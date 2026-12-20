#!/usr/bin/env python3
"""Stage 3: one LLM call that explains the codebase from the digest plus key source excerpts.

Usage:
  python ask.py out/graph.json --repo <repo>            # dry run: build prompt, count tokens, show cost
  python ask.py out/graph.json --repo <repo> --send     # the one paid call (needs ANTHROPIC_API_KEY)

Writes out/prompt.md (exactly what is sent; read it before --send: it contains your source code)
and, with --send, out/answer.md, which docs.py turns into out/docs/. Without --send no model call is made, but with an
API key set the prompt still goes to the free count_tokens endpoint for an exact count. Never above --max-cost.
"""
import argparse
import json
import os
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # works under python -I too
from report import Graph, load_rules  # noqa: E402

# USD per million tokens (input, output), from Anthropic's price list as of 2026-11; check before relying on it
PRICES = {'claude-sonnet-5-5': (2.0, 10.0), 'claude-opus-5-5': (4.0, 20.0), 'claude-haiku-5-5': (0.10, 0.50)}

# {stack}, {project}, {data_access_how}: from the stack's rules.py
SYSTEM = """You are a senior engineer onboarding onto a {stack} codebase that your team has taken over.
You receive a static-analysis digest (entry points, call trees, data access, integrations, type catalog, possibly
unused code, analysis gaps) and source excerpts of the most important methods. You get this one request only:
there is no follow-up, so put everything into this answer.

Rules:
- Base every statement on the digest or the excerpts. Name the class/method it comes from.
- Mark anything you infer rather than read as "(inferred)". Do not invent behaviour, configuration values or business rules.
- The digest lists its own analysis gaps; when a conclusion depends on one, say so.
- <data_access> lists, per entry point, the tables it may write and the tables it only reads (static:
  {data_access_how}). Take reads and writes from it; do not call a flow read-only if it
  lists writes there.
- Prefer grouping by business capability over listing every endpoint.
- Respect the length limits in the task: a reader drowning in detail reads nothing."""

TASK = """Write onboarding docs for a developer who just took over this codebase. They read the way a developer
reads a new {project}: what is it and how is it built, how is it organized, what comes in (controllers,
listeners, jobs), what it stores, how the main things work, what it talks to, what to worry about.

Tables of endpoints, entities, fields, config keys and unused code are generated separately from the analysis:
do NOT repeat them. Write the explanations a table cannot give. Open every part with a 2-3 line summary, then
detail, so a reader can stop at any depth. Bullets and short paragraphs; at most 25 words per sentence.

Reply with exactly these parts, each starting with its marker line, nothing before the first marker:

=== README.md ===
At most 300 words: the big picture for a first read, in plain words. No class or method names before section 6;
detail belongs in the other parts. Exactly these headings, in this order (section 7 is added by a script):
- "> **In one line:** " what the system is, in at most 15 words.
- "## 1. What it does": 2-3 sentences. What it stores and does, and how it is used (API, screens, events).
- "## 2. Who uses it": one bullet per kind of user or calling system, "- **Who:** what they do with it".
- "## 3. How it works": a list a script turns into a diagram, exactly in this form, 4-9 bullets, no other text:
  "- Called by: <who calls it>", then "- The system: <what runs, in a few words>", then one bullet per thing it
  uses, "- <Database | Payments | Mail | Files | Search...>: <products, when the digest shows them (MySQL, Stripe, S3)>".
- "## 4. Main features": 5-8 bullets, a few words each.
- "## 5. How the code is organised": a table "| Module | Holds |", one row per build module or top-level package.
- "## 6. Where to start reading": 2-4 files to open first, each "- `full/path/File.java`: why, in a few words".
  Do not list the doc pages: their reading order is at the top of the page.

=== architecture.md ===
500-900 words. Modules and packages and their roles, the request path through the layers, and the cross-cutting
parts: security, transactions, error handling, caching, validation, events. A "## Where each feature lives" list: one
line per business capability, naming its main classes (controller, service, entity). Point out where the code breaks
its own pattern.

=== flows.md ===
The 6-10 most important flows, write paths first, 100-200 words each. Per flow: a "## name" heading, the trigger,
numbered steps as class.method, data read and written, outside calls, and what happens on failure.

=== risks.md ===
Top 10 risks ranked by impact (what, where as class.method, why it matters), then "## Questions for the previous team"
(at most 8). Unused code is listed separately: mention it only when it matters for a risk.

=== controllers ===
One line per controller, exactly: "- Name: what it is for, in at most 15 words". Controllers: {controllers}

=== entities ===
One line per entity, exactly: "- Name: what it represents, in at most 15 words". Entities: {entities}"""


def est_tokens(s):
    return len(s) // 4  # shortcut: chars/4, only used when no API key is set for count_tokens


def excerpts(g, repo, budget, rules):
    """Source of entry handlers first, then the most-called methods, until the token budget is spent."""
    nodes = {n['id']: n for n in g['nodes']}
    fan_in = Counter(e['dst'] for e in g['edges'] if e['kind'] == 'calls')
    methods = [n for n in g['nodes'] if n['kind'] == 'method' and n.get('line') and not nodes[n['type']].get('test')
               and not n.get('abstract') and not rules.ACCESSOR.match(n['name']) and not rules.SETTER.match(n['name'])]
    entries = sorted((m for m in methods if m.get('entry')), key=lambda m: m['id'])
    # logic lives in services, not in thin controller handlers: those get 70% of the budget
    others = sorted((m for m in methods if not m.get('entry')), key=lambda m: (-fan_in[m['id']] - 3 * bool(m.get('sql')), m['id']))
    ranked = entries + others
    out, cache = [], {}
    cap = {True: budget * 0.3, False: budget * 0.7}
    spent = {True: 0, False: 0}
    for m in ranked:
        f = nodes[m['type']]['file']
        if f not in cache:
            p = repo / f
            cache[f] = p.read_text('utf-8', 'replace').splitlines() if p.is_file() else None
        lines = cache[f]
        if lines is None:
            continue
        block = f"### {m['id']} ({f}:{m['line']}-{m['end_line']})\n```{Path(f).suffix[1:]}\n" + '\n'.join(lines[m['line'] - 1:m['end_line']]) + '\n```'
        kind = bool(m.get('entry'))
        if spent[kind] + est_tokens(block) > cap[kind]:
            continue  # a smaller one may still fit
        out.append(block)
        spent[kind] += est_tokens(block)
    missing = sum(1 for f, v in cache.items() if v is None)
    return out, len(ranked), missing


def data_access(graph_path, budget):
    """One line per entry point: tables it may write / only read, from docs.reach(). Writers and non-HTTP first."""
    from docs import reach
    G = Graph(json.loads(Path(graph_path).read_text('utf-8')), include_tests=False)
    rows = []
    for m in G.methods.values():
        e = m.get('entry')
        if not e or e['kind'] == 'main':
            continue
        w, r, _ = reach(G, m['id'])
        if not (w or r):
            continue
        what = f"{e['verb']} {e['path']}" if e['kind'] == 'http' else f"{e['kind']} {e.get('detail', '')}".strip()
        line = f"- {what} `{G.tname(m['type'])}.{m['name']}`: writes {', '.join(w) or '-'}; only reads {', '.join(r) or '-'}"
        rows.append(((e['kind'] == 'http', not w, what), line))
    out, used = [], 0
    for _, line in sorted(rows):
        if used + est_tokens(line) > budget:
            out.append(f'- ... {len(rows) - len(out)} more entry points cut (--data-tokens)')
            break
        out.append(line)
        used += est_tokens(line)
    return '\n'.join(out), len(rows)


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument('graph')
    ap.add_argument('--repo', required=True, help='root of the project the graph was built from')
    ap.add_argument('--model', default='claude-sonnet-5-5')
    ap.add_argument('--source-tokens', type=int, default=100000, help='approx tokens of source excerpts to include')
    ap.add_argument('--digest-tokens', type=int, default=0, help='cap the digest (report.py --budget); 0 = uncut')
    ap.add_argument('--data-tokens', type=int, default=8000, help='approx tokens for the per-entry-point table list')
    ap.add_argument('--max-output', type=int, default=64000, help='max output tokens (thinking included)')
    ap.add_argument('--effort', default='high', choices=['low', 'medium', 'high', 'xhigh', 'max'])
    ap.add_argument('--max-cost', type=float, default=3.0, help='refuse to send if the worst case costs more (USD)')
    ap.add_argument('--send', action='store_true', help='make the paid call')
    ap.add_argument('-o', '--out', default=None, help='answer file (default: answer.md next to the graph); docs/ is built from it')
    a = ap.parse_args()

    graph_path, repo = Path(a.graph), Path(a.repo)
    outdir = graph_path.parent
    if not repo.is_dir():
        sys.exit(f'[ask] ERROR: --repo {repo} is not a directory')
    g = json.loads(graph_path.read_text('utf-8'))
    rules = load_rules(g)  # before report.py runs: its error for an unknown stack would be swallowed in its captured output

    # uncut by default: the model has room and the cost check below is the limit; --digest-tokens for small contexts
    digest_path = outdir / ('digest-full.md' if not a.digest_tokens else f'digest-{a.digest_tokens}.md')
    subprocess.run([sys.executable, Path(__file__).with_name('report.py'), graph_path, '-o', digest_path,
                    '--budget', str(a.digest_tokens or 100000000)], check=True, capture_output=True)
    digest = digest_path.read_text('utf-8')
    system = SYSTEM.format(stack=rules.PROMPT_STACK, data_access_how=rules.DATA_ACCESS_HOW)
    src, ranked, missing = excerpts(g, repo, a.source_tokens, rules)
    data, ndata = data_access(graph_path, a.data_tokens)
    print(f'[ask] data access: {ndata} entry points with tables (~{est_tokens(data)} tokens)')
    print(f'[ask] digest ~{est_tokens(digest)} tokens; source excerpts: {len(src)} of {ranked} methods (~{a.source_tokens} token cap)')
    if missing:
        print(f'[ask] WARNING: {missing} source files not found under --repo {repo}. Is it the same repo as the graph?')
    if not src:
        print('[ask] WARNING: no source excerpts. The answer will rest on the digest alone.')

    types = [n for n in g['nodes'] if n['kind'] == 'type' and not n.get('test')]
    ctrl = sorted({n['name'] for n in types if n.get('role') == 'controller'})
    ents = sorted({n['name'] for n in types if n.get('role') == 'entity'})
    task = TASK.format(project=rules.PROMPT_PROJECT, controllers=', '.join(ctrl) or '(none found)', entities=', '.join(ents) or '(none found)')
    user = f"<digest>\n{digest}\n</digest>\n\n<data_access>\n{data}\n</data_access>\n\n<source_excerpts>\n" + '\n\n'.join(src) + f"\n</source_excerpts>\n\n{task}"
    prompt_path = outdir / 'prompt.md'
    prompt_path.write_text(f'<!-- system -->\n{system}\n\n<!-- user -->\n{user}\n', 'utf-8')
    messages = [{'role': 'user', 'content': user}]

    price_in, price_out = PRICES.get(a.model, (None, None))
    if price_in is None:
        sys.exit(f'[ask] ERROR: no price for {a.model}; add it to PRICES')
    have_key = bool(os.environ.get('ANTHROPIC_API_KEY') or os.environ.get('ANTHROPIC_AUTH_TOKEN'))
    client = None
    if have_key:
        import anthropic
        client = anthropic.Anthropic()
        tin = client.messages.count_tokens(model=a.model, system=system, messages=messages).input_tokens  # free
        how = 'exact (count_tokens)'
    else:
        tin = est_tokens(system + user)
        how = 'ESTIMATE chars/4, code often runs 20-30% higher; set ANTHROPIC_API_KEY for an exact count'
    worst = tin * price_in / 1e6 + a.max_output * price_out / 1e6
    print(f'[ask] input {tin} tokens ({how})')
    print(f'[ask] cost: input ${tin * price_in / 1e6:.2f} + output up to ${a.max_output * price_out / 1e6:.2f} '
          f'= worst case ${worst:.2f} on {a.model} (cap --max-cost ${a.max_cost:.2f})')
    print(f'[ask] wrote {prompt_path}: this is exactly what would be sent, source code included. Read it first.')

    if not a.send:
        print('[ask] dry run: ' + ('no model call; the prompt went only to count_tokens' if client else 'nothing sent')
              + '. Add --send to make the call.')
        return
    if not client:
        sys.exit('[ask] ERROR: --send needs ANTHROPIC_API_KEY (the key Claude Code uses works).')
    if worst > a.max_cost:
        sys.exit(f'[ask] NOT SENT: worst case ${worst:.2f} > --max-cost ${a.max_cost:.2f}. Lower --source-tokens/--max-output or raise --max-cost.')

    print('[ask] sending (streaming; long answers take minutes)...', flush=True)
    chars = 0
    with client.beta.messages.stream(
        model=a.model, max_tokens=a.max_output, system=system, messages=messages,
        output_config={'effort': a.effort},
        betas=['server-side-fallback-2026-07-01'], fallbacks='default',  # a declined request is retried on a fallback model
    ) as stream:
        for text in stream.text_stream:
            chars += len(text)
            if chars // 4000 != (chars - len(text)) // 4000:
                print(f'[ask]   ...{chars // 4} tokens of answer', flush=True)
        msg = stream.get_final_message()

    u = msg.usage
    cost = u.input_tokens * price_in / 1e6 + u.output_tokens * price_out / 1e6
    print(f'[ask] done: model {msg.model}, stop {msg.stop_reason}, input {u.input_tokens}, output {u.output_tokens} tokens, ~${cost:.2f}')
    if msg.stop_reason == 'refusal':
        sys.exit(f'[ask] ERROR: request declined ({getattr(msg.stop_details, "category", None)}); nothing saved.')
    answer = ''.join(b.text for b in msg.content if b.type == 'text')
    out = Path(a.out or outdir / 'answer.md')
    out.write_text(answer + f'\n\n<!-- {msg.model}, {u.input_tokens} in / {u.output_tokens} out, ~${cost:.2f} -->\n', 'utf-8')
    if msg.stop_reason == 'max_tokens':
        print(f'[ask] WARNING: answer cut off at --max-output {a.max_output}; later sections are missing. Raise it and resend.')
    if not answer.strip():
        print('[ask] WARNING: empty answer.')
    print(f'[ask] wrote {out} ({len(answer)} chars, parts: {len(re.findall(r"^=== .+ ===$", answer, re.M))}/6)')
    subprocess.run([sys.executable, Path(__file__).with_name('docs.py'), graph_path, '--answer', out], check=True)


if __name__ == '__main__':
    main()
