#!/usr/bin/env python3
"""Answer-side lookup: the part of graph.json and the docs that a question is about, so a follow-up needs no code search.

Local and free. Matches the question's words against type, method, table and route names, then prints for each
matched type its file, the doc pages that mention it, and per method the line range, callers and calls.

  python lookup.py <out>/.work/graph.json "how does a refund reach the payment gateway?"
"""
import argparse
import difflib
import json
import math
import os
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
called call calls used use uses using show tells tell explain mean means goes going get gets got make makes made stuff
thing things someone somebody something people person kept keep keeps""".split())


PARTICLES = {'up', 'in', 'out', 'on', 'off', 'back', 'over', 'down'}
ENDINGS = {'s', 'es', 'd', 'ed', 'led', 'ing', 'ling'}


def words(name):
    return {w.lower() for w in re.findall(r'[A-Z]+(?=[A-Z][a-z])|[A-Z]?[a-z]+|[A-Z]+|\d+', name or '')}


def question_words(q):
    """The words worth searching for, plus each pair of words written apart that code writes as one (log in: login)."""
    raw = [w.lower() for w in re.findall(r'[A-Za-z]+', q)]
    # a verb and its particle, the verb also without its ending: signs up -> signup, logged in -> login
    joined = {re.sub(r'(?<=\w\w\w)(s|ed|ged|ing)$', '', a) + b for a, b in zip(raw, raw[1:]) if b in PARTICLES and len(a) >= 3}
    joined |= {a + b for a, b in zip(raw, raw[1:]) if b in PARTICLES and len(a) >= 3}
    return sorted({w for w in words(q) | joined if len(w) >= 3 and w not in COMMON_WORDS and w not in QUESTION_WORDS})


def doc_words(texts, qws, types):
    """Plain words to code names through the docs: a page line that holds a question word (a shopper checks out) links
    it to the names cited in backticks on that line and the two after it (`OrderApi.checkout`): {type id: words}."""
    by_name = defaultdict(set)
    for tid, t in types.items():
        by_name[t['name']].add(tid)
    out = defaultdict(set)
    for text in texts.values():
        lines = text.splitlines()
        for i, line in enumerate(lines):
            h = hits(qws, words(line))
            if h:
                for name in re.findall(r'`([A-Z]\w*)', '\n'.join(lines[i:i + 3])):
                    for tid in by_name.get(name, ()):
                        out[tid] |= h
    return out


def hits(qws, names):
    """The question words that match a name's words: the name word may extend the question word (pay ~ payment), the
    question word only by an ending (refunds ~ refund, cancelled ~ cancel), so customer does not match Custom."""
    nw = {w for w in names if len(w) >= 3}
    return {q for q in qws if any(w.startswith(q) or (q.startswith(w) and q[len(w):] in ENDINGS) for w in nw)}


def doc_mentions(texts, name, limit=4):
    pat = re.compile(rf'\b{re.escape(name)}\b')
    out = []
    for p, text in texts.items():
        for i, line in enumerate(text.splitlines(), 1):
            if pat.search(line):
                out.append(f'{p.name if p.parent.name != "reference" else "reference/" + p.name}:{i}')
                break  # first mention per page is enough to point the reader there
    return out[:limit]


LIST_PAGES = {'2-data-model.md', '5-api.md'}  # docs.py FILES: the pages that list rather than explain


def doc_sections(texts, qws, budget):
    """The docs sections a question is about, diagrams left out: the pages say in plain words what the code does and
    cite it, so plain wording (sign up, shops) reaches the right code where name matching misses it. Rarer words weigh
    more."""
    secs = []
    for p, text in texts.items():
        if p.parent.name == 'reference' or p.name in LIST_PAGES:
            continue  # lists of routes and tables: the graph part covers them
        for part in re.split(r'^## ', text, flags=re.M)[1:]:
            head, _, body = part.partition('\n')
            body = re.sub(r'^```.*?^```\n?', '', body, flags=re.M | re.S).strip()  # diagrams repeat the text
            secs.append((p, head.strip(), body, hits(qws, words(head)), hits(qws, words(body))))
    if not secs:
        return []
    df = {q: sum(1 for s in secs if q in s[3] | s[4]) for q in qws}
    idf = {q: math.log((len(secs) + 1) / (df[q] + 1)) + 0.1 for q in qws}
    total = sum(idf[q] for q in qws if df[q])  # a word no section uses says nothing about which one
    # the heading must hold a question word, and the section at least a third of the question's weight: one common word
    # (product, order) in a heading is not what the question is about
    score = [(3 * sum(idf[q] for q in s[3]) + sum(idf[q] for q in s[4] - s[3]), i) for i, s in enumerate(secs)
             if s[3] and sum(idf[q] for q in s[3] | s[4]) >= total / 3]
    out, left = [], budget
    ranked = sorted(score, key=lambda x: -x[0])[:2]
    for sc, i in ranked:
        if out and sc < ranked[0][0] / 2:
            break
        p, head, body = secs[i][:3]
        text = f"## From the docs: {p.name}, {head}\n{body}"
        if len(text) > left:
            if left < 300:
                break  # a heading and a line or two: not worth the space
            text = text[:left - 40].rsplit('\n', 1)[0] + f"\n(section cut: the rest is in {p.name})"
        out.append(text)
        left -= len(text)
    return out


def lookup(gp, question, tokens=4000, docs_dir=None, excerpt_tokens=0, repo=None, section_chars=0):
    """The lookup as lines of text. Raises ValueError when the question has no word to search for."""
    lines = []
    emit = lines.append
    g = json.loads(Path(gp).read_text('utf-8'))
    G = Graph(g, include_tests=False)
    docs = sorted(Path(docs_dir).glob('*.md')) + sorted(Path(docs_dir).glob('reference/*.md'))
    texts = {p: p.read_text('utf-8', 'replace') for p in docs}

    qws = question_words(question)
    if not qws:
        raise ValueError('no searchable words in the question. Name a class, table, route or feature.')

    name_w, meth_w, why, meth_hits, entry_hit = defaultdict(set), defaultdict(set), defaultdict(set), defaultdict(set), set()
    for t in G.types.values():
        name_w[t['id']] = hits(qws, words(t['name']) | words(t.get('table')))
    for m in G.methods.values():
        if m['kind'] != 'method' or G.is_accessor(m) or m['type'] not in G.types:
            continue
        e = m.get('entry') or {}
        # a word its class name already holds says nothing about the method (every method of CartFacade says cart)
        h = hits(qws, words(m['name']) | words(e.get('path')) | words(e.get('detail'))) - name_w[m['type']]
        # tables named only in SQL (no entity class): the methods that touch them
        h |= {w for q in m.get('sql', []) for tb in q['tables'] for w in hits(qws, words(tb))} - name_w[m['type']]
        if h:
            meth_w[m['type']] |= h
            meth_hits[m['type']].add(m['id'])
            if e:
                entry_hit.add(m['type'])
    doc_w = doc_words(texts, qws, G.types)
    for tid in G.types:
        why[tid] = name_w[tid] | meth_w[tid] | doc_w[tid]
    # a word few classes match tells more than one most of them match (order in a shop): weight by rarity (IDF)
    df = {q: sum(1 for w in why.values() if q in w) for q in qws}
    idf = {q: math.log((len(G.types) + 1) / (df[q] + 1)) + 0.1 for q in qws}
    score = {tid: 1.5 * sum(idf[q] for q in name_w[tid]) + sum(idf[q] for q in meth_w[tid] - name_w[tid])
             + 0.75 * sum(idf[q] for q in doc_w[tid] - name_w[tid] - meth_w[tid])  # the docs: weaker than a name
             + (0.5 if tid in entry_hit else 0) for tid in G.types if why[tid]}
    why = {k: v for k, v in why.items() if v}

    ranked = sorted(score, key=lambda t: (-score[t], G.types[t]['role'] == 'other', t))  # DTOs last among equals
    found = set().union(*why.values()) if why else set()
    typed = words(question)  # warn about the words asked, not the joined forms tried (signsup), nor one a join covered
    missing = [q for q in qws if q not in found and q in typed and not any(f.startswith(q) and f not in typed for f in found)]
    vocab = sorted({w for x in G.types.values() for w in words(x['name']) | words(x.get('table')) if len(w) >= 3}
                   | {w for x in G.methods.values() if x['kind'] == 'method' for w in words(x['name']) if len(w) >= 3})

    commits = [r.get('source', {}).get('commit') for r in g.get('repos') or []] or [g.get('source', {}).get('commit')]
    emit(f"[lookup] graph of commit {', '.join(c[:10] for c in commits if c) or 'unknown (not a git checkout)'}: "
          'line numbers are from it; a newer checkout may have moved them.')
    emit(f"[lookup] {g['meta']['root']}: question words {', '.join(qws)}; {len(ranked)} types match. "
          f"Paths are relative to the repo root.")
    if missing:
        near = {q: difflib.get_close_matches(q, vocab, n=4, cutoff=0.6) for q in missing}
        emit('[lookup] WARNING: no name holds ' + '; '.join(f"'{q}'" + (f" (close: {', '.join(n)})" if n else '')
                                                         for q, n in near.items())
              + '. In-house abbreviations or words the code never uses: check the terms in 0-overview.md.')
    sections = doc_sections(texts, qws, section_chars) if section_chars else []
    if sections:
        emit('\n\n'.join(sections))
    if not ranked:
        emit('[lookup] WARNING: nothing in the graph matches. Answer from the docs pages, or name a class.')
        return lines

    out, left, shown = [], [], []
    for tid in ranked:
        if out and score[tid] < score[ranked[0]] / 3:
            left.append(G.tname(tid))
            continue
        t = G.types[tid]
        ms = [m for m in G.methods.values() if m.get('type') == tid and m['kind'] == 'method' and not G.is_accessor(m)
              and not m.get('synthetic')]
        ms.sort(key=lambda m: m.get('line', 0))
        # full detail for the methods the question names and the entry points; the rest by name, so a big class fits
        full = [m for m in ms if m['id'] in meth_hits[tid] or m.get('entry')][:12] or ms[:8]
        block = [f"## {G.tname(tid)} ({t['role']} {t['type_kind']}) {t['file']}",
                 f"matched: {', '.join(sorted(why[tid]))}" + (f"; table `{t['table']}`" if t.get('table') else '')]
        pages = doc_mentions(texts, t['name'])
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
        if out and est_tokens('\n\n'.join(out + [text])) > tokens:
            left.append(G.tname(tid))
            continue
        out.append(text)
        shown.append(tid)
    emit('\n\n'.join(out))
    if left:
        emit(f"\n[lookup] {len(left)} more types match weakly or past --tokens {tokens}: {', '.join(left[:20])}"
              + (' ...' if len(left) > 20 else ''))
    if excerpt_tokens and repo:
        emit(excerpts(G, [m for tid in shown for m in sorted(meth_hits[tid], key=lambda x: G.methods[x].get('line', 0))
                          if G.methods[m].get('end_line')], repo, excerpt_tokens))
    return lines


def excerpts(G, mids, repo, budget):
    """The source of the methods the question names, as numbered lines, so the reader needs no file read for them."""
    out, files, skipped = ['## Source of the matched methods'], {}, []
    for mid in mids:
        m = G.methods[mid]
        if m.get('abstract') or G.is_setter(m):
            continue
        f = G.types[m['type']]['file']
        if f not in files:
            path = Path(repo) / f
            files[f] = path.read_text('utf-8', 'replace').splitlines() if path.is_file() else None
        src = files[f]
        if src is None:
            continue
        lo, hi = m['line'], m['end_line']  # the whole method: a cut one sends the reader to the file anyway
        text = f"{f}:{lo}-{hi}\n" + '\n'.join(f'{i} {src[i - 1]}' for i in range(lo, min(hi, len(src)) + 1))
        if est_tokens('\n'.join(out + [text])) > budget:
            skipped.append(f'{f}:{lo}-{hi}')  # too big for what is left: a smaller one after it may still fit
            continue
        out.append(text)
    if skipped:
        out.append(f"(more matched methods, over the budget: {', '.join(skipped[:6])})")
    missing = [f for f, v in files.items() if v is None]
    if missing:
        out.append(f"(source not found under {repo}: {', '.join(missing[:5])}; the graph may be from another checkout)")
    return '\n\n'.join(out) if len(out) > 1 else '(no source excerpts: the matched methods are abstract or not found)'


HOOK_CHARS = 9500  # Claude Code saves hook output over 10,000 characters to a file, and the model pays a request to read it


def fit(text, limit=HOOK_CHARS):
    """text cut at a line end to at most limit characters, saying so; the estimate in the budgets runs short on code."""
    if len(text) <= limit:
        return text
    note = '\n(cut to fit the hook size limit: open the docs pages or files above for more)'
    return text[:limit - len(note)].rsplit('\n', 1)[0] + note


ASKING = re.compile(r'\?|^\s*(how|what|where|why|which|who|when|does|do|is|are|can|explain|show|walk|tell)\b', re.I)


def find_graph(start):
    """<dir>/codebase-docs/.work/graph.json in the start folder or a parent (a skill's default output folder)."""
    for d in [Path(start), *Path(start).parents][:8]:
        if (d / 'codebase-docs' / '.work' / 'graph.json').is_file():
            return d / 'codebase-docs' / '.work' / 'graph.json'
        if (d / '.work' / 'graph.json').is_file():
            return d / '.work' / 'graph.json'
    return None


def hook():
    """UserPromptSubmit hook: for a question in a repo with codebase docs, add the lookup to the model's context, so
    it can answer in the turn already paid for instead of searching the code over several turns. Silent otherwise:
    it runs on every prompt and must never block one."""
    try:
        ev = json.load(sys.stdin)
        prompt = (ev.get('prompt') or '').strip()
        asked = re.match(r'/(?:codebase-docs:)?ask\b', prompt)  # the ask skill: always a question, never runs Bash itself
        if asked:
            prompt = prompt[asked.end():]
        elif prompt.startswith('/') or not ASKING.search(prompt):
            return  # another command, or not a question: add nothing
        if os.environ.get('CODEBASE_DOCS_LOOKUP', '').lower() in ('0', 'off', 'false'):
            return
        gp = find_graph(ev.get('cwd') or os.getcwd())
        if not gp:
            return
        out = gp.parent.parent
        # sizes: the docs sections, the graph part and the source share the hook's 9,500 characters
        text = '\n'.join(lookup(gp, prompt, tokens=700, docs_dir=out, excerpt_tokens=950, repo=out.parent, section_chars=2400))
    except Exception:  # noqa: BLE001 - a broken lookup must not stop the user's prompt
        return
    if '\n## ' not in text:
        return  # nothing matched: adding only warnings would cost tokens for no help
    print(fit(f"[codebase-docs] Local lookup for this question in {out} (docs pages there; paths relative to {out.parent}). "
              "The docs sections and source lines below are the current code's: do not read them again. Answer from them "
              "and the graph part; open other files only if these do not answer the question, and say so. Ignore it if the question is not about this code.\n" + text))


def main():
    if sys.argv[1:] == ['--hook']:
        return hook()
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument('graph')
    ap.add_argument('question')
    ap.add_argument('--docs', help='the docs folder (default: the folder holding .work/)')
    ap.add_argument('--tokens', type=int, default=4000, help='approx size of the graph part')
    ap.add_argument('--source-tokens', type=int, default=1500, help='approx size of the source excerpts; 0 = none')
    ap.add_argument('--repo', help='the repo root, for the excerpts (default: the folder holding the docs folder)')
    a = ap.parse_args()
    gp = Path(a.graph)
    docs_dir = Path(a.docs) if a.docs else (gp.parent.parent if gp.parent.name == '.work' else gp.parent)
    try:
        print('\n'.join(lookup(gp, a.question, a.tokens, docs_dir, a.source_tokens, Path(a.repo) if a.repo else docs_dir.parent)))
    except ValueError as e:
        sys.exit(f'ERROR: {e}')


if __name__ == '__main__':
    main()
