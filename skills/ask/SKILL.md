---
name: ask
description: Answer a question about a codebase that has codebase-docs output (a folder holding `.work/graph.json`, default `<repo>/codebase-docs/`) from the docs and a local graph lookup, instead of searching the code. Use for follow-up questions about how that code works, where something happens or what calls what, when the prompt does not already carry a "[codebase-docs] Local lookup" block (the plugin's hook adds one for questions asked in the repo), or when asked for /codebase-docs:ask.
---

# Answer from the codebase docs

The question: **$ARGUMENTS** (empty: the user's last question).

Without prompt caching, every turn resends the whole context: the user's setup, the conversation and every file read
so far. So answer in as few turns as you can: one lookup, then the answer. Do not search the codebase.

## 1. Look up (free, local), in one command

If the prompt already has a "[codebase-docs] Local lookup" block, skip to step 2: the plugin's hook ran this lookup.
It does so for questions asked in a repo whose docs are in `<repo>/codebase-docs/`, and for `/codebase-docs:ask`.

Find the docs folder: `<repo>/codebase-docs/` by default, or the folder the user named; it holds `.work/graph.json`.
None: reply only `No codebase docs here. Run /codebase-docs:spring or /codebase-docs:java-lambda first.`

```sh
PY=$(sh "${CLAUDE_PLUGIN_ROOT}/skills/spring/setup.sh" "${CLAUDE_PLUGIN_ROOT}") && "$PY" -I "${CLAUDE_PLUGIN_ROOT}/codebase_docs/core/lookup.py" "<out>/.work/graph.json" "<the question>"
```
Run it as one command, so the Python path stays set. Pass `--repo <root>` if the code is not in the folder holding
`<out>`.

It prints the matching classes, best first (file, the doc pages that mention each, and per method its line range,
callers and calls), then the source of the methods the question names. Weak matches are listed by name only.

## 2. Answer

Answer from the lookup and its source excerpts. Read more only when they do not answer the question, and then only
the lines it names (a method range, a doc page line), in one turn of parallel reads, not one file at a time.

Short, plain words, for someone new to the code. Name each class and method you rely on with `file:line`. Say what
came from the graph (calls, entry points, tables) and what from source. Say what you could not see: a question word
the lookup matched to no name (it warns; spell out an abbreviation and run the lookup once more), wiring the analysis
cannot see (reflection, runtime config, framework magic), and a graph from another commit than the checkout, which
the lookup's first line names.
