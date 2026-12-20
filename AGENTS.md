# Notes for coding agents

Read `CONTRIBUTING.md` first: it has the layout, where each kind of change goes, how to add a stack,
and the `graph.json` contract. This file only adds what an agent tends to get wrong.

- **Check:** `.venv/Scripts/python tests/spring/selfcheck.py` (and every other `tests/*/selfcheck.py`)
  must print only PASS lines and exit 0. Set up `.venv` from `requirements.txt` if it is missing. It
  needs no API key.
- **Never call the model API from a check or while testing.** Run `core/ask.py` without `--send` and with
  `ANTHROPIC_API_KEY` and `ANTHROPIC_AUTH_TOKEN` unset, as the selfchecks do: with a key, even the dry run
  sends the prompt to the API to count its tokens. Do not run a skill's subagent step either: it and `--send`
  cost money and send source code out. Test with a hand-written `answer.md`, as the selfchecks do.
- **Keep the core stack-free.** Stack-specific knowledge (annotations, frameworks, file types) goes in
  `codebase_docs/<stack>/` (`rules.py` for what the core reads), not in `codebase_docs/core/`. The
  selfcheck fails on Spring names in core strings.
- **Do not edit expected values in a selfcheck to make it pass** unless the check itself is wrong;
  say why in the commit message. A new check must be seen failing without the fix.
- **The model writes content, never layout.** Its answer is labelled fields (`core/answer.py`); `docs.py`
  turns them into pages. Never ask the model for headings, section numbers, tables or drawings. To change
  how a page looks, change `docs.py` and rerun it on a saved `answer.md`: if that seems to need a model
  call, the content/layout split is wrong, so fix the split. Any model call is the user's to approve.
- **Do not edit generated output** (`out/`, `examples/*/codebase-docs/`, any folder `docs.py` writes).
  Change the scripts and rerun. To refresh an example, follow `examples/README.md`; it makes a paid
  model call, so only when asked.
- **Working files go next to `graph.json`.** A skill writes the docs straight into its output folder, so
  a path built from the docs folder's parent lands in the user's repo. Only pages for people go in the
  docs folder; the selfcheck checks where `citations.md` lands.
- **Skills are instructions for another agent.** In `skills/<stack>/SKILL.md`, keep the steps
  explicit, the single subagent call, and the warnings to relay to the user.
- **Keep examples generic.** Code, tests and docs here are read by others: use the mock repos and
  public sample repos, never names from a private codebase.
- Paths in this repo are run from its root. Scripts find their siblings through `__file__`, so they
  also work under `python -I`.
