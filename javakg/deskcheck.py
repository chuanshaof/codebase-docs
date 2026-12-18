#!/usr/bin/env python3
"""Desk check: can a reader answer real questions from docs/ alone? Local, no LLM.

Usage:
  python deskcheck.py out/graph.json                          # writes out/deskcheck-prompt.md (docs + questions)
  python deskcheck.py out/graph.json --grade out/deskcheck-answer.md   # grades the answer -> out/deskcheck.md

Questions come from the graph, so their answers are known: which classes run for a write endpoint, which
endpoints touch a table, what a listener or job does. A fresh agent (or the API) answers from the docs only and
writes "GAP: ..." wherever the docs were silent. Grading compares the class and table names in each answer with
the graph. Low recall or many GAPs point at what the docs (or the task in ask.py) should cover better.
The report goes next to docs/, not inside it.
"""
import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # works under python -I too
from docs import reach  # noqa: E402
from report import Graph  # noqa: E402

TABLE_DEPTH = 4  # tables reached deeper than this are incidental (lookups of reference data)
INSTRUCTIONS = """You are a developer who just joined the team. Answer the questions below using ONLY the documentation
in <docs>. Do not guess from general knowledge of similar systems.

For each question write a "## Q<n>" heading, then:
- the answer, naming classes as `ClassName` or `ClassName.method` and tables as `table_name`, in backticks;
- one line per gap: "GAP: <what you needed and could not find>", whenever the docs did not say.
If the docs do not answer a question at all, write only the GAP lines. Nothing else."""


def path_types(G, start, depth=6):
    """Project classes reached from a method through calls and links, nearest first."""
    seen, order, todo = {start}, [], [(start, 0)]
    while todo:
        mid, d = todo.pop(0)
        m = G.methods.get(mid)
        if m is not None and m['kind'] == 'inherited' and m['type'] in G.nodes:  # e.g. Spring Data save() on a repository
            name = G.nodes[m['type']]['name']
            if name not in order:
                order.append(name)
            continue
        if m is None or m['kind'] != 'method' or (mid != start and (G.is_accessor(m) or re.match(r'^set[A-Z]', m['name']))):
            continue  # getters and setters on data objects are not steps of a flow
        name = G.nodes[m['type']]['name']
        if name not in order and G.nodes[m['type']]['role'] != 'entity':
            order.append(name)
        if d >= depth:
            continue
        for e in G.out[mid]:
            if e['kind'] in ('calls', 'remote'):
                for nxt in [e['dst']] + G.impls.get(e['dst'], []):
                    if nxt not in seen:
                        seen.add(nxt)
                        todo.append((nxt, d + 1))
    return order


def questions(G):
    entries = [m for m in G.methods.values() if m.get('entry')]
    http = [m for m in entries if m['entry']['kind'] == 'http']
    qs = []
    writes = [m for m in http if re.search(r'POST|PUT|DELETE|PATCH', m['entry']['verb'])]
    picked = []
    for m in sorted(writes or http, key=lambda m: (-len(path_types(G, m['id'])), m['id'])):
        if len(picked) == 2:
            break
        if any(p['type'] == m['type'] for p in picked):
            continue  # two different controllers say more than two endpoints of one
        picked.append(m)
    for m in picked:
        data, _ = reach(G, m['id'], depth=TABLE_DEPTH)
        qs.append({'q': f"What happens when a client calls `{m['entry']['verb']} {m['entry']['path']}`? "
                        'Name the classes involved in call order, and the tables it reads or writes.',
                   'classes': path_types(G, m['id']), 'tables': data})
    by_table = {}
    for m in http:
        for tb in reach(G, m['id'], depth=TABLE_DEPTH)[0]:
            by_table.setdefault(tb, []).append(m)
    if by_table:
        tb, ms = max(sorted(by_table.items()), key=lambda x: len(x[1]))
        qs.append({'q': f"Which endpoints read or write the table `{tb}`, and through which repository or data-access class?",
                   'classes': sorted({G.nodes[m['type']]['name'] for m in ms}), 'tables': [tb]})
    other = [m for m in entries if m['entry']['kind'] not in ('http', 'main') and len(path_types(G, m['id'])) > 1]
    if other:
        m = sorted(other, key=lambda m: (-len(path_types(G, m['id'])), m['id']))[0]
        data, _ = reach(G, m['id'], depth=TABLE_DEPTH)
        qs.append({'q': f"What does `{G.tname(m['type'])}.{m['name']}` ({m['entry']['kind']}) do, step by step, and what data does it change?",
                   'classes': path_types(G, m['id']), 'tables': data})
    qs.append({'q': 'You must add a new field to the most important business entity and return it from the API. '
                    'Which files do you change, in which order?', 'classes': [], 'tables': []})
    return qs


def grade(answer, qs):
    parts = re.split(r'^##\s*Q(\d+)\s*$', answer, flags=re.M)
    by_q = {int(parts[i]): parts[i + 1] for i in range(1, len(parts) - 1, 2)}
    rows, gaps = [], []
    for i, q in enumerate(qs, 1):
        text = by_q.get(i, '')
        cited = set(re.findall(r'`([^`]+)`', text))
        names = {c.split('.')[0].split('(')[0] for c in cited}
        want = set(q['classes'][:8])  # the first classes on the path matter most; deep helpers are optional
        hit_c = want & names
        hit_t = set(q['tables']) & {c.strip() for c in cited}
        g = [x.strip() for x in re.findall(r'^\s*[-*]?\s*GAP:\s*(.+)$', text, re.M)]
        gaps += [(i, x) for x in g]
        rows.append((i, len(hit_c), len(want), len(hit_t), len(q['tables']), len(g), sorted(want - names), sorted(set(q['tables']) - hit_t)))
    return rows, gaps


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument('graph')
    ap.add_argument('--docs', help='docs folder (default: docs/ next to the graph)')
    ap.add_argument('--grade', help='answer file to grade')
    a = ap.parse_args()
    g = json.loads(Path(a.graph).read_text('utf-8'))
    G = Graph(g, include_tests=False)
    out = Path(a.graph).parent
    qs = questions(G)
    (out / 'deskcheck-questions.json').write_text(json.dumps(qs, indent=1), 'utf-8')
    if not a.grade:
        docs = Path(a.docs or out / 'docs')
        files = sorted(docs.glob('*.md'))
        if not files:
            sys.exit(f'[deskcheck] ERROR: no docs in {docs}. Run docs.py first.')
        body = '\n\n'.join(f'<doc name="{f.name}">\n{f.read_text("utf-8")}\n</doc>' for f in files)
        qtext = '\n'.join(f'Q{i}. {q["q"]}' for i, q in enumerate(qs, 1))
        (out / 'deskcheck-prompt.md').write_text(f'{INSTRUCTIONS}\n\n<docs>\n{body}\n</docs>\n\n<questions>\n{qtext}\n</questions>\n', 'utf-8')
        print(f'[deskcheck] {len(qs)} questions from the graph; wrote {out / "deskcheck-prompt.md"} '
              f'(~{len(body) // 4} tokens of docs). Give it to a fresh agent, save the reply, then run --grade.')
        return
    rows, gaps = grade(Path(a.grade).read_text('utf-8'), qs)
    rep = ['# Desk check', '', 'A fresh reader answered questions from docs/ alone. Expected names come from the code graph.', '',
           '| Q | question | classes named | tables named | gaps | missed |', '|---|---|---|---|---|---|']
    for (i, hc, wc, ht, wt, ng, mc, mt), q in zip(rows, qs):
        missed = ', '.join(f'`{x}`' for x in mc + mt)
        rep.append(f"| {i} | {q['q'][:90]} | {hc}/{wc} | {ht}/{wt} | {ng} | {missed} |")
    rep += ['', '## Gaps reported by the reader'] + ([f'- Q{i}: {x}' for i, x in gaps] or ['- none'])
    (out / 'deskcheck.md').write_text('\n'.join(rep) + '\n', 'utf-8')
    hc, wc = sum(r[1] for r in rows), sum(r[2] for r in rows)
    ht, wt = sum(r[3] for r in rows), sum(r[4] for r in rows)
    print(f'[deskcheck] classes named {hc}/{wc}, tables named {ht}/{wt}, gaps {len(gaps)}; wrote {out / "deskcheck.md"}')
    if wc and hc / wc < 0.5:
        print('[deskcheck] WARNING: the reader found under half of the expected classes: the docs do not explain the flows well enough.')


if __name__ == '__main__':
    main()
