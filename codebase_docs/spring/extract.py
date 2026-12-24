#!/usr/bin/env python3
"""Stage 1: parse a Java codebase into a code knowledge graph (graph.json). Local only, no LLM.

Usage: python extract.py <project_root> [-o out/graph.json]

Nodes: types, methods, inherited framework methods (e.g. JpaRepository.save on a repo),
external dependencies called through fields (RestTemplate, KafkaTemplate, JdbcTemplate...).
Edges: extends, implements, has_field, calls, instantiates, overrides.
"""
import argparse
import json
import re
import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from pathlib import Path

import tree_sitter_java

sys.path.insert(0, str(Path(__file__).resolve().parent))  # kotlin.py sits next to this file; works under python -I
from tree_sitter import Language, Parser

IGNORED = {'Transient', 'DynamoDBIgnore', 'DynamoDbIgnore'}  # a field that is not stored
STACK = 'spring'  # meta.stack: the rules the core reads; codebase_docs/java_lambda/extract.py sets its own
PARSER = Parser(Language(tree_sitter_java.language()))
SKIP_DIRS = {'.git', 'target', 'build', 'out', 'node_modules', '.idea', '.gradle', 'bin', '.mvn'}  # .mvn: Maven wrapper
TYPE_DECLS = {'class_declaration': 'class', 'interface_declaration': 'interface', 'enum_declaration': 'enum',
              'record_declaration': 'record', 'annotation_type_declaration': 'annotation'}
PRIMS = {'void', 'boolean', 'byte', 'short', 'int', 'long', 'char', 'float', 'double', 'var'}
BOXED = {'int': 'Integer', 'long': 'Long', 'double': 'Double', 'float': 'Float', 'boolean': 'Boolean',
         'char': 'Character', 'short': 'Short', 'byte': 'Byte'}
JAVA_LANG = {'String', 'Object', 'Integer', 'Long', 'Double', 'Float', 'Short', 'Byte', 'Boolean', 'Character',
             'Math', 'System', 'StringBuilder', 'Thread', 'Class', 'Enum', 'Number', 'Runtime', 'Iterable'}
# common classes of JDK packages, for names that come in through a wildcard import (java.util.*)
JDK_WILDCARD = {'java.util': {'List', 'ArrayList', 'LinkedList', 'Map', 'HashMap', 'LinkedHashMap', 'TreeMap', 'Set', 'HashSet',
                              'LinkedHashSet', 'TreeSet', 'Collection', 'Collections', 'Arrays', 'Optional', 'Queue', 'Deque',
                              'ArrayDeque', 'Iterator', 'Objects', 'UUID', 'Date', 'Calendar', 'Properties', 'Random', 'Scanner',
                              'StringJoiner', 'Locale', 'Comparator', 'EnumMap', 'EnumSet', 'Stack', 'Vector', 'Hashtable'},
                'java.util.concurrent': {'ConcurrentHashMap', 'ConcurrentMap', 'CompletableFuture', 'Future', 'ExecutorService',
                                         'Executors', 'TimeUnit', 'CopyOnWriteArrayList', 'ExecutionException'},
                'java.io': {'File', 'InputStream', 'OutputStream', 'Reader', 'Writer', 'IOException', 'BufferedReader',
                            'InputStreamReader', 'ByteArrayOutputStream', 'ByteArrayInputStream', 'PrintWriter', 'Serializable'},
                'java.time': {'Instant', 'Duration', 'LocalDate', 'LocalDateTime', 'ZonedDateTime', 'ZoneId', 'OffsetDateTime'}}
LOGGING = re.compile(r'(^|\.)(Logger|Log|LogFactory)$|^org\.slf4j|^org\.apache\.(log4j|logging|commons\.logging)')
ENUM_METHODS = {'name', 'ordinal', 'compareTo', 'values', 'valueOf', 'getDeclaringClass'}
OBJECT_METHODS = {'toString', 'equals', 'hashCode', 'getClass', 'notify', 'notifyAll', 'wait', 'clone', 'finalize'}

# Framework knowledge lives in these tables only; extend them for other stacks.
ROLE_ANNOTATIONS = {'RestController': 'controller', 'Controller': 'controller', 'Path': 'controller',
                    'ControllerAdvice': 'controller', 'RestControllerAdvice': 'controller',
                    'Service': 'service', 'Repository': 'repository', 'Mapper': 'repository',
                    'Component': 'component', 'Configuration': 'config', 'FeignClient': 'client',
                    'Entity': 'entity', 'Embeddable': 'entity', 'Document': 'entity', 'Table': 'entity',
                    'DynamoDBTable': 'entity', 'DynamoDbBean': 'entity', 'DynamoDbImmutable': 'entity'}
# DynamoDB key annotations (SDK v1 mapper and v2 enhanced client), on fields or getters
DYNAMO_KEYS = {'DynamoDBHashKey': 'partition', 'DynamoDbPartitionKey': 'partition',
               'DynamoDBRangeKey': 'sort', 'DynamoDbSortKey': 'sort'}
DYNAMO_HANDLES = ('DynamoDbTable', 'DynamoDbAsyncTable', 'DynamoDBMapper', 'DynamoDbClient', 'DynamoDbAsyncClient', 'AmazonDynamoDB')
DYNAMO_WRITE = re.compile(r'^(put|save|update|delete|batchWrite|transactWrite|batchSave|batchDelete)', re.I)
LAMBDA_SUPERS = {'RequestHandler', 'RequestStreamHandler'}
# AWS SDK service clients (v2 S3Client, v1 AmazonS3): integrations even when held in a local or parameter, as Lambda code does
SDK_CLIENT = re.compile(r'^(software\.amazon\.awssdk\.services|com\.amazonaws\.services)\.(?!lambda\.runtime\.)[\w.]+\.(\w+Client|Amazon\w+)$')
# a Lambda handler named in deploy config: SAM/CloudFormation `Handler:`, serverless.yml `handler:`, Terraform `handler =`,
# CDK `.handler("...")`; value `pkg.Class` or `pkg.Class::method`
HANDLER_VALUE = r'''["']?([A-Za-z_][\w$]*(?:\.[A-Za-z_][\w$]*)+)(?:::([A-Za-z_]\w*))?["']?'''
DEPLOY_HANDLER = re.compile(r'''^\s*-?\s*["']?[Hh]andler["']?\s*[:=]\s*''' + HANDLER_VALUE + r'\s*,?\s*(#.*)?$')
CDK_HANDLER = re.compile(r'\.handler\(\s*' + HANDLER_VALUE + r'\s*\)')  # in .java/.kt: `handler = x.y` there is code, not config
PROFILE_ENV = 'SPRING_PROFILES_ACTIVE'  # a deploy variable that picks the profile
DEPLOY_FILES = re.compile(r'.*\.(ya?ml|json|tf|java|kt)$')
# an attribute value of the low-level DynamoDB client: AttributeValue.builder().s(..), AttributeValue.fromN(..), v1 withS(..)
AV_TYPE = re.compile(r'AttributeValue(?:\.builder\(\)\s*\.|\.from|\(\)\s*\.with)(s|n|b|bool|ss|ns|bs|l|m|nul)\(', re.I)
AV_WORDS = {'s': 'string', 'n': 'number', 'b': 'binary', 'bool': 'boolean', 'ss': 'string set', 'ns': 'number set',
            'bs': 'binary set', 'l': 'list', 'm': 'map', 'nul': 'null'}
TABLE_INIT = re.compile(r'\.table(?:Name)?\(\s*"([^"]+)"\s*,\s*TableSchema\.from\w*\(\s*([\w.]+)\.class')
HTTP_VERBS = {'GetMapping': 'GET', 'PostMapping': 'POST', 'PutMapping': 'PUT', 'DeleteMapping': 'DELETE',
              'PatchMapping': 'PATCH', 'RequestMapping': 'ANY',
              'GET': 'GET', 'POST': 'POST', 'PUT': 'PUT', 'DELETE': 'DELETE', 'PATCH': 'PATCH'}
TRIGGERS = {'Scheduled': 'schedule', 'KafkaListener': 'kafka', 'RabbitListener': 'rabbit', 'JmsListener': 'jms',
            'SqsListener': 'sqs', 'EventListener': 'event', 'TransactionalEventListener': 'event'}
# Non-annotation entry points: a method with this name in a class extending/implementing this external type.
ENTRY_SUPERTYPES = {'HttpServlet': {'doGet', 'doPost', 'doPut', 'doDelete', 'service'},
                    'MessageListener': {'onMessage'}, 'Job': {'execute'},
                    'CommandLineRunner': {'run'}, 'ApplicationRunner': {'run'}}
SQL_TABLE_RE = re.compile(r'\b(?:FROM|JOIN(?:\s+FETCH)?|UPDATE|INTO|TABLE)\s+([A-Za-z_][\w.]*)', re.I)
# aliases a query defines ("from Product p", "join p.categories c"), so "c.descriptions" is known as a path, not a table
SQL_ALIAS_RE = re.compile(r'\b(?:FROM|JOIN(?:\s+FETCH)?)\s+[\w.]+\s+(?:AS\s+)?([A-Za-z_]\w*)', re.I)
SQL_CTE_RE = re.compile(r'\b(\w+)\s*(?:\([^()]*\)\s*)?AS\s*(?:NOT\s+MATERIALIZED\s*|MATERIALIZED\s*)?\(\s*(?:SELECT|WITH|INSERT|UPDATE|DELETE|VALUES)\b', re.I)  # WITH recent AS (SELECT: no table
SQL_WORDS = {'WHERE', 'LEFT', 'RIGHT', 'INNER', 'OUTER', 'JOIN', 'ON', 'ORDER', 'GROUP', 'SET', 'VALUES', 'FETCH', 'SELECT', 'AND', 'OR'}
SQL_NOT_TABLES = {'SELECT', 'FETCH', 'WHERE', 'SET', 'AND', 'OR', 'ON', 'AS', 'IN', 'NOT', 'NULL', 'VALUES'}
SQL_CLAUSE_START = re.compile(r'^\s*(FROM|JOIN|LEFT|RIGHT|INNER|OUTER|WHERE|AND|OR|ORDER\s+BY|GROUP\s+BY|SET|VALUES)\b', re.I)
# SQL shape, not single words: "values from object" is English, "from Product p where" is a query
SQL_SHAPE = re.compile(r'\bSELECT\b.+\bFROM\b|\bUPDATE\s+[\w.]+\s+SET\b|\bINSERT\s+INTO\b|\bDELETE\s+FROM\b'
                       r'|\bFROM\s+[\w.]+(\s+(AS\s+)?\w+)?\s+(WHERE|JOIN|LEFT|INNER|ORDER\s+BY|GROUP\s+BY)\b', re.I)
SQL_OP_RE = re.compile(r'^\s*(SELECT|INSERT|UPDATE|DELETE|MERGE|WITH|CALL)\b', re.I)
LOG_CALLS = {'print', 'println', 'printf', 'trace', 'debug', 'info', 'warn', 'warning', 'error', 'fatal', 'log'}
GETENV_RE = re.compile(r'^System\.getenv(?:\(\)\.getOrDefault)?\(\s*"([^"]+)"\s*(?:\)|,.*\))$')  # a value set at deploy time: only its name is kept
# names the code mentions only as text, for the citation check: short identifier- or path-like string literals
# (deploy ids "ApiUrl", env names "TABLE_NAME", routes "/{id}"; no spaces, so no messages or SQL) and library
# constants (Runtime.JAVA_21). Kept in graph.json only, never in the prompt.
MENTION_RE = re.compile(r'"([A-Za-z_/$.][\w./{}$-]{0,59})"|\b([A-Z]\w*\.[A-Z][A-Z0-9_]+)\b')
STRING_RE = re.compile(r'"((?:[^"\\]|\\.)*)"')

types = {}      # fqn -> type dict (keys starting with _ are not written out)
methods = {}    # method id -> method dict
edges = []
stats = Counter()
unresolved_samples = Counter()
top_inits = {}  # 'package.name' -> (value node, ctx) of a Kotlin top-level property
duplicates = []  # (fqn, file kept, file dropped): one class name defined twice, e.g. two copies of one app
dynamo_tables = {}  # entity fqn -> table name, from client.table("name", TableSchema.fromBean(X.class))


def register_type(t):
    """Add a parsed type; a second class of the same name replaces the first, so record it to report."""
    old = types.get(t['id'])
    if old is not None and old['file'] != t['file']:
        duplicates.append((t['id'], t['file'], old['file']))
    types[t['id']] = t


def in_log_call(n):
    """The literal is (part of) the message of a print or logger call: "read " + id + " from the database in ms "."""
    p = n.parent
    while p is not None and p.type in ('binary_expression', 'parenthesized_expression', 'argument_list', 'value_argument', 'value_arguments'):
        p = p.parent
    if p is not None and p.type == 'call_expression':  # Kotlin
        return txt(p.named_children[0]).rsplit('.', 1)[-1] in LOG_CALLS
    return p is not None and p.type == 'method_invocation' and txt(p.child_by_field_name('name')) in LOG_CALLS


def looks_like_sql(s, piece=False):
    """A query, or a piece of one when piece (the literal is joined with +); not a log line such as "error from token"."""
    if re.match(r'\s*UPDATE\b', s, re.I) and not re.match(r'\s*UPDATE\s+[\w.]+\s*(SET\b|$)' if piece
                                                            else r'\s*UPDATE\s+[\w.]+\s+SET\b', s, re.I):
        return False  # "Update inventory" log line; real UPDATE has SET, or ends after the table in a + piece
    return bool(SQL_OP_RE.match(s) or SQL_CLAUSE_START.match(s) or SQL_SHAPE.search(s))


def txt(n):
    return n.text.decode('utf-8', 'replace') if n is not None else ''


def preorder(n):
    st = [n]  # iterative: long string concatenations nest deeper than Python's recursion limit
    while st:
        x = st.pop()
        yield x
        st.extend(reversed(x.named_children))


def strings(s):
    return STRING_RE.findall(s)


def doc_of(decl):
    p = decl.prev_named_sibling
    if p is None or p.type != 'block_comment' or not p.text.startswith(b'/**'):
        return None
    t = re.sub(r'^/\*\*|\*/$', '', txt(p))
    t = ' '.join(re.sub(r'^\s*\*', '', line) for line in t.splitlines()).split(' @')[0]
    t = ' '.join(t.split())
    return t[:240] or None


def modifiers(decl):
    for c in decl.children:
        if c.type == 'modifiers':
            return c
    return None


def annotations(decl):
    out = []
    m = modifiers(decl)
    for a in (m.named_children if m else []):
        if a.type not in ('marker_annotation', 'annotation'):
            continue
        args = {}
        al = a.child_by_field_name('arguments')
        for x in (al.named_children if al else []):
            if x.type == 'element_value_pair':
                args[txt(x.child_by_field_name('key'))] = txt(x.child_by_field_name('value'))
            elif 'comment' not in x.type:
                args['value'] = txt(x)
        out.append({'name': txt(a.child_by_field_name('name')).split('.')[-1], 'args': args})
    return out


def has_mod(decl, word):
    m = modifiers(decl)
    return m is not None and word in txt(m).split()


def base_type(raw):
    t = re.sub(r'@\w+(\([^)]*\))?\s*', '', raw or '')
    t = re.sub(r'<.*>', '', t).replace('[]', '').replace('...', '').replace('final ', '').strip()
    return t


def resolve(raw, ctx, scope):
    """Type name as written -> (fqn, is_project_type). Mirrors Java's lookup order, simplified."""
    t = base_type(raw)
    if not t or t in PRIMS:
        return None
    head, _, rest = t.partition('.')
    tail = '.' + rest if rest else ''
    cands = []
    s = scope
    while s:  # nested types of the enclosing chain, then their supertypes' nested types
        cands.append(s + '.' + t)
        cands += [sup + '.' + t for sup in types[s].get('_super_fqns', [])]
        s = types[s]['outer']
    if head in ctx['imports']:
        cands.append(ctx['imports'][head] + tail)
    cands.append((ctx['package'] + '.' if ctx['package'] else '') + t)
    cands += [w + '.' + t for w in ctx['wildcards']]
    cands.append(t)
    for c in cands:
        if c in types:
            return c
    if head in ctx['imports']:
        return ctx['imports'][head] + tail
    # shortcut: only the common JDK names in JDK_WILDCARD are known; another one from java.util.* stays a bare name
    return next((w + '.' + t for w in ctx['wildcards'] if t in JDK_WILDCARD.get(w, ())), t)


def var_type(raw, ctx, scope):
    """Type of a variable: like resolve(), but keeps primitives (int, long...) so overloads can be told apart."""
    b = base_type(raw)
    return b if b in BOXED else resolve(raw, ctx, scope)


def is_project(fqn):
    return fqn in types


# ---------------------------------------------------------------- pass 1: declarations

def collect(container, ctx, outer, rel, is_test):
    for decl in container.named_children:
        if decl.type == 'enum_body_declarations':
            collect(decl, ctx, outer, rel, is_test)
        if decl.type not in TYPE_DECLS:
            continue
        name = txt(decl.child_by_field_name('name'))
        fqn = (outer + '.' if outer else (ctx['package'] + '.' if ctx['package'] else '')) + name
        supers = []
        for c in decl.children:
            rel_kind = {'superclass': 'extends', 'super_interfaces': 'implements', 'extends_interfaces': 'extends'}.get(c.type)
            if rel_kind:
                lst = c.named_children[0] if c.named_children and c.named_children[0].type == 'type_list' else c
                supers += [(rel_kind, txt(x)) for x in lst.named_children]
        t = {'id': fqn, 'kind': 'type', 'type_kind': TYPE_DECLS[decl.type], 'name': name, 'package': ctx['package'],
             'outer': outer, 'file': rel, 'line': decl.start_point[0] + 1, 'end_line': decl.end_point[0] + 1,
             'test': is_test, 'abstract': has_mod(decl, 'abstract'), 'annotations': annotations(decl),
             'doc': doc_of(decl), 'supers_raw': supers, 'fields': {}, '_ctx': ctx, '_methods': [], '_inits': {}}
        tp = decl.child_by_field_name('type_parameters')
        if tp is not None:
            t['type_params'] = [txt(next((c for c in x.named_children if c.type in ('type_identifier', 'identifier')), x)).split()[0]
                                for x in tp.named_children if x.type == 'type_parameter']
        register_type(t)
        if decl.type == 'record_declaration':  # components = fields + implicit accessors
            for p in decl.child_by_field_name('parameters').named_children:
                if p.type == 'formal_parameter':
                    pn, pt = txt(p.child_by_field_name('name')), txt(p.child_by_field_name('type'))
                    t['fields'][pn] = {'type_raw': pt, 'static': False, 'annotations': []}
                    t['_methods'].append(({'name': pn, 'params': [], 'returns': pt, 'synthetic': True}, None))
        body = decl.child_by_field_name('body')
        if body is None:
            continue
        if decl.type == 'enum_declaration':
            t['constants'] = [txt(c.child_by_field_name('name')) for c in body.named_children if c.type == 'enum_constant']
            t['_inits'].update((txt(c.child_by_field_name('name')), c) for c in body.named_children if c.type == 'enum_constant')
        for m in body.named_children:
            if m.type in ('field_declaration', 'constant_declaration'):
                for d in m.named_children:
                    if d.type == 'variable_declarator':
                        val = d.child_by_field_name('value')
                        if val is not None:
                            t.setdefault('_field_inits', []).append(txt(val))
                            t['_inits'][txt(d.child_by_field_name('name'))] = val
                        t['fields'][txt(d.child_by_field_name('name'))] = {
                            'type_raw': txt(m.child_by_field_name('type')), 'static': has_mod(m, 'static'),
                            'annotations': annotations(m) + ([{'name': 'transient', 'args': {}}] if has_mod(m, 'transient') else [])} | (
                            {'value': txt(val).strip('"')} if val is not None and val.type == 'string_literal' else
                            {'env': GETENV_RE.match(txt(val)).group(1)} if val is not None and GETENV_RE.match(txt(val)) else {})
            elif m.type in ('method_declaration', 'constructor_declaration', 'compact_constructor_declaration'):
                params = []
                pnode = m.child_by_field_name('parameters')
                for p in (pnode.named_children if pnode else []):
                    if p.type in ('formal_parameter', 'spread_parameter'):
                        pn = p.child_by_field_name('name') or next((x for x in p.named_children if x.type == 'variable_declarator'), None)
                        ptype = p.child_by_field_name('type') or next((x for x in p.named_children if 'type' in x.type), None)
                        params.append((txt(pn).split('=')[0].strip(), txt(ptype) + ('...' if p.type == 'spread_parameter' else ''),
                                       annotations(p)))
                ctor = m.type != 'method_declaration'
                t['_methods'].append(({'name': '<init>' if ctor else txt(m.child_by_field_name('name')), 'params': params,
                                       'returns': None if ctor else txt(m.child_by_field_name('type')),
                                       'annotations': annotations(m), 'static': has_mod(m, 'static'),
                                       'abstract': m.child_by_field_name('body') is None,
                                       'public': has_mod(m, 'public') or t['type_kind'] == 'interface',
                                       'line': m.start_point[0] + 1, 'end_line': m.end_point[0] + 1,
                                       'doc': doc_of(m)}, m))
        collect(body, ctx, fqn, rel, is_test)


def parse_file(path, root, prefix=''):
    src = path.read_bytes()
    tree = PARSER.parse(src)
    rel = prefix + path.relative_to(root).as_posix()
    ctx = {'package': '', 'imports': {}, 'wildcards': [], 'static_imports': {}, 'static_wildcards': [], 'file': rel}
    for n in tree.root_node.named_children:
        if n.type == 'package_declaration':
            ctx['package'] = txt(n.named_children[-1]) if n.named_children else ''
        elif n.type == 'import_declaration':
            s = txt(n)
            name = re.sub(r'^import\s+(static\s+)?|;$', '', s).strip().replace(' ', '')
            static = re.match(r'import\s+static', s) is not None
            if name.endswith('.*'):
                ctx['static_wildcards' if static else 'wildcards'].append(name[:-2])
            elif static:
                cls, _, member = name.rpartition('.')
                ctx['static_imports'][member] = cls
            else:
                ctx['imports'][name.rsplit('.', 1)[-1]] = name
    collect(tree.root_node, ctx, None, rel, '/src/test/' in '/' + rel or '/test/' in '/' + rel)
    return rel, tree.root_node.has_error, len(src.splitlines())


# ---------------------------------------------------------------- pass 2: types, members, roles

def ann(obj, name):
    return next((a for a in obj.get('annotations', []) if a['name'] == name), None)


def ancestors(fqn):
    seen, todo = [], list(types[fqn].get('_super_fqns', []))
    while todo:
        s = todo.pop(0)
        if s in types and s not in seen:
            seen.append(s)
            todo += types[s].get('_super_fqns', [])
    return seen


def call_edge(src, r, line, detail):
    """A 'calls' edge; 'recv' is the receiver's static type when it is not the class that declares the target
    (this.create() in a subclass, customerService.create() declared on a generic base), 'exact' marks super calls."""
    e = {'src': src, 'dst': r['target'], 'kind': 'calls', 'line': line, 'detail': detail}
    if r.get('recv') and r['recv'] != methods.get(r['target'], {}).get('type', r['target'].split('#')[0]):
        e['recv'] = r['recv']
    if r.get('exact'):
        e['exact'] = True
    return e


def type_args(raw):
    """'Base<Long, Map<K, V>>' -> ['Long', 'Map<K, V>'] (top-level type arguments only)."""
    i = raw.find('<')
    if i < 0 or not raw.rstrip().endswith('>'):
        return []
    out, depth, cur = [], 0, ''
    for ch in raw[i + 1:raw.rstrip().rfind('>')]:
        if ch == ',' and depth == 0:
            out.append(cur.strip())
            cur = ''
            continue
        depth += (ch == '<') - (ch == '>')
        cur += ch
    return [a for a in out + [cur.strip()] if a]


def link_types():
    for fqn, t in types.items():
        t['_super_fqns'] = []
        t['external_supers'] = []
    for fqn, t in types.items():  # supers resolved before members: nested-type lookup walks them
        for rel_kind, raw in t['supers_raw']:
            r = resolve(raw, t['_ctx'], t['outer'] or None)
            if is_project(r):
                t['_super_fqns'].append(r)
                e = {'src': fqn, 'dst': r, 'kind': rel_kind}
                targs = type_args(raw)
                if targs:  # Base<Long, Order>: lets readers bind the base class's type parameters
                    e['args'] = [resolve(a, t['_ctx'], fqn) or a for a in targs]
                edges.append(e)
            else:
                t['external_supers'].append(raw)
    for fqn, t in types.items():
        for fname, f in t['fields'].items():
            f['type'] = var_type(f['type_raw'], t['_ctx'], fqn)
            v = ann(f, 'Value')
            if v:
                t.setdefault('config_keys', []).extend(re.findall(r'\$\{([^}:]+)', v['args'].get('value', '')))
            if not f['static']:
                for word in set(re.findall(r'[A-Z]\w*(?:\.\w+)*', f['type_raw'])):
                    r = resolve(word, t['_ctx'], fqn)
                    if is_project(r) and r != fqn:
                        edges.append({'src': fqn, 'dst': r, 'kind': 'has_field', 'detail': fname})
        for init in t.get('_field_inits', []):  # client.table("orders", TableSchema.fromBean(X.class)) in a field
            for tname, bean in TABLE_INIT.findall(init):
                dynamo_tables[resolve(bean, t['_ctx'], fqn)] = tname
        for m, node in t['_methods']:
            m['id'] = f"{fqn}#{m['name']}({','.join(base_type(p[1]).split('.')[-1] for p in m['params'])})"
            m.update({'kind': 'method', 'type': fqn})
            m['_node'] = node
            methods[m['id']] = m
            for p in m['params']:
                v = next((a for a in p[2] if a['name'] == 'Value'), None) if len(p) > 2 else None
                if v:
                    t.setdefault('config_keys', []).extend(re.findall(r'\$\{([^}:]+)', v['args'].get('value', '')))
        cp = ann(t, 'ConfigurationProperties')
        if cp:
            t.setdefault('config_keys', []).extend(f + '.*' for f in strings(cp['args'].get('value', '') + cp['args'].get('prefix', '')))
        # role
        role = next((ROLE_ANNOTATIONS[a['name']] for a in t['annotations'] if a['name'] in ROLE_ANNOTATIONS), None)
        ext = [base_type(s).split('.')[-1] for s in t['external_supers']]
        if role is None and any(e.endswith('Repository') for e in ext):
            role = 'repository'
        t['role'] = role
        for m, _ in t['_methods']:  # an annotation on the getter speaks for the field
            ignored = [a for a in m.get('annotations', []) if a['name'] in IGNORED]
            f = t['fields'].get(re.sub(r'^(?:get|is)([A-Z])', lambda x: x.group(1).lower(), m['name'])) if ignored else None
            if f:
                f['annotations'] = f['annotations'] + ignored
        keys = {DYNAMO_KEYS[a['name']]: n for n, f in t['fields'].items() for a in f['annotations'] if a['name'] in DYNAMO_KEYS}
        keys |= {DYNAMO_KEYS[a['name']]: re.sub(r'^(get|is)([A-Z])', lambda x: x.group(2).lower(), m['name'])
                 for m, _ in t['_methods'] for a in m.get('annotations', []) if a['name'] in DYNAMO_KEYS}
        if keys:
            t['keys'] = keys
        # repository -> entity it manages, from JpaRepository<Order, Long> style generics
        for s in t['external_supers']:
            g = re.search(r'<\s*([\w.]+)', s)
            if g and base_type(s).endswith('Repository'):
                e = resolve(g.group(1), t['_ctx'], fqn)
                if is_project(e):
                    t['repo_entity'] = e
        dt = ann(t, 'DynamoDBTable')
        tb = ann(t, 'Table')
        if dt:
            t['table'] = (strings(dt['args'].get('tableName', '')) or [t['name']])[0]
        elif tb:
            t['table'] = (strings(tb['args'].get('name', '')) or strings(tb['args'].get('value', '')) or [t['name']])[0]
        elif ann(t, 'Entity'):
            t['table'] = t['name']
        for f in t['fields'].values():  # a many-to-many link: a real table with no entity class of its own
            jt = ann(f, 'JoinTable')
            if jt and strings(jt['args'].get('name', '')):
                f['join_table'] = strings(jt['args']['name'])[0]
    for fqn, t in types.items():  # interfaces/abstract bases take the role of their implementors
        if t['role'] is None and t['type_kind'] in ('interface', 'class'):
            impl_roles = {types[e['src']]['role'] for e in edges
                          if e['dst'] == fqn and e['kind'] in ('implements', 'extends') and types[e['src']]['role']}
            if len(impl_roles) == 1:
                t['role'] = impl_roles.pop()
        t['role'] = t['role'] or 'other'


def same_type(param_raw, arg_fqn):
    norm = lambda t: (lambda x: BOXED.get(x, x))(base_type(t).split('.')[-1])
    return norm(param_raw) == norm(arg_fqn)


def find_method(fqn, name, nargs, with_outer=False, argtypes=None):
    """argtypes: known argument types (None where unknown) to pick between same-arity overloads."""
    chain = [fqn] + ancestors(fqn)
    if with_outer:
        o = types[fqn]['outer']
        while o:
            chain += [o] + ancestors(o)
            o = types[o]['outer']
    for tf in chain:
        cands = [m for m, _ in types[tf]['_methods'] if m['name'] == name]
        if cands:
            exact = [m for m in cands if len(m['params']) == nargs] or cands
            if argtypes and len(exact) > 1:  # overloads: most parameters matching the known argument types wins
                exact = sorted(exact, key=lambda m: -sum(1 for p, a in zip(m['params'], argtypes) if a and same_type(p[1], a)))
            return exact[0]['id']
    return None


def find_field(fqn, name):
    chain, o = [], fqn
    while o:
        chain += [o] + ancestors(o)
        o = types[o]['outer']
    for tf in chain:
        if name in types[tf]['fields']:
            return types[tf]['fields'][name]['type']
    return None


# ---------------------------------------------------------------- SQL text, followed through constants

STRING_NODES = {'string_literal', 'multiline_string_literal'}  # the second is Kotlin's text block
JOIN_NODES = {'binary_expression', 'parenthesized_expression'}
MEMBER_NODES = {'field_access', 'navigation_expression'}  # Queries.FIND in Java, in Kotlin
QUERY_ANNOTATIONS = ('Query', 'Select', 'Update', 'Insert', 'Delete', 'NamedQuery')


def find_init(name, ctx, scope):
    """The value a constant, field or enum constant is declared with, wherever it is declared: (node, its ctx, its type)."""
    head, _, field = name.rpartition('.')
    owners = []
    if head and head != 'this':
        r = resolve(head, ctx, scope)
        owners = [r if is_project(r) else scope and find_field(scope, head)]
    else:
        o = scope
        while o:
            owners.append(o)
            o = types[o]['outer']
        if not head:
            owners += [ctx['static_imports'].get(field)] + ctx['static_wildcards']
    for o in owners:
        for tf in [o] + ancestors(o) if is_project(o) else ():
            if field in types[tf]['_inits']:
                return types[tf]['_inits'][field], types[tf]['_ctx'], tf
    for full in [f"{ctx['package']}.{name}".lstrip('.'), ctx['imports'].get(name, name)] + [f'{w}.{name}' for w in ctx['wildcards']]:
        if full in top_inits:
            return (*top_inits[full], None)
    return None


def text_of(n, ctx, scope, seen=()):
    """The text of a string expression: literals, constants and + joined; a part only known at run time is a space."""
    out, todo = [], [n]
    while todo:
        x = todo.pop()
        if x.type in JOIN_NODES:
            todo.extend(reversed(x.named_children))
        elif x.type in STRING_NODES:
            s = re.sub(r'\\[nrt]', ' ', txt(x).strip('"'))
            if ctx['file'].endswith('.kt'):  # "from $TABLE", "from ${Tables.ORDERS}"
                s = re.sub(r'\$(?:\{([\w.]+)\}|(\w+))', lambda m: constant_text(m.group(1) or m.group(2), ctx, scope, seen), s)
            out.append(s)
        else:
            out.append(constant_text(txt(x), ctx, scope, seen) if x.type == 'identifier' or x.type in MEMBER_NODES else ' ')
    return ''.join(out)


def constant_text(name, ctx, scope, seen):
    hit = find_init(name, ctx, scope) if name not in seen else None
    return text_of(*hit, (*seen, name)) if hit else ' '


def sql_in(node, ctx, scope, local=(), seen=None, query=False):
    """SQL texts a piece of code uses: written there, joined from parts, or held by a constant or field it names.
    query: the code is a query annotation, so its texts need not look like SQL."""
    seen = set() if seen is None else seen  # declarations already followed: constants can name each other
    out, read = [], set()  # read: parts of a + already read whole; alone, "from app_" + NAME would add a table app_
    for n in preorder(node):
        p = n.parent.type if n.parent is not None else ''
        if n.id in read:
            continue
        if n.type in STRING_NODES or n.type == 'binary_expression' and p not in JOIN_NODES:
            s = text_of(n, ctx, scope)
            if query or SQL_TABLE_RE.search(s) and looks_like_sql(s, p == 'binary_expression') and not in_log_call(n):
                out.append(s)
                todo = [n]
                while todo:
                    x = todo.pop()
                    if x.type in JOIN_NODES:
                        todo += x.named_children
                    elif text_of(x, ctx, scope).strip():
                        read.add(x.id)
        elif n.type in MEMBER_NODES or n.type == 'identifier' and p not in MEMBER_NODES:
            name = txt(n)
            if name.split('.')[0] in local or in_log_call(n) \
                    or p == 'method_invocation' and n == n.parent.child_by_field_name('name'):  # orders(): a method, not the field
                continue
            hit = find_init(name, ctx, scope) if re.fullmatch(r'[\w.]+', name) else None
            if hit and hit[0].id not in seen:
                seen.add(hit[0].id)
                out += sql_in(*hit, seen=seen, query=query)
    return out


def sql_entry(sql):
    """One entry per method: string pieces of one query are often split across literals."""
    ops = sorted({SQL_OP_RE.match(s).group(1).upper() for s in sql if SQL_OP_RE.match(s)}) or ['?']
    aliases = {a for s in sql for a in SQL_ALIAS_RE.findall(s) if a.upper() not in SQL_WORDS} | {a for s in sql for a in SQL_CTE_RE.findall(s)}
    tables = sorted({t for s in sql for t in SQL_TABLE_RE.findall(s)
                     if t.split('.')[0] not in aliases and t.upper() not in SQL_NOT_TABLES})  # "Order" can be a table
    return [{'op': ','.join(ops), 'tables': tables}] if tables else None


# what a body does, counted from the syntax so that formatting does not matter: statements, calls, objects made (Java, Kotlin)
STEP = re.compile(r'_statement$|^(local_variable_declaration|method_invocation|object_creation_expression|call_expression|'
                  r'property_declaration|assignment|(if|when|return|throw|try)_expression)$')


def count_steps(body):
    return sum(1 for n in preorder(body) if STEP.search(n.type))


# library handles a class runs queries through; a class holding one is expected to name tables
DB_CLIENTS = re.compile(r'\b(\w*JdbcTemplate|\w*JdbcOperations|JdbcClient|EntityManager|SessionFactory|SqlSession\w*|DSLContext|'
                        r'MongoTemplate|MongoOperations|R2dbcEntityTemplate|DatabaseClient)\b')


def blind_stores():
    """Data access classes whose tables were not found: (their ids, how many data access classes there are)."""
    family = defaultdict(set)  # a DAO interface and its implementation are one store
    for x in types:
        for y in [x] + ancestors(x):
            family[x].add(y)
            family[y].add(x)
    known = {m['type'] for m in methods.values() if any(q['tables'] != ['?'] for q in m.get('sql', []))} \
        | {x for x, t in types.items() if t.get('repo_entity')}
    stores = [x for x, t in types.items() if not t['test'] and (t['role'] == 'repository' or ann(t, 'Mapper') or any(DB_CLIENTS.search(f['type_raw']) for f in t['fields'].values()))]
    return sorted(x for x in stores if not family[x] & known), len(stores)


def link_overrides():
    for fqn, t in types.items():
        for m, _ in t['_methods']:
            if m['name'] == '<init>' or m.get('static'):
                continue
            sig = [base_type(p[1]).split('.')[-1] for p in m['params']]
            for a in ancestors(fqn):
                same = [x for x, _ in types[a]['_methods'] if x['name'] == m['name'] and len(x['params']) == len(m['params'])]
                sup = next((x for x in same if [base_type(p[1]).split('.')[-1] for p in x['params']] == sig), None) or \
                    (same[0] if len(same) == 1 else None)
                if sup:
                    edges.append({'src': m['id'], 'dst': sup['id'], 'kind': 'overrides'})
                    m['overrides'] = True


def classify_entry(t, m):
    names = {a['name']: a for a in m.get('annotations', [])}
    verb = next((HTTP_VERBS[n] for n in names if n in HTTP_VERBS), None)
    if verb:
        mapping = next((names[n] for n in names if n.endswith('Mapping')), None)
        if mapping and 'method' in mapping['args']:
            verb = '|'.join(re.findall(r'\b(GET|POST|PUT|DELETE|PATCH)\b', mapping['args']['method'])) or verb
        prefix = ''
        o = t
        while o:  # class-level @RequestMapping / @Path, outermost last
            ca = ann(o, 'RequestMapping') or ann(o, 'Path')
            if ca:
                prefix = (strings(ca['args'].get('value', '') or ca['args'].get('path', '')) or [''])[0] + prefix
            o = types.get(o['outer']) if o['outer'] else None
        src = mapping or names.get('Path') or {'args': {}}
        path = (strings(src['args'].get('value', '') or src['args'].get('path', '')) or [''])[0]
        return {'kind': 'http', 'verb': verb, 'path': '/' + '/'.join(x.strip('/') for x in (prefix, path) if x.strip('/'))}
    for n, a in names.items():
        if n in TRIGGERS:
            return {'kind': TRIGGERS[n], 'detail': ', '.join(f'{k}={v}' for k, v in a['args'].items())[:160]}
    for s in t['external_supers']:
        if base_type(s).split('.')[-1] in LAMBDA_SUPERS and m['name'] == 'handleRequest':
            ev = re.search(r'<\s*([\w.]+)', s)
            return {'kind': 'lambda', 'detail': ev.group(1) if ev else base_type(s)}  # event type, e.g. SQSEvent
    if m['name'] == 'main' and m.get('static') and len(m['params']) == 1:
        return {'kind': 'main'}
    for s in t['external_supers']:
        if m['name'] in ENTRY_SUPERTYPES.get(base_type(s).split('.')[-1], ()):
            return {'kind': 'framework', 'detail': base_type(s)}
    return None


# ---------------------------------------------------------------- pass 3: method bodies

class Body:
    def __init__(self, t, m):
        self.t, self.m, self.scope, self.ctx = t, m, t['id'], t['_ctx']
        self.locals = {p[0]: var_type(p[1], self.ctx, self.scope) for p in m['params']}
        self.memo = {}

    def expr_type(self, n):
        k = n.type
        if k == 'identifier':
            name = txt(n)
            if name in self.locals:
                return self.locals[name]
            f = find_field(self.scope, name)
            if f:
                return f
            return resolve(name, self.ctx, self.scope) if name[:1].isupper() else None  # static Type.method()
        if k == 'this':
            return self.scope
        if k == 'field_access':
            full = resolve(txt(n), self.ctx, self.scope)
            if is_project(full):
                return full  # fully qualified type: com.acme.util.Money.round(...)
            obj = self.expr_type(n.child_by_field_name('object'))
            fname = txt(n.child_by_field_name('field'))
            if is_project(obj):
                if fname in types[obj].get('constants', []):
                    return obj  # enum constant
                return find_field(obj, fname) or resolve(fname, types[obj]['_ctx'], obj)
            return f'{obj}.{fname}' if obj else None  # e.g. System.out: library, not project
        if k == 'method_invocation':
            r = self.resolve_call(n)
            if r['kind'] == 'project':
                tm = methods[r['target']]
                return resolve(tm['returns'], types[tm['type']]['_ctx'], tm['type']) if tm['returns'] else None
            # library call results (StringBuilder chains, streams) are library objects; inherited ones
            # (repo.findById) may hold project types, so those stay unknown
            return 'library-result' if r['kind'] in ('ignored', 'external') else None
        if k in ('object_creation_expression', 'cast_expression'):
            return resolve(txt(n.child_by_field_name('type')), self.ctx, self.scope)
        if k == 'parenthesized_expression':
            return self.expr_type(n.named_children[0])
        if k == 'string_literal':
            return 'String'
        if k in ('decimal_integer_literal', 'hex_integer_literal'):
            return 'long' if txt(n)[-1:] in 'lL' else 'int'
        if k == 'decimal_floating_point_literal':
            return 'float' if txt(n)[-1:] in 'fF' else 'double'
        if k in ('true', 'false'):
            return 'boolean'
        if k == 'array_access':
            return self.expr_type(n.child_by_field_name('array'))
        return None

    def is_field_ref(self, n):
        if n.type == 'identifier':
            return txt(n) not in self.locals and find_field(self.scope, txt(n)) is not None
        return n.type == 'field_access' and n.child_by_field_name('object').type == 'this'

    def resolve_call(self, n):
        key = (n.start_byte, n.end_byte)
        if key in self.memo:
            return self.memo[key]
        obj = n.child_by_field_name('object')
        name = txt(n.child_by_field_name('name'))
        args = n.child_by_field_name('arguments')
        argn = [a for a in args.named_children if 'comment' not in a.type] if args else []
        nargs = len(argn)
        argtypes = [self.expr_type(a) for a in argn]
        res = {'kind': 'unresolved', 'name': name}
        if obj is None:
            target = find_method(self.scope, name, nargs, with_outer=True, argtypes=argtypes)
            if target:
                res = {'kind': 'project', 'target': target, 'recv': self.scope}
            elif name in self.ctx['static_imports']:
                cls = self.ctx['static_imports'][name]
                tgt = find_method(cls, name, nargs, argtypes=argtypes) if is_project(cls) else None
                res = {'kind': 'project', 'target': tgt} if tgt else {'kind': 'ignored'}
            elif any(find_method(w, name, nargs) for w in self.ctx['static_wildcards'] if is_project(w)):
                w = next(w for w in self.ctx['static_wildcards'] if is_project(w) and find_method(w, name, nargs))
                res = {'kind': 'project', 'target': find_method(w, name, nargs, argtypes=argtypes)}
            elif any(not is_project(w) for w in self.ctx['static_wildcards']):
                res = {'kind': 'ignored'}  # shortcut: assumed to come from the library static wildcard import
            elif self.t['external_supers']:
                res = {'kind': 'inherited', 'recv': self.scope, 'name': name}
        else:
            recv = (next(iter(self.t['_super_fqns']), None) or 'super') if obj.type == 'super' else self.expr_type(obj)
            if recv is None:
                unresolved_samples[' '.join(txt(obj).split())[:60] + '.' + name] += 0 if self.t['test'] else 1
            elif is_project(recv):
                target = find_method(recv, name, nargs, argtypes=argtypes)
                if target:  # super.x() keeps this object as receiver but calls the parent's code
                    res = {'kind': 'project', 'target': target, 'recv': self.scope if obj.type == 'super' else recv,
                           'exact': obj.type == 'super'}
                elif name in OBJECT_METHODS or (types[recv]['type_kind'] == 'enum' and name in ENUM_METHODS):
                    res = {'kind': 'ignored'}
                elif types[recv]['external_supers'] or any(types[a]['external_supers'] for a in ancestors(recv)):
                    res = {'kind': 'inherited', 'recv': recv, 'name': name}
                else:
                    unresolved_samples[f'{types[recv]["name"]}.{name}'] += 0 if self.t['test'] else 1
            elif SDK_CLIENT.match(recv) and not (obj.type == 'identifier' and txt(obj)[:1].isupper()) or self.is_field_ref(obj) and not recv.startswith(('java.', 'javax.')) \
                    and recv.split('.')[0] not in JAVA_LANG and not LOGGING.search(recv):
                # a collaborator held in a field (RestTemplate, KafkaTemplate...); JDK-typed fields are data, not integrations
                res = {'kind': 'external', 'recv': recv, 'name': name}
            else:
                res = {'kind': 'ignored'}  # String, collections, JDK helpers on locals: noise for flows
        self.memo[key] = res
        return res

    def item_attrs(self, n, nm, args):
        """DynamoDB item attributes this method writes: Map.of("k", AttributeValue..), item.put(K, AttributeValue..);
        a Map.of inside .key(..) names the key."""
        a = [x for x in args.named_children if 'comment' not in x.type] if args is not None else []
        obj = n.child_by_field_name('object')
        pairs = list(zip(a[::2], a[1::2])) if nm == 'of' and obj is not None and txt(obj) == 'Map' else \
            [(a[0], a[1])] if nm == 'put' and len(a) == 2 else []
        up = n.parent.parent if n.parent is not None and n.parent.type == 'argument_list' else None
        is_key = up is not None and up.type == 'method_invocation' and txt(up.child_by_field_name('name')) == 'key'
        for k, v in pairs:
            t, name = AV_TYPE.search(txt(v)), self.table_name(k)
            if t and name:
                self.m.setdefault('_attrs', {})[name] = AV_WORDS[t.group(1).lower()]
                if is_key:
                    self.m.setdefault('_keys', set()).add(name)

    def on_request(self, n):
        """x.tableName(..) on a DynamoDB request builder (GetItemRequest.builder(), b -> b.tableName in a client call),
        not on deploy setup that creates the table (CDK TableProps.builder().tableName)."""
        root = n.child_by_field_name('object')
        while root is not None and root.type == 'method_invocation':
            root = root.child_by_field_name('object')
        if root is None or root.type != 'identifier':
            return False
        typ = resolve(txt(root), self.ctx, self.scope) if txt(root)[:1].isupper() else self.expr_type(root)
        return typ == 'library-result' or bool(re.search(r'Request(\.Builder)?$', typ or ''))

    def table_name(self, a):
        """A table name argument: a literal, a String constant, or System.getenv("X") (shown as ${X}); else None."""
        s = txt(a)
        if a.type == 'string_literal':
            return s.strip('"')
        env = GETENV_RE.match(s)
        if env:
            return '${%s}' % env.group(1)
        cls, _, name = s.replace('this.', '').rpartition('.')
        f = (None if cls else self.t['fields'].get(name)) or next(
            (t['fields'][name] for t in types.values() if name in t['fields'] and (not cls or t['name'] == cls.split('.')[-1])), None)
        return f and (f.get('value') or f.get('env') and '${%s}' % f['env'])

    def dynamo_call(self, n, r):
        """Record a DynamoDB read/write: entity from DynamoDbTable<X> fields, X.class or a mapped object argument."""
        obj = n.child_by_field_name('object')
        args = n.child_by_field_name('arguments')
        ent = None
        f = self.t['fields'].get(txt(obj).replace('this.', '')) if obj is not None else None
        g = re.search(r'<\s*([\w.]+)', f['type_raw']) if f else None
        if g:
            ent = resolve(g.group(1), self.ctx, self.scope)
        for a in (args.named_children if args else []):
            if ent and is_project(ent):
                break
            lit = re.match(r'^([\w.]+)\.class$', txt(a))
            ent = resolve(lit.group(1), self.ctx, self.scope) if lit else self.expr_type(a)
        op = 'WRITE' if DYNAMO_WRITE.match(r['name']) else 'READ'
        self.m.setdefault('_dynamo', []).append((op, ent if ent and is_project(ent) else None, None))

    def run(self, node):
        body = node.child_by_field_name('body') if node is not None else None
        if body is not None:
            self.m['steps'] = count_steps(body)
        for n in (preorder(body) if body is not None else ()):  # no body: still read @Query below
            k = n.type
            if k == 'local_variable_declaration' or k == 'resource':
                raw = txt(n.child_by_field_name('type'))
                for d in ([n] if k == 'resource' else n.named_children):
                    if d.type in ('variable_declarator', 'resource') and d.child_by_field_name('name'):
                        val = d.child_by_field_name('value')
                        self.locals[txt(d.child_by_field_name('name'))] = (
                            self.expr_type(val) if raw == 'var' and val is not None else var_type(raw, self.ctx, self.scope))
            elif k == 'enhanced_for_statement':
                self.locals[txt(n.child_by_field_name('name'))] = var_type(txt(n.child_by_field_name('type')), self.ctx, self.scope)
            elif k == 'catch_formal_parameter':
                ct = next((x for x in n.named_children if x.type == 'catch_type'), None)
                first = ct.named_children[0] if ct is not None and ct.named_children else None
                self.locals[txt(n.child_by_field_name('name'))] = resolve(txt(first), self.ctx, self.scope) if first else None
            elif k == 'lambda_expression':
                p = n.child_by_field_name('parameters')
                call = n.parent.parent if n.parent is not None and n.parent.type == 'argument_list' else None
                # sns.publish(b -> b.topicArn(..)): the parameter of a lambda given to an external client is that library's builder
                lib = call is not None and call.type == 'method_invocation' and self.resolve_call(call)['kind'] == 'external'
                for x in ([p] if p is not None and p.type == 'identifier' else (p.named_children if p else [])):
                    nm = x.child_by_field_name('name') if x.type == 'formal_parameter' else x
                    self.locals[txt(nm)] = 'library-result' if lib else None  # shortcut: lambda param types not inferred, upgrade if many unresolved
            elif k == 'method_invocation':
                pre = 'test_' if self.t['test'] else ''
                stats[pre + 'calls_total'] += 1
                r = self.resolve_call(n)
                stats[pre + 'calls_' + r['kind']] += 1
                args = n.child_by_field_name('arguments')
                detail = ' '.join(txt(args).split())[:100] if args else ''
                line = n.start_point[0] + 1
                if r['kind'] == 'project':
                    edges.append(call_edge(self.m['id'], r, line, detail))
                elif r['kind'] in ('inherited', 'external'):
                    if r['kind'] == 'external' and r['recv'].split('.')[-1] in DYNAMO_HANDLES:
                        self.dynamo_call(n, r)
                    dst = f"{r['recv']}#{r['name']}" if r['kind'] == 'inherited' else f"ext:{r['recv']}#{r['name']}"
                    if dst not in methods:
                        methods[dst] = {'id': dst, 'kind': r['kind'], 'name': r['name'], 'type': r['recv']}
                    edges.append({'src': self.m['id'], 'dst': dst, 'kind': 'calls', 'line': line, 'detail': detail})
                nm = txt(n.child_by_field_name('name'))
                self.item_attrs(n, nm, args)
                tname = self.table_name(args.named_children[0]) if nm in ('table', 'tableName') and args is not None \
                    and args.named_children and (nm == 'table' or self.on_request(n)) else None
                if tname:
                    bean = re.search(r'TableSchema\.from\w*\(\s*([\w.]+)\.class', txt(args))
                    if bean:
                        dynamo_tables[resolve(bean.group(1), self.ctx, self.scope)] = tname
                    elif nm == 'tableName':  # a low-level request builder: GetItemRequest.builder().tableName(..)
                        self.m.setdefault('_table_names', []).append(tname)
            elif k == 'object_creation_expression':
                r = resolve(txt(n.child_by_field_name('type')), self.ctx, self.scope)
                if is_project(r):
                    edges.append({'src': self.m['id'], 'dst': r, 'kind': 'instantiates', 'line': n.start_point[0] + 1})
        sql = sql_in(body, self.ctx, self.scope, self.locals) if body is not None else []
        for a in (modifiers(node).named_children if node is not None and modifiers(node) else ()):  # @Query("select ..."), @Query(Queries.FIND)
            if a.type == 'annotation' and txt(a.child_by_field_name('name')).split('.')[-1] in QUERY_ANNOTATIONS:
                sql += sql_in(a.child_by_field_name('arguments'), self.ctx, self.scope, query=True)
        names = self.m.pop('_table_names', [])
        if names:  # the client calls of this method use the tables its request builders name
            # shortcut: a request built in one method and sent in another gives "DYNAMODB ?" there and table ? here
            dyn = self.m.get('_dynamo', [])
            ops = [op for op, ent, tn in dyn if ent is None and tn is None] or ['?']
            self.m['_dynamo'] = [d for d in dyn if d[1] is not None or d[2] is not None] + [(op, None, tn) for op in ops for tn in names]
        if entry := sql_entry(sql):
            self.m['sql'] = entry


# ---------------------------------------------------------------- pass 4: links over HTTP and messaging

SENDERS = {'KafkaTemplate': {'send', 'sendDefault'}, 'RabbitTemplate': {'convertAndSend', 'send'},
           'JmsTemplate': {'convertAndSend', 'send'}, 'SqsTemplate': {'send', 'convertAndSend'},
           'QueueMessagingTemplate': {'convertAndSend', 'send'}, 'StreamBridge': {'send'}}
HTTP_CLIENTS = {'RestTemplate', 'WebClient', 'RestClient', 'TestRestTemplate'}
LISTEN_ARGS = ('topics', 'queues', 'destination', 'value', 'queueNames')
remote_unmatched = []


def constant(name, ctx=None):
    """Value of a String constant: ORDERS_PAID or Topics.ORDERS_PAID."""
    cls, _, field = name.rpartition('.')
    for t in types.values():
        f = t['fields'].get(field)
        if f and 'value' in f and (not cls or t['name'] == cls.split('.')[-1]):
            return f['value']
    return None


def destinations(text):
    """String literals and resolvable constants in an argument text."""
    out = strings(text)
    for ident in re.findall(r'(?<!["\w.])([A-Z][\w]*\.[A-Z][A-Z0-9_]+|[A-Z][A-Z0-9_]{2,})(?![\w"])', text):
        v = constant(ident)
        if v:
            out.append(v)
    return out


def norm_path(p):
    p = re.sub(r'%[sd]', '{}', p.split('?')[0])  # String.format placeholders are path params
    return re.sub(r'\{[^}]*\}', '{}', '/' + p.strip('/'))


def link_remote(repos):
    """Outgoing HTTP calls -> endpoints, and sent messages -> listeners, inside one repo or across repos."""
    repo_of = lambda mid: next((r['name'] for r in repos if methods[mid].get('type') in types
                                and types[methods[mid]['type']]['file'].startswith(r['prefix'])), repos[0]['name'])
    endpoints = [m for m in methods.values() if m.get('entry', {}).get('kind') == 'http']
    listeners = defaultdict(list)
    for m in methods.values():
        e = m.get('entry')
        if e and e['kind'] in ('kafka', 'rabbit', 'jms', 'sqs'):
            for a in m.get('annotations', []):
                for k in LISTEN_ARGS:
                    for d in destinations(a['args'].get(k, '')):
                        listeners[d].append(m['id'])
    links = []

    def add(kind, via, src, dst):
        links.append({'kind': kind, 'via': via, 'from': src, 'to': dst, 'cross_repo': repo_of(src) != repo_of(dst)})
        edges.append({'src': src, 'dst': dst, 'kind': 'remote', 'detail': f'{kind} {via}'})

    def match_http(verb, path, src, suffix=False):
        want = norm_path(path)
        hits = [e for e in endpoints if (norm_path(e['entry']['path']).endswith(want) if suffix else norm_path(e['entry']['path']) == want)
                and (verb in ('ANY', None) or verb in e['entry']['verb'] or e['entry']['verb'] == 'ANY')]
        for e in hits:
            add('http', f"{verb or ''} {path}".strip(), src, e['id'])
        if not hits:
            remote_unmatched.append(f'{verb or "HTTP"} {path}')

    for m in list(methods.values()):
        if m.get('remote'):
            match_http(m['remote']['verb'], m['remote']['path'], m['id'])
    for e in list(edges):
        if e['kind'] != 'calls' or not e['dst'].startswith('ext:') or types[methods[e['src']]['type']]['test']:
            continue  # tests call their own app's endpoints: not a production link
        cls, _, name = e['dst'][4:].rpartition('#')
        cls = cls.split('.')[-1]
        if cls in HTTP_CLIENTS:
            for lit in re.findall(r'"(/[^"\s]*)"', e.get('detail', '')):  # "/charges" in baseUrl + "/charges"
                verb = next((v for v in ('GET', 'POST', 'PUT', 'DELETE', 'PATCH') if name.lower().startswith(v.lower())), None)
                match_http(verb, lit, e['src'], suffix=True)
        elif name in SENDERS.get(cls, ()):
            first = re.split(r',(?![^(]*\))', e.get('detail', '').strip('()'))[0]
            for d in destinations(first):
                if listeners.get(d):
                    for l in listeners[d]:
                        add('message', d, e['src'], l)
                else:
                    remote_unmatched.append(f'message {d}')
    return links


# ---------------------------------------------------------------- build files and config (keys only, never values)

def build_info(root, prefix=''):
    info = {'modules': [], 'dependencies': []}
    for pom in sorted(p for p in root.rglob('pom.xml') if not SKIP_DIRS & set(p.parts)):
        try:
            x = ET.parse(pom).getroot()
        except ET.ParseError as e:
            print(f'  WARN cannot parse {pom}: {e}', file=sys.stderr)
            continue
        ns = {'m': x.tag.split('}')[0].strip('{')} if x.tag.startswith('{') else {'m': ''}
        q = (lambda p: p.replace('m:', '')) if not ns['m'] else (lambda p: p)
        g = lambda e, p: (e.findtext(q(p), namespaces=ns) or '').strip()
        props = lambda k: g(x, f'm:properties/m:{k}')
        boot = g(x, 'm:parent/m:version') if g(x, 'm:parent/m:artifactId') == 'spring-boot-starter-parent' else ''
        for d in x.findall(q('m:dependencyManagement/m:dependencies/m:dependency'), ns):
            if g(d, 'm:artifactId') == 'spring-boot-dependencies':
                boot = boot or g(d, 'm:version')
        info['modules'].append({'file': prefix + pom.relative_to(root).as_posix(), 'artifact': g(x, 'm:artifactId'),
                                'version': g(x, 'm:version'), 'parent': g(x, 'm:parent/m:artifactId'),
                                'java': props('java.version') or props('maven.compiler.release') or props('maven.compiler.source'),
                                'spring_boot': boot if not boot.startswith('${') else props(boot[2:-1]) or boot,
                                'kotlin': props('kotlin.version')})
        for d in x.findall(q('m:dependencies/m:dependency'), ns):
            info['dependencies'].append(f"{g(d, 'm:groupId')}:{g(d, 'm:artifactId')}")
    for gr in sorted(p for p in root.rglob('build.gradle*') if not SKIP_DIRS & set(p.parts)):
        info['modules'].append({'file': prefix + gr.relative_to(root).as_posix(), 'artifact': gr.parent.name})
        for m in re.finditer(r'(?:implementation|api|compile|runtimeOnly|compileOnly)\s*\(?\s*[\'"]([^\'"]+)[\'"]', gr.read_text('utf-8', 'replace')):
            info['dependencies'].append(':'.join(m.group(1).split(':')[:2]))
    info['dependencies'] = sorted(set(info['dependencies']))
    return info


FIX_RE = re.compile(r'\b(fix(es|ed)?|bug|hotfix|revert|patch)\b', re.I)


def git(root, *args):
    r = subprocess.run(['git', '-C', str(root), *args], capture_output=True, text=True, encoding='utf-8', errors='replace')
    return r.stdout.strip() if r.returncode == 0 else None


def git_info(root, months=12):
    """Commit the analysis describes, plus change hotspots from history. No author names are kept."""
    if not shutil.which('git'):
        return {'warning': 'git is not installed: no commit pin and no change history'}
    if git(root, 'rev-parse', '--is-inside-work-tree') != 'true':
        return {'warning': 'not a git checkout: no commit pin and no change history'}
    info = {'commit': git(root, 'rev-parse', 'HEAD'), 'branch': git(root, 'rev-parse', '--abbrev-ref', 'HEAD'),
            'date': git(root, 'log', '-1', '--format=%ad', '--date=short'),
            'dirty': bool(git(root, 'status', '--porcelain', '--', '.')),
            'commits': int(git(root, 'rev-list', '--count', 'HEAD', '--', '.') or 0)}
    if git(root, 'rev-parse', '--is-shallow-repository') == 'true':
        info['warning'] = f"shallow clone ({info['commits']} commits): change history is missing; fetch with --unshallow for hotspots"
    log = git(root, 'log', '--relative', f'--since={months}.months', '--name-only', '--date=short',
              '--format=@@%ad%x09%s', '--', '.') or ''
    files, recent, cur = {}, [], None
    for line in log.splitlines():
        if line.startswith('@@'):
            date, _, subj = line[2:].partition('\t')
            cur = (date, subj)
            if len(recent) < 15:
                recent.append({'date': date, 'subject': subj[:120]})
        elif line.strip() and cur and not SKIP_DIRS & set(Path(line).parts):
            f = files.setdefault(line.strip(), {'file': line.strip(), 'commits': 0, 'fixes': 0, 'last': cur[0]})
            f['commits'] += 1
            f['fixes'] += bool(FIX_RE.search(cur[1]))
    info['months'] = months
    shallow = 'warning' in info  # one squashed commit touches every file: no signal
    info['hotspots'] = [] if shallow else sorted(files.values(), key=lambda f: (-f['commits'], -f['fixes'], f['file']))[:20]
    info['recent'] = recent
    return info


def config_keys(root, prefix=''):
    out = {}
    for f in root.rglob('*'):
        if SKIP_DIRS & set(f.parts) or not f.is_file() or not re.match(r'(application|bootstrap).*\.(ya?ml|properties)$', f.name):
            continue
        keys, stack = [], []
        for line in f.read_text('utf-8', 'replace').splitlines():
            if f.suffix == '.properties':
                m = re.match(r'\s*([^#!\s=:][^=:\s]*)\s*[=:]', line)
                if m:
                    keys.append(m.group(1))
                continue
            m = re.match(r'^(\s*)([\w.\-\[\]]+):\s*(.*)$', line)
            if not m or line.lstrip().startswith('#'):
                continue
            ind = len(m.group(1))
            while stack and stack[-1][0] >= ind:
                stack.pop()
            stack.append((ind, m.group(2)))
            if m.group(3).strip() and not m.group(3).strip().startswith('#'):
                keys.append('.'.join(s[1] for s in stack))
        out[prefix + f.relative_to(root).as_posix()] = keys
    return out


# connection-string scheme -> database name; jdbc\\: covers the escaped colons .properties files allow
DB_URL = re.compile(r'\b(?:jdbc|r2dbc)\\?:(\w+)|\b(mongodb)(?:\+srv)?://|\b(rediss?)://')
DB_NAMES = {'mysql': 'MySQL', 'mariadb': 'MariaDB', 'postgresql': 'PostgreSQL', 'h2': 'H2', 'hsqldb': 'HSQLDB', 'derby': 'Derby',
            'oracle': 'Oracle', 'sqlserver': 'SQL Server', 'db2': 'Db2', 'sqlite': 'SQLite', 'mongodb': 'MongoDB', 'redis': 'Redis',
            'rediss': 'Redis'}
DB_DRIVER = re.compile(r'\b(com\.mysql|org\.mariadb|org\.postgresql|org\.h2|org\.hsqldb|org\.apache\.derby|oracle\.jdbc|'
                       r'com\.microsoft\.sqlserver|com\.ibm\.db2|org\.sqlite)\.[\w.]*Driver\b')  # a driver class names it too


def databases(root, prefix=''):
    """Databases named by connection strings or driver classes in config files: [{'name', 'where', 'file'}].

    Only the database type is kept from a connection string, never its host, user or password. Commented-out lines
    and placeholders (${DB_URL}) name nothing. 'where' says which setup uses it: tests, a profile, or the file.
    """
    out = []
    for f in sorted(root.rglob('*')):
        if SKIP_DIRS & set(f.parts) or not f.is_file() or f.suffix not in ('.properties', '.yml', '.yaml', '.xml'):
            continue
        rel = prefix + f.relative_to(root).as_posix()
        profile = re.search(r'/profiles?/([^/]+)/', '/' + rel) or re.match(r'(?:application|bootstrap)-([\w-]+)\.', f.name)
        where = ('tests' if '/src/test/' in '/' + rel else f'{profile.group(1)} profile' if profile
                 else 'main config' if re.match(r'(application|bootstrap)\.', f.name) else rel)
        for line in f.read_text('utf-8', 'replace').splitlines():
            if re.match(r'\s*(#|!|//|<!--)', line):
                continue
            found = [m.group(1) or m.group(2) or m.group(3) for m in DB_URL.finditer(line)]
            found += [m.group(1).split('.')[-1] for m in DB_DRIVER.finditer(line)]
            for key in found:
                name = DB_NAMES.get({'jdbc': 'oracle'}.get(key.lower(), key.lower()))  # oracle.jdbc.Driver
                if name and not any(d['name'] == name and d['where'] == where for d in out):
                    out.append({'name': name, 'where': where, 'file': rel})
    return out


def yaml_pairs(text):
    """Block YAML -> [(key path, value text)]; list items are keys '#0', '#1'... Enough for deploy templates: tags
    (!Ref X) and flow lists stay text. Comment lines are skipped."""
    out, stack, counters = [], [], {}
    for line in text.splitlines():
        s = line.strip()
        if not s or s.startswith('#') or s in ('---', '...'):
            continue
        ind = len(line) - len(line.lstrip())
        if s == '-' or s.startswith('- '):
            stack = [x for x in stack if x[0] < ind]
            parent = tuple(k for _, k in stack)
            counters[parent] = counters.get(parent, -1) + 1
            stack.append((ind, f'#{counters[parent]}'))
            s, ind = s[1:].strip(), ind + 2
            if not s:
                continue
        m = re.match(r'^(["\']?)([\w.\-/]+)\1\s*:(?:\s+(.*))?$', s)
        if m:
            stack = [x for x in stack if x[0] < ind] + [(ind, m.group(2))]
            if m.group(3) and not m.group(3).startswith('#'):
                out.append((tuple(k for _, k in stack), m.group(3).strip()))
        else:
            out.append((tuple(k for _, k in stack), s))
    return out


def switches(root, prefix=''):
    """Deploy-template parameters that make one codebase several deployments ('Audience: public | internal'):
    [{'name', 'file', 'values', 'only': {value: [resources]}, 'env': [variables set from it], 'network': [mappings]}].

    Only names are kept: the parameter, its allowed values, resource and variable names, and the mapping that holds
    each value's network. Subnet, VPC and security-group ids and every other value stay out.
    """
    out = []
    for f in sorted(root.rglob('*')):
        rel = f.relative_to(root)
        if SKIP_DIRS & set(rel.parts) or 'cdk.out' in rel.parts or not f.is_file() or f.suffix not in ('.yml', '.yaml'):
            continue
        pairs = yaml_pairs(f.read_text('utf-8', 'replace'))
        if not any(p[0] == 'Resources' for p, _ in pairs):
            continue
        value = dict(pairs)
        params = {}
        for p, v in pairs:
            if len(p) >= 3 and p[0] == 'Parameters' and p[2] == 'AllowedValues':
                params.setdefault(p[1], []).extend(re.findall(r'[\w\-]+', v) if v.startswith('[') else [v.strip('"\'')])
        for name, values in params.items():
            if len(values) < 2:
                continue
            ref = re.compile(r'!Ref\s+' + re.escape(name) + r'\b|\{\s*"?Ref"?\s*:\s*"?' + re.escape(name) + r'\b')
            conds = {}  # condition -> the value it tests for (shortcut: only !Equals [!Ref P, value], either order)
            for p, v in pairs:
                m = len(p) == 2 and p[0] == 'Conditions' and re.match(
                    r'!Equals\s*\[\s*(?:!Ref\s+' + re.escape(name) + r'\s*,\s*["\']?([\w\-]+)|["\']?([\w\-]+)["\']?\s*,\s*!Ref\s+'
                    + re.escape(name) + r')\s*\]', v)
                if m:
                    conds[p[1]] = m.group(1) or m.group(2)
            only = {v: [] for v in values}
            for p, v in pairs:
                if len(p) == 3 and p[0] == 'Resources' and p[2] == 'Condition' and conds.get(v) in only:
                    only[conds[v]].append(p[1])
            env, network = set(), set()
            for p, v in pairs:
                if not ref.search(v):
                    continue
                if v.strip() == ref.search(v).group(0) and 'Variables' in p:
                    env.add(p[-1])
                elif v.strip() == ref.search(v).group(0) and p[-1] == 'Value' and value.get(p[:-1] + ('Name',)):
                    env.add(value[p[:-1] + ('Name',)])
                if re.search(r'Subnet|SecurityGroup|Vpc', ' '.join(p)):
                    network.update(re.findall(r'FindInMap\W+(\w+)', v) or ['(set from the parameter)'])
            out.append({'name': name, 'file': prefix + rel.as_posix(), 'values': values, 'only': only,
                        'env': sorted(env), 'network': sorted(network)})
    return out


def switch_code(sw, types, calls, methods, config_keys):
    """What in the code follows a switch: classes live under one value's profile, the settings file per value and the
    classes its keys switch, and the classes that read the switch's variables, with their callers."""
    values = sw['values']
    sw['classes'] = {v: [] for v in values}
    if PROFILE_ENV in sw['env']:  # the switch picks the profile: application-<value>.yml and @Profile("<value>")
        for t in types.values():
            for a in t['annotations']:
                if a['name'] == 'Profile':
                    for want in re.findall(r'"(!?[\w\-]+)"', a['args'].get('value', '')):
                        for v in values:
                            if (want == v or want.startswith('!') and want[1:] != v) and t['id'] not in sw['classes'][v]:
                                sw['classes'][v].append(t['id'])
        sw['settings'] = {v: [f for f in config_keys if re.search(rf'(application|bootstrap)-{re.escape(v)}\.(ya?ml|properties)$', f)]
                          for v in values}
        keys = sorted({k for fs in sw['settings'].values() for f in fs for k in config_keys[f]})
        sw['setting_keys'] = keys
        sw['set_by_settings'] = sorted(t['id'] for t in types.values() if set(t.get('config_keys') or []) & set(keys) or any(
            a['name'].startswith('Conditional') and any(k in a['args'].get('name', a['args'].get('value', '')) for k in keys)
            for a in t['annotations']))
    readers = sorted(t['id'] for t in types.values() if any(f.get('env') in sw['env'] for f in t['fields'].values()))
    mine = {m['id'] for m in methods.values() if m['type'] in readers}
    sw['readers'] = readers
    sw['used_by'] = sorted(src for src, dsts in calls.items() if dsts & mine and src in methods and methods[src]['type'] not in readers)


def deploy_handlers(root):
    """Lambda handlers named in deploy config: (class, method or None, function name or None, file:line).

    Handler values are read only to match a class in the code, never written out otherwise: they name code, not secrets.
    """
    out = []
    for f in root.rglob('*'):
        rel = f.relative_to(root)
        if SKIP_DIRS & set(rel.parts) or 'cdk.out' in rel.parts or not f.is_file() or not DEPLOY_FILES.match(f.name):
            continue
        keys = []  # YAML key path, to name the function: Resources.<Name>.Properties.Handler, functions.<name>.handler
        for i, line in enumerate(f.read_text('utf-8', 'replace').splitlines(), 1):
            k = re.match(r'^(\s*)-?\s*([\w.\-]+):', line) if f.suffix in ('.yml', '.yaml') else None
            if k:
                keys = [x for x in keys if x[0] < len(k.group(1))] + [(len(k.group(1)), k.group(2))]
            h = (CDK_HANDLER if f.suffix in ('.java', '.kt') else DEPLOY_HANDLER).search(line)
            if h:
                path = [x[1] for x in keys]
                fn = (path[-3] if len(path) > 2 and path[-2] == 'Properties' else path[-2] if len(path) > 1 else None) if k else None
                out.append((h.group(1).replace('$', '.'), h.group(2), fn, f'{rel.as_posix()}:{i}'))
    return out


# ---------------------------------------------------------------- main

def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument('roots', nargs='+', metavar='root', help='one repo, or every repo of one system (linked by HTTP and messaging)')
    ap.add_argument('-o', '--out', default='out/graph.json')
    a = ap.parse_args()
    roots = [Path(r).resolve() for r in a.roots]
    multi = len(roots) > 1
    if multi and len({r.name for r in roots}) < len(roots):
        sys.exit('[extract] ERROR: two repos share a folder name; paths would collide.')
    parse_errors, loc, repos, nfiles, mentions = [], 0, [], 0, set()
    for root in roots:
        files = sorted(p for p in root.rglob('*.java') if not SKIP_DIRS & set(p.relative_to(root).parts))
        kotlin = sorted(p for p in root.rglob('*.kt') if not SKIP_DIRS & set(p.relative_to(root).parts))
        print(f'[extract] {root}: {len(files)} .java and {len(kotlin)} .kt files found')
        if not files and not kotlin:
            sys.exit(f'[extract] ERROR: no .java or .kt files found in {root}. Wrong root?')
        if kotlin:
            import kotlin as kt  # noqa: E402  (codebase_docs/spring/kotlin.py; needs tree-sitter-kotlin)
            kt.init(sys.modules[__name__])
        rloc = 0
        prefix = root.name + '/' if multi else ''
        for f in files + kotlin:
            rel, err, n = (kt.parse_file if f.suffix == '.kt' else parse_file)(f, root, prefix)
            if '/test/' not in '/' + rel:
                mentions.update(x for pair in MENTION_RE.findall(f.read_text('utf-8', 'replace')) for x in pair if x)
            rloc += n
            if err:
                parse_errors.append(rel)
        loc += rloc
        nfiles += len(files) + len(kotlin)
        repos.append({'name': root.name, 'prefix': prefix, 'files': len(files), 'loc': rloc, 'kotlin_files': len(kotlin),
                      'source': git_info(root), 'build': build_info(root, prefix), 'config_keys': config_keys(root, prefix),
                      'databases': databases(root, prefix),
                      'switches': switches(root, prefix),
                      # how to build and run is the README's job: the docs link it, never restate it
                      'readme': next((prefix + p.name for p in sorted(root.iterdir()) if p.is_file() and p.name.lower().startswith('readme')), None)})
    print(f'[extract] parsed {loc} lines, {len(types)} types; files with syntax errors: {len(parse_errors)}')
    if duplicates:
        folders = Counter(tuple(sorted((kept.split('/src/')[0], dropped.split('/src/')[0]))) for _, kept, dropped in duplicates)
        print(f'[extract] WARNING: {len(duplicates)} classes are defined more than once (copies of one app?); only the last '
              f'is kept, the rest of the graph is wrong for them. Run on one copy at a time. Folders: {dict(folders.most_common(3))}; '
              f'e.g. ' + ', '.join(f'{f} ({d} replaced by {k})' for f, k, d in duplicates[:3]))
    link_types()
    link_overrides()
    declared, missing, other = {}, [], []  # (class, method) -> function name, for handlers the deploy config names
    for root in roots:
        for cls, meth, fn, where in deploy_handlers(root):
            t = types.get(cls)
            ms = [m for m, _ in t['_methods'] if m['name'] == (meth or 'handleRequest')] if t else []
            if ms:
                declared[(cls, ms[0]['name'])] = fn or declared.get((cls, ms[0]['name']))  # CDK names no function: keep SAM's
            elif t or '.' in cls and cls.rsplit('.', 1)[0] in {x['package'] for x in types.values()}:
                missing.append(f"{cls}{'::' + meth if meth else ''} ({where})")  # a class of this code's packages that is not there
            else:
                other.append(cls)
    for fqn, t in list(types.items()):
        feign = ann(t, 'FeignClient')
        for m, node in t['_methods']:
            e = classify_entry(t, m)
            if (fqn, m['name']) in declared:  # deploy config names it: a Lambda handler, also a plain class with no Lambda interface
                fn = declared.pop((fqn, m['name']))
                if not e or e['kind'] != 'lambda':
                    e = {'kind': 'lambda', 'detail': base_type(m['params'][0][1]).split('.')[-1] if m['params'] else '-'}
                if fn:
                    e['detail'] += f', function {fn}'
            if e and feign and e['kind'] == 'http':  # a Feign interface method is an outgoing call, not an endpoint
                base = (strings(feign['args'].get('path', '')) or [''])[0]
                m['remote'] = {'verb': e['verb'], 'path': '/' + '/'.join(x.strip('/') for x in (base, e['path']) if x.strip('/'))}
            elif e:
                m['entry'] = e
            (kt.KBody if t.get('lang') == 'kotlin' else Body)(t, m).run(node)
    for r in repos:  # hotspot paths in the same form as type files
        for h in r['source'].get('hotspots', []):
            h['file'] = r['prefix'] + h['file']
    links = link_remote(repos)

    for ent, tname in dynamo_tables.items():
        if ent in types and not types[ent].get('table'):
            types[ent]['table'] = tname
    calls = defaultdict(set)
    for e in edges:
        if e['kind'] == 'calls':
            calls[e['src']].add(e['dst'])
    all_switches = [sw for r in repos for sw in r['switches']]
    for sw in all_switches:
        switch_code(sw, types, calls, methods, {k: v for r in repos for k, v in r['config_keys'].items()})
    item_shapes = {}  # low-level DynamoDB table -> the keys and attributes this code writes (no entity class to read)
    for m in methods.values():
        tnames = {tn for _, ent, tn in m.get('_dynamo', []) if ent is None and tn}
        if not tnames:
            continue
        near, todo = {m['id']}, [m['id']]
        for _ in range(2):  # the method and what it calls two levels down: item builders such as toItem(order)
            todo = [d for s in todo for d in calls[s] if d in methods and d not in near]
            near.update(todo)
        # shortcut: what the method writes two calls down is credited to each of its tables; follow the item variable if tables mix
        for tn in tnames:
            shape = item_shapes.setdefault(tn, {'keys': set(), 'attributes': {}})
            for x in near:
                shape['keys'] |= methods[x].get('_keys', set())
                shape['attributes'].update(methods[x].get('_attrs', {}))
    for m in methods.values():  # DynamoDB calls become data access entries like SQL
        by_op = defaultdict(set)
        for op, ent, tname in m.get('_dynamo', []):
            by_op[op].add(tname or (types[ent].get('table') or types[ent]['name'] if ent else '?'))
        if by_op:
            m['sql'] = m.get('sql', []) + [{'op': f'DYNAMODB {op}', 'tables': sorted(tb)} for op, tb in sorted(by_op.items())]
    resolved = stats['calls_project'] + stats['calls_inherited'] + stats['calls_external'] + stats['calls_ignored']
    rate = resolved / stats['calls_total'] if stats['calls_total'] else 1.0
    seen, uniq = set(), []
    for e in edges:  # one edge per (src, dst, kind, receiver); keep first line. orders.save(o) and stock.save(s) can share a dst
        k = (e['src'], e['dst'], e['kind'], e.get('recv'))
        if k not in seen:
            seen.add(k)
            uniq.append(e)
    entries = [m for m in methods.values() if m.get('entry')]
    graph = {
        'meta': {'stack': STACK, 'root': ' + '.join(r['name'] for r in repos), 'files': nfiles, 'loc': loc, 'parse_errors': parse_errors,
                 'calls': dict(stats), 'call_resolution_rate': round(rate, 3),
                 'unresolved_top': [x for x in unresolved_samples.most_common(25) if x[1]],
                 # simple names of imported library classes (SpringApplication, StringUtils): cite.py treats them as known
                 'mentions': sorted(mentions),
                 'imported_names': sorted({k for t in types.values() for k, full in t['_ctx']['imports'].items() if full not in types})},
        'build': {'modules': [m for r in repos for m in r['build']['modules']],
                  'dependencies': sorted({d for r in repos for d in r['build']['dependencies']})},
        'source': repos[0]['source'],
        'repos': [{k: v for k, v in r.items() if k not in ('build', 'config_keys', 'databases', 'switches')} for r in repos],
        'switches': all_switches,
        'databases': [d for r in repos for d in r['databases']],
        'config_keys': {k: v for r in repos for k, v in r['config_keys'].items()},
        'links': links,
        'item_shapes': {tn: {'keys': sorted(s['keys']), 'attributes': dict(sorted(s['attributes'].items()))}
                        for tn, s in sorted(item_shapes.items()) if s['keys'] or s['attributes']},
        'nodes': [{k: v for k, v in t.items() if not k.startswith('_') and k != 'supers_raw'} | {'supers_raw': [s[1] for s in t['supers_raw']]}
                  for t in types.values()]
                 + [{k: (v if k != 'params' else [p[:2] for p in v]) for k, v in m.items() if not k.startswith('_')}
                    for m in methods.values()],
        'edges': uniq,
    }
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(graph, indent=1, default=str), 'utf-8')
    kinds = Counter(e['kind'] for e in uniq)
    print(f'[extract] {len(methods)} methods, {len(uniq)} edges {dict(kinds)}')
    print(f'[extract] entry points: {dict(Counter(m["entry"]["kind"] for m in entries))}')
    print(f'[extract] production calls: {stats["calls_total"]} total, {rate:.0%} resolved '
          f'(project {stats["calls_project"]}, framework-inherited {stats["calls_inherited"]}, '
          f'external-dependency {stats["calls_external"]}, JDK/noise {stats["calls_ignored"]}, unresolved {stats["calls_unresolved"]})')
    if stats['test_calls_total']:
        print(f"[extract] (test code, not in the rate above: {stats['test_calls_total']} calls, {stats['test_calls_unresolved']} unresolved)")
    for r in repos:
        src, tag = r['source'], f" {r['name']}" if multi else ''
        if src.get('commit'):
            print(f"[extract] source{tag}: commit {src['commit'][:12]} ({src['branch']}, {src['date']}){' + uncommitted changes' if src['dirty'] else ''}, "
                  f"{len(src['hotspots'])} change hotspots in the last {src['months']} months")
        if src.get('warning'):
            print(f"[extract] WARNING{tag}: {src['warning']}")
        if r['kotlin_files']:
            print(f"[extract]{tag} {r['kotlin_files']} Kotlin files read by the Kotlin front end (same heuristics; lambdas and extension functions less precise)")
    if links or multi:
        cross = sum(1 for x in links if x['cross_repo'])
        print(f"[extract] links: {len(links)} HTTP/messaging links ({cross} between repos)")
        unmatched = [x for x in remote_unmatched]
        if unmatched:
            print(f"[extract] NOTE: {len(unmatched)} outgoing calls/messages had no matching endpoint or listener in the analysed repos: {unmatched[:5]}")
    if missing:
        print(f'[extract] WARNING: deploy config names {len(missing)} Lambda handlers not found in the code (renamed or removed?): {missing[:5]}')
    if other:
        print(f'[extract] NOTE: deploy config names {len(other)} handlers outside this code (another language, or a framework adapter): {other[:5]}')
    if not entries:
        print('[extract] WARNING: no entry points found. Flows will be empty; add your framework to TRIGGERS/HTTP_VERBS/ENTRY_SUPERTYPES.')
    blind, stores = blind_stores()
    if len(blind) * 2 > stores:
        print(f'[extract] WARNING: no table found for {len(blind)} of {stores} data access classes: the docs will miss what they read and '
              f'write. Their queries may be in XML, config files or built at run time: {[types[x]["name"] for x in blind[:5]]}')
    if rate < 0.7:
        print(f'[extract] WARNING: only {rate:.0%} of calls resolved. Top unresolved: {[x for x in unresolved_samples.most_common(5) if x[1]]}')
    if parse_errors:
        print(f'[extract] WARNING: syntax errors in {len(parse_errors)} files (partial graph for them): {parse_errors[:5]}')
    print(f'[extract] wrote {out}')


if __name__ == '__main__':
    main()
