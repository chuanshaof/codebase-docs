#!/usr/bin/env python3
"""Stage 4: write human-readable docs (a docs/ folder) from graph.json, plus the LLM answer if there is one.

Usage: python docs.py out/graph.json [--answer out/answer.md] [-o out/docs]

Reference parts (API, data model, integrations, unused code) come from the graph: free, complete, exact.
Explanations (README, architecture, flows, risks, one line per controller/entity) come from the one LLM
answer written by ask.py. Without --answer the docs still get written, with the explanations left out.
"""
import argparse
import json
import re
from collections import defaultdict
from itertools import takewhile
from pathlib import Path

import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))  # works under python -I too
from report import Graph, dead_code, hotspots, source_line  # noqa: E402
import cite  # noqa: E402

# file names carry the reading order: 0-3 read top to bottom, 4-6 are tables to look things up in
FILES = {'README.md': '0-overview.md', 'architecture.md': '1-architecture.md', 'flows.md': '2-flows.md',
         'risks.md': '3-risks.md', 'api.md': '4-api.md', 'data-model.md': '5-data-model.md', 'integrations.md': '6-integrations.md'}
READ, LOOKUP = list(FILES)[:4], list(FILES)[4:]
LLM_PARTS = ['README.md', 'architecture.md', 'flows.md', 'risks.md', 'controllers', 'entities']
NO_ANSWER = '_(No LLM answer yet: run `ask.py --send`, then `docs.py --answer`. The tables below are complete without it.)_'


def parse_answer(text):
    """Split the answer on '=== name ===' lines into {name: body}."""
    parts, cur = {}, None
    for line in text.splitlines():
        m = re.match(r'^===\s*(.+?)\s*===\s*$', line)
        if m:
            cur = m.group(1)
            parts[cur] = []
        elif cur:
            parts[cur].append(line)
    # drop a leading "# title": each file has its own heading
    return {k: re.sub(r'\A#\s[^\n]*\n+', '', '\n'.join(v).strip()) for k, v in parts.items()}


def one_liners(text):
    """'- Name: text' lines -> {Name: text}."""
    out = {}
    for line in (text or '').splitlines():
        m = re.match(r'^\s*[-*]\s*`?([\w.]+)`?\s*[:\u2014-]\s*(.+)$', line)
        if m:
            out[m.group(1)] = m.group(2).strip()
    return out


def seeds(G, start):
    """Where a request starts: the handler, plus the @ModelAttribute methods Spring runs before every handler of that controller."""
    if not hasattr(G, 'model_attrs'):
        G.model_attrs = defaultdict(list)
        for m in G.methods.values():
            if m['kind'] == 'method' and any(a['name'] == 'ModelAttribute' for a in m.get('annotations', [])):
                G.model_attrs[m['type']].append(m['id'])
    m = G.methods.get(start)
    extra = G.model_attrs.get(m['type'], []) if m and (m.get('entry') or {}).get('kind') == 'http' else []
    return [start] + [x for x in extra if x != start]


def path_types(G, start, depth=6):
    """Project classes reached from a method through calls and links, nearest first."""
    seen = set(seeds(G, start))
    order, todo = [], [(x, 0) for x in seeds(G, start)]
    seen_starts = set(seen)
    while todo:
        mid, d = todo.pop(0)
        m = G.methods.get(mid)
        if m is not None and m['kind'] == 'inherited' and m['type'] in G.nodes:  # e.g. Spring Data save() on a repository
            name = G.nodes[m['type']]['name']
            if name not in order:
                order.append(name)
            continue
        if m is None or m['kind'] != 'method' or (mid not in seen_starts and (G.is_accessor(m) or re.match(r'^set[A-Z]', m['name']))):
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


def reach(G, start, depth=6):
    """Entities/tables and external systems reachable from a method through project calls."""
    data, ext = set(), set()
    seen = set(seeds(G, start))
    todo = [(x, 0) for x in seeds(G, start)]
    while todo:
        mid, d = todo.pop()
        m = G.methods.get(mid)
        if m is None:
            continue
        for q in m.get('sql', []):
            data.update(G.ent_table.get(tb, tb) for tb in q['tables'])  # JPQL names the entity, SQL the table
        if m['kind'] != 'external':
            ent = G.types.get(m['type'], {}).get('repo_entity')
            if ent:
                data.add(G.nodes[ent].get('table') or G.tname(ent))
        for e in G.out[mid]:
            if e['kind'] not in ('calls', 'remote'):  # remote: HTTP or message link, possibly into another repo
                continue
            n = G.methods.get(e['dst'])
            if n and n['kind'] == 'external':
                ext.add(n['type'].rsplit('.', 1)[-1])
            elif d < depth:
                for nxt in [e['dst']] + G.impls.get(e['dst'], []):  # interface call: follow every implementation
                    if nxt not in seen:
                        seen.add(nxt)
                        todo.append((nxt, d + 1))
    return sorted(data), sorted(ext)


def short(items, n=4):
    return ', '.join(items[:n]) + (f' +{len(items) - n}' if len(items) > n else '') if items else ''


def md_link(G, t):
    return f"`{G.tname(t['id'])}` ({t['file']})"


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument('graph')
    ap.add_argument('--answer', help='LLM answer file from ask.py (or a stand-in)')
    ap.add_argument('-o', '--out', default=None, help='output folder (default: docs/ next to the graph)')
    a = ap.parse_args()
    g = json.loads(Path(a.graph).read_text('utf-8'))
    G = Graph(g, include_tests=False)
    out = Path(a.out or Path(a.graph).with_name('docs'))
    out.mkdir(parents=True, exist_ok=True)

    ans = parse_answer(Path(a.answer).read_text('utf-8')) if a.answer else {}
    if a.answer:
        missing = [p for p in LLM_PARTS if not ans.get(p)]
        print(f"[docs] answer parts found: {len(LLM_PARTS) - len(missing)}/{len(LLM_PARTS)}")
        if missing:
            print(f"[docs] WARNING: answer is missing {', '.join(missing)}; those parts stay empty.")
    else:
        print('[docs] no --answer: writing the graph-based parts only.')
    if ans:  # check every name the model cited against the graph; unknown ones are flagged where they appear
        idx = cite.Index(g)
        results = {part: cite.check(text, idx) for part, text in ans.items()}
        bad = {part: [r[0] for r in res if not r[2]] for part, res in results.items()}
        ans = {part: cite.mark_unknown(text, bad[part]) for part, text in ans.items()}
        total, nbad = sum(len(r) for r in results.values()), sum(len(b) for b in bad.values())
        rep = ['# Citation check', '', f'{total} names cited by the model were checked against the code graph: '
               f'{total - nbad} found, {nbad} not found. Not-found names are marked "(not found in code)" in the docs; '
               'check each one by hand. Library classes and prose are not checked.', '',
               '| part | name | kind | found |', '|---|---|---|---|']
        rep += [f"| {part} | `{tok}` | {kind} | {'yes' if ok else '**NO**'} |" for part, res in results.items() for tok, kind, ok in res]
        (out.parent / 'citations.md').write_text('\n'.join(rep) + '\n', 'utf-8')
        print(f'[docs] citations: {total} checked, {total - nbad} found, {nbad} not found (see {out.parent / "citations.md"})')
        if nbad:
            print('[docs] WARNING: not found in code: ' + ', '.join(t for b in bad.values() for t in b)[:400])
    ctrl_notes, ent_notes = one_liners(ans.get('controllers')), one_liners(ans.get('entities'))
    meta, b = g['meta'], g['build']
    link = lambda k: f'[{FILES[k][:-3]}]({FILES[k]})'
    nav = 'Read in order: ' + ' > '.join(link(k) for k in READ) + ' | Look up: ' + ' · '.join(link(k) for k in LOOKUP)
    entries = [m for m in G.methods.values() if m.get('entry')]
    http = [m for m in entries if m['entry']['kind'] == 'http']
    other = [m for m in entries if m['entry']['kind'] != 'http']
    entities = sorted((t for t in G.types.values() if t['role'] == 'entity'), key=lambda t: t['name'])
    controllers = sorted({m['type'] for m in http}, key=lambda t: G.tname(t))
    written = {}

    # README: the LLM introduction, then facts from the build
    r = [f"# {meta['root']}", nav, '', ans.get('README.md') or NO_ANSWER, '', '## Facts from the code',
         f"- {source_line(g)}",
         f"- {meta['files']} source files (Java and Kotlin), {meta['loc']} lines, {len(G.types)} types (tests excluded).",
         f"- {len(http)} HTTP endpoints in {len(controllers)} controllers, {len(other)} other entry points "
         f"(listeners, jobs, main): see [api](api.md).",
         f"- {len(entities)} entities (JPA and DynamoDB): see [data-model](data-model.md).",
         '- Modules: ' + '; '.join(f"`{m['artifact']}` {m.get('version') or ''} ({m['file']})" for m in b['modules']),
         '- Main dependencies: ' + ', '.join(sorted({d.split(':')[1] if ':' in d else d for d in b['dependencies']})),
         '- Config files: ' + ', '.join(f'`{f}`' for f in g['config_keys']) + ' (keys in [integrations](integrations.md))']
    written['README.md'] = r

    written['architecture.md'] = ['# Architecture', nav, '', ans.get('architecture.md') or NO_ANSWER]
    written['flows.md'] = ['# Key flows', nav, '', ans.get('flows.md') or NO_ANSWER,
                           '', '_Every entry point with the data and systems it reaches is listed in [api](api.md)._']

    # API: controller by controller, then the other entry points
    api = ['# API and entry points', nav, '',
           f"{len(http)} HTTP endpoints in {len(controllers)} controllers. \"Reaches\" = tables and external systems "
           'found by following calls up to 6 levels from the handler (static analysis: interface calls may miss some).', '',
           '## Controllers', '| controller | base path | endpoints | purpose |', '|---|---|---|---|']
    by_ctrl = defaultdict(list)
    for m in http:
        by_ctrl[m['type']].append(m)
    for c in controllers:
        ms = by_ctrl[c]
        paths = sorted({m['entry']['path'] for m in ms})
        segs = [p.split('/') for p in paths]
        prefix = '/'.join(x[0] for x in takewhile(lambda x: len(set(x)) == 1 and '{' not in x[0], zip(*segs)))
        anchor = re.sub(r'[^a-z0-9-]', '', G.tname(c).lower().replace('.', ''))
        api.append(f"| [{G.tname(c)}](#{anchor}) | `{prefix or '/'}` | {len(ms)} | {ctrl_notes.get(G.nodes[c]['name'], '')} |")
    for c in controllers:
        t = G.nodes[c]
        api += ['', f"## {G.tname(c)}", f"`{t['file']}`" + (f" — {t['doc']}" if t.get('doc') else '')]
        if ctrl_notes.get(t['name']):
            api.append(ctrl_notes[t['name']])
        api += ['', '| verb | path | handler | reaches data | reaches external | goes through (nearest first) |', '|---|---|---|---|---|---|']
        for m in sorted(by_ctrl[c], key=lambda m: (m['entry']['path'], m['entry']['verb'])):
            data, ext = reach(G, m['id'])
            api.append(f"| {m['entry']['verb']} | `{m['entry']['path']}` | `{m['name']}` (line {m['line']}) | {', '.join(data)} | {short(ext, 3)} | {short(path_types(G, m['id'])[1:], 6)} |")
    if other:
        api += ['', '## Other entry points (messages, schedules, startup)', '| kind | detail | handler | reaches data | reaches external | goes through (nearest first) |', '|---|---|---|---|---|---|']
        for m in sorted(other, key=lambda m: (m['entry']['kind'], m['id'])):
            data, ext = reach(G, m['id'])
            api.append(f"| {m['entry']['kind']} | {m['entry'].get('detail', '')} | `{G.tname(m['type'])}.{m['name']}` ({G.nodes[m['type']]['file']}) | {', '.join(data)} | {short(ext, 3)} | {short(path_types(G, m['id'])[1:], 6)} |")
    written['api.md'] = api

    # data model
    names = {t['name']: t for t in entities}
    repos = defaultdict(list)
    for t in G.types.values():
        if t.get('repo_entity'):
            repos[t['repo_entity']].append(t)
    dm = ['# Data model', nav, '', f"{len(entities)} entities (JPA and DynamoDB). Relations are fields whose type names another entity.", '',
          '| entity | table | repository | meaning |', '|---|---|---|---|']
    for t in entities:
        tbl = f"`{t['table']}`" if t.get('table') else '- (no @Table)'
        dm.append(f"| [{G.tname(t['id'])}](#{t['name'].lower()}) | {tbl} | "
                  f"{', '.join(G.tname(r['id']) for r in repos[t['id']]) or '-'} | {ent_notes.get(t['name'], t.get('doc') or '')} |")
    for t in entities:
        fields = {n: f for n, f in t['fields'].items() if not f['static']}
        rel = [f"{n} -> {w}" for n, f in fields.items() for w in re.findall(r'[A-Z]\w*', f['type_raw']) if w in names and w != t['name']]
        enums = [(n, G.nodes[f['type']]) for n, f in fields.items() if f.get('type') in G.nodes and G.nodes[f['type']].get('constants')]
        dm += ['', f"## {t['name']}", f"`{t['file']}`" + (f", table `{t['table']}`" if t.get('table') else '') + (f" — {t['doc']}" if t.get('doc') else '')]
        if ent_notes.get(t['name']):
            dm.append(ent_notes[t['name']])
        dm.append('- fields: ' + ', '.join(f"{n}: {f['type_raw']}" for n, f in fields.items()))
        if t.get('keys'):
            dm.append('- DynamoDB keys: ' + ', '.join(f"{k} `{v}`" for k, v in t['keys'].items()))
        if rel:
            dm.append('- relations: ' + ', '.join(rel))
        for n, e in enums:
            dm.append(f"- {n} values: " + ', '.join(e['constants']))
        for rp in repos[t['id']]:
            ms = [m for m in G.methods.values() if m.get('type') == rp['id'] and m['kind'] == 'method']
            if ms:
                dm.append(f"- {G.tname(rp['id'])} queries: " + ', '.join(f"`{m['name']}`" for m in sorted(ms, key=lambda m: m['name'])))
    sqlt = defaultdict(set)
    for m in G.methods.values():
        for q in m.get('sql', []):
            for tb in q['tables']:
                sqlt[G.ent_table.get(tb, tb)].add(f"{q['op']} in `{G.tname(m['type'])}.{m['name']}`")
    if sqlt:
        dm += ['', '## Tables used from SQL, JPQL and DynamoDB calls', '| table | used by |', '|---|---|']
        dm += [f"| `{tb}` | {'; '.join(sorted(v))} |" for tb, v in sorted(sqlt.items())]
    written['data-model.md'] = dm

    # integrations
    ext = defaultdict(lambda: defaultdict(set))
    for m in G.methods.values():
        if m['kind'] == 'external':
            for e in G.inc[m['id']]:
                if e['src'] in G.methods:
                    ext[m['type']][m['name']].add(G.tname(G.methods[e['src']]['type']))
    it = ['# Integrations and configuration', nav, '', 'Outside systems the code calls, found from library calls on fields. '
          'Config values are never read, only key names.', '', '## Outside calls', '| library class | methods | called from |', '|---|---|---|']
    for typ, ms in sorted(ext.items()):
        it.append(f"| `{typ}` | {', '.join(sorted(ms))} | {short(sorted(set().union(*ms.values())), 6)} |")
    if other:
        it += ['', '## Messaging, schedules, startup', '| kind | detail | handler |', '|---|---|---|']
        it += [f"| {m['entry']['kind']} | {m['entry'].get('detail', '')} | `{G.tname(m['type'])}.{m['name']}` |" for m in other]
    links = g.get('links', [])
    if links:
        name = lambda mid: f"`{G.tname(G.nodes[mid]['type'])}.{G.nodes[mid]['name']}`"
        it += ['', '## Links between services and components', 'Outgoing HTTP calls matched to endpoints, and sent messages '
               'matched to listeners, by path or topic/queue name.', '', '| kind | via | from | to | between repos |', '|---|---|---|---|---|']
        it += [f"| {x['kind']} | `{x['via']}` | {name(x['from'])} | {name(x['to'])} | {'yes' if x['cross_repo'] else ''} |" for x in links]
    keyed = [t for t in G.types.values() if t.get('config_keys') or any(x['name'] in ('Profile',) or x['name'].startswith('Conditional') for x in t['annotations'])]
    it += ['', '## Configuration keys by file']
    for f, ks in g['config_keys'].items():
        it += [f'### `{f}`', ', '.join(f'`{k}`' for k in ks)]
    if keyed:
        it += ['', '## Classes that read config or switch on profiles', '| class | keys | condition |', '|---|---|---|']
        for t in sorted(keyed, key=lambda t: t['id']):
            cond = ' '.join(f"@{x['name']}({', '.join(x['args'].values())})" for x in t['annotations']
                            if x['name'] == 'Profile' or x['name'].startswith('Conditional'))
            it.append(f"| `{G.tname(t['id'])}` | {', '.join(f'`{k}`' for k in t.get('config_keys') or [])} | {cond} |")
    written['integrations.md'] = it

    # risks: LLM findings, then the unused-code list from the graph
    dead_t, dead_m, _ = dead_code(G)
    rk = ['# Risks, unused code, open questions', nav, '', ans.get('risks.md') or NO_ANSWER, '',
          f"## Possibly unused code ({len(dead_t)} types, {len(dead_m)} methods)",
          'No static references found. Check reflection, Spring wiring, templates and config before deleting.', '']
    rk += [f"- type {md_link(G, t)}" for t in sorted(dead_t, key=lambda t: t['id'])]
    rk += [f"- method `{G.tname(m['type'])}.{m['name']}` ({G.types[m['type']]['file']}:{m['line']})" for m in sorted(dead_m, key=lambda m: m['id'])]
    hs = hotspots(g)
    rk += ['', '## Change hotspots', 'Files changed most often recently. Many fix commits on one file usually mark fragile code.', '']
    if hs:
        rk += ['Last 12 months. "fixes" counts commits whose message says fix, bug, hotfix, revert or patch.', '',
               '| file | commits | fixes | last change |', '|---|---|---|---|']
        rk += [f"| `{h['file']}` | {h['commits']} | {h['fixes']} | {h['last']} |" for h in hs[:20]]
    else:
        warns = [s.get('warning') for s in [r['source'] for r in g.get('repos') or []] or [g.get('source', {})] if s.get('warning')]
        rk.append(f"_Not available: {'; '.join(warns) or 'no commits in the period'}._")
    rk += ['', '## Analysis gaps', f"- Call resolution {meta['call_resolution_rate']:.0%}. Not visible: Spring wiring, reflection, AOP, XML config.",
           f"- Most common unresolved calls: {', '.join(f'`{k}` x{v}' for k, v in meta['unresolved_top'][:8])}"]
    written['risks.md'] = rk

    for old in list(FILES) + list(FILES.values()):  # files from an earlier layout or run
        (out / old).unlink(missing_ok=True)
    for k, f in FILES.items():
        text = '\n'.join(written[k])
        for k2, f2 in FILES.items():
            text = text.replace(f']({k2})', f']({f2})')  # links written with the short names
        (out / f).write_text(text + '\n', 'utf-8')
    words = {f: len(' '.join(written[k]).split()) for k, f in FILES.items()}
    print(f"[docs] wrote {out}: " + ', '.join(f'{f} {n}w' for f, n in words.items()))
    if not entries:
        print('[docs] WARNING: no entry points found; api.md is empty. Is this the right repo?')


if __name__ == '__main__':
    main()
