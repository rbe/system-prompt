#!/bin/sh
# Builds the output styles of the plugin "styles" from their prompt files,
# and copies user-template/prompt-template.md into the plugin write-prompt.
# Run this after every change to a prompt or the template, then commit the results.
set -eu
root=$(cd "$(dirname "$0")/.." && pwd)

# The plugin version owns the version of the full prompt: 14.3.0 is prompt v14.3.
prompt_version=$(sed -n 's/.*"version": *"\([0-9]*\.[0-9]*\)\..*/\1/p' "$root/plugins/styles/.claude-plugin/plugin.json")
[ -n "$prompt_version" ] || { echo "No version found in plugins/styles/.claude-plugin/plugin.json" >&2; exit 1; }

# build_style <source file> <style name> <description> <force: true|false>
# Writes plugins/styles/output-styles/<style name>.md. In Claude Code the style
# appears as styles:<style name>. Only one style may set force to true, because
# a forced style overrides the user's choice and blocks the other styles.
build_style() {
  dst="$root/plugins/styles/output-styles/$2.md"
  {
    printf '%s\n' '---'
    printf 'name: %s\n' "$2"
    printf 'description: %s Generated from %s; do not edit by hand.\n' "$3" "$1"
    printf '%s\n' 'keep-coding-instructions: true'
    if [ "$4" = true ]; then printf '%s\n' 'force-for-plugin: true'; fi
    printf '%s\n' '---'
    printf '\n'
    cat "$root/$1"
  } > "$dst"
  echo "Wrote $dst"
}

build_style system-prompt/general-system-prompt.md general "General system prompt v$prompt_version." true
# Add more styles here, for example:
# build_style system-prompt/core/general-system-prompt-core.md core "Always-on core of v14." false

tpl_src="$root/user-template/prompt-template.md"
tpl_dst="$root/plugins/write-prompt/skills/write-prompt/prompt-template.md"
cp "$tpl_src" "$tpl_dst"
echo "Wrote $tpl_dst"
