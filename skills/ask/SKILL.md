---
name: ask
description: Answer a question about a codebase that already has codebase-docs output (a folder holding `.work/graph.json`, default `<repo>/codebase-docs/`), from the generated docs and graph instead of searching the code. Use for any follow-up question about how that code works, where something happens or what calls what, also without /codebase-docs:ask. Pass the user's whole question as the argument, with any names from earlier in the conversation written out: the skill runs in a fresh context and sees nothing else.
context: fork
---

# Answer from the codebase docs

The question: **$ARGUMENTS**

You run in a fresh context: the conversation before this is not here, so the question above is all you know. If it
is empty or refers to something you cannot see ("that class", "the one above"), reply only: `Ask again with the
names written out: this skill does not see the conversation.`

Answer it from what the docs run already worked out: a local lookup in `graph.json`, the pages it points to, and only
the source lines it names. Do not search or read the codebase beyond that; the point is to answer with a few small
reads.

## 1. Find the docs

Find `.work/graph.json` under the current folder (Glob `**/.work/graph.json`). None: reply only `No codebase docs
here. Run /codebase-docs:spring or /codebase-docs:java-lambda first.` Several: take the one whose folder or repo name
the question names, else the one nearest the current folder, and name it in your answer. `<out>` below is the folder
that holds `.work/`; the repo root is the folder holding `<out>` unless the lookup's paths say otherwise.

## 2. Look up (free, local)

```sh
PY=$(sh "${CLAUDE_PLUGIN_ROOT}/skills/spring/setup.sh" "${CLAUDE_PLUGIN_ROOT}")
"$PY" -I "${CLAUDE_PLUGIN_ROOT}/codebase_docs/core/lookup.py" "<out>/.work/graph.json" "<the question>"
```
Shell variables do not survive between commands: write out the python path `setup.sh` printed in place of `$PY` (on
Git Bash, a leading `/c/` as `C:/`).

It prints the matching classes, best first: file, the doc pages that mention each (`page:line`), and per method its
line range, callers and calls. If it warns that a word matches no name and the word is an abbreviation or synonym
you can spell out (acct, pwd, signup), run it once more with the words the code would use. If it still matches
nothing, look for the term in `<out>/0-overview.md` (its key terms) once, then stop looking.

## 3. Read only what the lookup names

- The doc page lines it lists for the top classes: about 40 lines around each, at most 3 pages.
- Source: only the method line ranges your answer depends on, at most 5 ranges, each read with offset and limit, not
  the whole file. Read source when the answer turns on what a method does inside (a condition, a value, an order of
  steps), which the graph does not hold.
- No Grep or Glob over the codebase, no other files. If the answer needs more than this, say so and name what to read
  next instead of reading it.

## 4. Answer

Short, plain words, for someone new to the code. Name each class and method you rely on with `file:line`. Say what
came from the graph (calls, entry points, tables) and what from reading source. Say what you could not see: a
question word the lookup could not match, a class the lookup cut, wiring the analysis cannot see (reflection,
runtime config, framework magic). If the lookup says the graph is from a different commit than the checkout
(`git -C <repo root> rev-parse HEAD`), say line numbers may have moved and the docs may be stale.
