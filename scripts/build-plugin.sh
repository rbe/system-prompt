#!/bin/sh
# Writes the one version into the other components, and copies the licences into all plugins
# and both templates of user-template/ into the plugin write-prompt.
# scripts/update.py runs this script. Run update.py after a change, not this script alone.
set -eu
root=$(cd "$(dirname "$0")/.." && pwd)

# This file owns the version of all components. 14.3.2 holds the prompt v14.3.
version=$(sed -n 's/.*"version": *"\([0-9]*\.[0-9]*\.[0-9]*\)".*/\1/p' "$root/plugins/styles/.claude-plugin/plugin.json")
[ -n "$version" ] || { echo "No version found in plugins/styles/.claude-plugin/plugin.json" >&2; exit 1; }

# stamp <file> <sed expression>: rewrites the version in a file.
stamp() {
  sed "$2" "$root/$1" > "$root/$1.tmp"
  mv "$root/$1.tmp" "$root/$1"
  grep -qF "$version" "$root/$1" || { echo "No version line found in $1" >&2; exit 1; }
}
stamp plugins/write-prompt/.claude-plugin/plugin.json "s/\"version\": *\"[^\"]*\"/\"version\": \"$version\"/"
stamp user-template/prompt-template.md "s/^Version [0-9.]*\.\$/Version $version./"
stamp user-template/short-template.md "s/^Version [0-9.]*\.\$/Version $version./"

# An installed plugin holds only its own folder, so the licence texts must be inside it.
for plugin in styles write-prompt; do
  cp "$root/LICENSE" "$root/LICENSE-CODE" "$root/plugins/$plugin/"
done

skill="$root/plugins/write-prompt/skills/write-prompt"
cp "$root/user-template/prompt-template.md" "$skill/prompt-template.md"
# The short template links to files that are not in the plugin, so its copy links to the repository.
repo=https://github.com/rbe/system-prompt/blob/main
sed -e "s|](\.\./|]($repo/|g" -e "s|](examples\.md|]($repo/user-template/examples.md|g" \
  "$root/user-template/short-template.md" > "$skill/short-template.md"
echo "Wrote the templates to $skill"
