#!/usr/bin/env python3
"""Answer-side lookup: the part of graph.json and the docs that a question is about, so a follow-up needs no code search.

Local and free. Matches the question's words against type, method, table and route names, then prints for each
matched type its file, the doc pages that mention it, and per method the line range, callers and calls.

  python lookup.py <out>/.work/graph.json "how does a refund reach the payment gateway?"
"""
import argparse
import difflib
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # works under python -I too
from report import COMMON_WORDS, Graph, est_tokens, label, noise  # noqa: E402

# question words that never name code
QUESTION_WORDS = set("""how what where when why which who whom whose does did do done can could should would will was were
are been being has have had this that these those there here into onto out about after before then than them they
their its it our your you me my we us an any some each every work works working happen happens handled handle
called call calls used use uses using show tells tell explain mean means goes going get gets got make makes made""".split())


ENDINGS = {'s', 'es', 'd', 'ed', 'led', 'ing', 'ling'}


def words(name):
    return {w.lower() for w in re.findall(r'[A-Z]+(?=[A-Z][a-z])|[A-Z]?[a-z]+|[A-Z]+|\d+', name or '')}


def question_words(q):
    return sorted({w for w in words(q) if len(w) >= 3 and w not in COMMON_WORDS and w not in QUESTION_WORDS})


def hits(qws, names):
    """The question words that match a name's words: the name word may extend the question word (pay ~ payment), the
    question word only by an ending (refunds ~ refund, cancelled ~ cancel), so customer does not match Custom."""
    nw = {w for w in names if len(w) >= 3}
    return {q for q in qws if any(w.startswith(q) or (q.startswith(w) and q[len(w):] in ENDINGS) for w in nw)}


def doc_mentions(docs, name, limit=4):
    pat = re.compile(rf'\b{re.escape(name)}\b')
    out = []
    for p in docs:
        for i, line in enumerate(p.read_text('utf-8', 'replace').splitlines(), 1):
            if pat.search(line):
                out.append(f'{p.name if p.parent.name != "reference" else "reference/" + p.name}:{i}')
                break  # first mention per page is enough to point the reader there
    return out[:limit]


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument('graph')
    ap.add_argument('question')
    ap.add_argument('--docs', help='the docs folder (default: the folder holding .work/)')
    ap.add_argument('--tokens', type=int, default=4000, help='approx size of the output')
    a = ap.parse_args()
    gp = Path(a.graph)
    g = json.loads(gp.read_text('utf-8'))
    G = Graph(g, include_tests=False)
    docs_dir = Path(a.docs) if a.docs else (gp.parent.parent if gp.parent.name == '.work' else gp.parent)
    docs = sorted(docs_dir.glob('*.md')) + sorted(docs_dir.glob('reference/*.md'))

    qws = question_words(a.question)
    if not qws:
        sys.exit('ERROR: no searchable words in the question. Name a class, table, route or feature.')

    score, why, meth_hits = defaultdict(int), defaultdict(set), defaultdict(set)
    for t in G.types.values():
        h = hits(qws, words(t['name']) | words(t.get('table')))
        if h:
            score[t['id']] += 3 * len(h)
            why[t['id']] |= h
    for m in G.methods.values():
        if m['kind'] != 'method' or G.is_accessor(m):
            continue
        e = m.get('entry') or {}
        # a word its class name already holds says nothing about the method (every method of CartFacade says cart)
        h = hits(qws, words(m['name']) | words(e.get('path')) | words(e.get('detail'))) - hits(qws, words(G.types[m['type']]['name']))
        if h:
            score[m['type']] += len(h) + (2 if e else 0)
            why[m['type']] |= h
            meth_hits[m['type']].add(m['id'])
    # tables named only in SQL (no entity class): credit the methods that touch them
    for m in G.methods.values():
        for q in m.get('sql', []):
            if any(hits(qws, words(tb)) for tb in q['tables']) and m['kind'] == 'method':
                score[m['type']] += 1
                meth_hits[m['type']].add(m['id'])
                why[m['type']] |= {w for tb in q['tables'] for w in hits(qws, words(tb))}

    ranked = sorted((t for t in score if t in G.types), key=lambda t: (-score[t], G.types[t]['role'] == 'other', t))  # DTOs last among equals
    found = set().union(*why.values()) if why else set()
    missing = [q for q in qws if q not in found]
    vocab = sorted({w for x in G.types.values() for w in words(x['name']) | words(x.get('table')) if len(w) >= 3}
                   | {w for x in G.methods.values() if x['kind'] == 'method' for w in words(x['name']) if len(w) >= 3})

    commits = [r.get('source', {}).get('commit') for r in g.get('repos') or []] or [g.get('source', {}).get('commit')]
    print(f"[lookup] graph of commit {', '.join(c[:10] for c in commits if c) or 'unknown (not a git checkout)'}: "
          'line numbers are from it; a newer checkout may have moved them.')
    print(f"[lookup] {g['meta']['root']}: question words {', '.join(qws)}; {len(ranked)} types match. "
          f"Paths are relative to the repo root.")
    if missing:
        near = {q: difflib.get_close_matches(q, vocab, n=4, cutoff=0.6) for q in missing}
        print('[lookup] WARNING: no name holds ' + '; '.join(f"'{q}'" + (f" (close: {', '.join(n)})" if n else '')
                                                         for q, n in near.items())
              + '. In-house abbreviations or words the code never uses: check the terms in 0-overview.md.')
    if not ranked:
        print('[lookup] WARNING: nothing in the graph matches. Answer from the docs pages, or name a class.')
        return

    out, left = [], []
    for tid in ranked:
        t = G.types[tid]
        ms = [m for m in G.methods.values() if m.get('type') == tid and m['kind'] == 'method' and not G.is_accessor(m)
              and not m.get('synthetic')]
        ms.sort(key=lambda m: m.get('line', 0))
        # full detail for the methods the question names and the entry points; the rest by name, so a big class fits
        full = [m for m in ms if m['id'] in meth_hits[tid] or m.get('entry')][:12] or ms[:8]
        block = [f"## {G.tname(tid)} ({t['role']} {t['type_kind']}) {t['file']}",
                 f"matched: {', '.join(sorted(why[tid]))}" + (f"; table `{t['table']}`" if t.get('table') else '')]
        pages = doc_mentions(docs, t['name'])
        block.append('docs: ' + (', '.join(pages) if pages else 'not mentioned in the pages'))
        for m in full:
            e = m.get('entry')
            line = f"- {m['name']}({', '.join(p[1] for p in m['params'])}) L{m.get('line')}-{m.get('end_line')}"
            line += f"  [entry {e['kind']}{' ' + e.get('verb', '') + ' ' + e.get('path', '') if e.get('path') else ''}]" if e else ''
            callers = sorted({f"{G.tname(G.methods[x['src']]['type'])}.{G.methods[x['src']]['name']}"
                              for x in G.inc[m['id']] if x['kind'] == 'calls' and x['src'] in G.methods})
            if callers:
                line += f"\n  called by: {', '.join(callers[:6])}" + (' ...' if len(callers) > 6 else '')
            calls = [label(G, G.methods[x['dst']], x.get('detail', '')) for x in G.calls(m['id']) if not noise(G, x)]
            if calls:
                line += f"\n  calls: {'; '.join(dict.fromkeys(calls))}"
            block.append(line)
        rest = [f"{m['name']} L{m.get('line')}" for m in ms if m not in full and not G.is_setter(m) and m['name'] != '<init>']
        if rest:
            block.append(f"- other methods: {', '.join(rest)}")
        text = '\n'.join(block)
        if est_tokens('\n\n'.join(out + [text])) > a.tokens and out:
            left.append(G.tname(tid))
            continue
        out.append(text)
    print('\n\n'.join(out))
    if left:
        print(f"\n[lookup] {len(left)} more types match, cut by --tokens {a.tokens}: {', '.join(left[:20])}"
              + (' ...' if len(left) > 20 else ''))


if __name__ == '__main__':
    main()
