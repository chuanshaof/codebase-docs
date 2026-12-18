#!/usr/bin/env sh
# Prints the python to use for codebase_docs, creating its virtualenv on first run. Usage: setup.sh <plugin-root>
set -e
root=$(printf %s "$1" | sed 's|^/\([a-zA-Z]\)/|\1:/|')   # Git Bash /c/... -> C:/...
venv="${CLAUDE_PLUGIN_DATA:-$HOME/.cache/codebase-docs}/venv"
py="$venv/bin/python"; [ -x "$venv/Scripts/python.exe" ] && py="$venv/Scripts/python.exe"
stamp="$venv/.requirements"
if [ ! -x "$py" ] || ! cmp -s "$root/requirements.txt" "$stamp"; then
  base=""   # the first that really runs 3.9+: on Windows, python3 can be a Microsoft Store stub that only prints a hint
  for c in python3 python py; do
    command -v "$c" >/dev/null 2>&1 && "$c" -c 'import sys; sys.exit(sys.version_info < (3, 9))' >/dev/null 2>&1 && { base=$c; break; }
  done
  [ -n "$base" ] || { echo "ERROR: no working Python 3.9+ on PATH (python3, python, py). Install Python, then retry." >&2; exit 1; }
  echo "[codebase-docs] setting up Python packages in $venv (first run, about a minute)" >&2
  "$base" -m venv "$venv" >&2
  py="$venv/bin/python"; [ -x "$venv/Scripts/python.exe" ] && py="$venv/Scripts/python.exe"
  # only the parsers: the plugin never calls the API, so the anthropic SDK is not needed
  "$py" -m pip install -q --disable-pip-version-check $(grep '^tree-sitter' "$root/requirements.txt") >&2 || { echo "ERROR: pip install failed (offline, or a proxy blocks PyPI?). See the output above." >&2; exit 1; }
  cp "$root/requirements.txt" "$stamp"
fi
"$py" -I -c "import tree_sitter, tree_sitter_java, tree_sitter_kotlin" || { echo "ERROR: tree-sitter packages do not import; delete $venv and retry." >&2; exit 1; }
printf '%s\n' "$py"
