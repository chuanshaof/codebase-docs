# Notes for coding agents

Read `CONTRIBUTING.md` first: it has the layout, where each kind of change goes, how to add a stack,
and the `graph.json` contract. This file only adds what an agent tends to get wrong.

- **Check:** `.venv/Scripts/python tests/spring/selfcheck.py` (and every other `tests/*/selfcheck.py`)
  must print only PASS lines and exit 0. Set up `.venv` from `requirements.txt` if it is missing. It
  needs no API key.
- **Never call the model API from a check or while testing.** `core/ask.py` is a dry run unless
  given `--send`. Do not pass `--send`: it costs money and sends source code out.
- **Keep the core stack-free.** Stack-specific knowledge (annotations, frameworks, file types) goes in
  `codebase_docs/<stack>/` (`rules.py` for what the core reads), not in `codebase_docs/core/`. The
  selfcheck fails on Spring names in core strings.
- **Do not edit expected values in a selfcheck to make it pass** unless the check itself is wrong;
  say why in the commit message. A new check must be seen failing without the fix.
- **Do not edit generated output** (`docs/`, `out/`, `examples/*/codebase-docs/`). Change the scripts and
  rerun. To refresh an example, follow `examples/README.md`; it makes a paid model call, so only when asked.
- **Skills are instructions for another agent.** In `skills/<stack>/SKILL.md`, keep the steps
  explicit, the single subagent call, and the warnings to relay to the user.
- **Keep examples generic.** Code, tests and docs here are read by others: use the mock repos and
  public sample repos, never names from a private codebase.
- Paths in this repo are run from its root. Scripts find their siblings through `__file__`, so they
  also work under `python -I`.
