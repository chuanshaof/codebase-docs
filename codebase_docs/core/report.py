#!/usr/bin/env python3
"""Stage 2: turn graph.json into flows and a compact digest (digest.md). Local only, no LLM.

Usage: python report.py out/graph.json [-o out/digest.md] [--budget 30000] [--depth 8] [--include-tests]

The digest is written for two readers: you, and later one single LLM call. Sections are ordered by
value; when the token budget runs out, the type catalog is cut first (lowest-ranked types first).
"""
import argparse
import importlib.util
import json
import re
import sys
from collections import Counter, defaultdict
from functools import lru_cache
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # python -I leaves this folder out
import diagrams  # noqa: E402

TRIVIAL_STEPS = 4  # statements plus calls: 'if (x == null) x = new X(); return x;' is still a plain getter
TRIVIAL_LINES = 6  # the same limit for a graph without 'steps'

STACKS = Path(__file__).resolve().parents[1]  # codebase_docs/: one folder per stack, each with its rules.py


def est_tokens(s):
    return len(s) // 4  # shortcut: chars/4 estimate, swap in a real tokenizer if the budget gets tight


@lru_cache(maxsize=None)
def stack_rules(stack):
    """codebase_docs/<stack>/rules.py: the names, conventions and wording of one stack (Spring: annotations, JPA...)."""
    path = STACKS / str(stack) / 'rules.py'
    if not re.fullmatch(r'\w+', str(stack)) or not path.is_file():
        sys.exit(f"ERROR: graph.json names stack {stack!r}, which has no {STACKS.name}/<stack>/rules.py. "
                 "Rebuild the graph with the stack's extract.py.")
    spec = importlib.util.spec_from_file_location(f'{stack}_rules', path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def load_rules(g):
    return stack_rules(g['meta'].get('stack'))


class Graph:
    def __init__(self, g, include_tests):
        self.g = g
        self.rules = load_rules(g)
        self.nodes = {n['id']: n for n in g['nodes']}
        self.types = {k: n for k, n in self.nodes.items() if n['kind'] == 'type' and (include_tests or not n['test'])}
        self.methods = {k: n for k, n in self.nodes.items() if n['kind'] != 'type'
                        and (n['kind'] != 'method' or n['type'] in self.types)}
        self.out = defaultdict(list)
        self.inc = defaultdict(list)
        self.impls = defaultdict(list)
        for e in g['edges']:
            self.out[e['src']].append(e)
            self.inc[e['dst']].append(e)
            if e['kind'] == 'overrides' and e['src'] in self.methods:  # a fake in the tests is no implementation
                self.impls[e['dst']].append(e['src'])
        self._works = None
        names = defaultdict(set)
        for t in self.types.values():
            names[t['name']].add(t['id'])
        self.ambiguous = {n for n, ids in names.items() if len(ids) > 1}
        self.ent_table = {t['name']: t['table'] for t in self.types.values() if t.get('table')}  # JPQL entity name -> table

    def tname(self, fqn):
        t = self.nodes.get(fqn)
        if t is None:
            return fqn.rsplit('.', 1)[-1]
        if t['outer']:
            return self.tname(t['outer']) + '.' + t['name']
        return f"{t['package'].rsplit('.', 1)[-1]}.{t['name']}" if t['name'] in self.ambiguous else t['name']

    def works(self, m):
        """Does a method do more than hand over a field? Judged by its body, not its name: data access, an entry point,
        more than a few steps, or a call to a method that works. An interface method does what its implementations do;
        with none in the code (a query interface, a remote client) it works unless it reads like a property."""
        if self._works is None:  # from the methods that work by themselves back to their callers and interfaces: calls can loop
            todo = [k for k, x in self.methods.items() if self.works_alone(x)]
            self._works = set(todo)
            while todo:
                x = todo.pop()
                for y in [e['src'] for e in self.inc[x] if e['kind'] == 'calls'] + [e['dst'] for e in self.out[x] if e['kind'] == 'overrides']:
                    if y in self.methods and y not in self._works:
                        self._works.add(y)
                        todo.append(y)
        return m['id'] in self._works

    def works_alone(self, m):
        size = m['steps'] > TRIVIAL_STEPS if 'steps' in m else m.get('end_line', 0) - m.get('line', 0) >= TRIVIAL_LINES
        return bool(m['kind'] != 'method' or m.get('sql') or m.get('entry') or not m.get('abstract') and size
                    or m.get('abstract') and not self.impls[m['id']] and (not self.is_property(m) or self.nodes[m['type']].get('repo_entity')))

    def named_accessor(self, m):
        return bool(m.get('synthetic') or self.rules.ACCESSOR.match(m['name']) or self.rules.SETTER.match(m['name']))

    def is_property(self, m):
        """The shape of a bean property, whatever it does: frameworks call these by reflection."""
        return bool(self.named_accessor(m) and (not m.get('params') or self.rules.SETTER.match(m['name'])))

    def trivial(self, m):
        """A plain getter or setter: left out of flows and source excerpts."""
        return m['kind'] == 'method' and self.named_accessor(m) and not self.works(m)

    def is_accessor(self, m):
        return not m.get('params') and not self.rules.SETTER.match(m['name']) and self.trivial(m)

    def is_setter(self, m):
        return self.rules.SETTER.match(m['name']) is not None and self.trivial(m)

    def calls(self, mid):
        return sorted((e for e in self.out[mid] if e['kind'] == 'calls' and e['dst'] in self.methods), key=lambda e: e.get('line', 0))


def label(G, m, detail=''):
    """One flow line: Type.method plus the facts that matter for understanding (state change, SQL, I/O)."""
    if m['kind'] == 'external':
        return f"EXT {m['type'].rsplit('.', 1)[-1]}.{m['name']}({detail[1:-1][:70]})"
    ent = G.nodes.get(G.nodes.get(m['type'], {}).get('repo_entity'), {})
    db = f" [DB {ent['table']}]" if ent.get('table') else ''
    if m['kind'] == 'inherited':
        return f"{G.tname(m['type'])}.{m['name']}{db}"
    s = f"{G.tname(m['type'])}.{m['name']}{db}"
    if G.is_setter(m):
        s += detail
    tags = [a['name'] for a in m.get('annotations', []) if a['name'] in G.rules.FLOW_TAGS]
    tags += [f"SQL {q['op']} {','.join(q['tables'])}" for q in m.get('sql', [])]
    return s + (f"  @{' @'.join(tags)}" if tags and not tags[0].startswith('SQL') else (f"  [{'; '.join(tags)}]" if tags else ''))


def noise(G, e):
    t = G.methods[e['dst']]
    return G.is_accessor(t) or (G.is_setter(t) and not G.rules.CONST_ARGS.match(e.get('detail', '')))


def flow(G, root, max_depth, expanded):
    """expanded is shared by all flows: each method's subtree is printed once in the whole digest."""
    lines = []

    def steps(mid):
        """The calls worth a line, one per method: the line does not say through which receiver a shared one is called."""
        first = {}
        for e in G.calls(mid):
            if not noise(G, e):
                first.setdefault(e['dst'], e)
        return first.values()

    def walk(mid, depth, detail):
        m = G.methods[mid]
        pad = '  ' * depth
        impls = G.impls.get(mid, [])
        if m['kind'] == 'method' and m.get('abstract') and len(impls) == 1:
            iface = G.tname(m['type'])
            mid, m = impls[0], G.methods[impls[0]]  # interface with one implementation: show the implementation
            lines.append(f"{pad}- {label(G, m, detail)}  (via {iface})")
        elif m['kind'] == 'method' and m.get('abstract') and len(impls) > 3:
            # generic base interface (BaseService.getById...): the real one depends on the receiver, list names only
            names = sorted(G.tname(G.methods[i]['type']) for i in impls)
            lines.append(f"{pad}- {label(G, m, detail)}  (interface, {len(impls)} implementations: {', '.join(names[:6])}{', ...' if len(names) > 6 else ''})")
            return
        elif m['kind'] == 'method' and m.get('abstract') and impls:
            lines.append(f"{pad}- {label(G, m, detail)}  (interface, {len(impls)} implementations)")
            if depth < max_depth:
                for i in impls:
                    walk(i, depth + 1, detail)
            return
        else:
            lines.append(f"{pad}- {label(G, m, detail)}")
        if mid in expanded and G.calls(mid):
            lines[-1] += '  (see above)'
            return
        expanded.add(mid)
        if depth >= max_depth:
            if G.calls(mid):
                lines[-1] += '  (depth limit)'
            return
        for e in steps(mid):
            walk(e['dst'], depth + 1, e.get('detail', ''))

    expanded.add(root)
    for e in steps(root):
        walk(e['dst'], 0, e.get('detail', ''))
    return lines


def dead_code(G):
    """Types and methods with no static references (candidates only: reflection, DI and config are not visible)."""
    g = G.g
    used = {e['dst'] for e in g['edges'] if e['src'] != e['dst']}
    used_types = used | {G.nodes[x]['type'] for x in used if x in G.nodes and G.nodes[x]['kind'] != 'type'}
    for m in G.methods.values():  # a type named in another type's signatures or fields is in use
        if m['kind'] == 'method':
            words = set(re.findall(r'[A-Z]\w*', ' '.join([m.get('returns') or ''] + [p[1] for p in m['params']])))
            used_types |= {t['id'] for t in G.types.values() if t['name'] in words and t['id'] != m['type']}
    for t in G.types.values():
        words = set(re.findall(r'[A-Z]\w*', ' '.join(f['type_raw'] for f in t['fields'].values())))
        used_types |= {u['id'] for u in G.types.values() if u['name'] in words and u['id'] != t['id']}
    dead_t = [t for t in G.types.values() if t['id'] not in used_types and t['role'] in ('other', 'component', 'service')
              and not any(m.get('entry') or m.get('annotations') for m in G.methods.values() if m.get('type') == t['id'])
              and not any(e['kind'] == 'has_field' for e in G.inc[t['id']])]
    dead_ids = {t['id'] for t in dead_t}
    dead_m = [m for m in G.methods.values() if m['kind'] == 'method' and m['type'] not in dead_ids
              and m['id'] not in used and not m.get('entry') and not m.get('overrides') and not m.get('annotations')
              and m['name'] != '<init>' and not G.is_property(m)]
    return dead_t, dead_m, used


def kinds(G):
    """-> (' (Java)', ' (JPA)'): the languages and entity kinds this code uses, from the stack's maps; '' when none."""
    langs = {G.rules.LANGUAGES.get(t['file'].rsplit('.', 1)[-1]) for t in G.types.values()}
    ents = {G.rules.ENTITY_KINDS.get(a['name']) for t in G.types.values() if t['role'] == 'entity' for a in t['annotations']}
    return tuple(f" ({' and '.join(sorted(s - {None}))})" if s - {None} else '' for s in (langs, ents))


def source_line(g):
    """Which commit and platform versions the analysis describes, so readers can tell when it is stale."""
    repos, names = g.get('repos') or [], load_rules(g).VERSIONS
    if len(repos) > 1:
        return '\n- '.join(f"{r['name']}: " + _source_line(r['source'], [m for m in g['build']['modules'] if m['file'].startswith(r['prefix'])], names)
                        for r in repos)
    return _source_line(g.get('source', {}), g['build']['modules'], names)


def databases_line(g):
    """'H2 (tests, docker profile); MySQL (local profile)': the databases config files connect to, or '' if none."""
    by = {}
    for d in g.get('databases') or []:
        by.setdefault(d['name'], []).append(d['where'])
    return '; '.join(f"{n} ({', '.join(w)})" for n, w in sorted(by.items()))


def switch_facts(G, sw):
    """One deployment switch as named facts: [(label, {value: [names]} or [names])], empty entries left out."""
    meth = lambda mid: G.tname(mid.split('#')[0]) + '.' + mid.split('#')[1].split('(')[0]
    base = lambda f: f.rsplit('/', 1)[-1]
    facts = [('Deployed only here', sw.get('only', {})),
             ('Classes active only here (profile)', {v: [G.tname(t) for t in ts] for v, ts in sw.get('classes', {}).items()}),
             ('Settings file', {v: [base(f) for f in fs] for v, fs in sw.get('settings', {}).items()}),
             ('Network (VPC, subnets) chosen per deployment by the mapping', sw.get('network', [])),
             ('Passed to the code as', sw.get('env', [])),
             ('Settings set per deployment', sw.get('setting_keys', [])),
             ('Classes those settings switch', [G.tname(t) for t in sw.get('set_by_settings', [])]),
             ('Code that reads the switch', [G.tname(t) for t in sw.get('readers', [])]),
             ('Called from', [meth(m) for m in sw.get('used_by', [])])]
    return [(k, v) for k, v in facts if (any(v.values()) if isinstance(v, dict) else v)]


# words every codebase uses: never jargon, so left out of the word list the model picks key terms from
COMMON_WORDS = set("""impl service services controller api apis repository repo config configuration util utils helper helpers manager
factory builder base abstract default exception exceptions handler handlers listener event events dto request response model
models entity entities type types list map set get put create update delete find save add remove test tests main app
application common core web rest client server data info id key value values name names item items status code error
errors constants constant enum interface class object string impl2 v1 v2 com org net io src resources new old the of to by
for and in on with is from all by util""".split())


def name_words(G, g, top=60, least=3):
    """Words that recur across class, package, module and table names, most frequent first, common programming words
    left out: [(word, how many names hold it)]. The candidates for key terms; the model decides which are jargon."""
    split = lambda n: {w.lower() for w in re.findall(r'[A-Z]+(?=[A-Z][a-z])|[A-Z]?[a-z]+|[A-Z]+', n)}
    count = Counter()  # per class: its name, package and table; per module: its name
    for t in G.types.values():
        count.update(set().union(*(split(x) for x in [t['id'], t.get('table') or ''])) - COMMON_WORDS)
    for m in g['build']['modules']:
        count.update(split(m['artifact']) - COMMON_WORDS)
    return [(w, c) for w, c in count.most_common() if c >= least and len(w) > 1][:top]


def hotspots(g):
    src = [r['source'] for r in g.get('repos') or []] or [g.get('source', {})]
    return sorted((h for s in src for h in s.get('hotspots', [])), key=lambda h: (-h['commits'], -h['fixes'], h['file']))


def _source_line(src, mods, names):
    vers = sorted({f"{v} {m[k]}" for m in mods for k, v in names.items() if m.get(k)})
    pin = (f"commit {src['commit'][:12]} on {src['branch']} ({src['date']}){', uncommitted changes' if src.get('dirty') else ''}"
           if src.get('commit') else 'no git commit')
    return f"Analysed: {pin}. Versions: {', '.join(vers) or 'not declared in build files'}." + (f" Note: {src['warning']}." if src.get('warning') else '')


def stored(entities, rules):
    """The entities with only the fields their tables hold: one filled in memory is neither a column nor a link."""
    keep = lambda f: not any(a['name'] in rules.NOT_STORED for a in f.get('annotations', []))
    return [t | {'fields': {n: f for n, f in t['fields'].items() if keep(f)}} for t in entities]


def table_fields(entities, budget):
    """Entity id -> its field names, a link with the entity it points to: what a table stores itself and what it only refers
    to. Most linked entities first, until the token budget is spent: the type catalog shows few entities of a big repo."""
    names = {t['name'] for t in entities}
    rel = diagrams.relations(entities)
    by_id = diagrams.id_targets(entities)
    links = Counter(x for r in rel + diagrams.id_links(entities, rel) for x in r[:2])
    out = {}
    for t in sorted((t for t in entities if t.get('table')), key=lambda t: (-links[t['name']], t['id'])):
        to = lambda f: next((w for w in re.findall(r'[A-Z]\w*', f['type_raw']) if w in names), None)
        line = ', '.join(n + (f' -> {to(f)}' if to(f) else f' -> {by_id[(t["name"], n)]}?' if (t['name'], n) in by_id else '') for n, f in t['fields'].items() if not f['static'])
        budget -= est_tokens(line) + 8  # and the entity's name
        if budget < 0:
            break
        out[t['id']] = line
    return out


def entry_title(G, m):
    e = m['entry']
    where = f"{G.tname(m['type'])}.{m['name']}"
    if e['kind'] == 'http':
        return f"{e['verb']} {e['path']}", where
    return f"{e['kind']}{' ' + e['detail'] if e.get('detail') else ''}", where


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument('graph')
    ap.add_argument('-o', '--out', default=None)
    ap.add_argument('--budget', type=int, default=30000, help='approx token budget for the digest')
    ap.add_argument('--depth', type=int, default=8)
    ap.add_argument('--include-tests', action='store_true')
    a = ap.parse_args()
    g = json.loads(Path(a.graph).read_text('utf-8'))
    G = Graph(g, a.include_tests)
    meta = g['meta']
    out = Path(a.out or Path(a.graph).with_name('digest.md'))

    entries = sorted((m for m in G.methods.values() if m.get('entry')),
                     key=lambda m: (m['entry']['kind'] != 'http', m['entry'].get('path', ''), m['id']))
    print(f'[report] {len(G.types)} types, {len(entries)} entry points')

    sec = {}
    b = g['build']
    sec['overview'] = '\n'.join([
        f"# Code digest: {meta['root']}",
        f"{meta['files']} source files{kinds(G)[0]}, {meta['loc']} lines, {len(G.types)} types. "
        f"Call resolution {meta['call_resolution_rate']:.0%} (static analysis; reflection/DI wiring not visible).",
        'Modules: ' + '; '.join(f"{m['artifact']}{' ' + m['version'] if m.get('version') else ''} (parent {m.get('parent') or '-'})" for m in b['modules']),
        'Dependencies: ' + ', '.join(d.split(':')[1] if ':' in d else d for d in b['dependencies']),
        source_line(g),
        *[f"Deployment switch `{sw['name']}` ({sw['file']}): one codebase deployed once per value ({', '.join(sw['values'])}). "
          + '; '.join(f"{k}: " + (', '.join(f"{v}: {', '.join(x) or '-'}" for v, x in val.items()) if isinstance(val, dict) else ', '.join(val))
                      for k, val in switch_facts(G, sw)) for sw in g.get('switches') or []],
        'Databases in config (type only, from connection strings): ' + (databases_line(g) or 'none found'),
        'Words used across names (candidates for key terms; number of names holding each): '
        + ', '.join(f'{w} {c}' for w, c in name_words(G, g)),
        'Config keys (values omitted): ' + '; '.join(f"{f}: {', '.join(ks)}" for f, ks in g['config_keys'].items()),
    ])

    rows = ['## Entry points', '| trigger | handler |', '|---|---|']
    rows += [f'| {t} | {w} |' for t, w in (entry_title(G, m) for m in entries)]
    sec['entries'] = '\n'.join(rows)

    def flows_at(depth):
        expanded, parts = set(), []
        for m in entries:
            t, w = entry_title(G, m)
            body = flow(G, m['id'], depth, expanded)
            parts.append(f"### {t} -> {w}\n" + ('\n'.join(body) if body else '- (no project calls)'))
        return parts

    # data and integrations
    d = ['## Data and integrations']
    for t in sorted(G.types.values(), key=lambda t: t['id']):
        if t.get('table'):
            repos = [G.tname(r['id']) for r in G.types.values() if r.get('repo_entity') == t['id']]
            d.append(f"- entity {G.tname(t['id'])} -> table `{t['table']}`" + (f" (repository: {', '.join(repos)})" if repos else ''))
    sqlt = defaultdict(set)
    for m in G.methods.values():
        for q in m.get('sql', []):
            for tb in q['tables']:
                sqlt[tb].add(f"{q['op']} by {G.tname(m['type'])}.{m['name']}")
    def store(ops):  # every op on the table from one store (DYNAMODB WRITE...) names it, else it is SQL
        return next((name for pre, name in G.rules.STORE_OPS.items() if all(x.startswith(pre) for x in ops)), 'raw SQL')
    d += [f"- {store(v)} table `{tb}`: {'; '.join(sorted(v))}" for tb, v in sorted(sqlt.items())]
    for t in sorted(G.types.values(), key=lambda t: t['id']):
        if t.get('keys'):
            d.append(f"- {G.tname(t['id'])} {G.rules.KEYS_LABEL}: " + ', '.join(f'{k} `{v}`' for k, v in t['keys'].items()))
    for tb, sh in g.get('item_shapes', {}).items():  # tables with no entity class: what the code writes
        d.append(f"- table `{tb}` items (inferred from writes): key {', '.join(sh['keys']) or '?'}; "
                 + ', '.join(f'{a} {ty}' for a, ty in sh['attributes'].items()))
    ext = defaultdict(lambda: defaultdict(set))
    for m in G.methods.values():
        if m['kind'] == 'external':
            for e in G.inc[m['id']]:
                if e['src'] in G.methods:
                    lit = re.findall(r'"([^"]*)"', e.get('detail', ''))
                    ext[m['type']][m['name']].add(G.tname(G.methods[e['src']]['type']) + (f' "{lit[0][:50]}"' if lit else ''))
    for typ, ms in sorted(ext.items()):
        d.append(f"- uses {typ}: " + '; '.join(f"{n} from {', '.join(sorted(v))}" for n, v in ms.items()))
    for x in g.get('links', []):
        d.append(f"- link {x['kind']} `{x['via']}`: {G.tname(G.nodes[x['from']]['type'])}.{G.nodes[x['from']]['name']} -> "
                 f"{G.tname(G.nodes[x['to']]['type'])}.{G.nodes[x['to']]['name']}" + (' (between repos)' if x['cross_repo'] else ''))
    hs = hotspots(g)
    if hs:
        d += ['## Change hotspots (last 12 months; fixes = commits whose message says fix/bug/revert)']
        d += [f"- {h['file']}: {h['commits']} commits, {h['fixes']} fixes, last {h['last']}" for h in hs[:12]]
        recent = [r for s in ([x['source'] for x in g.get('repos') or []] or [g.get('source', {})]) for r in s.get('recent', [])]
        d += ['## Recent commits'] + [f"- {r['date']} {r['subject']}" for r in sorted(recent, key=lambda r: r['date'], reverse=True)[:10]]
    sec['data'] = '\n'.join(d)

    # dead code candidates and hotspots
    dead_t, dead_m, used = dead_code(G)
    fan_in = sorted(((len({e['src'] for e in G.inc[m['id']] if e['kind'] == 'calls'}), m) for m in G.methods.values()
                     if m['kind'] == 'method' and not G.is_accessor(m)), key=lambda x: -x[0])
    sec['health'] = '\n'.join(
        ['## Possibly unused (no static references; check reflection, DI, config before deleting)']
        + [f"- type {G.tname(t['id'])} ({t['file']})" for t in dead_t[:30]]
        + ([f'- ... {len(dead_t) - 30} more types (graph.json)'] if len(dead_t) > 30 else [])
        + [f"- method {G.tname(m['type'])}.{m['name']} ({G.types[m['type']]['file']}:{m['line']})" for m in dead_m[:30]]
        + ([f'- ... {len(dead_m) - 30} more methods (graph.json)'] if len(dead_m) > 30 else [])
        + ['## Most-called methods'] + [f"- {G.tname(m['type'])}.{m['name']}: {n} callers" for n, m in fan_in[:10] if n > 1]
        + ['## Analysis gaps', f"- unresolved call receivers (top): {', '.join(f'{k} x{v}' for k, v in meta['unresolved_top'][:10])}"]
        + ([f"- files with syntax errors: {', '.join(meta['parse_errors'][:20])}"] if meta['parse_errors'] else []))

    # type catalog, ranked by connectivity so budget cuts drop the least connected types
    def degree(t):
        mids = [m['id'] for m in G.methods.values() if m.get('type') == t['id']]
        return len(G.inc[t['id']]) + len(G.out[t['id']]) + sum(len(G.inc[x]) + len(G.out[x]) for x in mids)

    def card(t):
        ms = [m for m in G.methods.values() if m.get('type') == t['id'] and m['kind'] == 'method']
        sup = [G.tname(e['dst']) for e in G.out[t['id']] if e['kind'] in ('extends', 'implements')] + \
              [s for s in t['supers_raw'] if s.split('<')[0].rsplit('.', 1)[-1] not in {G.nodes.get(x, {}).get('name') for x in [e['dst'] for e in G.out[t['id']]]}]
        head = f"- **{G.tname(t['id'])}** ({t['role']} {t['type_kind']}, {t['file']})"
        head += f" : {', '.join(sup)}" if sup else ''
        cond = [f"@{x['name']}({', '.join(x['args'].values())})" for x in t['annotations'] if G.rules.BEAN_CHOICE.match(x['name'])]
        head += f" {' '.join(cond)}" if cond else ''  # which bean is live depends on these
        head += f" — {t['doc']}" if t.get('doc') else ''
        lines = [head]
        if t.get('constants'):
            lines.append('  values: ' + ', '.join(t['constants']))
        if t['role'] == 'entity' or t['type_kind'] == 'record':
            lines.append('  fields: ' + ', '.join(f"{n}:{f['type_raw']}" for n, f in t['fields'].items() if not f['static']))
        if t.get('config_keys'):
            lines.append('  config: ' + ', '.join(t['config_keys']))
        sig = [f"{m['name']}({', '.join(p[1] for p in m['params'])})" + (f": {m['returns']}" if m.get('returns') and m['returns'] != 'void' else '')
               + (f" — {m['doc']}" if m.get('doc') else '')
               for m in ms if m.get('public') and not m.get('synthetic') and not (t['role'] == 'entity' and (G.is_accessor(m) or G.is_setter(m)))
               and m['name'] != '<init>']
        if sig:
            lines.append('  methods: ' + '; '.join(sig))
        return '\n'.join(lines)

    # flows get what is left after the small sections, minus 20% kept for the type catalog;
    # too big -> lower the depth, then drop the last flows (they stay listed in the entry table)
    small = lambda: est_tokens('\n\n'.join(sec[k] for k in ('overview', 'entries', 'data', 'health')))
    held = table_fields(stored([t for t in G.types.values() if t['role'] == 'entity'], G.rules), min(a.budget // 10, (int(a.budget * 0.8) - small()) // 2))
    if held:
        sec['data'] += '\n'.join(['', '## Fields of the tables (most linked first; `->` points to another entity, `?` guessed from the name of an id field)']
                                 + [f'- {G.tname(k)}: {v}' for k, v in held.items()])
    fl_budget = int(a.budget * 0.8) - small()
    head = '## Flows (call trees from each entry point; getters and copy-setters hidden; each subtree shown once; EXT = external system, DB = repository)'
    full = est_tokens('\n'.join(flows_at(a.depth)))
    for depth in range(a.depth, 0, -1):
        parts = flows_at(depth)
        if est_tokens('\n'.join(parts)) <= fl_budget:
            break
    kept = []
    for p in parts:
        if est_tokens('\n'.join(kept + [p])) > fl_budget:
            break
        kept.append(p)
    if len(kept) < len(parts):
        kept.append(f'### ({len(parts) - len(kept)} more flows cut by budget; see the entry-point table)')
    print(f'[report] flows: depth {depth}, {len(kept) if len(kept) == len(parts) else len(kept) - 1}/{len(parts)} shown')
    if len(kept) < len(parts) or depth < a.depth:
        print(f'[report] WARNING: budget {a.budget} too small for full flows: depth {a.depth} needs --budget {int((full + int(a.budget * 0.8) - fl_budget) / 0.8)}.')
    sec['flows'] = head + '\n' + '\n'.join(kept)

    fixed = '\n\n'.join(sec[k] for k in ('overview', 'entries', 'flows', 'data', 'health'))
    remaining = a.budget - est_tokens(fixed) - 100  # 100: catalog heading + "types omitted" line
    ranked = sorted(G.types.values(), key=lambda t: -degree(t))
    cards, dropped = [], []
    for t in ranked:
        c = card(t)
        if est_tokens(c) <= remaining:
            cards.append((t['id'], c))
            remaining -= est_tokens(c)
        else:
            dropped.append(G.tname(t['id']))
    cat = ['## Type catalog (signatures only)'] + [c for _, c in sorted(cards)]
    if dropped:
        cat.append(f"- (budget) {len(dropped)} more types omitted: {', '.join(dropped)}"[:300])
    text = fixed.replace(sec['health'], '\n'.join(cat) + '\n\n' + sec['health'])
    out.write_text(text + '\n', 'utf-8')
    print(f'[report] catalog: {len(cards)}/{len(G.types)} types, dead-code candidates: '
          f'{len(dead_t)} types + {len(dead_m)} methods')
    print(f'[report] wrote {out} (~{est_tokens(text)} tokens, budget {a.budget})')
    if dropped:
        print(f'[report] NOTE: {len(dropped)} types cut by budget')


if __name__ == '__main__':
    main()
