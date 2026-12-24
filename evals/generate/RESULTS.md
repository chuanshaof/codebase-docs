# Generation eval results

`eval.py` generates the docs for the Shopizer example with codebase-docs (the spring skill's steps: local analysis, one
model call, local page build) and with plain Claude asked to write the same seven pages from the code, then scores
each doc set the same way. Each run's record is in `results/`, named by the plugin commit it ran on. Newest first.

## 2026-12-24, commit a7fec92

- Claude Code 2.1.358, model `sonnet` (claude-sonnet-5-6), Shopizer at 6a4a0a65 (1,204 Java files)
- 3 generations per arm; the 22 questions of `evals/lookup/questions.json` asked of each doc set (132 answers).
  No run failed. Data: `results/a7fec92-sonnet.jsonl`
- codebase-docs: `--max-input 150000`, the call made with `claude -p` and the skill's subagent prompt (the skill's own
  orchestration turns are not counted). Plain: Read, Grep, Glob and Write, prompt in `eval.py`.

| Means per generation | codebase-docs | Plain Claude |
|---|---|---|
| Requests | 3.0 | 20.3 |
| Input tokens | 698k | 3,866k |
| Output tokens | 17k | 45k |
| Cost without prompt caching (Sonnet list prices) | **$1.57** | **$8.18** |
| Billed by Claude Code (with prompt caching) | $1.52 | $1.88 |
| Pages, characters | 9 pages, 360k | 7 pages, 38k |
| Code names cited in backticks | 1,218 | 267 |
| Of those, not found in the source | 1 (the file name `README.md`) | 3 (`ROLE_AUTH`, built from `ROLE_` and a constant; `GUD`, a shorthand the page defines; `README.md`) |
| Questions whose key code the docs name | 22/22 | 21.7/22 |

| Means per question, answered from the docs alone (no source) | codebase-docs docs | Plain Claude docs |
|---|---|---|
| Answers right | 66/66 | 66/66 |
| Requests | 4.2 | 3.0 |
| Cost without prompt caching | $0.353 | $0.221 |
| Billed with prompt caching | $0.161 | $0.121 |

What it shows:

- Generating costs a fifth as much without prompt caching ($1.57 against $8.18): codebase-docs sends one prompt the
  scripts built; plain Claude explores the code over about 20 requests, each resending everything read so far.
  With caching the bills are close ($1.52 against $1.88), and every codebase-docs run cost the same within 2%;
  plain runs ranged from 19 to 22 requests.
- Neither invented code names. codebase-docs cites 4.5 times as many, because its tables list every endpoint and
  entity; plain Claude's pages are a tenth the size.
- Both doc sets answered all 22 questions with the right code named. With grading by name, this eval cannot tell the
  two apart on answer quality.
- Answering from codebase-docs' pages costs more per question (4.2 requests against 3.0, $0.35 against $0.22
  without caching): its pages are ten times longer, so finding the answer takes more reading. With the hook in the
  repo (`evals/lookup/RESULTS.md`), a question costs $0.42 without caching, the source included.

How it was graded: names, as in the lookup eval. Several keys were too narrow for answers from docs alone (a route
or `?store=` in place of a class name, `AuthenticateUserApi` and `DefaultEmailSenderImpl` in place of the keys'
classes); they were widened after reading those answers (questions 2, 10, 13, 16), and all answers and both lookup
runs were graded again (the lookup results did not change). Not measured: whether the explanations are right beyond
the names, and how readable the pages are. The doc sets were kept outside the repo for reading.
