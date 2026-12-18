#!/usr/bin/env python3
"""Stage 3: one LLM call that explains the codebase from the digest plus key source excerpts.

Usage:
  python ask.py out/graph.json --repo <java-repo>            # dry run: build prompt, count tokens, show cost
  python ask.py out/graph.json --repo <java-repo> --send     # the one paid call (needs ANTHROPIC_API_KEY)

Writes out/prompt.md (exactly what is sent; read it before --send: it contains your source code)
and, with --send, out/overview.md. Nothing is sent without --send, and never above --max-cost.
"""
import argparse
import json
import os
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

# USD per million tokens (input, output), from Anthropic's price list as of 2026-11; check before relying on it
PRICES = {'claude-sonnet-5-5': (2.0, 10.0), 'claude-opus-5-5': (4.0, 20.0), 'claude-haiku-5-5': (0.10, 0.50)}
ACCESSOR = re.compile(r'^(get|is|has|set)[A-Z]')

SYSTEM = """You are a senior engineer onboarding onto a Java (Maven, Spring) codebase that your team has taken over.
You receive a static-analysis digest (entry points, call trees, data access, integrations, type catalog, possibly
unused code, analysis gaps) and source excerpts of the most important methods. You get this one request only:
there is no follow-up, so put everything into this answer.

Rules:
- Base every statement on the digest or the excerpts. Name the class/method it comes from.
- Mark anything you infer rather than read as "(inferred)". Do not invent behaviour, configuration values or business rules.
- The digest lists its own analysis gaps; when a conclusion depends on one, say so.
- Prefer grouping by business capability over listing every endpoint.
- Respect the length limits in the task: a reader drowning in detail reads nothing."""

TASK = """Write a markdown document for a developer who has 10 minutes. Short beats complete: pick the most
important items, never list everything. Bullets and tables, one fact per line, at most 20 words per sentence.
Whole document at most 1,500 words. Use exactly these sections and stay within each limit:

# In short
5 bullets: what the system is for, who calls it, the main tech, the biggest risk, the first thing to read.

# 1. What this system does
At most 6 bullets, one per business capability, each naming its main controller or entry class.

# 2. Architecture
One request-path line (for example Controller -> Service -> Repository -> DB), then a table of at most
8 rows: module/package | role. Then one line each for data stores, external systems, messaging, scheduled work.

# 3. Key flows
The 5 most important flows only, write paths first. For each: a heading, then one line of
class.method -> class.method steps, then one line for data written and one for what can go wrong.
End with one line naming the other flows by group, without detail.

# 4. Domain model
A table of at most 10 core entities: entity | table | one-line meaning. Status values only if they drive a flow.

# 5. Top risks
The 5 highest-impact findings, ranked. Each: one line saying what and where (class.method), one line saying why it matters.

# 6. Questions for the previous team
At most 6, one line each.

# 7. Where to start reading
5 files in order, one line each on why."""


def est_tokens(s):
    return len(s) // 4  # shortcut: chars/4, only used when no API key is set for count_tokens


def excerpts(g, repo, budget):
    """Source of entry handlers first, then the most-called methods, until the token budget is spent."""
    nodes = {n['id']: n for n in g['nodes']}
    fan_in = Counter(e['dst'] for e in g['edges'] if e['kind'] == 'calls')
    methods = [n for n in g['nodes'] if n['kind'] == 'method' and n.get('line') and not nodes[n['type']].get('test')
               and not n.get('abstract') and not ACCESSOR.match(n['name'])]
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
        block = f"### {m['id']} ({f}:{m['line']}-{m['end_line']})\n```java\n" + '\n'.join(lines[m['line'] - 1:m['end_line']]) + '\n```'
        kind = bool(m.get('entry'))
        if spent[kind] + est_tokens(block) > cap[kind]:
            continue  # a smaller one may still fit
        out.append(block)
        spent[kind] += est_tokens(block)
    missing = sum(1 for f, v in cache.items() if v is None)
    return out, len(ranked), missing


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument('graph')
    ap.add_argument('--repo', required=True, help='root of the Java project the graph was built from')
    ap.add_argument('--model', default='claude-sonnet-5-5')
    ap.add_argument('--source-tokens', type=int, default=100000, help='approx tokens of source excerpts to include')
    ap.add_argument('--digest-tokens', type=int, default=0, help='cap the digest (report.py --budget); 0 = uncut')
    ap.add_argument('--max-output', type=int, default=48000, help='max output tokens (thinking included)')
    ap.add_argument('--effort', default='high', choices=['low', 'medium', 'high', 'xhigh', 'max'])
    ap.add_argument('--max-cost', type=float, default=3.0, help='refuse to send if the worst case costs more (USD)')
    ap.add_argument('--send', action='store_true', help='make the paid call')
    ap.add_argument('-o', '--out', default=None, help='answer file (default: overview.md next to the graph)')
    a = ap.parse_args()

    graph_path, repo = Path(a.graph), Path(a.repo)
    outdir = graph_path.parent
    if not repo.is_dir():
        sys.exit(f'[ask] ERROR: --repo {repo} is not a directory')
    g = json.loads(graph_path.read_text('utf-8'))

    # uncut by default: the model has room and the cost check below is the limit; --digest-tokens for small contexts
    digest_path = outdir / ('digest-full.md' if not a.digest_tokens else f'digest-{a.digest_tokens}.md')
    subprocess.run([sys.executable, Path(__file__).with_name('report.py'), graph_path, '-o', digest_path,
                    '--budget', str(a.digest_tokens or 100000000)], check=True, capture_output=True)
    digest = digest_path.read_text('utf-8')
    src, ranked, missing = excerpts(g, repo, a.source_tokens)
    print(f'[ask] digest ~{est_tokens(digest)} tokens; source excerpts: {len(src)} of {ranked} methods (~{a.source_tokens} token cap)')
    if missing:
        print(f'[ask] WARNING: {missing} source files not found under --repo {repo}. Is it the same repo as the graph?')
    if not src:
        print('[ask] WARNING: no source excerpts. The answer will rest on the digest alone.')

    user = f"<digest>\n{digest}\n</digest>\n\n<source_excerpts>\n" + '\n\n'.join(src) + f"\n</source_excerpts>\n\n{TASK}"
    prompt_path = outdir / 'prompt.md'
    prompt_path.write_text(f'<!-- system -->\n{SYSTEM}\n\n<!-- user -->\n{user}\n', 'utf-8')
    messages = [{'role': 'user', 'content': user}]

    price_in, price_out = PRICES.get(a.model, (None, None))
    if price_in is None:
        sys.exit(f'[ask] ERROR: no price for {a.model}; add it to PRICES')
    have_key = bool(os.environ.get('ANTHROPIC_API_KEY') or os.environ.get('ANTHROPIC_AUTH_TOKEN'))
    client = None
    if have_key:
        import anthropic
        client = anthropic.Anthropic()
        tin = client.messages.count_tokens(model=a.model, system=SYSTEM, messages=messages).input_tokens  # free
        how = 'exact (count_tokens)'
    else:
        tin = est_tokens(SYSTEM + user)
        how = 'ESTIMATE chars/4, code often runs 20-30% higher; set ANTHROPIC_API_KEY for an exact count'
    worst = tin * price_in / 1e6 + a.max_output * price_out / 1e6
    print(f'[ask] input {tin} tokens ({how})')
    print(f'[ask] cost: input ${tin * price_in / 1e6:.2f} + output up to ${a.max_output * price_out / 1e6:.2f} '
          f'= worst case ${worst:.2f} on {a.model} (cap --max-cost ${a.max_cost:.2f})')
    print(f'[ask] wrote {prompt_path}: this is exactly what would be sent, source code included. Read it first.')

    if not a.send:
        print('[ask] dry run: nothing sent. Add --send to make the call.')
        return
    if not client:
        sys.exit('[ask] ERROR: --send needs ANTHROPIC_API_KEY (the key Claude Code uses works).')
    if worst > a.max_cost:
        sys.exit(f'[ask] NOT SENT: worst case ${worst:.2f} > --max-cost ${a.max_cost:.2f}. Lower --source-tokens/--max-output or raise --max-cost.')

    print('[ask] sending (streaming; long answers take minutes)...', flush=True)
    chars = 0
    with client.beta.messages.stream(
        model=a.model, max_tokens=a.max_output, system=SYSTEM, messages=messages,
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
    out = Path(a.out or outdir / 'overview.md')
    out.write_text(answer + f'\n\n<!-- {msg.model}, {u.input_tokens} in / {u.output_tokens} out, ~${cost:.2f} -->\n', 'utf-8')
    if msg.stop_reason == 'max_tokens':
        print(f'[ask] WARNING: answer cut off at --max-output {a.max_output}; later sections are missing. Raise it and resend.')
    if not answer.strip():
        print('[ask] WARNING: empty answer.')
    print(f'[ask] wrote {out} ({len(answer)} chars, sections: {len(re.findall(r"^# ", answer, re.M))}/7)')


if __name__ == '__main__':
    main()
