"""Kotlin front end for extract.py: reads .kt files into the same graph shape as Java (types, members, calls).

extract.py calls init(itself) once, then parse_file() per .kt file and KBody(t, m).run(node) per method, so
Kotlin and Java classes resolve against each other. Same heuristics as the Java side, with Kotlin specifics:
primary-constructor val/var parameters are fields, object/companion members are static, top-level functions
live on a synthetic <File>Kt class, and unresolved bare calls are treated as Kotlin stdlib (listOf, require...).
"""
import re
from pathlib import Path

import tree_sitter_kotlin
from tree_sitter import Language, Parser

KPARSER = Parser(Language(tree_sitter_kotlin.language()))
X = None  # the extract module, set by init()
TYPE_NODES = ('user_type', 'nullable_type', 'function_type', 'parenthesized_type')
SCOPE_FUNS = {'let', 'apply', 'also', 'run', 'with', 'takeIf', 'takeUnless', 'copy', 'use', 'to', 'invoke',
              'component1', 'component2', 'component3', 'toString', 'equals', 'hashCode'}


def init(extract_module):
    global X
    X = extract_module


def txt(n):
    return n.text.decode('utf-8', 'replace') if n is not None else ''


def kid(n, *kinds):
    return next((c for c in n.named_children if c.type in kinds), None) if n is not None else None


def kids(n, *kinds):
    return [c for c in n.named_children if c.type in kinds] if n is not None else []


def tokens(n):
    """Keyword tokens and modifier words directly on a declaration (class, interface, val, enum, private...)."""
    out = {c.type for c in n.children if not c.is_named}
    for m in kids(n, 'modifiers'):
        out |= {txt(x) for x in m.named_children if x.type != 'annotation'}
    return out


def type_of(n):
    t = kid(n, *TYPE_NODES)
    return txt(t).rstrip('?').strip() if t is not None else None


def annotations(n):
    """Annotations in a node's modifiers (or parameter_modifiers), as {'name', 'args'} like the Java side."""
    out = []
    for mods in kids(n, 'modifiers', 'parameter_modifiers') if n.type not in ('modifiers', 'parameter_modifiers') else [n]:
        for a in kids(mods, 'annotation'):
            ci = kid(a, 'constructor_invocation')
            ut = kid(ci or a, 'user_type')
            args = {}
            for v in kids(kid(ci, 'value_arguments'), 'value_argument'):
                ch, raw = v.named_children, txt(v)
                if len(ch) >= 2 and ch[0].type == 'identifier' and re.match(rf'\s*{re.escape(txt(ch[0]))}\s*=', raw):
                    args[txt(ch[0])] = raw.split('=', 1)[1].strip()
                else:
                    args.setdefault('value', raw)
            out.append({'name': txt(ut).split('<')[0].split('.')[-1], 'args': args})
    return out


def kdoc(n):
    p = n.prev_named_sibling
    if p is not None and p.type in ('block_comment', 'multiline_comment') and txt(p).startswith('/**'):
        lines = [re.sub(r'^\s*/?\*+/?\s?', '', x).strip() for x in txt(p).splitlines()]
        return ' '.join(x for x in lines if x and not x.startswith('@'))[:300] or None
    return None


def method_of(f, t, static):
    params, pending = [], []
    for c in kid(f, 'function_value_parameters').named_children if kid(f, 'function_value_parameters') else []:
        if c.type == 'parameter_modifiers':
            pending = annotations(c)
        elif c.type == 'parameter':
            params.append((txt(kid(c, 'identifier')), type_of(c) or 'Any', pending))
            pending = []
    ret = next((txt(c).rstrip('?') for c in f.named_children if c.type in TYPE_NODES), None)
    tk = tokens(f)
    return {'name': txt(f.child_by_field_name('name') or kid(f, 'identifier')), 'params': params, 'returns': ret,
            'annotations': annotations(f), 'static': static, 'abstract': kid(f, 'function_body') is None,
            'public': not tk & {'private', 'protected', 'internal'}, 'line': f.start_point[0] + 1,
            'end_line': f.end_point[0] + 1, 'doc': kdoc(f)}


def field_of(p, static):
    v = kid(p, 'variable_declaration')
    init_ = next((c for c in p.named_children if c.type not in ('modifiers', 'variable_declaration') and c.type not in TYPE_NODES), None)
    raw = type_of(v) or type_of(p)
    if raw is None and init_ is not None:  # val x = Foo(...) / val s = "..."
        if init_.type == 'call_expression' and init_.named_children[0].type == 'identifier' and txt(init_.named_children[0])[:1].isupper():
            raw = txt(init_.named_children[0])
        elif init_.type == 'string_literal':
            raw = 'String'
    f = {'type_raw': raw or 'Any', 'static': static, 'annotations': annotations(p)}
    if init_ is not None and init_.type == 'string_literal' and not kid(init_, 'interpolation', 'string_template_expression'):
        f['value'] = txt(init_).strip('"')
    return txt(kid(v, 'identifier')), f, init_


def collect(container, ctx, outer, rel, is_test, stem):
    top = None
    for decl in container.named_children:
        if decl.type == 'property_declaration' and outer is None:
            name, _, init_ = field_of(decl, True)
            if init_ is not None:
                X.top_inits[f"{ctx['package']}.{name}".lstrip('.')] = (init_, ctx)
        if decl.type == 'function_declaration' and outer is None:  # top-level function -> <File>Kt
            if top is None:
                fqn = (ctx['package'] + '.' if ctx['package'] else '') + stem + 'Kt'
                top = X.types.setdefault(fqn, new_type(fqn, stem + 'Kt', 'class', ctx, None, rel, is_test, decl, []))
            top['_methods'].append((method_of(decl, top, True), decl))
            continue
        if decl.type not in ('class_declaration', 'object_declaration'):
            continue
        tk = tokens(decl)
        kind = 'interface' if 'interface' in tk else 'enum' if 'enum' in tk else 'class'
        name = txt(decl.child_by_field_name('name') or kid(decl, 'identifier'))
        fqn = (outer + '.' if outer else (ctx['package'] + '.' if ctx['package'] else '')) + name
        supers = []
        for d in kids(kid(decl, 'delegation_specifiers'), 'delegation_specifier'):
            ci = kid(d, 'constructor_invocation')
            ut = kid(ci or d, 'user_type')
            if ut is not None:
                supers.append(('extends' if ci is not None or kind == 'interface' else 'implements', txt(ut)))
        t = new_type(fqn, name, kind, ctx, outer, rel, is_test, decl, supers)
        t['abstract'] = 'abstract' in tk
        tp = kid(decl, 'type_parameters')
        if tp is not None:
            t['type_params'] = [txt(kid(x, 'identifier')) for x in kids(tp, 'type_parameter')]
        X.register_type(t)
        for cp in kids(kid(kid(decl, 'primary_constructor'), 'class_parameters'), 'class_parameter'):
            if {'val', 'var'} & {c.type for c in cp.children}:  # constructor-injected collaborators and data fields
                t['fields'][txt(kid(cp, 'identifier'))] = {'type_raw': type_of(cp) or 'Any', 'static': False, 'annotations': annotations(cp)}
        body = kid(decl, 'class_body', 'enum_class_body')
        if body is not None and body.type == 'enum_class_body':
            t['constants'] = [txt(kid(e, 'identifier')) for e in kids(body, 'enum_entry')]
            t['_inits'].update((txt(kid(e, 'identifier')), e) for e in kids(body, 'enum_entry'))
        members(body, t, ctx, fqn, rel, is_test, stem, static=decl.type == 'object_declaration')
    return top


def members(body, t, ctx, fqn, rel, is_test, stem, static):
    for m in body.named_children if body is not None else []:
        if m.type == 'property_declaration':
            n, f, init_ = field_of(m, static)
            t['fields'][n] = f
            if init_ is not None:
                t['_inits'][n] = init_
        elif m.type == 'function_declaration':
            t['_methods'].append((method_of(m, t, static), m))
        elif m.type == 'companion_object':  # companion members belong to the class, statically
            members(kid(m, 'class_body'), t, ctx, fqn, rel, is_test, stem, static=True)
    if body is not None:
        collect(body, ctx, fqn, rel, is_test, stem)


def new_type(fqn, name, kind, ctx, outer, rel, is_test, decl, supers):
    return {'id': fqn, 'kind': 'type', 'type_kind': kind, 'name': name, 'package': ctx['package'], 'outer': outer,
            'file': rel, 'line': decl.start_point[0] + 1, 'end_line': decl.end_point[0] + 1, 'test': is_test,
            'abstract': False, 'annotations': annotations(decl), 'doc': kdoc(decl), 'supers_raw': supers,
            'fields': {}, '_ctx': ctx, '_methods': [], '_inits': {}, 'lang': 'kotlin'}


def parse_file(path, root, prefix=''):
    src = path.read_bytes()
    tree = KPARSER.parse(src)
    rel = prefix + path.relative_to(root).as_posix()
    ctx = {'package': '', 'imports': {}, 'wildcards': [], 'static_imports': {}, 'static_wildcards': [], 'file': rel}
    for n in tree.root_node.named_children:
        if n.type == 'package_header':
            ctx['package'] = txt(kid(n, 'qualified_identifier', 'identifier'))
        elif n.type == 'import':
            s = re.sub(r'^import\s+', '', txt(n)).strip()
            name, _, alias = s.partition(' as ')
            name = name.strip()
            if name.endswith('.*'):
                ctx['wildcards'].append(name[:-2])
                ctx['static_wildcards'].append(name[:-2])  # Kotlin imports functions the same way
            else:
                ctx['imports'][(alias.strip() or name.rsplit('.', 1)[-1])] = name
                ctx['static_imports'][name.rsplit('.', 1)[-1]] = name.rsplit('.', 1)[0]
    collect(tree.root_node, ctx, None, rel, '/src/test/' in '/' + rel or '/test/' in '/' + rel, path.stem)
    return rel, tree.root_node.has_error, len(src.splitlines())


class KBody:
    """Calls, instantiations and SQL strings in one Kotlin function body."""

    def __init__(self, t, m):
        self.t, self.m, self.scope, self.ctx = t, m, t['id'], t['_ctx']
        self.locals = {p[0]: X.var_type(p[1], self.ctx, self.scope) for p in m['params']}

    def expr_type(self, n):
        k = n.type
        if k == 'identifier':
            name = txt(n)
            if name in self.locals:
                return self.locals[name]
            f = X.find_field(self.scope, name)
            if f:
                return f
            return X.resolve(name, self.ctx, self.scope) if name[:1].isupper() else None
        if k == 'this_expression':
            return self.scope
        if k == 'navigation_expression':
            obj, last = n.named_children[0], n.named_children[-1]
            o = self.expr_type(obj)
            name = txt(last)
            if X.is_project(o):
                if name in X.types[o].get('constants', []):
                    return o
                return X.find_field(o, name) or (X.resolve(name, X.types[o]['_ctx'], o) if name[:1].isupper() else None)
            full = X.resolve(txt(n), self.ctx, self.scope)
            return full if X.is_project(full) else None
        if k == 'call_expression':
            r = self.resolve_call(n)
            if r['kind'] == 'project':
                tm = X.methods[r['target']]
                return X.resolve(tm['returns'], X.types[tm['type']]['_ctx'], tm['type']) if tm['returns'] else None
            if r['kind'] == 'new':
                return r['type']
            return 'library-result' if r['kind'] in ('ignored', 'external') else None
        if k == 'string_literal':
            return 'String'
        if k == 'parenthesized_expression' and n.named_children:
            return self.expr_type(n.named_children[0])
        if k == 'as_expression':
            return X.resolve(type_of(n), self.ctx, self.scope)
        return None

    def resolve_call(self, n):
        callee = n.named_children[0]
        argn = kids(kid(n, 'value_arguments'), 'value_argument') + kids(n, 'annotated_lambda', 'lambda_literal')
        nargs = len(argn)
        argtypes = [self.expr_type(a.named_children[-1]) if a.type == 'value_argument' and a.named_children else None for a in argn]
        if callee.type == 'identifier':
            name = txt(callee)
            target = X.find_method(self.scope, name, nargs, with_outer=True, argtypes=argtypes)
            if target:
                return {'kind': 'project', 'target': target, 'recv': self.scope}
            if name[:1].isupper():
                r = X.resolve(name, self.ctx, self.scope)
                return {'kind': 'new', 'type': r} if X.is_project(r) else {'kind': 'ignored'}
            pkgs = {self.ctx['package'], self.ctx['static_imports'].get(name)} | set(self.ctx['static_wildcards'])
            for tf in [x for x in X.types if x.endswith('Kt') and X.types[x]['package'] in pkgs]:  # top-level functions
                tgt = X.find_method(tf, name, nargs, argtypes=argtypes)
                if tgt:
                    return {'kind': 'project', 'target': tgt}
            if self.t['external_supers']:
                return {'kind': 'inherited', 'recv': self.scope, 'name': name}
            return {'kind': 'ignored'}  # shortcut: assumed Kotlin stdlib (listOf, require, println...)
        if callee.type != 'navigation_expression':
            return {'kind': 'ignored'}  # lambda invocation, generic call forms
        obj, name = callee.named_children[0], txt(callee.named_children[-1])
        recv = self.expr_type(obj)
        if recv is None:
            X.unresolved_samples[' '.join(txt(obj).split())[:60] + '.' + name] += 0 if self.t['test'] else 1
            return {'kind': 'unresolved', 'name': name}
        if X.is_project(recv):
            target = X.find_method(recv, name, nargs, argtypes=argtypes)
            if target:
                sup = obj.type == 'super_expression'
                return {'kind': 'project', 'target': target, 'recv': self.scope if sup else recv, 'exact': sup}
            if name in SCOPE_FUNS or name in X.OBJECT_METHODS or name in X.ENUM_METHODS:
                return {'kind': 'ignored'}
            if X.types[recv]['external_supers'] or any(X.types[a]['external_supers'] for a in X.ancestors(recv)):
                return {'kind': 'inherited', 'recv': recv, 'name': name}
            X.unresolved_samples[f"{X.types[recv]['name']}.{name}"] += 0 if self.t['test'] else 1
            return {'kind': 'unresolved', 'name': name}
        field_ref = (obj.type == 'identifier' and txt(obj) not in self.locals and X.find_field(self.scope, txt(obj))) or \
                    (obj.type == 'navigation_expression' and obj.named_children[0].type == 'this_expression')
        if field_ref and recv != 'library-result' and not recv.startswith(('java.', 'javax.', 'kotlin.')) \
                and recv.split('.')[0] not in X.JAVA_LANG and not X.LOGGING.search(recv):
            return {'kind': 'external', 'recv': recv, 'name': name}
        return {'kind': 'ignored'}

    def run(self, node):
        body = kid(node, 'function_body') if node is not None else None
        if body is not None:
            self.m['steps'] = X.count_steps(body)
        for n in (X.preorder(body) if body is not None else ()):
            k = n.type
            if k == 'property_declaration':
                v = kid(n, 'variable_declaration')
                init_ = n.named_children[-1] if n.named_children and n.named_children[-1] is not v else None
                raw = type_of(v)
                self.locals[txt(kid(v, 'identifier'))] = X.var_type(raw, self.ctx, self.scope) if raw else \
                    (self.expr_type(init_) if init_ is not None else None)
            elif k == 'call_expression':
                pre = 'test_' if self.t['test'] else ''
                r = self.resolve_call(n)
                line = n.start_point[0] + 1
                detail = ' '.join(txt(kid(n, 'value_arguments')).split())[:100]
                if r['kind'] == 'new':
                    X.edges.append({'src': self.m['id'], 'dst': r['type'], 'kind': 'instantiates', 'line': line})
                    continue
                X.stats[pre + 'calls_total'] += 1
                X.stats[pre + 'calls_' + r['kind']] += 1
                if r['kind'] == 'project':
                    X.edges.append(X.call_edge(self.m['id'], r, line, detail))
                elif r['kind'] in ('inherited', 'external'):
                    dst = f"{r['recv']}#{r['name']}" if r['kind'] == 'inherited' else f"ext:{r['recv']}#{r['name']}"
                    if dst not in X.methods:
                        X.methods[dst] = {'id': dst, 'kind': r['kind'], 'name': r['name'], 'type': r['recv']}
                    X.edges.append({'src': self.m['id'], 'dst': dst, 'kind': 'calls', 'line': line, 'detail': detail})
        sql = X.sql_in(body, self.ctx, self.scope, self.locals) if body is not None else []
        for a in self.m.get('annotations', []):
            if a['name'] in X.QUERY_ANNOTATIONS:
                sql += X.strings(a['args'].get('value', ''))
        for a in (kids(kid(node, 'modifiers'), 'annotation') if node is not None else ()):  # @Query(Queries.FIND)
            if txt(kid(kid(a, 'constructor_invocation'), 'user_type')).split('.')[-1] in X.QUERY_ANNOTATIONS:
                sql += X.sql_in(a, self.ctx, self.scope)
        if entry := X.sql_entry(sql):
            self.m['sql'] = entry
