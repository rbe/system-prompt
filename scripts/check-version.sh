#!/bin/sh
# Fails if a component changed since a base commit, but the version was not raised.
# All components share one version, in plugins/styles/.claude-plugin/plugin.json.
# Claude Code keeps users on the old version until the version changes.
# Usage: scripts/check-version.sh <base commit>
set -eu
base=$1
cd "$(dirname "$0")/.."

manifest=plugins/styles/.claude-plugin/plugin.json
prompt=docs/general-system-prompt.md
read_version() { sed -n 's/.*"version": *"\([0-9.]*\)".*/\1/p'; }

old=$(git show "$base:$manifest" | read_version)
new=$(read_version < "$manifest")

if git diff --quiet "$base" -- plugins "$prompt" docs/general-system-prompt-core.md \
  user-template/prompt-template.md user-template/short-template.md; then
  exit 0
fi
highest=$(printf '%s\n%s\n' "$old" "$new" | sort -V | tail -n 1)
if [ "$old" = "$new" ] || [ "$highest" != "$new" ]; then
  echo "A component changed, but \"version\" in $manifest did not go up ($old, now $new). Raise it and run scripts/update.py." >&2
  exit 1
fi
# Before 14.5.1, the prompt stood in system-prompt/.
if git cat-file -e "$base:$prompt" 2>/dev/null; then old_prompt=$prompt; else old_prompt=system-prompt/general-system-prompt.md; fi
if ! git show "$base:$old_prompt" | cmp -s - "$prompt" && [ "${old%.*}" = "${new%.*}" ]; then
  echo "The text of $prompt changed. Raise the first or second number of the version ($old, now $new)." >&2
  exit 1
fi
