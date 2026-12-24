"""What the lookup hook saves on real questions: each question in questions.json is asked with `claude -p` in a
Shopizer checkout that has the example docs, with this plugin loaded (arm "on": the hook adds the lookup to the
question) and without it (arm "off": plain Claude Code, searching the code), --runs times each. The rest of the
setup is whatever this machine's Claude Code loads, the same in both arms.

Per run it records: requests sent, input tokens (fresh + cache write + cache read), what that input would cost
without prompt caching, what Claude Code billed (with caching), and whether the answer names the classes the
question needs (a grading proxy: right names, not a judged answer).

CALLS THE MODEL AND COSTS MONEY (a few dollars a run of the full set on Sonnet). Not a check: never run it from a
selfcheck. Results go to evals/lookup/results/<commit>-<model>.jsonl, one line per run, and a summary to stdout.

    .venv/Scripts/python evals/lookup/eval.py [--model sonnet] [--runs 3] [--jobs 4] [--only 2] [--repo PATH]
"""
import argparse, glob, json, shutil, statistics, subprocess, sys, tempfile, threading
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
EXAMPLE = ROOT / 'examples' / 'shopizer'
# $ per million tokens: (input, output). Anthropic API list prices; input here is every input token, uncached.
PRICES = {'claude-sonnet-5-6': (2, 10), 'claude-sonnet-5-5': (2, 10), 'claude-sonnet-5': (2, 10),
          'claude-opus-5-6': (4, 20), 'claude-opus-5-5': (4, 20), 'claude-haiku-5-5': (0.1, 0.5),
          'claude-haiku-4-5': (1, 5)}
HOOK_MARK = '[codebase-docs] Local lookup'
TOOLS = ['--allowedTools', 'Read,Grep,Glob', '--disallowedTools',
         'Bash,PowerShell,Edit,Write,NotebookEdit,WebFetch,WebSearch']


def git(*a, cwd=ROOT):
    return subprocess.run(['git', *a], cwd=cwd, capture_output=True, text=True, check=True).stdout.strip()


def checkout(repo):
    """A Shopizer checkout at the example's commit with the example's codebase-docs/ in it."""
    src = dict(l.split(': ', 1) for l in (EXAMPLE / 'SOURCE').read_text().splitlines() if ': ' in l)
    repo = Path(repo) if repo else Path(tempfile.gettempdir()) / 'codebase-docs-eval' / 'shopizer'
    if not (repo / '.git').is_dir():
        repo.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(['git', 'clone', '-q', src['repo'], str(repo)], check=True)
    subprocess.run(['git', 'checkout', '-q', src['commit']], cwd=repo, check=True)
    if not (repo / 'codebase-docs' / '.work' / 'graph.json').is_file():
        shutil.copytree(EXAMPLE / 'codebase-docs', repo / 'codebase-docs', dirs_exist_ok=True)
    return repo


def session_file(sid):
    hits = glob.glob(str(Path.home() / '.claude' / 'projects' / '*' / f'{sid}.jsonl'))
    return Path(hits[0]) if hits else None


def requests_and_hook(sid):
    """Requests the main conversation sent (subagents' are in their own files), and what the hook added: 'inline',
    'file' (over Claude Code's size limit, saved to a file the model must read) or None."""
    f = session_file(sid)
    if not f:
        return None, None
    ids, hook = set(), None
    for line in f.read_text(encoding='utf-8', errors='replace').splitlines():
        try:
            e = json.loads(line)
        except ValueError:
            continue
        att = e.get('attachment') or {}
        if e.get('type') == 'attachment' and att.get('hookEvent') == 'UserPromptSubmit':
            content = str(att.get('content') or att.get('additionalContext') or att)
            if HOOK_MARK in content:
                hook = 'inline'
            elif '<persisted-output' in content and 'codebase-docs' in content:
                hook = 'file'
        if e.get('type') == 'assistant' and (e.get('message') or {}).get('usage'):
            ids.add(e.get('requestId') or e['message'].get('id'))
    return len(ids), hook


def graded(answer, need):
    a = answer.lower()
    return all(any(n.lower() in a for n in group) for group in need)


def once(repo, model, arm, qi, q, run):
    plugin = ['--plugin-dir', str(ROOT)] if arm == 'on' else []
    cmd = [shutil.which('claude'), '-p', q['q'], '--model', model, '--output-format', 'json', *plugin, *TOOLS]
    p = subprocess.run(cmd, cwd=repo, stdin=subprocess.DEVNULL, capture_output=True, text=True,
                       encoding='utf-8', errors='replace', timeout=1200)
    rec = {'q': qi, 'arm': arm, 'run': run}
    try:
        out = json.loads(p.stdout)
    except ValueError:
        return {**rec, 'error': (p.stderr or p.stdout)[-300:]}
    usage = out.get('modelUsage') or {}
    tokens = sum(u.get('inputTokens', 0) + u.get('cacheReadInputTokens', 0) + u.get('cacheCreationInputTokens', 0)
                 for u in usage.values())
    nocache, unknown = 0.0, [m for m in usage if m not in PRICES]
    for m, u in usage.items():
        pin, pout = PRICES.get(m, (0, 0))
        nocache += (u.get('inputTokens', 0) + u.get('cacheReadInputTokens', 0) + u.get('cacheCreationInputTokens', 0)) \
            * pin / 1e6 + u.get('outputTokens', 0) * pout / 1e6
    reqs, hooked = requests_and_hook(out.get('session_id'))
    return {**rec, 'session': out.get('session_id'), 'models': sorted(usage), 'requests': reqs, 'hook': hooked, 'input_tokens': tokens,
            'nocache_usd': round(nocache, 5), 'billed_usd': out.get('total_cost_usd'),
            'answer': (out.get('result') or '')[:6000], 'correct': graded(out.get('result') or '', q['need']), 'unpriced': unknown,
            'error': out.get('is_error') and (out.get('result') or 'error')[:300] or None}


def summary(rows, qs):
    """Means per arm. Grades again from the stored answers, so a fixed answer key needs no new runs."""
    lines = []
    rows = [{**r, 'correct': graded(r.get('answer') or '', qs[r['q']]['need'])} for r in rows if r['q'] < len(qs)]
    by = {arm: [r for r in rows if r['arm'] == arm and not r.get('error')] for arm in ('on', 'off')}
    stat = {}
    for arm, rs in by.items():
        if not rs:
            continue
        mean = lambda k: statistics.mean(r[k] for r in rs if r.get(k) is not None)
        stat[arm] = {k: mean(k) for k in ('requests', 'input_tokens', 'nocache_usd', 'billed_usd')}
        stat[arm]['correct'] = sum(r['correct'] for r in rs) / len(rs)
        stat[arm]['n'] = len(rs)
        lines.append(f"hook {arm:3}: n={len(rs)}  correct {stat[arm]['correct']:.0%}  requests {stat[arm]['requests']:.2f}"
                     f"  input {stat[arm]['input_tokens']:,.0f}  no-cache ${stat[arm]['nocache_usd']:.4f}"
                     f"  billed ${stat[arm]['billed_usd']:.4f}  (means per question)")
    if 'on' in stat and 'off' in stat:
        for k, name in (('nocache_usd', 'without caching'), ('billed_usd', 'with caching (billed)')):
            lines.append(f"saved {name}: {1 - stat['on'][k] / stat['off'][k]:.0%}")
    errs = [r for r in rows if r.get('error')]
    if errs:
        lines.append(f"!! {len(errs)} runs failed and are left out: {errs[0]['error'][:200]}")
    return lines, stat


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--model', default='sonnet')
    ap.add_argument('--runs', type=int, default=3)
    ap.add_argument('--jobs', type=int, default=4)
    ap.add_argument('--only', type=int, help='first N questions (a trial)')
    ap.add_argument('--repo', help='an existing Shopizer checkout to use')
    a = ap.parse_args()
    qs = json.loads((HERE / 'questions.json').read_text(encoding='utf-8'))[:a.only]
    commit = git('rev-parse', '--short', 'HEAD')
    dirty = git('status', '--porcelain', '--', 'codebase_docs', 'hooks', 'skills')
    repo = checkout(a.repo)
    out = HERE / 'results' / f'{commit}{"-dirty" if dirty else ""}-{a.model}.jsonl'
    out.parent.mkdir(exist_ok=True)
    done = [json.loads(l) for l in out.read_text().splitlines()] if out.exists() else []
    have = {(r['q'], r['arm'], r['run']) for r in done if not r.get('error')}
    jobs = [(qi, arm, run) for run in range(a.runs) for qi in range(len(qs)) for arm in ('on', 'off')
            if (qi, arm, run) not in have]
    version = subprocess.run([shutil.which('claude'), '--version'], capture_output=True, text=True).stdout.strip()
    print(f'[eval] plugin {commit}{" (uncommitted changes!)" if dirty else ""}, {version}, model {a.model}, '
          f'{len(qs)} questions x 2 arms x {a.runs} runs: {len(jobs)} to run, {len(have)} already in {out.name}')
    lock, rows = threading.Lock(), [r for r in done if not r.get('error')]

    def go(job):
        qi, arm, run = job
        try:
            r = once(repo, a.model, arm, qi, qs[qi], run)
        except subprocess.TimeoutExpired:
            r = {'q': qi, 'arm': arm, 'run': run, 'error': 'timeout'}
        r.update(commit=commit, dirty=bool(dirty), claude=version, model_arg=a.model)
        with lock:
            with out.open('a', encoding='utf-8') as f:
                f.write(json.dumps(r) + '\n')
            rows.append(r)
            warn = ''
            if not r.get('error') and r['hook'] != ('inline' if arm == 'on' else None):
                warn = f"  !! hook output: {r['hook']}"  # on: inline expected; off: none
            if r.get('unpriced'):
                warn += f"  !! no price for {r['unpriced']}"
            print(f"[eval] {len(rows)}/{len(have) + len(jobs)} q{qi} {arm} run{run}: "
                  + (f"ERROR {r['error'][:120]}" if r.get('error') else
                     f"{r['requests']} req, {r['input_tokens']:,} in, ${r['billed_usd']:.4f} billed, "
                     f"{'right' if r['correct'] else 'WRONG'}") + warn, flush=True)

    with ThreadPoolExecutor(a.jobs) as ex:
        list(ex.map(go, jobs))
    lines, _ = summary(rows, qs)
    print('\n'.join(lines))


if __name__ == '__main__':
    sys.exit(main())
