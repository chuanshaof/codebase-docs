#!/usr/bin/env python3
"""Check the names an LLM answer cites (in backticks) against graph.json. Local, no LLM.

Usage: python cite.py out/graph.json out/answer.md      # prints a report; docs.py calls check() itself

A cited name is one of: Class, Class.method, Outer.Inner, pkg.Class, method, /http/path, config.key, a file path,
a table. Each is VERIFIED (exists in the code), UNKNOWN (looks like code but nothing matches: likely invented or
misspelt) or skipped (prose, framework names such as @Transactional, values). Unknown names are what to check by hand.
"""
import argparse
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # works under python -I too
from report import Graph  # noqa: E402

TICK = re.compile(r'`([^`\n]{2,120})`')
IDENT = re.compile(r'^[A-Za-z_][\w$]*(\.[A-Za-z_][\w$]*)*(\(\))?$')
VERB = re.compile(r'^(GET|POST|PUT|DELETE|PATCH)\s+', re.I)


class Index:
    def __init__(self, g):
        G = Graph(g, include_tests=True)
        self.source_exts = G.rules.SOURCE_EXTS
        exts = '|'.join(re.escape(x) for x in self.source_exts)
        self.file_ext = re.compile(rf'\.({exts}|ya?ml|properties|xml|sql|md)$')
        self.types = defaultdict(set)  # simple name -> fqns
        for t in G.types.values():
            self.types[t['name']].add(t['id'])
        self.members = defaultdict(set)  # fqn -> method and field names, own and inherited
        for m in G.methods.values():
            if m.get('type'):
                self.members[m['type']].add(m['name'])
        for t in G.types.values():
            self.members[t['id']] |= set(t['fields']) | set(t.get('constants', []))
        sup = defaultdict(set)
        for e in g['edges']:
            if e['kind'] in ('extends', 'implements'):
                sup[e['src']].add(e['dst'])
                sup[e['dst']].add(e['src'])  # an interface method is "on" its implementations and back
        self.related = sup
        self.method_names = {m['name'] for m in G.methods.values()}
        self.paths = {m['entry']['path'] for m in G.methods.values() if m.get('entry', {}).get('kind') == 'http'}
        self.keys = {k for ks in g['config_keys'].values() for k in ks}
        self.files = {t['file'] for t in G.types.values()} | set(g['config_keys']) | {m['file'] for m in g['build']['modules']}
        self.tables = {tb for t in G.types.values() if t.get('table') for tb in [t['table']]} | \
                      {tb for m in G.methods.values() for q in m.get('sql', []) for tb in q['tables']}
        self.packages = {t['package'] for t in G.types.values()}
        self.dirs = {d for f in self.files for d in (f.rsplit('/', i)[0] for i in range(1, f.count('/') + 1))}
        # names the code uses but does not define (standard and framework libraries): citing them is fine, not checkable
        words = ' '.join([t.get('supers_raw') and ' '.join(t['supers_raw']) or '' for t in G.types.values()]
                         + [f['type_raw'] for t in G.types.values() for f in t['fields'].values()]
                         + [' '.join([m.get('returns') or ''] + [p[1] for p in m.get('params', [])]) for m in G.methods.values()]
                         + [m['type'] for m in G.methods.values() if m['kind'] == 'external']
                         + [k for k, _ in g['meta'].get('unresolved_top', [])]
                         + [a['name'] for n in g['nodes'] for a in n.get('annotations', [])])
        self.library = (set(re.findall(r'[A-Z][\w$]*', words)) | set(g['meta'].get('imported_names', []))) - set(self.types)
        # names the code mentions only as text (graph meta.mentions) and the attributes of items it writes
        mentions = set(g['meta'].get('mentions', [])) | {a for sh in g.get('item_shapes', {}).values()
                                                         for a in list(sh['attributes']) + sh['keys']}
        self.mentions = mentions | {m.split('.')[-1] for m in mentions if re.fullmatch(r'[A-Z]\w*\.[A-Z][A-Z0-9_]+', m)}
        self.paths |= {m for m in mentions if m.startswith('/')}  # routes declared in deploy code
        self.fields = {f for t in G.types.values() for f in t['fields']} | {c for t in G.types.values() for c in t.get('constants', [])}

    @staticmethod
    def norm_path(p):
        return re.sub(r'\{[^}]*\}', '{}', p.split('?')[0].rstrip('/') or '/')

    def has_member(self, fqns, name, seen=None):
        seen = seen or set()
        for f in fqns - seen:
            seen.add(f)
            if name in self.members[f] or self.has_member(self.related[f], name, seen):
                return True
        return False

    def check(self, token):
        """-> (kind, ok) or None when the token is not a code name we can check."""
        t = token.strip()
        if t.startswith('@') or ' ' in VERB.sub('', t):
            return None  # annotations are framework names; prose with spaces is not a name
        if re.fullmatch(r'(GET|POST|PUT|DELETE|PATCH|HEAD|OPTIONS)', t, re.I):
            return None  # a bare HTTP verb is not a name
        t = VERB.sub('', t)
        is_file = self.file_ext.search(t) is not None
        if not is_file and t.startswith(('/', '.../')) or (VERB.match(token.strip()) and '/' in t):
            # endpoint: path params compared by position only; "..." and route globs (/api/**) stand for any prefix or rest
            pieces = [self.norm_path(x) for x in re.split(r'\.\.\.|\*+', t) if x.strip('/')]
            paths = [self.norm_path(x) for x in self.paths]
            if t == '/':
                return 'path', '/' in paths  # the root route
            return 'path', any(all(pc in x for pc in pieces) for x in paths) if pieces else None
        if '/' in t or is_file and not t.endswith(('.sql', '.md')):
            pieces = [x.strip('/') for x in t.replace('*', '...').split('...') if x.strip('/')]
            has_ext = re.search(r'\.\w+$', t) is not None
            hit = any(m.endswith(t) for m in self.mentions if '/' in m) or any(all(pc in f for pc in pieces) for f in self.files | self.dirs) or \
                  (not has_ext and any(f.endswith(tuple(f'/{t}.{x}' for x in self.source_exts)) for f in self.files))
            return ('file', hit) if hit or has_ext else None  # extensionless misses are often views or templates
        if t in self.tables:
            return 'table', True
        if t in self.mentions:
            return 'mention', True
        if re.match(r'^[a-z][\w]*(\.[\w\[\]]+)*\.[\w\[\]]*-[\w\-\[\].]*$', t):  # hyphenated dotted key: config
            return 'config', t in self.keys or any(k.startswith(t + '.') for k in self.keys)
        if not IDENT.match(t):
            return None
        t = t[:-2] if t.endswith('()') else t
        if re.fullmatch(r'[A-Z][A-Z0-9]*(_[A-Z0-9]+)+', t):
            return 'constant', t in self.fields  # PAYMENT_MODULES: a static field somewhere in the project
        parts = t.split('.')
        if parts[0][:1].islower():
            if t in self.keys or any(k.startswith(t + '.') for k in self.keys):
                return 'config', True
            if t in self.packages or any(p.endswith('.' + t) or p.startswith(t + '.') for p in self.packages):
                return 'package', True
            if len(parts) == 1:
                return ('method', True) if t in self.method_names else None  # lowercase single words are often prose
            if parts[-1] in self.method_names and all(x[:1].islower() for x in parts):
                return 'call', True  # variable.method(): the method exists in the project
            if all(x[:1].islower() for x in parts) and '-' not in t:
                return None  # variable.libraryMethod or prose: not checkable
            # pkg.Class or qualified.Class.method with a lowercase head: check from the first capitalised part
            caps = [i for i, x in enumerate(parts) if x[:1].isupper()]
            if not caps:
                return 'config', False if '-' in t or len(parts) > 2 else None
            parts = parts[caps[0]:]
        # Class, Outer.Inner, Class.method, Class.field, Outer.Inner.method
        fqns = self.types.get(parts[0])
        if not fqns:
            if parts[0] in self.library or re.search(r'(Exception|Error)$', parts[0]):
                return None  # a library or JDK class: exists, but not in this graph
            if len(parts) == 1 and any(t in p.split('.') for p in self.packages):
                return 'package', True  # a package folder with a capitalised name
            return 'class', False
        for i, x in enumerate(parts[1:], 1):
            inner = {f'{f}.{x}' for f in fqns} & {fq for s in self.types.values() for fq in s}
            if inner:
                fqns = inner
                continue
            ok = self.has_member(fqns, x) and i == len(parts) - 1
            return 'member', ok
        return 'class', True


def check(text, index):
    """-> list of (token, kind, ok) for every checkable backticked name, in order, deduplicated."""
    out, seen = [], set()
    for tok in TICK.findall(text):
        if tok in seen:
            continue
        seen.add(tok)
        r = index.check(tok)
        if r:
            out.append((tok, r[0], r[1]))
    return out


def mark_unknown(text, unknown):
    """Flag unknown names inline so readers see them where they are used."""
    for tok in unknown:
        text = text.replace(f'`{tok}`', f'`{tok}` (not found in code)')
    return text


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument('graph')
    ap.add_argument('answer')
    a = ap.parse_args()
    idx = Index(json.loads(Path(a.graph).read_text('utf-8')))
    res = check(Path(a.answer).read_text('utf-8'), idx)
    bad = [r for r in res if not r[2]]
    print(f'[cite] {len(res)} cited names checked: {len(res) - len(bad)} verified, {len(bad)} not found in code')
    for tok, kind, _ in bad:
        print(f'  NOT FOUND ({kind}): {tok}')


if __name__ == '__main__':
    main()
