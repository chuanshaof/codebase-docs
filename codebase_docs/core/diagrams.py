"""Mermaid diagrams for docs.py, built from the graph (no LLM, no tokens).

GitHub, GitLab and most Markdown viewers render ```mermaid blocks; plain viewers show the source, which still reads
as a list of boxes and arrows. Every diagram is capped so it stays readable: big systems show their core, not all of it.
"""
import re
from collections import Counter, defaultdict

GENERIC_PKG = {'api', 'apis', 'v1', 'v2', 'v3', 'rest', 'web', 'controller', 'controllers', 'resource', 'resources',
               'endpoint', 'endpoints', 'http', 'impl', 'store', 'shop', 'admin', 'private', 'public'}
LAYER = {'controller': 'controllers', 'service': 'services', 'repository': 'repositories'}  # entities: only getters/setters, noise


def nid(s):
    return re.sub(r'\W', '_', s)


def esc(s):
    return s.replace('"', "'")


def fence(lines):
    return ['```mermaid'] + lines + ['```']


def module_of(G, t):
    """Top folder of a type's file when the repo has several modules (sm-shop, sm-core), else ''."""
    f, sep = G.nodes[t].get('file', ''), G.rules.MODULE_DIR
    head = f.split(sep)[0] if sep in f else ''
    return head.split('/')[-1] if head else ''


def area_of(G, t):
    """Business area of a controller from its package: com.x.api.v1.customer.CustomerApi -> Customer."""
    parts = [p for p in G.nodes[t].get('package', '').split('.') if p][G.rules.PACKAGE_PREFIX:]  # skip the org prefix (com.company)
    for p in reversed(parts):
        if p.lower() not in GENERIC_PKG:
            return re.sub(r'(?<!^)(?=[A-Z])', ' ', p).capitalize()
    stem = re.sub(r'(Api|Controller|Resource|Endpoint|Rest)$', '', G.nodes[t]['name']) or G.nodes[t]['name']
    return re.sub(r'(?<!^)(?=[A-Z])', ' ', stem).capitalize()


ROLE_JOB = {'controllers': 'take requests', 'services': 'business logic', 'repositories': 'read and write tables'}


def layer_boxes(G):
    """Type id -> (module, layer) for the classes the layer picture draws. An interface is left out (its calls are
    drawn to the classes that implement it), except a repository: there the interface is all the code has."""
    return {t: (module_of(G, t), LAYER[n['role']]) for t, n in G.types.items()
            if n.get('role') in LAYER and (n.get('type_kind') != 'interface' or n['role'] == 'repository')}


def layer_edges(G, box):
    """(box, box) -> number of calls between them; a call on an interface counts for the classes behind it."""
    edges = Counter()
    for edges_out in G.out.values():
        for e in edges_out:
            if e['kind'] != 'calls' or e['src'] not in G.methods or e['dst'] not in G.methods:
                continue
            a = box.get(G.methods[e['src']]['type'])
            dst = [e['dst']] + G.impls.get(e['dst'], [])
            for b in {box.get(G.methods[d].get('type')) for d in dst if d in G.methods} - {None}:
                if a and a != b:
                    edges[(a, b)] += 1
    return edges


def layers(G, database=''):
    """How a request moves down the layers, per module: boxes are classes by role, arrows the calls between them."""
    box = layer_boxes(G)
    count = Counter(box.values())
    edges = layer_edges(G, box)
    if not count:
        return []
    order = ['controllers', 'services', 'repositories']
    out = ['flowchart TD', '  IN(["incoming requests"])']
    for m in sorted({m for m, _ in count}):
        inner = [f'  {nid(m + l)}["{l} ({count[(m, l)]}): {ROLE_JOB[l]}"]' for l in order if count[(m, l)]]
        out += ([f'  subgraph {nid("mod_" + m)}["{m}"]'] + ['  ' + x for x in inner] + ['  end']) if m else inner
    out += [f'  IN --> {nid(m + l)}' for m, l in count if l == 'controllers']
    downward = [(a, b) for a, b in edges if order.index(a[1]) <= order.index(b[1])]  # the request path, not callbacks
    out += [f'  {nid(a[0] + a[1])} --> {nid(b[0] + b[1])}' for a, b in sorted(downward, key=lambda x: -edges[x])[:12]]
    if database:
        out.append(f'  DB[("{esc(database)}")]')
        out += [f'  {nid(m + l)} --> DB' for m, l in count if l == 'repositories']
    return fence(out)


def layer_stack(stack, side):
    """The layers stacked top to bottom, each calling the one below; the other parts in a box beside them.
    stack: [(layer name, a class of it or '')], side: [layer name]."""
    out = ['flowchart TD']
    for i, (name, example) in enumerate(stack):
        out.append(f'  L{i}["{esc(name)}' + (f'<br/>e.g. {esc(example)}' if example else '') + '"]')
    out += [f'  L{i} --> L{i + 1}' for i in range(len(stack) - 1)]
    if side:
        out += ['  subgraph SIDE["used along the way"]', '    direction TB'] + [f'    S{i}["{esc(n)}"]' for i, n in enumerate(side)] + ['  end']
    return ['```mermaid'] + out + ['```']


def handoffs(G, chain, box, one, writes):
    """One request as a sequence: each layer calls the next with the types it hands over, the database writes, and
    the declared return types going back. chain = [(class, method called on it)], the entry method first."""
    kind = {}
    for t in G.types.values():
        kind.setdefault(t['name'], 'entity' if t.get('role') == 'entity' else 'API model' if t.get('role') == 'other' else '')

    def typ(raw):  # List<ShoppingCartItem> -> ShoppingCartItem (entity); String -> None: only the project's own types
        names = [w for w in re.findall(r'\w+', raw or '') if w in kind]
        return f"{names[-1]} ({kind[names[-1]]})" if names and kind[names[-1]] else names[-1] if names else None

    def args(mid, n=2):
        ts = [x for x in (typ(t) for _, t in G.methods[mid].get('params', [])) if x]
        return ', '.join(ts[:n]) + (', ...' if len(ts) > n else '')

    ids = [f'P{i}' for i in range(len(chain))]
    out = ["%%{init: {'sequence': {'mirrorActors': false}}}%%", 'sequenceDiagram',  # names on top only, not again below
           '  participant U as caller']
    for pid, (t, _) in zip(ids, chain):
        mod, layer = box[t]
        out.append(f"  participant {pid} as {esc(G.tname(t))} ({one[layer]}{', ' + mod if mod else ''})")
    if writes:
        out.append('  participant DB as database')
    e = G.methods[chain[0][1]]['entry']
    trig = f"{e['verb']} {e['path']}" if e['kind'] == 'http' else e['kind']
    out.append(f"  U->>P0: {esc(trig)}" + (f" + {esc(args(chain[0][1], 1))}" if args(chain[0][1], 1) else ''))
    for i in range(1, len(chain)):
        mid = chain[i][1]
        out.append(f"  {ids[i - 1]}->>{ids[i]}: {esc(G.methods[mid]['name'])}({esc(args(mid))})")
    if writes:
        out.append(f"  {ids[-1]}->>DB: writes {esc(', '.join(writes[:4]))}{', ...' if len(writes) > 4 else ''}")
    for i in range(len(chain) - 1, -1, -1):
        r = typ(G.methods[chain[i][1]].get('returns'))
        if r:
            out.append(f"  {ids[i]}-->>{'U' if i == 0 else ids[i - 1]}: {esc(r)}")
    return fence(out)


def flow(G, start, walk_fn, reach_fn, path_fn, cap=8):
    """One entry point: the first classes it goes through, the calls between them, and the tables it writes."""
    kinds = {n['name']: n.get('type_kind') for n in G.nodes.values() if n.get('kind') == 'type'}
    names = [x for x in path_fn(G, start) if kinds.get(x) != 'interface'][:cap]  # calls land on real classes
    if not names:
        return []
    keep, pairs = set(names), []
    for mid, d, c, steps, _ in walk_fn(G, start, 6):
        a = G.nodes[G.methods[mid]['type']]['name'] if G.methods[mid].get('type') in G.nodes else None
        for e, nxt, nc in steps:
            n = G.methods.get(nxt)
            b = G.nodes[n['type']]['name'] if n and n.get('type') in G.nodes else None
            if a in keep and b in keep and a != b and (a, b) not in pairs:
                pairs.append((a, b))
    wr, rd, ext = reach_fn(G, start)
    e = G.methods[start]['entry']
    trig = f"{e['verb']} {e['path']}" if e['kind'] == 'http' else f"{e['kind']} {e.get('detail', '')}"
    out = ['flowchart LR', f'  T(["{esc(trig)}"])']
    out += [f'  {nid(x)}["{x}"]' for x in names]
    out.append(f'  T --> {nid(names[0])}')
    out += [f'  {nid(a)} --> {nid(b)}' for a, b in pairs]
    sink = names[0]  # the totals belong to the whole flow, so they hang off the handler, not one class
    if wr:
        out.append(f'  W[("flow writes: {esc(", ".join(wr[:6]))}{" +" + str(len(wr) - 6) if len(wr) > 6 else ""}")]')
        out.append(f'  {nid(sink)} -.-> W')
    if ext:
        out.append(f'  X{{{{"flow uses libraries and services: {esc(", ".join(x.rsplit(".", 1)[-1] for x in ext[:4]))}"}}}}')
        out.append(f'  {nid(sink)} -.-> X')
    return fence(out)


def relations(entities):
    """(entity, entity it points to, to-many?, link table or None) from entity fields, one per pair of entities."""
    names = {t['name'] for t in entities}
    rel, seen = [], {}
    for t in entities:
        for f in t['fields'].values():
            if f['static']:
                continue
            many = bool(re.match(r'(Set|List|Collection|Map|Iterable)\b', f['type_raw']))
            for w in re.findall(r'[A-Z]\w*', f['type_raw']):
                if w in names and w != t['name']:
                    key = frozenset((t['name'], w))
                    if key not in seen:
                        seen[key] = len(rel)
                        rel.append((t['name'], w, many, f.get('join_table')))
                    elif f.get('join_table') and not rel[seen[key]][3]:  # the side that names the link table
                        rel[seen[key]] = (t['name'], w, many, f['join_table'])
    return rel


def hubs(entities, rel, domain=None):
    """Entities most others point to (the store, the language): pointed to from many packages (domains), not from one
    domain's own child tables. Drawn everywhere, they turn every picture into a star: name them once instead. `domain`
    (entity name -> its group) stands in for the package when the packages do not tell domains apart."""
    pkg = domain or {t['name']: t.get('package') for t in entities}
    tabled = {t['name'] for t in entities if t.get('table')}  # a piece embedded in others' tables is not a hub
    from_pkgs = defaultdict(set)
    for a, b, many, _ in rel:
        if not many:
            from_pkgs[b].add(pkg[a])
    n = len({pkg[t['name']] for t in entities if t.get('table')})
    return sorted(x for x, ps in from_pkgs.items() if x in tabled and len(ps) >= max(3, n // 3))


def area_map(area, rel, hub, labels):
    """Areas as boxes, an arrow where an entity in one area points to an entity in another."""
    links = Counter((area[a], area[b]) for a, b, _, _ in rel if a not in hub and b not in hub and area[a] != area[b])
    if not links:
        return []
    out = ['flowchart LR'] + [f'  {nid("A_" + k)}["{esc(v)}"]' for k, v in labels.items()]
    out += [f'  {nid("A_" + a)} -->|{c}| {nid("A_" + b)}' for (a, b), c in sorted(links.items(), key=lambda x: -x[1])[:20]]
    return fence(out)


def area_er(members, rel, hub, table):
    """One area's entities, their links to each other and to entities of other areas (drawn as plain boxes)."""
    mine = [(a, b, m, j) for a, b, m, j in rel if (a in members or b in members) and a not in hub and b not in hub]
    if not mine:
        return []
    out = ['erDiagram']
    for a, b, many, jt in mine:
        shape = '}o--o{' if jt else '||--o{' if many else '}o--||'
        out.append(f'  {nid(a)} {shape} {nid(b)} : "{jt or "has"}"')
    drawn = {x for a, b, _, _ in mine for x in (a, b)}
    out += [f'  {nid(n)} {{ string table "{table[n]}" }}' for n in sorted(members) if n not in drawn and table.get(n)]
    return fence(out)


def endpoint_index(G, http, reach_fn, notes, handler=lambda m: f"`{G.nodes[m['type']]['name']}.{m['name']}`"):
    """Readable API page body: endpoints grouped by business area, one short line each."""
    by_area = defaultdict(list)
    for m in http:
        by_area[area_of(G, m['type'])].append(m)
    out = ['', 'Areas: ' + ' · '.join(f"[{a}](#{re.sub(r'[^a-z0-9-]', '', a.lower().replace(' ', '-'))}) ({len(by_area[a])})"
                                       for a in sorted(by_area))]
    for area in sorted(by_area):
        ms = sorted(by_area[area], key=lambda m: (m['entry']['path'], m['entry']['verb']))
        ctrls = sorted({G.nodes[m['type']]['name'] for m in ms})
        out += ['', f'## {area}', f"{len(ms)} endpoints in {', '.join(ctrls)}."]
        out += [f"- **{c}**: {notes[c]}" for c in ctrls if notes.get(c)]
        out += ['', '| endpoint | changes | handler |', '|---|---|---|']
        for m in ms:
            wr, rd, _ = reach_fn(G, m['id'])
            change = ', '.join(wr[:3]) + (f' +{len(wr) - 3}' if len(wr) > 3 else '') if wr else ('reads only' if rd else '-')
            out.append(f"| `{m['entry']['verb']} {m['entry']['path']}` | {change} | {handler(m)} |")
    return out
