#!/usr/bin/env sh
# UserPromptSubmit: for a question in a repo with codebase docs, print the local lookup so the model can answer without
# searching the code. Silent when there are no docs or the skills' Python is not set up yet. Never fails the prompt.
# Both venv places: a hook may get CLAUDE_PLUGIN_DATA when the skill's shell, which ran setup.sh, did not.
for venv in "${CLAUDE_PLUGIN_DATA:-$HOME/.cache/codebase-docs}/venv" "$HOME/.cache/codebase-docs/venv"; do
  for py in "$venv/Scripts/python.exe" "$venv/bin/python"; do
    [ -x "$py" ] && exec "$py" -I "$(dirname "$0")/../codebase_docs/core/lookup.py" --hook
  done
done
exit 0
