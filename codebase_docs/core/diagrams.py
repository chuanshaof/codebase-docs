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


COLLECTION = re.compile(r'(Set|List|Collection|Map|Iterable)\b')


def relations(entities):
    """(entity, entity it points to, to-many?, link table or None) from entity fields, one per pair of entities."""
    names = {t['name'] for t in entities}
    rel, seen = [], {}
    for t in entities:
        for f in t['fields'].values():
            if f['static']:
                continue
            many = bool(COLLECTION.match(f['type_raw']))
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
    domain's own child tables, and by a quarter of the entities at least. Drawn everywhere, they turn every picture into a star: name them once instead. `domain`
    (entity name -> its group) stands in for the package when the packages do not tell domains apart."""
    pkg = domain or {t['name']: t.get('package') for t in entities}
    tabled = {t['name'] for t in entities if t.get('table')}  # a piece embedded in others' tables is not a hub
    from_pkgs, pointing = defaultdict(set), defaultdict(set)
    for a, b, many, _ in rel:
        if not many:
            from_pkgs[b].add(pkg[a])
            pointing[b].add(a)
    n = len({pkg[t['name']] for t in entities if t.get('table')})
    return sorted(x for x, ps in from_pkgs.items() if x in tabled and len(ps) >= max(3, n // 3) and len(pointing[x]) >= len(tabled) / 4)


def links(entities, rel, hub, kinds):
    """The links a picture draws: (from, to, arrow, label), from the one to the many ("one Order has many OrderLines"),
    whichever side the code declares it on. A plain id field named after an entity (customerId) is a link too, dotted: the
    code declares no relation. A label is a field name that says more than the entity's own name (owner, for a Customer)."""
    table = {t['name']: t.get('table') for t in entities}
    fields = defaultdict(list)  # pair of entities -> the fields that link them
    for t in entities:
        for name, f in t['fields'].items():
            for w in set(re.findall(r'[A-Z]\w*', f['type_raw'])) & set(table) - {t['name']}:
                if not f['static']:
                    fields[frozenset((t['name'], w))].append((name, f, w))
    out = []
    for a, b, many, join in rel:
        if not (table[a] and table[b]) or {a, b} & set(hub):
            continue
        fs = fields[frozenset((a, b))]
        kind = {kinds.get(x['name']) for _, f, _ in fs for x in f.get('annotations', [])}
        one = [(n, w) for n, f, w in fs if not COLLECTION.match(f['type_raw'])]  # the row that points: its field names the role
        label = ', '.join(n for n, w in one if plain(n) not in w.lower())
        if join or 'many' in kind:
            out.append((a, b, '<-->', join or ''))
        elif 'one' in kind and len(one) == len(fs):
            out.append((a, b, '---', label))
        else:
            out.append((a, b, '-->', label) if many else (b, a, '-->', label))
    out += [(b, a, '-.->', ', '.join(fs)) for a, b, fs in id_links(entities, rel) if not {a, b} & set(hub)]
    return out


def name_words(name):
    """A code or table name as lower-case words: OrderLine, orderLine and ORDER_LINE are all (order, line)."""
    return tuple(w.lower() for w in re.findall(r'[A-Z]+(?![a-z])|[A-Z]?[a-z]+|\d+', name))


def short_names(names, ends=(-1, 0)):
    """Name -> its words without the last (-1) or first (0) word most of the names share (CustomerEntity, T_CUSTOMER:
    customer)."""
    ws = {n: name_words(n) for n in names}
    for end in ends:
        rest = slice(1, None) if end == 0 else slice(None, -1)
        top = Counter(w[end] for w in ws.values() if len(w) > 1).most_common(1)
        if top and len(ws) > 2 and top[0][1] > len(ws) / 2:
            ws = {n: w[rest] if len(w) > 1 and w[end] == top[0][0] else w for n, w in ws.items()}
    return ws


def id_targets(entities):
    """(entity, field) -> the entity the field keeps an id of, with no relation declared: customerId, customer_id, or with a role before it (fromAccountId). The name before Id is matched to a class or table name; one that
    fits two entities is no link, nor one that fits after a role only without its first word (productLineId is no OrderLine). An entity's own id is none; parentCategoryId of a Category is."""
    tabled = [t for t in entities if t.get('table')]
    known, whole = defaultdict(set), defaultdict(set)  # words -> entities; whole: only when they are all the field says
    for key in ('name', 'table'):
        names = [t[key] for t in tabled]
        last, both = short_names(names, (-1,)), short_names(names)
        for t in tabled:
            for ws in {name_words(t[key]), last[t[key]]}:
                known[ws].add(t['name'])
            whole[both[t[key]]].add(t['name'])
    out = {}
    for t in tabled:
        for field, f in t['fields'].items():
            m = re.match(r'(.+?)(?:Id|ID|_id|_ID)$', field)
            if not m or f['static'] or COLLECTION.match(f['type_raw']):
                continue
            ws = name_words(m.group(1))
            if ws[:1] in (('external',), ('ext',)):  # an id in some other system
                continue
            to = known.get(ws) or whole.get(ws) or next((known[ws[i:]] for i in range(1, len(ws)) if ws[i:] in known), ())  # the longest name that fits
            if len(to) == 1 and (t['name'] not in to or ws not in known and ws not in whole):
                out[(t['name'], field)] = next(iter(to))
    return out


def id_links(entities, rel=()):
    """(entity, entity it points to, its fields) for the links of `id_targets`, but for the pairs `rel` declares."""
    declared = {frozenset(x[:2]) for x in rel}
    out = defaultdict(list)
    for (a, field), b in id_targets(entities).items():
        if a != b and frozenset((a, b)) not in declared:
            out[(a, b)].append(field)
    return [(a, b, fs) for (a, b), fs in out.items()]


def plain(field):
    """A field name as it would sit inside an entity's name: categories -> category, prices -> price."""
    return re.sub(r's$', '', re.sub(r'ies$', 'y', field)).lower()


def neighbours(link):
    near = defaultdict(set)
    for a, b, *_ in link:
        near[a].add(b)
        near[b].add(a)
    return near


def parts(link, entities):
    """Entity -> the entity whose box lists it: a small table linked to nothing else, that the other one keeps a collection of
    or that bears its name (OrderLine of Order). A User whose only link is its Role is no part of the role."""
    near = neighbours(link)
    keeps = {(t['name'], w) for t in entities for f in t['fields'].values() if COLLECTION.match(f['type_raw'])
             for w in re.findall(r'[A-Z]\w*', f['type_raw'])}
    ws = short_names([t['name'] for t in entities if t.get('table')], (-1,))
    bears = lambda b, a: any(ws[b][i:i + len(ws[a])] == ws[a] for i in range(len(ws[b])))
    return {b: a for a, b, arrow, _ in link if arrow in ('-->', '-.->') and len(near[b]) == 1 and len(near[a]) > 1
            and ((a, b) in keeps or bears(b, a))}


def main_entities(link, area, owner, cap=12):
    """The entities the rest hang on, grown from the most linked one along the links so the picture hangs together. A link to
    another area counts double, and each entity already picked from an area makes its next one count less."""
    near = neighbours(link)
    score = {x: sum(1 + (area[x] != area[y]) for y in ys) for x, ys in near.items() if x not in owner}
    picked, per_area = [], Counter()
    while len(picked) < min(cap, len(score)):
        left = [x for x in score if x not in picked]
        x = min([x for x in left if near[x] & set(picked)] or left, key=lambda x: (-score[x] / (1 + per_area[area[x]]), x))
        picked.append(x)
        per_area[area[x]] += 1
    return set(picked)


def self_links(entities):
    """Entity -> its fields that point to another row of the same table, such as the parent of a category."""
    by_id = id_targets(entities)
    own = {t['name']: [n for n, f in t['fields'].items() if not f['static'] and t['name'] in (f['type_raw'], by_id.get((t['name'], n)))] for t in entities}
    return {k: v for k, v in own.items() if v}


def entity_picture(names, link, owner, own, outside=None, keep=()):
    """Tables as boxes, the tables that belong to them listed inside, and the links between the boxes; a table with neither is
    left to the page's list, unless it is in `keep`. `outside`: entity name -> its area, for the boxes of another area (dashed), drawn only for their
    links to `names`."""
    outside = outside or {}
    held = defaultdict(list)
    for x, o in owner.items():
        if o in names and o not in outside:
            held[o].append(x)
    boxes = {x for x in names if x not in owner}
    drawn = [x for x in link if x[0] in boxes and x[1] in boxes and not (x[0] in outside and x[1] in outside)]
    shown = sorted(set(held) | set(keep) | {x for a, b, *_ in drawn for x in (a, b)})
    out = ['flowchart LR']
    for x in shown:
        lines = [f'<b>{x}</b>'] + ([f'({outside[x]})'] if x in outside else [f'+\u00a0{p}' for p in sorted(held[x])]
                                   + [f'\u21ba\u00a0{f}' for f in own.get(x, [])])
        out.append(f'  {nid(x)}["{esc("<br/>".join(lines))}"]')
    out += [f'  {nid(a)} {arrow}{f"|{esc(label)}|" if label else ""} {nid(b)}' for a, b, arrow, label in drawn]
    dashed = [nid(x) for x in shown if x in outside]
    if dashed:
        out += ['  classDef outside stroke-dasharray: 4 4', f'  class {",".join(dashed)} outside']
    return fence(out) if shown else []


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
