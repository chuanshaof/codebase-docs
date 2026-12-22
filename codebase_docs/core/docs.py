#!/usr/bin/env python3
"""Stage 4: write human-readable docs (a docs/ folder) from graph.json, plus the LLM answer if there is one.

Usage: python docs.py out/graph.json [--answer out/answer.md] [-o out/docs]

Reference parts (API, data model, integrations, unused code) come from the graph: free, complete, exact.
Explanations (README, architecture, flows, risks, one line per controller/entity) come from the one LLM
answer written by ask.py. Without --answer the docs still get written, with the explanations left out.
"""
import argparse
import json
import os
import re
from collections import Counter, defaultdict
from itertools import takewhile
from pathlib import Path

import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))  # works under python -I too
from report import Graph, stored, switch_facts, databases_line, dead_code, hotspots, kinds, source_line  # noqa: E402
import answer  # noqa: E402
import cite  # noqa: E402
import diagrams  # noqa: E402

# file names carry the reading order: 0-3 read top to bottom, 4-6 are tables to look things up in
# Reading order: overview, then the data model before the flows (newcomers first ask which type stands for a
# domain concept, and the flows name tables), then risks. API and integrations are looked up, not read.
FILES = {'README.md': '0-overview.md', 'architecture.md': '1-architecture.md', 'data-model.md': '2-data-model.md',
         'flows.md': '3-flows.md', 'risks.md': '4-risks.md', 'api.md': '5-api.md', 'integrations.md': '6-integrations.md'}
READ, LOOKUP = list(FILES)[:5], list(FILES)[5:]
REF_FILES = {'ref/api.md': 'reference/api.md', 'ref/data-model.md': 'reference/data-model.md'}
NAV_REF = '{nav} | Readable summary of this page: one folder up.'
NO_ANSWER = '_(No LLM answer yet: run `ask.py --send`, then `docs.py --answer`. The tables below are complete without it.)_'


def ours(p):
    """A page docs.py wrote: line 2 is its nav line (before the files were numbered: its link bar)."""
    lines = p.read_text('utf-8', 'replace').splitlines()[:2] if p.is_file() else []
    return len(lines) == 2 and lines[1].startswith(('Read in order: ', '[README](README.md) | '))


def seeds(G, start):
    """Where a request starts: the handler, plus the methods the framework runs before every handler of that class
    (rules.PRE_HANDLERS, e.g. Spring's @ModelAttribute)."""
    if not hasattr(G, 'pre_handlers'):
        G.pre_handlers = defaultdict(list)
        for m in G.methods.values():
            if m['kind'] == 'method' and any(a['name'] in G.rules.PRE_HANDLERS for a in m.get('annotations', [])):
                G.pre_handlers[m['type']].append(m['id'])
    m = G.methods.get(start)
    extra = G.pre_handlers.get(m['type'], []) if m and (m.get('entry') or {}).get('kind') == 'http' else []
    return [start] + [x for x in extra if x != start]


DISPATCH_CAP = 8  # more concrete receivers than this: the call is generic plumbing, follow only the declared method


def hierarchy(G):
    """Supertypes (with type arguments), subtypes and type parameters, built once."""
    if hasattr(G, 'sup'):
        return
    G.sup, G.sub = defaultdict(list), defaultdict(set)
    for edges in list(G.out.values()):
        for e in edges:
            if e['kind'] in ('extends', 'implements') and e['src'] in G.nodes and e['dst'] in G.nodes:
                G.sup[e['src']].append((e['dst'], e.get('args', [])))
                G.sub[e['dst']].add(e['src'])


def lineage(G, t):
    """t and its supertypes, classes before interfaces, nearest first."""
    out, todo = [], [t]
    while todo:
        x = todo.pop(0)
        if x not in out:
            out.append(x)
            todo += [s for s, _ in G.sup.get(x, [])]
    return out


def subtypes(G, t):
    out, todo = set(), [t]
    while todo:
        for s in G.sub.get(todo.pop(), ()):
            if s not in out:
                out.add(s)
                todo.append(s)
    return out


def bind(G, concrete, target):
    """Type parameters of `target` as seen from `concrete`: OrderServiceImpl -> Base<Long, Order> gives {'K': Long, 'E': Order}."""
    todo, seen = [(concrete, {})], set()
    while todo:
        t, env = todo.pop(0)
        if t == target:
            return env
        if t in seen:
            continue
        seen.add(t)
        for s, args in G.sup.get(t, []):
            params = G.nodes[s].get('type_params', [])
            todo.append((s, {p: env.get(a, a) for p, a in zip(params, args)}))
    return {}


def dispatch(G, dst, recv, exact):
    """[(method, concrete receiver)] a call can run: the override each concrete subtype of the receiver really uses."""
    if exact or recv not in G.nodes:
        return [(dst, recv if recv in G.nodes else G.methods[dst]['type'] if dst in G.methods else None)]
    cands, todo = {}, [dst]
    while todo:  # dst and every override of it, at any depth
        x = todo.pop()
        if x in G.methods and G.methods[x]['type'] not in cands:
            cands[G.methods[x]['type']] = x
            todo += G.impls.get(x, [])
    concretes = [t for t in [recv] + sorted(subtypes(G, recv))
                 if G.nodes[t].get('type_kind') in ('class', 'enum', 'record') and not G.nodes[t].get('abstract')]
    if len(concretes) > DISPATCH_CAP:
        return [(dst, recv)]
    if not concretes:  # e.g. a repository interface: its custom fragment Impl implements a parent interface only
        found = [(x, t) for t, x in cands.items() if x != dst]
        return found if 0 < len(found) <= DISPATCH_CAP else [(dst, recv)]
    out = []
    for c in concretes:
        hit = next((cands[t] for t in lineage(G, c) if t in cands), None)
        if hit and (hit, c) not in out:
            out.append((hit, c))
    return out or [(dst, recv)]


def step(G, mid, concrete):
    """Calls out of `mid` (running on an object of type `concrete`): [(edge, next method, its concrete receiver)]."""
    hierarchy(G)
    m = G.methods[mid]
    own = set(lineage(G, m['type']))
    out = []
    for e in G.out[mid]:
        if e['kind'] == 'remote':
            out.append((e, e['dst'], G.methods[e['dst']]['type'] if e['dst'] in G.methods else None))
            continue
        if e['kind'] != 'calls' or e['dst'] not in G.methods:
            continue
        n = G.methods[e['dst']]
        if n['kind'] != 'method':
            out.append((e, e['dst'], n.get('type')))
            continue
        recv = e.get('recv', n['type'])
        if recv in own and concrete and (e.get('recv') in (None, m['type']) or recv == concrete):
            recv = concrete  # this.x() or x(): same object, so its real class decides which override runs
        out += [(e, nxt, c) for nxt, c in dispatch(G, e['dst'], recv, e.get('exact'))]
    return out


def table_of(G, ent):
    return G.nodes[ent].get('table') or G.tname(ent)


def cascaded(G, ent, deleting):
    """Entities also written when `ent` is saved (or deleted): relations marked cascade (rules.RELATIONS, e.g. JPA's
    @OneToMany(cascade=...)), followed transitively."""
    if not hasattr(G, 'ent_by_name'):
        G.ent_by_name = {n['name']: i for i, n in G.nodes.items() if n.get('role') == 'entity'}
    rule = G.rules.CASCADE_DELETE if deleting else G.rules.CASCADE_SAVE
    out, todo = set(), [ent]
    while todo:
        for f in G.nodes[todo.pop()].get('fields', {}).values():
            args = ' '.join(f"{k}={v}" for a in f.get('annotations', []) if a['name'] in G.rules.RELATIONS
                            for k, v in a['args'].items())
            if args and rule.search(args):
                inner = re.findall(r'\w+', re.sub(r'^[\w.]*<|>$', '', f.get('type_raw', '')))
                child = next((G.ent_by_name[w] for w in reversed(inner) if w in G.ent_by_name), None)
                if child and child != ent and child not in out:
                    out.add(child)
                    todo.append(child)
    return out


def entity_write(G, ent, method_name, written, read):
    """Record a repository-style call on entity `ent`: a write also covers its cascaded relations."""
    if WRITE_CALL.match(method_name):
        written.add(table_of(G, ent))
        written.update(table_of(G, c) for c in cascaded(G, ent, re.match(r'(delete|remove)', method_name, re.I) is not None))
    else:
        read.add(table_of(G, ent))


def generic_repo_entity(G, mid, concrete, ext_type):
    """A call on a library repository field typed with a type parameter (rules.REPO_BASES, e.g. JpaRepository<E, K>
    in a generic base service): the entity that parameter is bound to for this concrete receiver."""
    if ext_type.rsplit('.', 1)[-1] not in G.rules.REPO_BASES or not concrete:
        return None
    t = G.methods[mid]['type']
    for f in G.nodes[t].get('fields', {}).values():
        mt = re.match(r'(\w+)\s*<\s*(\w+)', f.get('type_raw', ''))
        if mt and mt.group(1) == ext_type.rsplit('.', 1)[-1] and mt.group(2) in G.nodes[t].get('type_params', []):
            ent = bind(G, concrete, t).get(mt.group(2))
            if ent in G.nodes:
                return ent
    return None


def walk(G, start, depth):
    """Breadth-first over calls from the request's seeds: yields (method id, depth, concrete receiver, outgoing steps,
    declared type the caller called it through: an interface such as OrderService, or None)."""
    starts = seeds(G, start)
    todo = [(x, 0, G.methods[x]['type'], None) for x in starts if x in G.methods]
    seen = {(x, c) for x, _, c, _ in todo}
    while todo:
        mid, d, c, via = todo.pop(0)
        steps = step(G, mid, c) if G.methods[mid]['kind'] == 'method' else []
        yield mid, d, c, steps, via
        if d >= depth:
            continue
        for e, nxt, nc in steps:
            if (nxt, nc) not in seen and nxt in G.methods and G.methods[nxt]['kind'] != 'external':
                seen.add((nxt, nc))
                declared = G.methods[e['dst']]['type'] if e['dst'] in G.methods else None
                todo.append((nxt, d + 1, nc, e.get('recv') or declared))


def path_types(G, start, depth=6):
    """Project classes reached from a method through calls and links, nearest first."""
    starts, order, skip = set(seeds(G, start)), [], set()
    for mid, d, c, steps, via in walk(G, start, depth):
        m = G.methods[mid]
        if mid in skip:
            continue
        v = G.nodes.get(via) or {}
        if via != m['type'] and v.get('type_kind') == 'interface' and not v.get('type_params') and v.get('name') not in order:
            order.append(v['name'])  # the interface the caller holds (OrderService); generic base interfaces are plumbing
        if m['kind'] == 'inherited' and m['type'] in G.nodes:  # a library method on a project type: a repository's save()
            name = G.nodes[m['type']]['name']
        elif m['kind'] != 'method':
            continue
        elif mid not in starts and (G.is_accessor(m) or G.is_setter(m)):
            continue  # getters and setters on data objects are not steps of a flow
        elif G.nodes[m['type']]['role'] == 'entity':
            continue
        else:
            name = G.nodes[m['type']]['name']
        if name not in order:
            order.append(name)
    return order


def reach(G, start, depth=float('inf')):
    """Entities/tables and external systems reachable from a method through project calls, split into
    (tables written, tables only read, external systems). No depth limit: a cut walk drops tables without a word, and
    walk() visits each method once per receiver, so loops end."""
    written, read, ext = set(), set(), set()
    for mid, d, c, steps, _ in walk(G, start, depth):
        m = G.methods[mid]
        for q in m.get('sql', []):
            tabs = {G.ent_table.get(tb, tb) for tb in q['tables']}  # JPQL names the entity, SQL the table
            (written if WRITE_OP.search(q['op']) else read).update(tabs)
        ent = G.types.get(m['type'], {}).get('repo_entity')
        if ent and (m['kind'] == 'inherited' or (m['kind'] == 'method' and not m.get('sql'))):  # save(), findByName()...
            entity_write(G, ent, m['name'], written, read)
        for e, nxt, nc in steps:
            n = G.methods.get(nxt)
            if n and n['kind'] == 'external':
                ent = generic_repo_entity(G, mid, c, n['type'])
                if ent:
                    entity_write(G, ent, n['name'], written, read)
                elif not G.rules.IN_PROCESS.match(n['type']):
                    ext.add(n['type'].rsplit('.', 1)[-1])
    return sorted(written), sorted(read - written), sorted(ext)


MAIN_STEPS = 20  # statements plus calls: a method this long holds logic a reader needs explained


def write_path(G):
    """Ids of the methods that run behind the entry points that change data."""
    out = set()
    for m in G.methods.values():
        if m.get('entry') and m['entry']['kind'] != 'main' and reach(G, m['id'])[0]:
            out.update(x for x, *_ in walk(G, m['id'], float('inf')))
    return out


def unseen_logic(G, prompt):
    """The gap line on what the model did not read, from the prompt it was given; '' when it read all of it."""
    shown = set(re.findall(r'^### (\S+#.*?\)) \(\S+:\d+-\d+\)$', prompt, re.M))
    path = write_path(G)
    main = [m for m in G.methods.values() if m['kind'] == 'method' and m['id'] in path and m.get('steps', 0) >= MAIN_STEPS]
    left = sorted((m for m in main if m['id'] not in shown), key=lambda m: (-m['steps'], m['id']))
    if not left:
        return ''
    names = list(dict.fromkeys(f"`{G.tname(m['type'])}.{m['name']}`" for m in left))
    return (f"- The explanations were written without reading all the code: {len(main) - len(left)} of the {len(main)} longer methods behind "
            f"the entry points that change data were read. The others are known by name, calls and tables only, so read the code "
            f"itself for: {', '.join(names[:15])}{f' and {len(names) - 15} more' if len(names) > 15 else ''}.")


WRITE_OP = re.compile(r'INSERT|UPDATE|DELETE|MERGE|REPLACE|WRITE', re.I)
WRITE_CALL = re.compile(r'(save|insert|update|delete|remove|persist|merge|create|put|add|flush)', re.I)


def trigger_start(G, line):
    """The entry method a flow's 'Trigger:' line names, by endpoint or by Class.method, or None."""
    http = {(m['entry']['verb'], re.sub(r'\{[^}]*\}', '{}', m['entry']['path'])): m['id']
            for m in G.methods.values() if (m.get('entry') or {}).get('kind') == 'http'}
    by_name = {f"{G.tname(m['type'])}.{m['name']}": m['id'] for m in G.methods.values() if m.get('entry')}
    for tok in re.findall(r'`([^`]+)`', line):
        mt = re.match(r'(GET|POST|PUT|DELETE|PATCH)\s+(/\S*)', tok)
        start = http.get((mt.group(1), re.sub(r'\{[^}]*\}', '{}', mt.group(2).rstrip('/')))) if mt else None
        start = start or by_name.get(tok.rstrip('()'))
        if start:
            return start
    return None


def flows_with_diagrams(G, text):
    """The model's flows, with a generated diagram under each 'Trigger:' line whose endpoint is in the graph."""
    out = []
    for line in text.splitlines():
        out.append(line)
        start = trigger_start(G, line) if re.match(r'^\W*Trigger', line, re.I) else None
        if start:
            out += [''] + diagrams.flow(G, start, walk, reach, path_types) + ['']
    return '\n'.join(out)


LAYER_ONE = {'controllers': 'controller', 'services': 'service', 'repositories': 'repository'}


def one_request(G, flows, files, out_dir):
    """The first flow (as flows_md lays it out) the model picked, walked by the script: the first class it meets in each box of the layer
    picture, in call order, the method each one calls on the next, and the tables it writes, drawn as the handoffs between
    layers. Ties the layers together on a real request; the flows page has its steps."""
    title = re.search(r'^## (.+)$', flows, re.M)
    trig = re.search(r'^Trigger.*$', flows, re.M)
    start = trigger_start(G, trig.group(0)) if trig else None
    if not start:
        return [], []
    box = diagrams.layer_boxes(G)
    weight = diagrams.layer_edges(G, box)  # how much the whole code goes from one box to another: the main path
    order = ['controllers', 'services', 'repositories']
    calls = defaultdict(list)  # (class, class it calls) -> the methods called
    for mid, d, c, nxt_steps, _ in walk(G, start, 6):
        for e, nxt, nc in nxt_steps:
            if c in box and nc in box and box[c] != box[nc]:
                calls[(c, nc)].append(nxt)
    writes = lambda ms: len({t for m in set(ms) for t in reach(G, m)[0]})  # the class doing the request's main work writes most
    cur, seen, chain = G.methods[start]['type'], set(), [(G.methods[start]['type'], start)]
    while cur in box and box[cur] not in seen:
        seen.add(box[cur])
        nxt = [(weight[(box[cur], box[b])], writes(ms), len(ms), b) for (a, b), ms in calls.items()
               if a == cur and box[b] not in seen and order.index(box[b][1]) >= order.index(box[cur][1])]  # down, never back up
        if not nxt:
            break
        cur = max(nxt, key=lambda x: x[:3])[3]
        chain.append((cur, max(set(calls[(chain[-1][0], cur)]), key=lambda m: (writes([m]), m))))  # the method doing the most
    e = G.methods[start]['entry']
    wr = reach(G, start)[0]
    name = title.group(1).strip() if title else G.methods[start]['name']
    return ['**One real request: what each layer hands the next** (' + name + '; types from the code, every step in '
            '[flows](flows.md)):', ''] + diagrams.handoffs(G, chain, box, LAYER_ONE, wr) + [''], [c for c, _ in chain]


def layer_stack(G, chain, layers):
    """The model's layer lines in the order a request passes them: a layer goes with the first class of the walked
    request whose name, layer box or package holds the noun that names it (Facades -> OrderFacadeImpl); data layers
    (repositories, entities) come last. -> (stack [(name, class or '', line)], the other layers [(name, line)])."""
    box = diagrams.layer_boxes(G)
    # the noun that names the layer: "Order services" -> servic, "Mappers and populators" -> mapper, Repositories -> repositor
    stem = lambda k: re.sub(r'(ies|es|s)$', '', (re.split(r'\s+and\s+|[(,]', k)[0].split() or [''])[-1].lower())
    left, stack = list(layers), []
    for c in chain:
        where = ' '.join([G.tname(c).lower(), (box.get(c) or ('', ''))[1], G.types[c].get('package', '').lower()])
        hit = next((x for x in left if stem(x[0]) and stem(x[0]) in where), None)
        if hit:
            left.remove(hit)
            stack.append((hit[0], G.tname(c), hit[1]))
    for x in [x for x in left if stem(x[0]) and stem(x[0]) in 'repositories entities database tables']:
        left.remove(x)
        stack.append((x[0], '', x[1]))
    return stack, left


def short(items, n=4):
    return ', '.join(items[:n]) + (f' +{len(items) - n}' if len(items) > n else '') if items else ''


def linked(path, out):
    """A repo file as `path`, linked when the docs sit at <repo>/codebase-docs. Only one level up: further up is
    another folder (a copy of the docs elsewhere would link a README that is not the repo's)."""
    return f'[`{path}`](../{path})' if (out / '..' / path).is_file() else f'`{path}`'


def code_name(text, path, line, depth=1):
    """`text` linked to its line in the repo, as seen from a page `depth` folders below <repo>/codebase-docs. Always
    linked: outside the repo the link just finds no file."""
    return f"[`{text}`]({'../' * depth}{path}#L{line})" if path else f'`{text}`'


def resolve(path, files):
    """A path as the model wrote it (whole, or shortened with ...) -> the one repo file it names, or None."""
    pieces = [p.strip('/') for p in path.split('...') if p.strip('/')]
    hits = [f for f in files if all(p in f for p in pieces) and f.endswith(pieces[-1])] if pieces else []
    return hits[0] if len(hits) == 1 else None


def full_paths(text, files, out):
    """`sm-shop/.../Foo.java` -> the full path, linked when the docs sit inside the repo; left alone unless one file matches."""
    def full(m):
        hit = resolve(m.group(1), files)
        return linked(hit, out) if hit else m.group(0)
    return re.sub(r'`([^`\n]*\.\.\./[^`\n]*)`', full, text)


def mapv(v, fn):
    """Apply fn to every string in an answer value (text, list, pairs, records)."""
    if isinstance(v, str):
        return fn(v)
    if isinstance(v, (list, tuple)):
        return type(v)(mapv(x, fn) for x in v)
    return {k: mapv(x, fn) for k, x in v.items()} if isinstance(v, dict) else v


def flat(v):
    """An answer value as one text, for the name check."""
    if isinstance(v, str):
        return v
    if isinstance(v, (list, tuple)):
        return '\n'.join(flat(x) for x in v)
    return '\n'.join(flat(x) for x in v.values()) if isinstance(v, dict) else ''


def bold_pairs(pairs):
    return [f'- **{k}:** {v}' for k, v in pairs]


def parts_of(G, g):
    """The inside of the system, from the code: one box per repo (arrows for the HTTP calls and messages found
    between them) or, in one repo, per Lambda function. -> (boxes [(id, label)], arrows [(a, b, label)], ids callers
    reach). Empty for a single app: the overview then draws it as one box."""
    repos, links = g.get('repos') or [], g.get('links') or []
    if len(repos) > 1:
        def rid(mid):
            f = G.types.get(G.methods[mid]['type'], {}).get('file', '') if mid in G.methods else ''
            return next((f'R{i}' for i, r in enumerate(repos) if f.startswith(r['prefix'])), None)
        arrows = []
        for l in links:
            a = (rid(l['from']), rid(l['to']), l['via'])
            if l['cross_repo'] and None not in a and a not in arrows:
                arrows.append(a)
        inside = {l['to'] for l in links}  # entry points only the other services call
        reached = {rid(m['id']) for m in G.methods.values()
                   if (m.get('entry') or {}).get('kind') in ('http', 'lambda') and m['id'] not in inside} - {None}
        return [(f'R{i}', r['name']) for i, r in enumerate(repos)], arrows, reached
    fns = sorted((m for m in G.methods.values() if (m.get('entry') or {}).get('kind') == 'lambda'), key=lambda m: m['id'])
    if len(fns) > 1:
        def label(m):
            event, _, name = m['entry'].get('detail', '').partition(', function ')
            return f'{name or G.tname(m["type"])} ({event})' if event else name or G.tname(m['type'])
        return [(f'F{i}', label(m)) for i, m in enumerate(fns)], [], {f'F{i}' for i in range(len(fns))}
    return [], [], set()


def system_map(called_by, system, uses, parts=([], [], set())):
    """Callers -> the system -> what it uses, as a Mermaid chart: boxes and arrows the viewer lays out, so long
    labels wrap inside their box instead of breaking the picture. With several services or functions (parts_of),
    the system is a frame holding one box each, linked as the code links them."""
    q = lambda t: '"' + t.replace('"', '#quot;') + '"'
    boxes, arrows, reached = parts
    if not boxes:
        middle = [f'  C[{q(called_by)}] --> S[{q(system)}]']
    else:
        middle = ([f'  C[{q(called_by)}]', f'  subgraph S[{q(system)}]'] + [f'    {b}[{q(t)}]' for b, t in boxes]
                  + [f'    {a} -->|{q(t)}| {b}' for a, b, t in arrows] + ['  end'] + [f'  C --> {b}' for b, _ in boxes if b in reached])
    return ['```mermaid', 'flowchart LR'] + middle + [f'  S --> U{i}[{q(k + ": " + v)}]' for i, (k, v) in enumerate(uses)] + ['```']


def start_list(starts, files, out):
    """Files to open first, in order: the file name, linked when the docs sit in the repo, then its module and why.
    Full paths bury both."""
    def item(i, path, why):
        full = resolve(path.strip('`'), files)
        if not full:
            return f"{i}. `{path.strip('`')}`: {why}"
        name, module = full.rsplit('/', 1)[-1], full.split('/src/')[0] if '/src/' in full else ''
        link = f'[**`{name}`**](../{full})' if (out / '..' / full).is_file() else f'**`{name}`**'
        return f"{i}. {link}" + (f' ({module})' if module else '') + f': {why}'
    return [item(i, k, v) for i, (k, v) in enumerate(starts, 1)]


def config_names(files):
    """`application.properties` (sm-shop; sm-core tests): each file name once, then where its copies sit. Full paths
    are mostly folders and bury the name."""
    by = {}
    for f in files:
        module = f.split('/src/')[0] if '/src/' in f else ''
        by.setdefault(f.rsplit('/', 1)[-1], []).append(' '.join(x for x in (module, 'tests' if '/test/' in '/' + f else '') if x))
    return ', '.join(f'`{n}`' + (f" ({'; '.join(w for w in ws if w)})" if any(ws) else '') for n, ws in by.items())


def activity_line(g):
    """Is anyone still changing this, and is it tested? From the git history and the test classes found."""
    srcs = [r['source'] for r in g.get('repos') or []] or [g.get('source', {})]
    tests = sum(1 for n in g['nodes'] if n.get('kind') == 'type' and n.get('test'))
    if all('recent' in s and 'warning' not in s for s in srcs):  # a shallow clone or no git: no history to count
        n = sum(len(s['recent']) for s in srcs)
        more = any(len(s['recent']) >= 15 for s in srcs)  # the extractor keeps at most 15 recent commits per repo
        when = (f"{n}{' or more' if more else ''} commits" if n else 'no commits') + \
            f" in the {srcs[0].get('months', 12)} months before this analysis ran"
    else:
        when = 'unknown (no git history)'
    return f'- Activity: {when}. Tests: {tests} test classes.'


def deployments_md(G, g):
    """Each deployment switch as a table, one column per value, then the facts shared by every value. From the code
    and the deploy template only."""
    lines = []
    for sw in g.get('switches') or []:
        lines += [f"One codebase, deployed once per value of `{sw['name']}` (set in `{sw['file']}`).", '']
        facts = switch_facts(G, sw)
        rows = [(k, v) for k, v in facts if isinstance(v, dict)]
        if rows:
            lines += ['| | ' + ' | '.join(f'`{v}`' for v in sw['values']) + ' |', '|---' * (len(sw['values']) + 1) + '|']
            lines += [f'| {k} | ' + ' | '.join(', '.join(f'`{x}`' for x in v.get(val, [])) or '-' for val in sw['values']) + ' |'
                      for k, v in rows]
            lines.append('')
        lines += [f"- **{k}:** {', '.join(f'`{x}`' for x in v)}" for k, v in facts if not isinstance(v, dict)] + ['']
    return lines[:-1] if lines else []


def overview_md(ans, files, out, parts=([], [], set()), deploy=()):
    """The overview's numbered sections, from the fields the answer has: -> (lines, sections written)."""
    uses, mods = ans.get('overview.uses') or [], ans.get('overview.modules')
    how = (system_map(ans['overview.called_by'], ans['overview.system'], uses, parts) if ans.get('overview.called_by') and ans.get('overview.system')
           else bold_pairs(uses))
    parts = [('What it does', [ans['overview.what_it_does']] if ans.get('overview.what_it_does') else []),
             ('Who uses it', bold_pairs(ans.get('overview.users') or [])),
             ('How it works', how),
             ('Deployments', list(deploy)),
             ('Main features', [f'- {x}' for x in ans.get('overview.features') or []]),
             ('Key terms', bold_pairs(ans.get('overview.terms') or [])),
             ('How the code is organised', ['| Module | Holds |', '|---|---|'] + [f'| `{k}` | {v} |' for k, v in mods] if mods else [])]
    lines = [f"> **In one line:** {ans['overview.one_line']}", ''] if ans.get('overview.one_line') else []
    n = 0
    for title, body in parts:
        if body:
            n += 1
            lines += [f'## {n}. {title}'] + body + ['']
    return lines, n


ROLE_COL = {'controller': 'API', 'service': 'Logic', 'component': 'Logic', 'repository': 'Data access', 'entity': 'Entity'}


def feature_table(G, pairs):
    """Feature map as a table, one column per class role, when every entry is only class names; else the list."""
    col = {}
    for t in G.types.values():
        if t.get('role') in ROLE_COL:
            col.setdefault(t['name'], ROLE_COL[t['role']])
    if not pairs or any(not re.findall(r'`[^`]+`', v) or re.sub(r'`[^`]+`|[,.]|\band\b|\s', '', v) for _, v in pairs):
        return bold_pairs(pairs)
    rows = [(k, [(n, col.get(n.rsplit('.', 1)[-1], 'Other')) for n in re.findall(r'`([^`]+)`', v)]) for k, v in pairs]
    cols = [c for c in dict.fromkeys([*ROLE_COL.values(), 'Other']) if any(x == c for _, ns in rows for _, x in ns)]
    out = ['| Feature | ' + ' | '.join(cols) + ' |', '|---' * (len(cols) + 1) + '|']
    for k, ns in rows:
        out.append(f'| {k} | ' + ' | '.join(', '.join(f'`{n}`' for n, x in ns if x == c) for c in cols) + ' |')
    return out


ARCH_PARTS = {'How a request moves': 'the big picture: the layers a request passes through, the modules they sit in, and one real request',
              'Files to open first': 'where to start reading the code',
              'Each layer in detail': 'how the layers stack, what each does, and the rule to know there',
              'Where each feature lives': 'which classes hold each feature',
              'Shared concerns': 'security, errors, caching and the like, which every feature relies on'}


RISK_PARTS = {'Top risks': 'what could break, and why, most serious first',
              'Questions for the previous team': 'what the code cannot answer',
              'Where the code breaks its own pattern': 'places that work unlike the rest: check them before you change them',
              'Possibly unused code': 'classes and methods nothing in the code calls',
              'Change hotspots': 'the files changed most often',
              'Analysis gaps': 'what this analysis could not see'}


def unused_md(G, dead_t, dead_m):
    """Unused code by module, one row per class: a whole class, or the methods of it nothing calls."""
    rows = defaultdict(dict)  # module -> class id -> what is unused
    for t in dead_t:
        rows[t['file']][t['id']] = 'whole class'
    for m in sorted(dead_m, key=lambda m: (m['name'], m['line'])):
        t = G.types[m['type']]
        if rows[t['file']].get(t['id']) != 'whole class':
            if f"`{m['name']}`" not in rows[t['file']].get(t['id'], '').split(', '):  # overloads: the name once
                rows[t['file']][t['id']] = rows[t['file']].get(t['id'], '') + (', ' if t['id'] in rows[t['file']] else '') + f"`{m['name']}`"
    mod = lambda f: f.split('/')[0] if '/' in f and not f.startswith('src/') else ''
    by_mod = defaultdict(list)
    for f in sorted(rows):
        names = {c: G.tname(c) for c in rows[f]}
        whole = {n for c, n in names.items() if rows[f][c] == 'whole class'}
        for c, v in rows[f].items():  # a class inside an unused class is unused with it: one row
            if not any(names[c].startswith(w + '.') for w in whole):
                inner = sum(n.startswith(names[c] + '.') for n in whole) if v == 'whole class' else 0
                by_mod[mod(f)].append((names[c], v + (f' (and the {inner} classes inside it)' if inner else '')))
    out = []
    for m in sorted(by_mod, key=lambda m: (-len(by_mod[m]), m)):
        n = len(by_mod[m])
        out += ([f"**{f'`{m}`' if m else 'Root module'}** ({n} class{'es' if n > 1 else ''})", ''] if len(by_mod) > 1 else [])
        out += ['| class | unused |', '|---|---|'] + [f"| `{c}` | {v} |" for c, v in sorted(by_mod[m])] + ['']
    return out[:-1]


INT_PARTS = {'Outside calls': 'the outside systems the code talks to, and which classes call them',
             'Messaging, schedules, startup': 'code that runs without an HTTP request',
             'Links between services': 'calls between the services, matched by path or topic',
             'Configuration keys by file': 'which settings each config file sets, grouped by their first word',
             'Classes that read config': 'which class uses which setting',
             'Classes that run only under a profile': 'classes that are on or off depending on the profile or a setting',
             'Build': 'modules, versions and libraries'}


def keys_table(keys):
    """Config keys grouped by their first word: one row per group, the rest of each key listed."""
    groups = defaultdict(list)
    for k in dict.fromkeys(keys):
        head, _, rest = k.partition('.')
        groups[head if rest else '-'].append(rest or head)  # a one-word key: in one row with the others
    return ['| group | keys |', '|---|---|'] + [f"| `{h}` | {', '.join(f'`{r}`' for r in rs)} |" for h, rs in sorted(groups.items())]


def anchor(title):
    """The link target GitHub and GitLab give a heading."""
    return re.sub(r'[^\w\- ]', '', title.lower()).replace(' ', '-')


def contents(lines, parts):
    """A list of the page's sections, each linked, with what it gives the reader: read first, to know what is coming."""
    heads = [x[3:] for x in lines if x.startswith('## ')]
    return ['**On this page:**'] + [f"{i}. [{h}](#{anchor(h)}): " + next((v for k, v in parts.items() if h.startswith(k)), '')
                                    for i, h in enumerate(heads, 1)] + [''] if len(heads) > 2 else []


def entity_areas(entities, rel=None, big=15):
    """Entity name -> its area: the package level below what all entities share (catalog, order...); an area with more
    than `big` entities is split one level further down (catalog.product). An area still over `big` whose entities all
    sit in one package (code laid out by layer) is split by how its entities point to each other (`rel`) instead."""
    pk = [t.get('package', '').split('.') for t in entities]
    cut = len(os.path.commonprefix(pk)) if len(entities) > 1 else 0
    seg = lambda t, i: (t.get('package', '').split('.')[cut + i:cut + i + 1] or [''])[0]
    first = Counter(seg(t, 0) for t in entities)
    area = {t['name']: '.'.join(x for x in (seg(t, 0), seg(t, 1) if first[seg(t, 0)] > big else '') if x) for t in entities}
    for k, n in Counter(area.values()).items():
        mine = [t for t in entities if area[t['name']] == k]
        if rel is not None and n > big and len({t.get('package') for t in mine}) == 1:
            area.update({x: '.'.join(y for y in (k, g) if y) for x, g in linked_groups({t['name'] for t in mine}, rel, big, {t['name'] for t in mine if t.get('table')}).items()})
    return area


def linked_groups(names, rel, big, tabled=()):
    """Entity name -> its group: entities that point to each other, named after the group's most-linked entity (one with its own
    table first: a piece embedded in many is no name for a group); '' for one linked to nothing. A linked island over `big` is cut where links are sparse (`modularity_groups`)."""
    adj = defaultdict(set)
    for a, b, *_ in rel:
        if a in names and b in names and a != b:
            adj[a].add(b)
            adj[b].add(a)
    group, seen = {}, set()
    for start in sorted(names):
        if start in seen:
            continue
        island, todo = set(), [start]
        while todo:
            x = todo.pop()
            if x not in island:
                island.add(x)
                todo += adj[x] - island
        seen |= island
        comm = modularity_groups(island, adj) if len(island) > big else {x: start for x in island}
        for c in set(comm.values()):
            members = [x for x in island if comm[x] == c]
            top = min(members, key=lambda x: (x not in tabled, -len(adj[x] & set(members)), -len(adj[x]), x)) if len(island) > 1 else ''
            group.update({x: top for x in members})
    return group


def modularity_groups(nodes, adj):
    """Node -> its group, cut where links are sparse (Louvain: move each node to the neighbours' group that gains most
    links over chance until none moves, merge each group into one node, repeat while anything moves)."""
    part = {x: x for x in nodes}
    w = {x: Counter({y: 1 for y in adj[x] if y in nodes}) for x in nodes}
    inner = Counter()  # links inside a merged node
    while True:
        k = {x: sum(w[x].values()) + 2 * inner[x] for x in w}
        m2 = sum(k.values()) or 1
        comm, tot, changed, moved = {x: x for x in w}, Counter(k), False, True
        while moved:
            moved = False
            for x in sorted(w):
                here = comm[x]
                tot[here] -= k[x]
                near = Counter()
                for y, v in w[x].items():
                    near[comm[y]] += v
                best = max(set(near) | {here}, key=lambda c: (near[c] - tot[c] * k[x] / m2, c == here, c))
                tot[best] += k[x]
                if best != here:
                    comm[x], moved, changed = best, True, True
        if not changed:
            return part
        part = {x: comm[part[x]] for x in part}
        nw, ni = defaultdict(Counter), Counter()
        for x in w:
            ni[comm[x]] += inner[x]
            for y, v in w[x].items():
                if comm[x] == comm[y]:
                    ni[comm[x]] += v / 2  # each link is seen from both ends
                else:
                    nw[comm[x]][comm[y]] += v
        w, inner = {c: nw[c] for c in set(comm.values())}, ni


# how to read the pictures, for a reader who does not know databases: (what the page's Mermaid text must hold, the line)
PICTURE_KEY = [
    ('["', 'A box is a table.'),
    ('+\u00a0', 'A line starting with + in a box is a smaller table linked only to that one.'),
    ('\u21ba', '\u21ba in a box is a field that points to another row of the same table, such as a parent.'),
    (' -->', '`A --> B`: one A has many B (one customer, many orders). Each B row stores the id of its A.'),
    (' <-->', '`A <--> B`: many to many. A name on the arrow is the join table, which stores the pairs of ids.'),
    (' ---', '`A --- B`: the code declares it one to one.'),
    (' -.->', 'Dotted arrow: a guess from a field name. B keeps an id named after A, but the code declares no link.'),
    (' -->|', 'A name on a plain arrow is the field in B, shown when it says more than the name of A.'),
    (' outside', 'Dashed box: a table of another area, named under it.')]


STORY_TABLES = 7  # boxes in the opening picture when the page also has one per area: what a reader can take in
ONE_PICTURE = 12  # up to this many boxes, one picture shows them all


def story_entities(story, owner, near):
    """The linked entities the story names, in its order; a small table counts as the one whose box lists it."""
    named = [x for x in re.findall(r'`(\w+)`', ' '.join(story)) if x in near]
    return set(list(dict.fromkeys(owner.get(x, x) for x in named))[:STORY_TABLES])


def folded(title, lines):
    """A part of the page that opens on a click: for looking things up, not for reading through."""
    return ['<details>', f'<summary>{title}</summary>', ''] + lines + ['', '</details>', '']


def data_model_md(entities, bare, notes, shape_note, use=None, kinds=None, story=()):
    """The story of the data (the model's sentences), a picture of the tables it names, then to look things up, folded: per
    business area its picture and its entities with their tables. Join tables are drawn as the links they are; an entity with no table of its own says whose table holds it."""
    rel = diagrams.relations(entities)
    by_id = [(a, b, False, None) for a, b, _ in diagrams.id_links(entities, rel)]
    area = entity_areas(entities, rel + by_id)
    linked = area != entity_areas(entities)  # some areas come from links, not packages
    hub = set(diagrams.hubs(entities, rel + by_id, area if linked else None))
    table = {t['name']: t.get('table') for t in entities}
    holder = defaultdict(list)
    for a, b, many, _ in rel:  # an entity with no table of its own lives in the tables of the entities that hold it
        if not table.get(b) and table.get(a) and not many:
            holder[b].append(f'`{table[a]}`')
    inside = lambda n: 'inside ' + (', '.join(sorted(holder[n])) if len(holder[n]) <= 2 else f'{len(holder[n])} tables')
    members = defaultdict(list)
    for t in entities:
        members[area[t['name']]].append(t)
    top = Counter()
    for k, v in members.items():
        top[k.split('.')[0]] += len(v)
    order = sorted(members, key=lambda k: (linked and not k, -top[k.split('.')[0]], k.split('.')[0], -len(members[k]), k))  # a split area stays together; unlinked last
    label = {k: (': '.join(x[:1].upper() + x[1:] if i == 0 else x for i, x in enumerate(k.split('.'))) or 'Other') + f' ({len(members[k])})'
             for k in order}
    joins = sorted({j for *_, j in rel if j})
    use = use or {}

    def used(tb):  # how the code uses the table: what writes it, else what reads it; a fact beside the meaning
        wr, rd = (list(dict.fromkeys(x)) for x in use.get(tb, ([], [])))  # overloads share a name: once each
        return short(wr, 2) if wr else 'nothing; read by ' + short(rd, 2) if rd else 'no entry point reaches it' if tb else '-'
    out = ['## What to understand first', ''] + [f'{i}. {x}' for i, x in enumerate(story, 1)] + [''] if story else []
    facts = [f"An entity is a class the code works with; each object is one row in its table. {len(entities)} entities, "
           f"{sum(1 for t in entities if t.get('table'))} with their own table"
           + (f", {len(joins)} join table{'s' if len(joins) > 1 else ''} (linking two entities, with no class of its own)" if joins else '')
           + '. Fields, relations, enum values and repository queries per entity: [reference/data-model](reference/data-model.md).', '']
    facts += ['"Written by" names the entry points (endpoints, handlers) whose calls reach a write to the table, found by following '
            'calls in the code: one reached through a framework or reflection may be missing.', '']
    link = diagrams.links(entities, rel, hub, kinds or {})
    owner, own = diagrams.parts(link, entities), diagrams.self_links(entities)
    near = diagrams.neighbours(link)
    split = len([x for x in near if x not in owner]) > ONE_PICTURE  # one picture cannot hold them all: one per area too
    told = story_entities(story, owner, near)
    told = told if split and len(told) > 2 and any({a, b} <= told for a, b, *_ in link) else set()  # loose boxes explain nothing
    main = told or diagrams.main_entities(link, area, owner, STORY_TABLES if split else ONE_PICTURE)
    picture = diagrams.entity_picture(main, link, owner, own, keep=told)
    pictures = {}
    for k in order if split else []:
        names = {t['name'] for t in members[k]}
        around = names | {y for x in names if x not in owner for y in near[x]}
        pictures[k] = diagrams.entity_picture(around, link, owner, own, {x: label[area[x]].rsplit(' (', 1)[0] for x in around - names})
    drawn = '\n'.join(picture + [x for p in pictures.values() for x in p])
    if picture:
        out += ['## The main tables' if split else '## How the tables connect',
                'Follow an arrow from the one to the many: one customer, many orders.'
                + (' A dotted one is a guess from a field name.' if any(' -.->' in x for x in picture) else '')
                + (' Only the tables to know first; the rest are under "Look up a table".' if split else ''), ''] + picture + ['']
        if hub:
            out += ['Not drawn, because so many entities point to them: ' + ', '.join(f'`{x}`' for x in sorted(hub)) + '.', '']
        out += folded('How to read the pictures', [f'- {line}' for mark, line in PICTURE_KEY if mark in drawn])
    out += ['## Look up a table', *facts]
    if len(order) > 1:
        out += [
            *(['One package holds many of the entities, so they are grouped by how they point to each other, each group named '
               'after its most-linked entity. "Other" holds entities linked to none.', ''] if linked else []),
            'Jump to: ' + ' · '.join(f'[{label[k]}](#{anchor(label[k])})' for k in order), '']
    for k in order:
        names = {t['name'] for t in members[k]}
        er = pictures.get(k)
        rows = [f"| [{t['name']}](reference/data-model.md#{t['name'].lower()}) | "
                + (f"`{t['table']}`" if t.get('table') else inside(t['name']) if holder.get(t['name']) else '-')
                + f" | {notes.get(t['name'], t.get('doc') or '')} | {used(t.get('table'))} |" for t in sorted(members[k], key=lambda t: t['name'])]
        links = [f"`{j}` links `{a}` and `{b}`" for a, b, _, j in rel if j and (a in names or b in names)]
        body = (er + [''] if er else []) + [
            '| entity | table | meaning | written by (entry points) |', '|---|---|---|---|'] + rows + ([''] + ['Join tables: ' + '; '.join(links) + '.'] if links else [])
        out += [f'### {label[k]}', ''] + folded(('Picture and tables' if er else 'Tables') + ': ' + short(sorted((t['name'] for t in members[k]), key=lambda x: (-len(near.get(x, ())), x)), 3), body) if len(order) > 1 else folded('Picture and tables', body) if split else body + ['']
    if bare:
        out += [f'## Tables with no entity class ({len(bare)})', 'Named by queries or written directly by the code.', '',
                '| table | what the code writes |', '|---|---|'] + [f"| `{tb}` | {shape_note(tb) or '-'} |" for tb in bare] + ['']
    return out


def pair_table(pairs, head):
    """Labelled lines as a two-column table: the labels make a column to scan down."""
    return [f'| {head[0]} | {head[1]} |', '|---|---|'] + [f'| {k} | {v[:1].upper() + v[1:].replace("|", "/")} |' for k, v in pairs] if pairs else []


LEADING_NAMES = re.compile(r'^((?:`[^`]+`(?:,\s*|\s+and\s+|\s*/\s*)?)+)[\s:]*(\S.*)$')  # "`A`, `B`: what" or "`A` / `B` what"


def where_table(items, head):
    """Lines that each start with the code names they are about, as a table: the names, then the rest. Any other
    line keeps the list."""
    rows = [LEADING_NAMES.match(x) for x in items]
    if not items or not all(rows):
        return [f'- {x}' for x in items]
    return pair_table([(m.group(1).strip().rstrip(','), m.group(2)) for m in rows], head)


def architecture_md(ans, files, out_dir, G, diagram=()):
    out = [f"**Summary.** {ans['architecture.summary']}", ''] if ans.get('architecture.summary') else []
    out += list(diagram)  # the picture before the text that explains it
    walked, chain = one_request(G, flows_md(ans['flows']) if ans.get('flows') else '', files, out_dir)
    out += walked
    layers = ans.get('architecture.layers') or []
    stack, left = layer_stack(G, chain, layers)
    body = (diagrams.layer_stack([(n, c) for n, c, _ in stack], [n for n, _ in left]) + ['']
            + [f"{i}. **{n}**{f' (`{c}`)' if c else ''}: {t}" for i, (n, c, t) in enumerate(stack, 1)]
            + (['', '**Used along the way:**', ''] if stack and left else []) + bold_pairs(left)) if len(stack) > 1 else bold_pairs(layers)
    out += sections([
        ('Each layer in detail', 'Top to bottom, the way a request goes down through them:' if len(stack) > 1 else None, body),
        ('Shared concerns', 'Handled once for the whole app, not in each feature:',
         pair_table(ans.get('architecture.cross_cutting') or [], ('Concern', "How it's done"))),
        ('Where each feature lives', None, feature_table(G, ans.get('architecture.feature_map') or [])),
        ('Files to open first', 'Open these to get your bearings in the code:',
         start_list(ans['overview.start_files'], files, out_dir) if ans.get('overview.start_files') else [])])
    return '\n'.join(contents(out, ARCH_PARTS) + out).strip() if len(out) > len(diagram) else ''


def sections(parts):
    """(title, lead line or None, body lines) -> page lines; a part with no body is left out."""
    out = []
    for title, lead, body in parts:
        if body:
            out += [f'## {title}'] + ([lead, ''] if lead else []) + body + ['']  # a table needs a blank line above it
    return out


def pattern_breaks_md(ans):
    """Places that do not work like the rest of the code: a risk to whoever changes them, so on the risks page."""
    return sections([('Where the code breaks its own pattern', 'Places that do not work like the rest of the code: '
                      'check them before you change them.', where_table(ans.get('architecture.exceptions') or [], ('Where', "What's odd")))])


def flows_contents(text):
    """The flows, each linked, with what starts it (the trigger, without the handler): to pick the one you need."""
    heads = re.findall(r'^## (.+)\n(?:Trigger: (.*))?', text, re.M)
    return ['**On this page:**'] + [f"{i}. [{h}](#{anchor(h)})" + (f": {re.sub(r'\s*->\s*`[^`]*`', '', t).strip()}" if t else '')
                                    for i, (h, t) in enumerate(heads, 1)] + [''] if len(heads) > 2 else []


def flows_md(flows):
    out = []
    for f in flows:
        out.append(f"## {f['name']}")
        for k, v in f.items():
            if k != 'name' and v:
                out.append(v + '\n' if k.lower() == 'steps' else f'Trigger: {v}' if k.lower() == 'trigger' else f'- **{k}:** {v}')
        out.append('')
    return '\n'.join(out).strip()


def risks_md(risks, questions):
    out = ['## Top risks'] if risks else []
    for i, r in enumerate(risks, 1):
        more = ' '.join(f'**{k}:** {v}' for k, v in r.items() if k not in ('name', 'Where', 'Why') and v)
        out.append(f"{i}. **{r['name']}**" + (f" ({r['Where']})" if r.get('Where') else '') + (f": {r['Why']}" if r.get('Why') else '')
                   + (f' {more}' if more else ''))
    if questions:
        out += ['', '## Questions for the previous team'] + [f'- {q}' for q in questions]
    return '\n'.join(out).strip()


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
    theirs = [p for p in [out / f for f in FILES.values()] + [out / f for f in REF_FILES.values()] if p.exists() and not ours(p)]
    if theirs:  # -o can name a folder of hand-written docs: never overwrite them
        sys.exit(f"[docs] ERROR: {out} holds files docs.py did not write: "
                 f"{', '.join(p.relative_to(out).as_posix() for p in theirs)}. Move them, or pass another -o.")

    ans = answer.parse(Path(a.answer).read_text('utf-8')) if a.answer else {}
    if a.answer:
        roles, needs = {t['role'] for t in G.types.values()}, {'controllers': 'controller', 'entities': 'entity'}
        skip = {f for f, r in needs.items() if r not in roles}  # no controllers in the code: no notes expected
        expected = [f for f in answer.KIND if f not in skip]
        print(f"[docs] answer fields found: {sum(bool(ans.get(f)) for f in expected)}/{len(expected)}")
        warns = [w for w in answer.problems(ans) if w not in {f'no {f}' for f in skip}]
        if warns:
            print(f"[docs] WARNING: answer: {'; '.join(warns)}. A missing field leaves its section out.")
    else:
        print('[docs] no --answer: writing the graph-based parts only.')
    if ans:  # check every name the model cited against the graph; unknown ones are flagged where they appear
        idx = cite.Index(g)
        results = {part: cite.check(flat(v), idx) for part, v in ans.items()}
        bad = {part: [r[0] for r in res if not r[2]] for part, res in results.items()}
        ans = {part: mapv(v, lambda text, b=bad[part]: cite.mark_unknown(text, b)) for part, v in ans.items()}
        total, nbad = sum(len(r) for r in results.values()), sum(len(b) for b in bad.values())
        rep = ['# Citation check', '', f'{total} names cited by the model were checked against the code graph: '
               f'{total - nbad} found, {nbad} not found. Not-found names are marked "(not found in code)" in the docs; '
               'check each one by hand. Library classes and prose are not checked.', '',
               '| part | name | kind | found |', '|---|---|---|---|']
        rep += [f"| {part} | `{tok}` | {kind} | {'yes' if ok else '**NO**'} |" for part, res in results.items() for tok, kind, ok in res]
        cpath = Path(a.graph).with_name('citations.md')  # a working file: next to the graph, never in the docs for people
        cpath.write_text('\n'.join(rep) + '\n', 'utf-8')
        print(f'[docs] citations: {total} checked, {total - nbad} found, {nbad} not found (see {cpath})')
        if not total:
            print('[docs] WARNING: the answer cites no code names in backticks, so none could be checked against the code. '
                  'Check the names by hand, or rerun the model step.')
        if nbad:
            print('[docs] WARNING: not found in code: ' + ', '.join(t for b in bad.values() for t in b)[:400])
    files = {t['file'] for t in G.types.values()} | set(g['config_keys'])
    ans = {part: mapv(v, lambda text: full_paths(text, files, out)) for part, v in ans.items()}
    ctrl_notes, ent_notes = dict(ans.get('controllers') or []), dict(ans.get('entities') or [])
    intro, nsec = overview_md(ans, files, out, parts_of(G, g), deployments_md(G, g))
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
    by_kind = ', '.join(f'{n} {k}' for k, n in sorted(Counter(m['entry']['kind'] for m in other).items()))
    r = [f"# {meta['root']}", nav, ''] + (intro or [NO_ANSWER, '']) + [f'## {nsec + 1}. Key facts',
         f"- {source_line(g)}",
         activity_line(g),
         *([f'- Database (from config files): {databases_line(g)}'] if databases_line(g) else []),
         f"- {meta['files']} source files{kinds(G)[0]}, {meta['loc']} lines, {len(G.types)} types (tests excluded).",
         (f"- {len(http)} HTTP endpoints in {len(controllers)} controllers"
          + (f", {len(other)} other entry points ({by_kind})" if other else '') + ": see [api](api.md)." if http else
          f"- {len(other)} entry points ({by_kind}); no HTTP endpoints declared in the code: see [api](api.md)."),
         f"- {len(entities)} entities{kinds(G)[1]}"
         + (f", {len(g.get('item_shapes', {}))} tables with no entity class (item structure inferred from writes)"
            if g.get('item_shapes') else '') + ": see [data-model](data-model.md).",
         f"- {len(b['modules'])} build modules and {len(b['dependencies'])} dependencies: see [integrations](integrations.md#build).",
         '- Config files: ' + (config_names(g['config_keys']) + '. Keys: see [integrations](integrations.md).'
                               if g['config_keys'] else 'none found')]
    readmes = [r['readme'] for r in g.get('repos', []) if r.get('readme')]
    r.append('- How to build and run: ' + (', '.join(linked(x, out) for x in readmes) if readmes else 'no README in the repo root'))
    r += ['', '**Next:** [architecture](architecture.md): how the code is built, and the files to open first.']
    written['README.md'] = r

    dbs = sorted({d['name'] for d in g.get('databases', []) if d.get('where') != 'tests'})
    lay = diagrams.layers(G, 'database: ' + ', '.join(dbs) if dbs else 'database')
    shown = {m for m in re.findall(r'subgraph \w+\["([^"]+)"\]', '\n'.join(lay))}
    notes = [f'- **`{k.strip("`")}`:** {v}' for k, v in ans.get('overview.modules') or [] if k.strip('`') in shown]
    lay = (['## How a request moves through the code', 'Each box is one kind of class (how many in brackets), grouped by '
            'build module; arrows are calls found in the code.', ''] + lay + [''] + notes + ([''] if notes else [])) if lay else []
    arch = architecture_md(ans, files, out, G, lay)
    written['architecture.md'] = ['# Architecture', nav, '', arch or '\n'.join([NO_ANSWER, ''] + lay).strip()]
    use = defaultdict(lambda: ([], []))  # table -> (entry points that write it, entry points that only read it)
    nwrite = 0
    for m in sorted(entries, key=lambda m: m['id']):
        wr, rd, _ = reach(G, m['id'])
        nwrite += bool(wr)
        for tb in wr:
            use[tb][0].append(f"`{G.tname(m['type'])}.{m['name']}`")
        for tb in rd:
            use[tb][1].append(f"`{G.tname(m['type'])}.{m['name']}`")
    ftext = flows_md(ans['flows']) if ans.get('flows') else ''
    nflows = len(re.findall(r'^## ', ftext, re.M))
    scope = (f"_A selection, not all of them: the model picked {nflows} of the flows that matter most for a newcomer, "
             f"write paths first. The code has {len(entries)} entry points ({len(http)} HTTP endpoints"
             + (f", {len(other)} other" if other else '') + f"), {nwrite} of which change data. Every one, with the tables it "
             "writes and reads: [api](api.md)._") if nflows else ''
    written['flows.md'] = ['# Key flows', nav, ''] + ([scope, ''] if scope else []) + flows_contents(ftext) + ['Table and entity names are explained in [data-model](data-model.md).', '',
                           flows_with_diagrams(G, ftext) if ftext else NO_ANSWER,
                           '', '_Every entry point with the data and systems it reaches is listed in [api](api.md)._']

    # API: controller by controller, then the other entry points
    api = ['# API reference (every detail)', NAV_REF.format(nav=nav), '',
           f"{len(http)} HTTP endpoints in {len(controllers)} controllers. \"Reaches\" = tables and external systems "
           'found by following calls up to 6 levels from the handler (static analysis: interface calls may miss some).'] + (
           ['', '## Controllers', '| controller | base path | endpoints | purpose |', '|---|---|---|---|'] if controllers else [])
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
        api += ['', '| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |', '|---|---|---|---|---|---|---|']
        for m in sorted(by_ctrl[c], key=lambda m: (m['entry']['path'], m['entry']['verb'])):
            wr, rd, ext = reach(G, m['id'])
            api.append(f"| {m['entry']['verb']} | `{m['entry']['path']}` | {code_name(m['name'], t['file'], m['line'], 2)} (line {m['line']}) | {', '.join(wr)} | {', '.join(rd)} | {short(ext, 3)} | {short(path_types(G, m['id'])[1:], 6)} |")
    if other:
        api += ['', '## Other entry points (messages, schedules, startup)', '| kind | detail | handler | writes | only reads | reaches external | goes through (nearest first) |', '|---|---|---|---|---|---|---|']
        for m in sorted(other, key=lambda m: (m['entry']['kind'], m['id'])):
            wr, rd, ext = reach(G, m['id'])
            api.append(f"| {m['entry']['kind']} | {m['entry'].get('detail', '')} | {code_name(G.tname(m['type']) + '.' + m['name'], G.nodes[m['type']]['file'], m['line'], 2)} ({G.nodes[m['type']]['file']}) | {', '.join(wr)} | {', '.join(rd)} | {short(ext, 3)} | {short(path_types(G, m['id'])[1:], 6)} |")
    written['ref/api.md'] = api
    written['api.md'] = ['# API', nav, '',
        f"{len(http)} HTTP endpoints, grouped by business area. **changes** = tables the endpoint may write "
        '(\"reads only\" when it writes none). Every detail per endpoint (tables read, outside systems, classes it goes '
        'through): [reference/api](reference/api.md).' if http else 'No HTTP endpoints declared in the code. Every detail per entry point '
        '(tables read, outside systems, classes it goes through): [reference/api](reference/api.md). Routes set outside '
        'the code, such as in deploy config, are not read: a function behind an HTTP route shows as its trigger here.'] + (
        diagrams.endpoint_index(G, http, reach, ctrl_notes,
                                lambda m: code_name(f"{G.nodes[m['type']]['name']}.{m['name']}", G.nodes[m['type']]['file'], m['line'])) if http else []) + (
        ['', '## Other entry points', '| trigger | handler | changes |', '|---|---|---|'] +
        [f"| {m['entry']['kind']} {m['entry'].get('detail', '')} | {code_name(G.tname(m['type']) + '.' + m['name'], G.nodes[m['type']]['file'], m['line'])} | "
         f"{', '.join(reach(G, m['id'])[0][:3]) or '-'} |" for m in sorted(other, key=lambda m: (m['entry']['kind'], m['id']))]
        if other else [])

    # data model
    names = {t['name']: t for t in entities}
    repos = defaultdict(list)
    for t in G.types.values():
        if t.get('repo_entity'):
            repos[t['repo_entity']].append(t)
    dm = ['# Data model reference (every detail)', NAV_REF.format(nav=nav), '', f"{len(entities)} entities{kinds(G)[1]}. Relations are fields whose type names another entity.", '',
          '| entity | table | repository | meaning |', '|---|---|---|---|']
    for t in entities:
        tbl = f"`{t['table']}`" if t.get('table') else G.rules.NO_TABLE
        dm.append(f"| [{G.tname(t['id'])}](#{t['name'].lower()}) | {tbl} | "
                  f"{', '.join(G.tname(r['id']) for r in repos[t['id']]) or '-'} | {ent_notes.get(t['name'], t.get('doc') or '')} |")
    for t, in_table in zip(entities, stored(entities, G.rules)):
        fields = {n: f for n, f in t['fields'].items() if not f['static']}
        rel = [f"{n} -> {w}" for n, f in fields.items() if n in in_table['fields'] for w in re.findall(r'[A-Z]\w*', f['type_raw']) if w in names and w != t['name']]
        enums = [(n, G.nodes[f['type']]) for n, f in fields.items() if f.get('type') in G.nodes and G.nodes[f['type']].get('constants')]
        dm += ['', f"## {t['name']}", f"`{t['file']}`" + (f", table `{t['table']}`" if t.get('table') else '') + (f" — {t['doc']}" if t.get('doc') else '')]
        if ent_notes.get(t['name']):
            dm.append(ent_notes[t['name']])
        dm.append('- fields: ' + ', '.join(f"{n}: {f['type_raw']}" + ('' if n in in_table['fields'] else ' (not stored)') for n, f in fields.items()))
        if t.get('keys'):
            dm.append(f'- {G.rules.KEYS_LABEL}: ' + ', '.join(f"{k} `{v}`" for k, v in t['keys'].items()))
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
        dm += ['', f'## Tables used from {G.rules.QUERY_SOURCES}', '| table | used by |', '|---|---|']
        dm += [f"| `{tb}` | {'; '.join(sorted(v))} |" for tb, v in sorted(sqlt.items())]
    shapes = g.get('item_shapes', {})  # tables with no entity class: the keys and attributes the code writes
    if shapes:
        dm += ['', '## Items written by this code (tables with no entity class)',
               'Inferred from the calls that write them. Other code writing the same table may add attributes.', '',
               '| table | key | attributes |', '|---|---|---|']
        dm += [f"| `{tb}` | {', '.join(f'`{k}`' for k in sh['keys']) or '-'} | "
               f"{', '.join(f'`{a}` {ty}' for a, ty in sh['attributes'].items()) or '-'} |" for tb, sh in shapes.items()]
    written['ref/data-model.md'] = dm
    tabled_names = {t['table'] for t in entities if t.get('table')}

    def shape_note(tb):
        sh = shapes.get(tb)
        if not sh:
            return ''
        return '; '.join(x for x in (('key ' if len(sh['keys']) == 1 else 'keys ') + ', '.join(f'`{k}`' for k in sh['keys']) if sh['keys'] else '',
                                     'attributes this code writes: ' + ', '.join(f'`{a}` {ty}' for a, ty in sh['attributes'].items())
                                     if sh['attributes'] else '') if x)
    written['data-model.md'] = ['# Data model', nav, ''] + data_model_md(stored(entities, G.rules), sorted(set(sqlt) - tabled_names), ent_notes,
                                                                          shape_note, use, G.rules.RELATION_KIND, ans.get('data.story') or [])

    # integrations
    ext = defaultdict(lambda: defaultdict(set))
    for m in G.methods.values():
        if m['kind'] == 'external':
            for e in G.inc[m['id']]:
                if e['src'] in G.methods:
                    ext[m['type']][m['name']].add(G.tname(G.methods[e['src']]['type']))
    it = ['# Integrations and configuration', nav, '', 'Outside systems the code calls, found from library calls on fields. '
          'Config values are never read, only key names.', '', '## Outside calls', '| library class | package | methods | called from |', '|---|---|---|---|']
    inside = sorted(typ for typ in ext if G.rules.IN_PROCESS.match(typ))  # framework and JDK: they never leave the process
    for typ, ms in sorted(ext.items(), key=lambda x: x[0].rsplit('.', 1)[-1]):
        if typ not in inside:
            pkg, _, name = typ.rpartition('.')
            it.append(f"| `{name}` | {pkg} | {', '.join(sorted(ms))} | {short(sorted(set().union(*ms.values())), 6)} |")
    if inside:
        it += ['', 'Not listed, because they run inside the application (framework and JDK): '
               + ', '.join(f"`{typ.rsplit('.', 1)[-1]}`" for typ in inside) + '.']
    if other:
        it += ['', '## Messaging, schedules, startup', '| kind | detail | handler |', '|---|---|---|']
        it += [f"| {m['entry']['kind']} | {m['entry'].get('detail', '')} | `{G.tname(m['type'])}.{m['name']}` |" for m in other]
    links = g.get('links', [])
    if links:
        name = lambda mid: f"`{G.tname(G.nodes[mid]['type'])}.{G.nodes[mid]['name']}`"
        it += ['', '## Links between services and components', 'Outgoing HTTP calls matched to endpoints, and sent messages '
               'matched to listeners, by path or topic/queue name.', '', '| kind | via | from | to | between repos |', '|---|---|---|---|---|']
        it += [f"| {x['kind']} | `{x['via']}` | {name(x['from'])} | {name(x['to'])} | {'yes' if x['cross_repo'] else ''} |" for x in links]
    keyed = [t for t in G.types.values() if t.get('config_keys') or any(G.rules.CONDITION.match(x['name']) for x in t['annotations'])]
    it += ['', '## Configuration keys by file']
    for f, ks in sorted(g['config_keys'].items(), key=lambda x: (bool(G.rules.TEST_FILE.search(x[0])), x[0])):  # the tests' config last
        it += ['', f"### `{f}`" + (' (tests only)' if G.rules.TEST_FILE.search(f) else ''), ''] + keys_table(ks)
    reads = sorted((t for t in keyed if t.get('config_keys')), key=lambda t: G.tname(t['id']))
    if reads:
        it += ['', '## Classes that read config', '| class | keys |', '|---|---|']
        it += [f"| `{G.tname(t['id'])}` | {', '.join(f'`{k}`' for k in dict.fromkeys(t['config_keys']))} |" for t in reads]
    conds = [(G.tname(t['id']), ' '.join(f"@{x['name']}({', '.join(x['args'].values())})" for x in t['annotations'] if G.rules.CONDITION.match(x['name'])))
             for t in keyed]
    conds = sorted(c for c in conds if c[1])
    if conds:
        it += ['', '## Classes that run only under a profile or setting', '| class | condition |', '|---|---|']
        it += [f"| `{n}` | `{c}` |" for n, c in conds]
    it += ['', '## Build', '| module | version | file |', '|---|---|---|']
    it += [f"| `{m['artifact']}` | {m.get('version') or '(inherited)'} | `{m['file']}` |" for m in b['modules']]
    it += ['', 'Dependencies: ' + ', '.join(sorted({d.split(':')[1] if ':' in d else d for d in b['dependencies']}))]
    it = '\n'.join(it).split('\n')
    written['integrations.md'] = it[:3] + contents(it, INT_PARTS) + it[3:]

    # risks: LLM findings, then the unused-code list from the graph
    dead_t, dead_m, _ = dead_code(G)
    rk = ['# Risks, unused code, open questions', nav, '', risks_md(ans.get('risks') or [], ans.get('risks.questions') or []) or NO_ANSWER, '',
          *pattern_breaks_md(ans),
          f"## Possibly unused code ({len(dead_t)} types, {len(dead_m)} methods)",
          f'Nothing in the code calls them. Check {G.rules.UNUSED_CAVEAT} before deleting.', '']
    rk += unused_md(G, dead_t, dead_m) if dead_t or dead_m else ['- none', '']
    hs = hotspots(g)
    if hs:  # no history: said once under the gaps, not as an empty section
        rk += ['', '## Change hotspots', 'Files changed most often in the last 12 months. Many fix commits on one file usually '
               'mark fragile code. "fixes" counts commits whose message says fix, bug, hotfix, revert or patch.', '',
               '| file | commits | fixes | last change |', '|---|---|---|---|']
        rk += [f"| `{h['file']}` | {h['commits']} | {h['fixes']} | {h['last']} |" for h in hs[:20]]
    warns = [s.get('warning') for s in [r['source'] for r in g.get('repos') or []] or [g.get('source', {})] if s.get('warning')]
    prompt = Path(a.graph).with_name('prompt.md')
    unseen = unseen_logic(G, prompt.read_text('utf-8')) if a.answer and prompt.is_file() else ''
    rk += ['', '## Analysis gaps', *([unseen] if unseen else []), f"- The analysis followed {meta['call_resolution_rate']:.0%} of calls. It cannot see {G.rules.NOT_VISIBLE}.",
           f"- Calls it could not follow, most common first: {', '.join(f'`{k}` x{v}' for k, v in meta['unresolved_top'][:5])}."] + (
        [] if hs else [f"- No change hotspots: {'; '.join(warns) or 'no commits in the last 12 months'}."])
    rk = '\n'.join(rk).split('\n')  # the model's part comes as one block: lines, to find its headings
    written['risks.md'] = rk[:3] + contents(rk, RISK_PARTS) + rk[3:]

    for old in [out / f for f in FILES] + sorted(out.glob('[0-9]-*.md')):  # pages from an earlier layout, order or run
        if ours(old):  # only pages docs.py wrote: the folder can hold the user's own
            old.unlink()
    (out / 'reference').mkdir(exist_ok=True)
    for k, f in REF_FILES.items():
        text = '\n'.join(written[k])
        for k2, f2 in FILES.items():
            text = text.replace(f']({k2})', f'](../{f2})').replace(f']({f2})', f'](../{f2})').replace(f'](../../{f2})', f'](../{f2})')  # code links keep theirs
        (out / f).write_text(text + '\n', 'utf-8')
    for k, f in FILES.items():
        text = '\n'.join(written[k])
        for k2, f2 in FILES.items():
            text = re.sub(rf'\]\({re.escape(k2)}(?=[)#])', f']({f2}', text)  # links written with the short names, anchors kept
        (out / f).write_text(text + '\n', 'utf-8')
    words = {f: len(' '.join(written[k]).split()) for k, f in FILES.items()}
    print(f"[docs] wrote {out}: " + ', '.join(f'{f} {n}w' for f, n in words.items()))
    if not entries:
        print('[docs] WARNING: no entry points found; api.md is empty. Is this the right repo?')


if __name__ == '__main__':
    main()
