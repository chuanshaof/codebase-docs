# Contributing

codebase-docs turns a codebase someone has inherited into onboarding docs. It is one Claude Code
plugin with one skill per stack (today: `/codebase-docs:spring`, `/codebase-docs:java-lambda`). This guide says where a change
goes, how to add a stack, and what every change must keep true.

## How to contribute

- **A bug or a wrong page:** open an [issue](https://github.com/chuanshaof/codebase-docs/issues). Say which skill,
  and paste what `extract.py` printed and the `ERROR:` or `WARNING:` lines. Point at a public repo that shows it if
  you can. Never paste code, `prompt.md` or generated docs from a private codebase: they hold its source.
- **An idea or a new stack:** open an issue first, so the design can be agreed before the work.
- **A code change:** fork, branch, make one change per commit (see [Commits and releases](#commits-and-releases)),
  run every selfcheck ([Testing](#testing)), and open a pull request that says what changed and how you checked it.
  Coding agents also read [AGENTS.md](AGENTS.md).

## Rules every change keeps

- **Local first, one model call.** Parsing, the graph, the digest and the docs are made by scripts,
  locally, for free. The model is called once per run, with a budgeted prompt: in a skill, by one
  subagent that reads only `prompt.md`; from the command line, by `ask.py --send`. No agent loops, no
  exploring the code, no second call to "fix up" the first. Follow-up questions after a run are answered the
  same way: `hooks/lookup.sh` runs `lookup.py` before the model's turn and adds the result to the prompt, so the
  model answers in one request instead of searching. One prompt becomes one request per tool step, and without
  prompt caching each request resends the user's whole context, so a change here is measured in requests.
- **Nothing is built or run.** Analysis reads source files only. A repo that does not compile must
  still give a (partial) graph.
- **Config values are never read**, only key names. Secrets must not be able to reach the prompt. Three exceptions,
  each kept only as a name: a Lambda `handler` value in deploy config, matched against the classes in the code (only a
  match is kept); a database connection string or driver class, of which only the database type is kept (MySQL,
  H2...), never a host, user or password; and a deploy-template parameter with allowed values (a deployment switch such
  as `Audience: public | internal`), of which the allowed values, resource and variable names and the mapping name
  are kept, never network ids or other values.
- **Facts come from the graph, prose from the model.** Tables, lists and diagrams in the docs are
  made from `graph.json`. The model writes explanations only, and every name it cites is checked
  against the graph (`core/cite.py`).
- **The model supplies content; the scripts own the layout.** The answer is a set of labelled fields
  (`core/answer.py`): short text, lists and `Key: value` lines, never pages. `docs.py` makes every
  heading, the section order and numbering, tables, diagrams and links from those fields, and checks
  each one (missing, over its limit), naming it in a warning. The task text says what to write, never
  how the page looks. A layout change must show up by rerunning `docs.py` on a saved `answer.md`, with
  no model call; if it cannot, the split is wrong. A layout left to the model breaks quietly when the
  model or its habits change, and every fix costs a paid call.
- **Say what was missed.** A script reports what it found and what it could not read (parse errors,
  unresolved calls, missing entry points), and warns loudly when the result will be thin.
- **Readers see only the docs.** A skill writes the pages straight into its output folder (default
  `<repo>/codebase-docs/`) and every working file (`graph.json`, the digest, `prompt.md`, `answer.md`,
  `citations.md`) into `.work/` inside it. A script writes its working files next to `graph.json`, never
  relative to the docs folder.
- **The docs are generated.** Never edit them by hand. Change the scripts or the task text, then rerun.

## Layout

```
codebase_docs/core/      graph.json -> digest, prompt, docs, checks. Shared by every stack.
  report.py              stage 2: flows and the token-budgeted digest
  ask.py                 stage 3: the prompt and the one model call (dry run by default)
  answer.py              the fields the model answers in; read by ask.py and docs.py
  docs.py                stage 4: the docs from graph.json and the model's answer
  cite.py, diagrams.py   name checks and Mermaid diagrams, used by docs.py; report.py takes entity links from diagrams.py
  deskcheck.py           can a fresh reader answer real questions from the docs alone?
  lookup.py              follow-up questions: the part of graph.json and the pages a question names
codebase_docs/<stack>/   stage 1 for one stack: repo -> graph.json
  spring/extract.py      Java and Spring (also Maven/Gradle builds, AWS Lambda handlers in Java)
  spring/kotlin.py       the Kotlin front end, called by extract.py
  spring/rules.py        what the core needs to know about Spring: annotations, JPA, conventions, wording
  java_lambda/           Java Lambda: extract.py runs spring/extract.py as stack java_lambda; rules.py takes the
                         spring rules and changes the wording. A stack on the same language reuses its front end.
skills/<stack>/          the skill: SKILL.md (steps the agent follows)
skills/ask/              follow-up questions for every stack (runs core/lookup.py)
hooks/                   hooks.json and lookup.sh: the follow-up lookup on each question asked in a repo with docs
  spring/setup.sh        the Python env, shared: every skill runs this one
tests/<stack>/           selfcheck.py and the mock repos it runs on
examples/<name>/         a skill's whole output for a public repo, copied (docs on top, working files in .work/);
                         SOURCE names the upstream commit.
                         Generated: refresh it as examples/README.md says, never edit it by hand
.claude-plugin/          plugin.json and marketplace.json
requirements.txt         parsers for every stack, plus the API SDK for ask.py --send
```

## Where does my change go?

| You want to | Change |
|---|---|
| Support another Java framework or annotation (Micronaut, Quarkus, a new listener) | The tables at the top of `codebase_docs/spring/extract.py`: `ROLE_ANNOTATIONS`, `HTTP_VERBS`, `TRIGGERS`, `ENTRY_SUPERTYPES`, `LAMBDA_SUPERS`. If the docs must treat it differently (cascades, conditions, flow tags), `codebase_docs/spring/rules.py`. Add the case to the mock and a check. |
| Read another kind of Lambda deploy config | `deploy_handlers` and `DEPLOY_HANDLER` in `codebase_docs/spring/extract.py`; a case in `deploy_cases` in `tests/java_lambda/selfcheck.py`. |
| Support another language or framework family (FastAPI, Express, Python Lambda) | A new stack: see below. |
| Change how the docs look (headings, order, tables, diagrams) | `codebase_docs/core/docs.py` (and `diagrams.py`). Check it by rerunning `docs.py` on a saved `answer.md`: no model call. |
| Change what the model writes | The fields in `codebase_docs/core/answer.py` (what each holds, its limit), and the page code in `docs.py` that places it. The general instructions are in `codebase_docs/core/ask.py`. |
| Change the digest or its budget | `codebase_docs/core/report.py`. |
| Change what the agent does when someone runs the skill | `skills/<stack>/SKILL.md`. |

## Adding a stack

Name the stack after what people will type: `/codebase-docs:<stack>`. Use a short, lowercase name
of the framework (`fastapi`), not the language, unless the language alone decides how to read it.

1. **Extractor.** Add `codebase_docs/<stack>/extract.py`. It takes one or more repo paths and
   `-o <graph.json>`, and writes the graph described below. Use tree-sitter if a grammar exists, so
   nothing needs to build. Print the same report lines as the Spring extractor: files found, parse
   errors, entry points, call resolution rate, and a warning when there are no entry points or the
   rate is low.
   It writes `"stack": "<stack>"` in `meta`: that is how the core finds the stack's rules.
2. **Rules.** Copy `codebase_docs/spring/rules.py` to `codebase_docs/<stack>/rules.py` and give
   every name a value for the stack: the prompt wording, getter and setter naming, file extensions,
   annotations that mark a condition or run before a handler, cascade and repository conventions.
   The core reads every name there, so leave none out; use an empty set or a pattern that never
   matches (`re.compile(r'(?!)')`) for a concept the stack does not have. The core holds no stack
   knowledge: `tests/spring/selfcheck.py` fails if a Spring name appears in a `core/` string.
3. **Skill.** Add `skills/<stack>/SKILL.md`, copied from `skills/spring/SKILL.md` and changed where
   the stack differs: the `name`, the description (when to use it, what it reads), how to detect a
   repo of this stack, the extractor path, and the setup line: outside `skills/spring/` it runs
   `${CLAUDE_PLUGIN_ROOT}/skills/spring/setup.sh`, as `skills/java-lambda/SKILL.md` does. Keep the
   steps, the one subagent call, the output layout and the warnings. Reuse `setup.sh`: if it must
   change, change it for every stack.
4. **Parser.** Add the stack's tree-sitter grammar to `requirements.txt`, and to the import check at
   the end of `setup.sh`.
5. **Tests.** Add `tests/<stack>/` with a small mock repo that has one of each thing the extractor
   claims to find, and a `selfcheck.py` that runs extract, report, ask (dry run) and docs on it and
   checks facts a reader needs. Copy `tests/spring/selfcheck.py` for the pattern.
6. **Real repo.** Run it on at least one public repo of the stack. Add a row to "Tested on" in the
   README with files, call resolution rate and entry points.
7. **Descriptions.** Update the stack list in `.claude-plugin/plugin.json`, `marketplace.json` and
   the README.

## The graph contract (`graph.json`)

The core reads only this file. Field names below are what the core uses today; look at a real one
with `codebase_docs/spring/extract.py tests/spring/mock-project -o out/graph.json`.

- **`meta`**: `stack` (the folder under `codebase_docs/` that holds `rules.py`), `root`, `files`,
  `loc`, `parse_errors`, `call_resolution_rate`, `unresolved_top`, `imported_names`, `mentions` (names the
  code holds only as text, such as short string literals and library constants: for the citation check, never sent
  to the model).
- **`source`**: the analysed commit: `commit`, `branch`, `date`, `dirty`, `hotspots` (`file`, `commits`,
  `fixes`, `last`), `recent` (`date`, `subject`). Outside a git checkout, only a `warning`.
- **`repos`**: one entry per analysed repo: `name`, `prefix` (path prefix of its files), `source`.
- **`build`**: `modules` (`file`, `artifact`, `version`, `parent`, and the version keys named in the stack's
  `VERSIONS`), `dependencies` (`group:artifact`). **`config_keys`**: config file -> key names (never values).
- **`nodes`**, by `kind`:
  - `type`: `id`, `name`, `package`, `outer` (enclosing type or null), `file`, `type_kind` (`class`, `interface`,
    `enum`, `record`, `annotation`), `role` (`controller`, `service`, `repository`, `entity`, `client`, `config`,
    `component`, `other`), `test`, `abstract`, `annotations` (`[{name, args}]`),
    `fields` (`{name: {type, type_raw, static, annotations}}`; the annotations include a getter's that says the field
    is not stored, and Java's `transient`), `constants` (enum values), `type_params`,
    `supers_raw` (supertypes as written), `config_keys` (keys it reads), `doc`. For data: `table`, `keys`
    (key role -> attribute, such as a DynamoDB partition key), and on a repository `repo_entity` (what it stores).
  - `method`: `id`, `type` (owner id), `name`, `params` (`[[name, type]]`), `returns`, `line`, `end_line` (the
    source excerpts are cut by these), `steps` (statements plus calls in the body: how the core tells a plain getter
    from one that does work; without it, line counts are used), `annotations`, `public`, `abstract`, `synthetic` (an implicit
    accessor, such as a record component's), `overrides`, `doc`, `sql` (`[{op, tables}]`), `entry`
    (`{kind, detail}` when it is an entry point, plus `verb` and `path` for `http`; `kind` is `http`,
    `schedule`, a listener kind, `lambda` (detail: event type, and `function <name>` when the deploy config
    names it), `framework`, `main`, ...).
  - `inherited` (a framework method such as `save` from a repository base) and `external` (a
    collaborator outside the code, such as an HTTP or messaging client): `id`, `name`, `type`.
- **`edges`**: `src`, `dst`, `kind` (`extends`, `implements`, `has_field`, `calls`, `instantiates`,
  `overrides`, `remote`), `line`. On calls: `detail` (the argument text), `recv` (the receiver type) and
  `exact` (a `super.` call: no dynamic dispatch). On `extends` and `implements`: `args` (type arguments).
- **`item_shapes`**: for a table with no entity class, what the code writes to it: `{table: {keys: [...],
  attributes: {name: type}}}`. Inferred from writes; optional.
- **`links`**: calls between repos or services: `kind` (`http`, `message`), `via`, `from`, `to`,
  `cross_repo`.

A stack that cannot fill a field leaves it out or empty. It must not guess. If the core needs a
concept the new stack does not have, change the core to cope with it missing, and add a check.

## Testing

```sh
python -m venv .venv && .venv/Scripts/pip install -r requirements.txt   # bin/ on Linux/mac
.venv/Scripts/python tests/spring/selfcheck.py                          # every PASS, exit 0
.venv/Scripts/python tests/java_lambda/selfcheck.py                     # every PASS, exit 0
```

- Run every stack's `selfcheck.py` before each commit. They need no API key and cost nothing.
- A new check counts only once you have seen it fail without your change.
- A failing check is evidence. Fix the code, not the check. Change an expected value only when the
  check itself is wrong, and say why in the commit message.
- Mock repos are fixtures: checks pin their exact contents. Adding to a mock is fine; changing or
  removing something in it means updating the checks that depend on it, on purpose.
- For a change to the docs, look at the output too (the docs for the mock and one real repo), not
  only the check results.

## Commits and releases

- One change per commit, so each can be reverted alone. Conventional messages with a scope, as in
  the history: `feat(extract): ...`, `fix(cite): ...`, `docs(readme): ...`, `refactor: ...`.
- Keep the README in step with the change in the same commit (paths, flags, "Tested on").
- Bump `version` in `.claude-plugin/plugin.json` for each release that installed users should get. Then tag
  `v<version>` and attach `git archive --format=zip -o codebase-docs-<version>.zip v<version>` to a GitHub release, for
  trying it for one session without installing (`claude --plugin-dir <zip>`).
