"""The model's answer: labelled fields of content, no layout. One list, read by ask.py and docs.py.

ask.py turns FIELDS into the answer format the model is given; docs.py parses the answer with parse() and lays the
pages out itself (headings, order, numbering, tables, diagrams). A field holds one of:
  text     prose, a limit in words
  list     "- item" lines, a limit in items
  pairs    "- Key: value" lines, a limit in items
  records  repeated groups: a lead line "Lead: name", then "Key: value" lines; numbered lines ("1. ...") belong to
           the key above them. A limit in records.
"""
import re

# (field, kind, limit, what to write). Order is the order the model is asked in.
FIELDS = [
    ('overview.one_line', 'text', 15, 'What the system is, in plain words.'),
    ('overview.what_it_does', 'text', 60, 'What it stores and does, and how it is used (API, screens, events). Plain words, '
                                          'no class names.'),
    ('overview.users', 'pairs', 6, '"- <kind of user or calling system>: what they do with it".'),
    ('overview.called_by', 'text', 15, 'Who or what calls it, as a short list in one line.'),
    ('overview.system', 'text', 15, 'What runs, in a few words (one web app with a REST API, two serverless functions...).'),
    ('overview.uses', 'pairs', 8, '"- <Database, Payments, Mail, Files, Search...>: <the products, when the digest shows them>", '
                                  'one line per thing it uses.'),
    ('overview.features', 'list', 8, 'Main features, a few words each, plain words.'),
    ('overview.terms', 'pairs', 8, '"- <term>: what the code shows it means, or: unclear from the code, ask the team". Only '
                                   'words a newcomer could not guess: abbreviations, in-house names, words this code uses in an '
                                   'unusual way, and pairs easy to confuse. Never standard programming or business words. Pick '
                                   'from the digest\'s "Words used across names". Fewer is fine; put each unclear one in '
                                   'risks.questions too.'),
    ('overview.modules', 'pairs', 10, '"- <build module or top-level package>: what it holds".'),
    ('overview.start_files', 'pairs', 4, '"- <full file path>: why open it first, in a few words".'),
    ('architecture.summary', 'text', 60, 'How the code is organised and how a request moves through it.'),
    ('architecture.layers', 'pairs', 8, '"- <layer or part of one (controllers, facades, services, repositories, '
                                        'integrations...)>: its job, where it lives (module or package), and the one rule a '
                                        'newcomer must know there (such as what a URL prefix means, or what scopes the data a call '
                                        'sees), in at most 30 words". The pages already draw the request path '
                                        'and list each feature\'s classes and the exceptions: do not repeat them.'),
    ('architecture.cross_cutting', 'pairs', 8, '"- <Security, Transactions, Error handling, Caching, Validation, Events>: how '
                                               'the code does it, gist first, in at most 20 words, naming at most 2 classes".'),
    ('architecture.feature_map', 'pairs', 15, '"- <business capability>: its main classes (controller, service, entity)".'),
    ('architecture.exceptions', 'list', 8, 'Where the code breaks its own pattern: the class, then what is odd, in at most 20 words.'),
    ('data.story', 'list', 6, 'What a newcomer must understand about the stored data, as a story in the order the business works: '
                              'what most records belong to (only if there is such a thing), the main things, how one leads to the next, and what is copied '
                              'rather than linked. One plain sentence per item, at most 25 words, saying what it means for someone '
                              'changing the code when that is not obvious. Name at most 7 entities in all, in backticks. Skip '
                              'translations, settings and lookup lists.'),
    ('flows', 'records', 10, 'The 6-10 most important flows, write paths first, 100-200 words each. Per flow: "Flow: <name>", '
                             '"Trigger: <endpoint or event> -> <Class.method>", "Steps:" then numbered steps as Class.method, '
                             '"Reads: ...", "Writes: ...", "Outside calls: ...", "On failure: ...".'),
    ('risks', 'records', 10, 'Top risks, most impact first. Per risk: "Risk: <what, in a few words>", "Where: <Class.method>", '
                             '"Why: <why it matters, one sentence of at most 25 words>". Unused code is listed separately: mention it only for a risk.'),
    ('risks.questions', 'list', 8, 'Questions for the previous team.'),
    ('controllers', 'pairs', None, '"- Name: what it is for, in at most 15 words", one line per controller. Controllers: {controllers}'),
    ('entities', 'pairs', None, '"- Name: what it represents, in at most 15 words", one line per entity. Entities: {entities}'),
]
KIND = {f: k for f, k, _, _ in FIELDS}
LIMIT = {f: n for f, _, n, _ in FIELDS}
LEAD = {'flows': 'Flow', 'risks': 'Risk'}  # records: the key that starts each one


def parse(text):
    """'=== field ===' blocks -> {field: value}: str (text), list of str (list), list of (key, value) (pairs),
    list of dicts (records, each with its lead under 'name' and numbered lines under the key above them)."""
    raw, cur = {}, None
    for line in text.splitlines():
        m = re.match(r'^===\s*(.+?)\s*===\s*$', line)
        if m:
            cur = m.group(1)
            raw[cur] = []
        elif cur:
            raw[cur].append(line)
    return {f: value(KIND.get(f, 'text'), '\n'.join(lines).strip(), LEAD.get(f)) for f, lines in raw.items()}


def value(kind, body, lead=None):
    bullets = [re.sub(r'^\s*[-*]\s+', '', x).strip() for x in body.splitlines() if re.match(r'^\s*[-*]\s+\S', x)]
    if kind == 'list':
        return bullets
    if kind == 'pairs':
        return [(k.strip().strip('`*'), v.strip()) for k, v in (re.split(r'\s*:\s+|\s+\u2014\s+', b, 1) for b in bullets if
                                                                re.search(r':\s|\s\u2014\s', b)) if v.strip()]
    if kind == 'records':
        out, key = [], None
        for line in body.splitlines():
            s = re.sub(r'^\s*[-*]\s+', '', line).strip()
            m = re.match(r'^\**([A-Z][\w ]{0,24}?)\**:\s*(.*)$', s)
            if m and m.group(1).lower() == lead.lower():
                out.append({'name': m.group(2).strip()})
                key = None
            elif not out:
                continue
            elif m and not re.match(r'^\d+[.)]', s):
                key = m.group(1)
                out[-1][key] = m.group(2).strip()
            elif re.match(r'^\d+[.)]\s+', s) and key:
                out[-1][key] = (out[-1][key] + '\n' + s).strip()
            elif s and key:
                out[-1][key] += ' ' + s
        return out
    return body


def words(v):
    return len((v if isinstance(v, str) else ' '.join(map(str, v))).split())


def problems(ans):
    """-> warnings: fields that are missing, over their limit, or unknown (an answer for an older prompt)."""
    out = [f'unknown field {f} (an answer written for an older prompt?)' for f in ans if f not in KIND]
    for f, kind, limit, _ in FIELDS:
        v = ans.get(f)
        if not v:
            out.append(f'no {f}')
        elif limit and kind == 'text' and words(v) > limit:
            out.append(f'{f} has {words(v)} words (limit {limit})')
        elif limit and kind != 'text' and len(v) > limit:
            out.append(f'{f} has {len(v)} items (limit {limit})')
    return out
