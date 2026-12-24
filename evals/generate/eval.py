"""Are the generated docs right, useful and cheap, against plain Claude writing docs? On the Shopizer example:

- arm "cd": the spring skill's steps as it runs them: extract.py and ask.py (local), one `claude -p` call that reads
  prompt.md and writes answer.md (the skill's subagent step, with its prompt), then docs.py (local). The skill's own
  orchestration turns are not counted.
- arm "plain": `claude -p` asked to write the same seven pages from the code, with Read, Grep, Glob and Write.

--runs generations per arm. Each doc set is scored the same way:
- names: backticked code names in the pages, and how many exist in the source (every part of a dotted name)
- coverage: of the lookup eval's 22 questions, how many have the names a right answer needs somewhere in the pages
- answers: each question asked with `claude -p` in a folder holding only the pages, graded as in the lookup eval

CALLS THE MODEL AND COSTS MONEY (about $30 for the default run on Sonnet). Not a check. Results go to
evals/generate/results/<commit>-<model>.jsonl, one line per generation and per answer; the doc sets stay in the work
folder for reading.

    .venv/Scripts/python evals/generate/eval.py [--model sonnet] [--runs 3] [--only-questions N] [--work DIR] [--repo PATH]
"""
import argparse, json, os, re, shutil, statistics, subprocess, sys, tempfile, threading
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / 'evals' / 'lookup'))
import eval as lk  # noqa: E402  the lookup eval: checkout, prices, grading, request count

PY = sys.executable
PAGES = ['0-overview.md', '1-architecture.md', '2-data-model.md', '3-flows.md', '4-risks.md', '5-api.md', '6-integrations.md']
PLAIN_PROMPT = (
    'Write onboarding docs for the codebase in this folder, for a developer who is new to it, as markdown files in '
    '{out}: ' + ', '.join(PAGES) + '. Cover what it does and who uses it, how a request moves through the code, the '
    'main tables, the key flows step by step, risks and open questions, the API endpoints, and outside systems and '
    'configuration. Cite the classes and methods you describe in backticks. Write nothing outside {out}.')
QA_PREFIX = 'This folder holds the onboarding docs of a codebase (Shopizer); the source code is not here. Answer from the docs: '
SOURCE_EXT = {'.java', '.kt', '.xml', '.properties', '.yml', '.yaml', '.sql', '.json', '.drl'}
NAME = re.compile(r'^[A-Za-z_][\w$]*(\.[A-Za-z_][\w$]*)*(\(\))?$')


def claude(prompt, cwd, tools, model, budget):
    """One `claude -p` run: its result, session, input tokens, cost without caching and billed cost."""
    cmd = [shutil.which('claude'), '-p', prompt, '--model', model, '--output-format', 'json', '--allowedTools', tools,
           '--disallowedTools', 'Bash,PowerShell,Edit,NotebookEdit,WebFetch,WebSearch', '--max-budget-usd', str(budget)]
    env = {k: v for k, v in os.environ.items() if k not in ('ANTHROPIC_API_KEY', 'ANTHROPIC_AUTH_TOKEN')}
    p = subprocess.run(cmd, cwd=cwd, env=env, stdin=subprocess.DEVNULL, capture_output=True, text=True,
                       encoding='utf-8', errors='replace', timeout=3600)
    try:
        out = json.loads(p.stdout)
    except ValueError:
        return {'error': (p.stderr or p.stdout)[-300:]}
    usage = out.get('modelUsage') or {}
    tok = lambda u: u.get('inputTokens', 0) + u.get('cacheReadInputTokens', 0) + u.get('cacheCreationInputTokens', 0)
    nocache = sum(tok(u) * lk.PRICES.get(m, (0, 0))[0] / 1e6 + u.get('outputTokens', 0) * lk.PRICES.get(m, (0, 0))[1] / 1e6
                  for m, u in usage.items())
    reqs, _ = lk.requests_and_hook(out.get('session_id'))
    return {'result': out.get('result') or '', 'session': out.get('session_id'), 'models': sorted(usage),
            'unpriced': [m for m in usage if m not in lk.PRICES], 'requests': reqs,
            'input_tokens': sum(tok(u) for u in usage.values()), 'output_tokens': sum(u.get('outputTokens', 0) for u in usage.values()),
            'nocache_usd': round(nocache, 4), 'billed_usd': out.get('total_cost_usd'),
            'error': out.get('is_error') and (out.get('result') or 'error')[:300] or None}


def generate_cd(repo, out, model):
    work = out / '.work'
    work.mkdir(parents=True, exist_ok=True)
    env = {k: v for k, v in os.environ.items() if k not in ('ANTHROPIC_API_KEY', 'ANTHROPIC_AUTH_TOKEN')}
    run = lambda *a: subprocess.run([PY, '-I', *map(str, a)], env=env, capture_output=True, text=True, encoding='utf-8', check=True)
    run(ROOT / 'codebase_docs' / 'spring' / 'extract.py', repo, '-o', work / 'graph.json')
    ask = run(ROOT / 'codebase_docs' / 'core' / 'ask.py', work / 'graph.json', '--repo', repo, '--max-input', '150000').stdout
    pieces = re.search(r'read prompt\.md in these pieces: (.+)', ask).group(1).strip()
    prompt = (f'Read `{work / "prompt.md"}` in full. Make all these Read calls together, in one step: {pieces}. The file has a '
              'system part and a user part. Follow them exactly and write your whole reply, in the requested format starting '
              f'with the first `===` marker line, to `{work / "answer.md"}`. Read no other file. Reply with one line: done, '
              'or what went wrong.')  # the skill's step 3 prompt (skills/spring/SKILL.md)
    r = claude(prompt, out, 'Read,Write', model, 15)
    if r.get('error'):
        return r
    if not (work / 'answer.md').is_file():
        return {**r, 'error': 'no answer.md written'}
    d = subprocess.run([PY, '-I', str(ROOT / 'codebase_docs' / 'core' / 'docs.py'), str(work / 'graph.json'), '--answer',
                        str(work / 'answer.md'), '-o', str(out)], env=env, capture_output=True, text=True, encoding='utf-8')
    r['docs_py'] = '\n'.join(l for l in d.stdout.splitlines() if 'citations' in l or 'WARNING' in l or 'fields found' in l)[:600]
    return r


def generate_plain(repo, out, model):
    out.mkdir(parents=True, exist_ok=True)
    return claude(PLAIN_PROMPT.format(out=out), repo, 'Read,Grep,Glob,Write', model, 20)


def source_words(repo):
    words = set()
    for p in Path(repo).rglob('*'):
        if p.suffix in SOURCE_EXT and 'codebase-docs' not in p.parts and 'target' not in p.parts and p.is_file():
            words |= set(re.findall(r'[A-Za-z_][\w$]*', p.read_text('utf-8', 'replace')))
    return words


def pages_of(out):
    return sorted(Path(out).glob('*.md')) + sorted(Path(out).glob('reference/*.md'))


def score(out, src, qs):
    """Names cited and found in the source, and question coverage, for one doc set."""
    text = '\n'.join(p.read_text('utf-8', 'replace') for p in pages_of(out))
    text = re.sub(r'\(not found in code\)', '', text)
    names = {s for s in re.findall(r'`([^`\n]+)`', text) if NAME.match(s) and len(s) >= 3 and re.search(r'[A-Z]', s)}
    missing = sorted(n for n in names if not all(part in src for part in re.findall(r'[A-Za-z_][\w$]*', n)))
    return {'pages': len(pages_of(out)), 'chars': len(text), 'names': len(names), 'names_missing': len(missing),
            'missing_sample': missing[:15], 'covered': sum(lk.graded(text, q['need']) for q in qs)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--model', default='sonnet')
    ap.add_argument('--runs', type=int, default=3)
    ap.add_argument('--only-questions', type=int)
    ap.add_argument('--work', help='where the doc sets go (default: a temp folder)')
    ap.add_argument('--repo', help='an existing Shopizer checkout to use')
    ap.add_argument('--jobs', type=int, default=4)
    a = ap.parse_args()
    qs = json.loads((ROOT / 'evals' / 'lookup' / 'questions.json').read_text('utf-8'))
    qa_qs = qs[:a.only_questions]
    commit = lk.git('rev-parse', '--short', 'HEAD')
    dirty = lk.git('status', '--porcelain', '--', 'codebase_docs', 'skills')
    repo = lk.checkout(a.repo)
    work = Path(a.work) if a.work else Path(tempfile.gettempdir()) / 'codebase-docs-eval' / 'generate'
    res = HERE / 'results' / f'{commit}{"-dirty" if dirty else ""}-{a.model}.jsonl'
    res.parent.mkdir(exist_ok=True)
    done = [json.loads(l) for l in res.read_text('utf-8').splitlines()] if res.exists() else []
    ok = [r for r in done if not r.get('error')]
    lock = threading.Lock()
    version = subprocess.run([shutil.which('claude'), '--version'], capture_output=True, text=True).stdout.strip()
    print(f'[gen] plugin {commit}{" (uncommitted changes!)" if dirty else ""}, {version}, model {a.model}, {a.runs} runs per arm, '
          f'{len(qa_qs)} questions on each doc set; doc sets in {work}', flush=True)

    def save(r):
        r.update(commit=commit, dirty=bool(dirty), claude=version, model_arg=a.model)
        with lock:
            with res.open('a', encoding='utf-8') as f:
                f.write(json.dumps(r) + '\n')
            if not r.get("error"):
                ok.append(r)

    src = source_words(repo)
    gens = [(arm, n) for n in range(a.runs) for arm in ('cd', 'plain')
            if not any(r['kind'] == 'gen' and r['arm'] == arm and r['run'] == n for r in ok)]

    def gen(job):
        arm, n = job
        out = work / f'{arm}-{n}'
        if out.exists():
            shutil.rmtree(out)
        try:
            r = (generate_cd if arm == 'cd' else generate_plain)(repo, out, a.model)
        except Exception as e:  # noqa: BLE001 - one failed generation must not stop the others
            r = {'error': f'{type(e).__name__}: {e}'[:300]}
        r = {'kind': 'gen', 'arm': arm, 'run': n, 'out': str(out), **r}
        if not r.get('error'):
            r.update(score(out, src, qs))
            if r['pages'] < 7:
                r['warning'] = f"only {r['pages']} pages written"
        save(r)
        print(f"[gen] {arm}-{n}: " + (f"ERROR {r['error']}" if r.get('error') else
              f"{r['requests']} req, {r['input_tokens']:,} in, {r['output_tokens']:,} out, ${r['billed_usd']:.3f} billed; "
              f"{r['pages']} pages, {r['chars']:,} chars; {r['names']} names, {r['names_missing']} not in source; "
              f"{r['covered']}/{len(qs)} questions covered {r.get('warning', '')}"), flush=True)

    with ThreadPoolExecutor(min(a.jobs, 3)) as ex:
        list(ex.map(gen, gens))

    sets = [r for r in ok if r['kind'] == 'gen']
    qa = [(r['arm'], r['run'], qi) for r in sets for qi in range(len(qa_qs))
          if not any(x['kind'] == 'qa' and (x['arm'], x['run'], x['q']) == (r['arm'], r['run'], qi) for x in ok)]
    for r in sets:  # only the pages, so the answers come from the docs and nothing else
        d = work / 'qa' / f"{r['arm']}-{r['run']}"
        if not d.exists():
            (d / 'reference').mkdir(parents=True)
            for p in pages_of(r['out']):
                shutil.copy(p, d / p.relative_to(r['out']))

    def ask(job):
        arm, n, qi = job
        r = claude(QA_PREFIX + qa_qs[qi]['q'], work / 'qa' / f'{arm}-{n}', 'Read,Grep,Glob', a.model, 3)
        r = {'kind': 'qa', 'arm': arm, 'run': n, 'q': qi, **{k: v for k, v in r.items() if k != 'result'},
             'answer': r.get('result', '')[:6000], 'correct': lk.graded(r.get('result', ''), qa_qs[qi]['need'])}
        save(r)
        print(f"[qa] {arm}-{n} q{qi}: " + (f"ERROR {r['error'][:100]}" if r.get('error') else
              f"{r['requests']} req, ${r['billed_usd']:.3f}, {'right' if r['correct'] else 'WRONG'}"), flush=True)

    with ThreadPoolExecutor(a.jobs) as ex:
        list(ex.map(ask, qa))

    print('\n'.join(summary(ok, qs, qa_qs)))


def summary(rows, qs, qa_qs):
    out = []
    mean = lambda rs, k: statistics.mean(r[k] for r in rs) if rs else float('nan')
    for arm in ('cd', 'plain'):
        g = [r for r in rows if r['kind'] == 'gen' and r['arm'] == arm]
        q = [r for r in rows if r['kind'] == 'qa' and r['arm'] == arm and r['q'] < len(qa_qs)]
        for r in q:
            r['correct'] = lk.graded(r.get('answer', ''), qa_qs[r['q']]['need'])
        if not g:
            continue
        for r in g:  # coverage again with the current answer keys, from the doc set when it is still there
            if Path(r['out']).is_dir():
                text = '\n'.join(p.read_text('utf-8', 'replace') for p in pages_of(r['out']))
                r['covered'] = sum(lk.graded(text, x['need']) for x in qs)
        out.append(f"{arm:5}: {len(g)} generations: requests {mean(g, 'requests'):.1f}, input {mean(g, 'input_tokens'):,.0f}, "
                   f"output {mean(g, 'output_tokens'):,.0f}, no-cache ${mean(g, 'nocache_usd'):.2f}, billed ${mean(g, 'billed_usd'):.2f}; "
                   f"names {mean(g, 'names'):.0f}, not in source {sum(r['names_missing'] for r in g) / max(1, sum(r['names'] for r in g)):.1%}; "
                   f"coverage {mean(g, 'covered'):.1f}/{len(qs)}")
        if q:
            out.append(f"       answers from the docs alone: {sum(r['correct'] for r in q)}/{len(q)} right, requests "
                       f"{mean(q, 'requests'):.1f}, no-cache ${mean(q, 'nocache_usd'):.3f}, billed ${mean(q, 'billed_usd'):.3f} a question")
    errs = [r for r in rows if r.get('error')]
    if errs:
        out.append(f'!! {len(errs)} failed runs left out')
    return out


if __name__ == '__main__':
    sys.exit(main())
