#!/bin/sh
# Fails if the files of a plugin changed since a base commit, but its version did not.
# Claude Code keeps users on the old version until the version changes.
# Usage: scripts/check-plugin-version.sh <base commit>
set -eu
base=$1
cd "$(dirname "$0")/.."

version_line() { grep '"version"' || true; }

status=0
for dir in plugins/*/; do
  manifest="${dir}.claude-plugin/plugin.json"
  if git diff --quiet "$base" -- "$dir"; then continue; fi
  # A new plugin has no version in the base commit.
  if ! git cat-file -e "$base:$manifest" 2>/dev/null; then continue; fi
  old=$(git show "$base:$manifest" | version_line)
  new=$(version_line < "$manifest")
  if [ "$old" = "$new" ]; then
    echo "$dir changed, but \"version\" in $manifest did not. Raise it." >&2
    status=1
  fi
done
exit $status
