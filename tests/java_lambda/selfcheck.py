#!/usr/bin/env python3
"""Run every stage on mock-lambda (Java AWS Lambda functions, no Spring) and assert what a reader needs. Exit 1 on failure."""
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent  # tests/java_lambda: this file and its mock repo
ROOT = HERE.parents[1]
CORE = ROOT / 'codebase_docs' / 'core'
STACK = ROOT / 'codebase_docs' / 'java_lambda'
MOCK = HERE / 'mock-lambda'
H = 'com.acme.orders.handler.'


def run(*a):
    env = {k: v for k, v in os.environ.items() if k not in ('ANTHROPIC_API_KEY', 'ANTHROPIC_AUTH_TOKEN')}  # never reach the API
    return subprocess.run([sys.executable, '-I', *map(str, a)], check=True, capture_output=True, text=True, env=env)


def deploy_cases():
    """Handler names in serverless.yml, Terraform and CDK; ordinary Java `handler = x.y` code is not config."""
    spec = importlib.util.spec_from_file_location('java_front', ROOT / 'codebase_docs' / 'spring' / 'extract.py')
    x = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(x)
    with tempfile.TemporaryDirectory() as d:
        (Path(d) / 'serverless.yml').write_text('functions:\n  ingest:\n    handler: com.acme.Ingest::handleRequest\n'
                                               '  thumbs:\n    handler: app.lambda_handler  # Python\n', 'utf-8')
        (Path(d) / 'main.tf').write_text('resource "aws_lambda_function" "f" {\n  handler = "com.acme.Report"\n}\n', 'utf-8')
        (Path(d) / 'Stack.java').write_text('class Stack { void a() { Function.Builder.create(this, "F").handler("com.acme.Cdk::run");\n'
                                            '  this.handler = factory.create; } }\n', 'utf-8')
        return sorted(h[:3] for h in x.deploy_handlers(Path(d)))


def cite_cases(graph):
    """Names the code mentions only as text (deploy setup ids, env var names, routes, library constants, item attributes)
    are real; invented ones are flagged."""
    sys.path.insert(0, str(CORE))
    import cite
    idx = cite.Index(graph)
    real = ['ApiUrl', 'IngestOrdersFunction', 'AUDIT_TABLE', 'GET /orders/{id}', 'Runtime.JAVA_21', 'JAVA_21', 'TTL', 'target/function.zip', 'GET /']
    fake = ['NoSuchStack', 'NO_SUCH_CONSTANT', 'GET /nowhere/{id}']
    flagged = lambda tok: (idx.check(tok) or (None, True))[1] is False
    return [t for t in real if flagged(t)], [t for t in fake if not flagged(t)]


def duplicate_case():
    """Two copies of one app in one repo: the same class twice must be reported, not silently dropped."""
    with tempfile.TemporaryDirectory() as d:
        for copy in ('app-v1', 'app-v2'):
            f = Path(d) / copy / 'src/main/java/com/acme/Svc.java'
            f.parent.mkdir(parents=True)
            f.write_text('package com.acme;\npublic class Svc { void run() {} }\n', 'utf-8')
        return run(ROOT / 'codebase_docs' / 'java_lambda' / 'extract.py', d, '-o', Path(d) / 'g.json').stdout


with tempfile.TemporaryDirectory() as d:
    repo = Path(d) / 'mock-lambda'  # a throwaway git repo, so the run never reads this repo's own history
    shutil.copytree(MOCK, repo)
    for a in (['init', '-q'], ['add', '-A'], ['commit', '-q', '-m', 'initial import']):
        subprocess.run(['git', '-C', repo, '-c', 'user.name=selfcheck', '-c', 'user.email=selfcheck@example.invalid', *a],
                       check=True, capture_output=True)
    graph = Path(d) / 'out' / 'graph.json'
    run_extract = run(STACK / 'extract.py', repo, '-o', graph)
    run_ask = run(CORE / 'ask.py', graph, '--repo', repo)  # dry run: sends nothing
    prompt = (graph.parent / 'prompt.md').read_text('utf-8')
    answer = graph.parent / 'answer.md'
    answer.write_text('=== overview.one_line ===\nREADME-TEXT\n=== overview.what_it_does ===\nStores orders as `OrderRecord` items.\n=== overview.users ===\n- Shops: send orders\n=== overview.called_by ===\nAPI Gateway\n=== overview.system ===\ntwo Lambda functions\n=== overview.uses ===\n- Database: DynamoDB\n=== overview.features ===\n- orders\n=== overview.terms ===\n- Record: an order as stored\n=== overview.modules ===\n- orders: the functions\n=== overview.start_files ===\n- template.yaml: the functions and their triggers\n=== architecture.summary ===\nA\n=== architecture.layers ===\n- Handlers: call a store.\n=== architecture.cross_cutting ===\n- Errors: logged\n=== architecture.feature_map ===\n- Orders: the handlers\n=== architecture.exceptions ===\n- none\n=== data.story ===\n- An `OrderRecord` is one order.\n=== flows ===\nFlow: Saving an order\nTrigger: an API call\nSteps:\n1. F\n=== risks ===\nRisk: K\nWhere: the store\nWhy: no retries\n=== risks.questions ===\n- Who reads the audit table?\n=== controllers ===\n=== entities ===\n- OrderRecord: ENT-NOTE\n', 'utf-8')
    run_docs = run(CORE / 'docs.py', graph, '--answer', answer)
    g = json.loads(graph.read_text('utf-8'))
    docs = {p.relative_to(graph.parent / 'docs').as_posix(): p.read_text('utf-8') for p in (graph.parent / 'docs').rglob('*.md')}

nodes = {n['id']: n for n in g['nodes']}
entries = {k[len(H):]: n['entry'] for k, n in nodes.items() if n.get('entry')}
calls = {(e['src'].split('.')[-1], e['dst'].split('.')[-1]) for e in g['edges'] if e['kind'] == 'calls'}
checks = {
    'graph names the java_lambda stack': g['meta'].get('stack') == 'java_lambda',
    'interface handler: event type and the function that deploys it':
        entries.get('IngestHandler#handleRequest(SQSEvent,Context)') == {'kind': 'lambda', 'detail': 'SQSEvent, function IngestOrdersFunction'},
    'plain-class handler named only in template.yaml is an entry point':
        entries.get('DailyReport#generate(Map)') == {'kind': 'lambda', 'detail': 'Map, function DailyReportFunction'},
    'no other entry points': len(entries) == 2,
    'handler in deploy config but not in code is reported':
        "not found in the code (renamed or removed?): ['com.acme.orders.handler.RetiredHandler::run (template.yaml:33)']" in run_extract.stdout,
    'SDK client in a local and in a parameter is an integration; its static factory is not':
        {('IngestHandler#handleRequest(SQSEvent,Context)', 'S3Client#putObject'), ('DailyReport#notify(SnsClient,String)', 'SnsClient#publish')} <= calls
        and not any(dst.endswith('#create') for _, dst in calls),
    'builder lambda given to an SDK call is not unresolved': not any(k.startswith('b.') for k, _ in g['meta']['unresolved_top']),
    'DynamoDB table named in a field initializer; reads and writes per method':
        nodes['com.acme.orders.store.OrderRecord'].get('table') == 'orders'
        and nodes['com.acme.orders.store.OrderStore#save(OrderRecord)'].get('sql') == [{'op': 'DYNAMODB WRITE', 'tables': ['orders']}],
    'deploy config: serverless.yml, Terraform, CDK read; Java code is not': deploy_cases() == [
        ('app.lambda_handler', None, 'thumbs'), ('com.acme.Cdk', 'run', None), ('com.acme.Ingest', 'handleRequest', 'ingest'),
        ('com.acme.Report', None, None)],
    'ask: dry run, Lambda wording, both handlers in the prompt': 'nothing sent' in run_ask.stdout
        and 'onboarding onto a Java (AWS Lambda) codebase' in prompt and 'Java Lambda project' in prompt
        and 'IngestHandler#handleRequest' in prompt and 'DailyReport#generate' in prompt,
    'log line with "from the ..." is not SQL': not any(s['op'] == '?' or 'the' in s['tables'] for n in nodes.values() for s in n.get('sql', [])),
    'JDK type from a wildcard import (java.util.*) is not an integration': not any('List' in k for k in nodes if k.startswith('ext:')),
    'same class in two folders of one repo is reported': 'defined more than once' in (dup := duplicate_case())
        and 'com.acme.Svc (app-v1/' in dup,
    'low-level DynamoDB client: table from a request builder, named by a constant or an environment variable':
        nodes['com.acme.orders.store.AuditLog#record(String)'].get('sql') == [{'op': 'DYNAMODB WRITE', 'tables': ['${AUDIT_TABLE}']}]
        and nodes['com.acme.orders.store.AuditLog#overLimit(String)'].get('sql') == [{'op': 'DYNAMODB READ', 'tables': ['order_limits']}]
        and nodes['com.acme.orders.store.AuditLog#forget(String)'].get('sql') == [{'op': 'DYNAMODB WRITE', 'tables': ['${AUDIT_TABLE}']}],
    'deploy setup code that creates a table (CDK TableProps.tableName) is not data access':
        not any(n.get('sql') for k, n in nodes.items() if 'OrdersStack' in k),
    'low-level DynamoDB items: keys and attributes the code writes, also through a helper that builds the item':
        g.get('item_shapes') == {
            '${AUDIT_TABLE}': {'keys': ['orderId'], 'attributes': {'TTL': 'number', 'at': 'number', 'orderId': 'string'}},
            'order_limits': {'keys': ['customerId'], 'attributes': {'customerId': 'string'}}},
    'ask: the model is told the item shape': '- table `${AUDIT_TABLE}` items (inferred from writes): key orderId; TTL number, at number, orderId string' in prompt,
    'docs: only the languages and entity kinds the code uses': '7 source files (Java), ' in docs['0-overview.md']
        and '1 entities (DynamoDB),' in docs['0-overview.md'],
    'docs: a pattern-break line that does not start with code names stays a list item':
        "## Where the code breaks its own pattern\nPlaces that do not work like the rest of the code: check them before you change them.\n\n- none\n" in docs['4-risks.md'],
    'docs: no README in the repo is said, not hidden': '- How to build and run: no README in the repo root' in docs['0-overview.md'],
    'docs: with several functions, How it works shows one box per function and its trigger':
        '    F0["DailyReportFunction (Map)"]\n    F1["IngestOrdersFunction (SQSEvent)"]\n  end\n  C --> F0\n  C --> F1' in docs['0-overview.md'],
    'docs: every table on the readable data-model page, with the item shape when there is no entity class':
        '| `${AUDIT_TABLE}` | key `orderId`; attributes this code writes: `TTL` number, `at` number, `orderId` string |' in docs['2-data-model.md']
        and '| [OrderRecord](reference/data-model.md#orderrecord) | `orders` |' in docs['2-data-model.md'],
    'cite: names the code mentions only as text are real, invented ones are not': cite_cases(g) == ([], []),
    'docs: each function with the tables and services it reaches':
        '| lambda | SQSEvent, function IngestOrdersFunction | [`IngestHandler.handleRequest`](../../src/main/java/com/acme/orders/handler/IngestHandler.java#L18)' in docs['reference/api.md']
        and re.search(r'`IngestHandler\.handleRequest`\]\([^)]*#L\d+\) \([^)]*\) \| \$\{AUDIT_TABLE\}, orders \|  \| DynamoDbClient, DynamoDbTable, S3Client \|', docs['reference/api.md'])
        and re.search(r'`DailyReport\.generate`\]\([^)]*#L\d+\) \([^)]*\) \|  \| orders \| DynamoDbTable, SnsClient \|', docs['reference/api.md']),
    'docs: unused code grouped by module, each named, the root one too; a class with unused methods on one row':
        '**Root module** (2 classes)\n\n| class | unused |\n|---|---|\n| `AuditLog` | `forget`, `overLimit` |\n| `Stats` | whole class |\n\n'
        '**`infra`** (1 class)\n\n| class | unused |\n|---|---|\n| `OrdersStack` | whole class |\n\n## ' in docs['4-risks.md'],
    'docs: data model keys, Lambda gaps, answer merged': 'DynamoDB keys: partition `orderId`' in docs['reference/data-model.md']
        and 'It cannot see deploy-time wiring' in docs['4-risks.md'] and 'README-TEXT' in docs['0-overview.md']
        and 'ENT-NOTE' in docs['reference/data-model.md'] and 'WARNING' not in run_docs.stdout and 'answer fields found: 20/20' in run_docs.stdout,
    'docs: overview counts functions and inferred tables, no empty config line':
        '- 2 entry points (2 lambda); no HTTP endpoints declared in the code' in docs['0-overview.md']
        and '1 entities (DynamoDB), 2 tables with no entity class (item structure inferred from writes)' in docs['0-overview.md']
        and '- Config files: none found' in docs['0-overview.md'],
    'docs: no empty endpoint or controller sections when there is no HTTP': 'No HTTP endpoints declared in the code.' in docs['5-api.md']
        and 'Areas:' not in docs['5-api.md'] and '## Controllers' not in docs['reference/api.md'],
}
for name, ok in checks.items():
    print(('PASS ' if ok else 'FAIL ') + name)
sys.exit(0 if all(checks.values()) else 1)
