---
name: java-lambda
description: Generate onboarding docs for an inherited repo of AWS Lambda functions written in Java or Kotlin (Maven or Gradle; SAM, CloudFormation, Serverless, Terraform or CDK): each function's handler, trigger event, the tables and AWS services it reaches, data model, flows, risks, with diagrams. Use when the user wants to understand, document or take over Java Lambda functions, or asks for /codebase-docs:java-lambda. For a Spring service use /codebase-docs:spring; for Lambdas in Python or Node this skill does not apply.
---

# Java Lambda codebase docs

Turns a repo of Java or Kotlin AWS Lambda functions into numbered, linked markdown docs. Handlers are found from the
code (`RequestHandler`, `RequestStreamHandler`) and from the deploy config (`Handler:` in SAM/CloudFormation,
`handler:` in serverless.yml, `handler =` in Terraform, `.handler("...")` in CDK), which also gives each its function
name. Scripts do the analysis: they parse the code
(nothing is built or run) and write every table and diagram. One model call, made by a fresh subagent, writes the
explanations. Config values are never read, only key names (plus the database type from a connection string, and the
allowed values of a deploy-template switch).

**Input:** `$ARGUMENTS` = one or more repo paths (several repos = one system, linked by HTTP calls and message topics),
optionally `-o <folder>`. No path given: use the current folder if it has `pom.xml`, `build.gradle` or
`build.gradle.kts`, else ask for the path. Before step 1, check the runtime: if the deploy config names only
non-Java runtimes (`Runtime: python3.12`, `nodejs20.x`) or the repo has no `.java`/`.kt` files, stop and tell the user
this skill reads Java and Kotlin only.

**Output folder:** `-o` if given, else `<first repo>/codebase-docs/`. Everything the run writes goes in that one folder:
the docs for people straight in it (`0-overview.md` ... `6-integrations.md`, `reference/`), and the working files
(`graph.json`, digest, `prompt.md`, `answer.md`, `citations.md`) out of sight in `<out>/.work/`. Write nothing else in
the repo. A new folder gets its own `.gitignore` (step 2), so nothing in it is committed by accident: `prompt.md` holds
source excerpts. If the top of `<out>` holds files from an older version of this skill (a `docs/` folder, `graph.json`,
`digest-*.md`, `prompt.md`, `answer.md`, `citations.md`), name them to the user as stale and ask before deleting them.

Run these steps in order. Tell the user one line per step. Stop and report on any ERROR line.
Never edit, commit or push the plugin's own files (`${CLAUDE_PLUGIN_ROOT}`): if the tool looks wrong (a crash, a real
name flagged as not found), say what and where, and leave the fix to its maintainers.

## 1. Python

```sh
PY=$(sh "${CLAUDE_PLUGIN_ROOT}/skills/spring/setup.sh" "${CLAUDE_PLUGIN_ROOT}")   # one setup for every stack
```
The first run creates a virtualenv and installs tree-sitter (about a minute). On failure, show its ERROR line; do not
install anything globally. Shell variables do not survive between commands: in the steps below, write out the python
path `setup.sh` printed in place of `$PY`, and `${CLAUDE_PLUGIN_ROOT}/codebase_docs` in place of `$J` (on Git Bash, write a
leading `/c/` as `C:/`).

## 2. Analyze (free, local)

```sh
[ -d "<out>" ] || { mkdir -p "<out>" && printf '*\n' > "<out>/.gitignore"; }   # new folder: git ignores all of it
"$PY" -I "$J/java_lambda/extract.py" <repo> [<repo2> ...] -o "<out>/.work/graph.json"
ANTHROPIC_API_KEY= ANTHROPIC_AUTH_TOKEN= "$PY" -I "$J/core/ask.py" "<out>/.work/graph.json" --repo <first repo>  # dry run
```
The dry run writes `<out>/.work/prompt.md` and sends nothing. Keep the two empty variables in front of it, here and
on a rerun: with an API key set, `ask.py` sends the prompt to the API to count its tokens, and the plugin's Python has
no API client, so it would stop with `ModuleNotFoundError`.
Relay what extract prints: files, types, entry points, call resolution rate. Warn loudly if it finds no entry points
or the resolution rate is under 80%: the docs will be thin. If it warns that classes are defined more than once, the
repo holds copies of one app (variants, old versions): show the folders it names and ask which one to analyse, then
rerun on that folder only. Relay any line about Lambda handlers named in the deploy
config but not found in the code (renamed or removed functions), and any NOTE about handlers outside this code
(another language, or a framework adapter such as Spring Cloud Function's `FunctionInvoker`).

If ask prints an `input` over 100,000 tokens, run it again with `--digest-tokens 40000 --source-tokens 12000`. The
subagent in step 3 reads `prompt.md` into its own context, and a larger prompt does not fit there whole. Tell the user
the digest was cut: the docs cover the most connected flows and types, and the tables in step 4 still list
everything.

## 3. Write the explanations (one subagent)

Tell the user first: `<out>/.work/prompt.md` holds a digest and source excerpts of their code, and the subagent sends it to
the model, as any Claude Code session reading that code would.

Start one subagent (Agent tool, `general-purpose`, no `model` argument: it runs on this session's model), with only
this prompt:

> Read `<out>/.work/prompt.md` in full. It has a system part and a user part. Follow them exactly and write your whole reply,
> in the requested format starting with the first `===` marker line, to `<out>/.work/answer.md`. Read no other file. Reply
> with one line: done, or what went wrong.

Do not add your own summary of the code to that prompt: the subagent must work from `prompt.md` alone.

## 4. Build the docs (free, local)

```sh
"$PY" -I "$J/core/docs.py" "<out>/.work/graph.json" --answer "<out>/.work/answer.md" -o "<out>"
```
Relay the `answer fields found` and `citations` lines, and any `WARNING: answer:` line (fields missing or too long). Names the model cited that are not in the code are marked
"(not found in code)" in the docs and listed in `<out>/.work/citations.md`: name them to the user.

## 5. Report

Give the user:
- `<out>/0-overview.md`: start there. Read 0-4 in order (overview, architecture, data model, flows, risks); look
  up in 5-api, 6-integrations and `reference/`. `.work/` holds the tool's working files, not for reading.
- The folder is ignored by git. To commit the docs on purpose: `git add -f "<out>/[0-9]-*.md" "<out>/reference"` (only
  the pages, in any shell), or delete `<out>/.gitignore` (everything, working files included). An existing folder is never
  given a new `.gitignore`, so that choice stays.
- Diagrams are Mermaid: GitHub and GitLab draw them; VS Code needs a Mermaid preview extension.
- Follow-up questions: ask them in plain words, or with `/codebase-docs:ask <question>`. Each is answered in a fresh
  context from the docs, a local lookup in `.work/graph.json` and the few source lines it names, so the conversation is
  not sent again and the code is not searched. Write names out in the question: the answer sees nothing else.
- What the analysis cannot see: event sources and IAM wired outside the repo, environment variable values (names of
  queues, buckets, topics set at deploy time), reflection, and functions in other repos. Tables can miss these.
