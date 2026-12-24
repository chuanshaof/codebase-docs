# Lookup hook eval results

`eval.py` asks each question in `questions.json` with `claude -p` in a Shopizer checkout that has the example docs,
with this plugin loaded (hook on) and without it (plain Claude Code), and records requests, input tokens, cost and
whether the answer names the code the question is about. Each run's record, answer included, is in `results/`, named
by the plugin commit it ran on. Newest first.

Answer keys: questions 2, 10, 13 and 16 were widened later, for the generation eval (`evals/generate/RESULTS.md`);
graded again with them, both runs below keep the same results.

## 2026-12-24, commit 8b8809f

- Plugin: commit 8b8809f. Since 3e0f946: the hook adds the docs section the question is about and whole methods
  (not 40 lines), and reads the docs pages once (the lookup took 3 to 8 seconds on Shopizer, now 0.4 to 2.7)
- Same setup as the run below: Claude Code 2.1.358, `sonnet` (claude-sonnet-5-6), Shopizer at 6a4a0a65, the same 22
  questions, 3 runs each, Read/Grep/Glob only. 132 runs, none failed. Data: `results/8b8809f-sonnet.jsonl`

| Means per question | Hook on | Hook off (no plugin) | Saved | Saved at 3e0f946 |
|---|---|---|---|---|
| Answers right | 66/66 | 66/66 | | |
| Requests | 4.18 | 5.23 | 20% | 8% |
| Input tokens | 194,546 | 257,990 | 25% | 4% |
| Cost without prompt caching (Sonnet list prices) | $0.418 | $0.553 | 24% | 4% |
| Billed by Claude Code (with prompt caching) | $0.140 | $0.178 | 21% | 10% |

What it shows:

- The docs section and whole methods cut a fifth of the requests. 8 of 66 hook runs answered in 1 or 2 requests;
  none did before. Where a flow in `3-flows.md` matches the question the saving is large (shipping quotes 87%, add to
  cart 88%); where none matches it stays small or negative (from -27% to +36% per question).
- No hook run timed out.
- Grading: the key of question 15 was widened after this run (a right answer named `OrderFacadeImpl` and the route,
  not `OrderStatus`); both runs were graded again with it.

## 2026-12-24, commit 3e0f946

- Plugin: commit 3e0f946 (0.8.1 plus the fix that keeps the hook's output under 10,000 characters)
- Claude Code 2.1.358, model `sonnet` (claude-sonnet-5-6), 4 runs at a time
- Repo: Shopizer at 6a4a0a65, docs from `examples/shopizer`
- 22 questions x 2 arms x 3 runs = 132 runs, none failed. Data: `results/3e0f946-sonnet.jsonl`
- Tools allowed: Read, Grep, Glob (no shell, no edits). The rest of the setup was this machine's own (two plugins
  with prompt hooks), the same in both arms.

| Means per question | Hook on | Hook off (no plugin) | Saved |
|---|---|---|---|
| Answers right | 66/66 | 66/66 | |
| Requests | 5.00 | 5.44 | 8% |
| Input tokens | 256,318 | 265,384 | 4% |
| Cost without prompt caching (Sonnet list prices) | $0.549 | $0.569 | 4% |
| Billed by Claude Code (with prompt caching) | $0.178 | $0.199 | 10% |

What it shows:

- Sonnet reads the source even when the hook hands it the lookup, so the hook saves under half a request a
  question. The one-question Haiku demo in the README (5 requests to 1) does not carry over to Sonnet.
- Per question the saving runs from 36% fewer tokens to 35% more. In single runs the model's own variation is
  bigger than the hook's effect.
- One hook run of 66 timed out (Claude Code's 10-second hook limit) and added nothing. Alone, the lookup takes 3 to 8
  seconds on this 11.5 MB graph, so on a slower machine or a bigger repo it will time out more often.
- Before this run the hook's output went over Claude Code's 10,000-character limit on 11 of the 22 questions, and the
  model then spent a request reading it from a file. Fixed in 3e0f946.

How it was graded: each question lists names (a class, method or file) that a right answer must mention. Some keys
were too narrow at first and marked right answers wrong (they named `caculateOrder`, the code's spelling, or
`OrderServiceImpl.process`). The keys of questions 0 to 3 were widened after a 2-question trial, before this run; the
key of question 18 after it, from the stored answers, which were graded again. No run was repeated. Grading by name
is a proxy: it does not check that the explanation around the names is right.
