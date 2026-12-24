#!/bin/sh
# Builds the output styles of the plugins "clear-and-careful" and "clear-and-careful-light" from their prompt files,
# writes the rules for subagents into its hook, writes the one version into the other components, and copies the licences into all plugins
# and user-template/prompt-template.md into the plugin write-prompt.
# scripts/update.py runs this script. Run update.py after a change, not this script alone.
set -eu
root=$(cd "$(dirname "$0")/.." && pwd)

# This file owns the version of all components. 14.3.2 holds the prompt v14.3.
version=$(sed -n 's/.*"version": *"\([0-9]*\.[0-9]*\.[0-9]*\)".*/\1/p' "$root/plugins/styles/.claude-plugin/plugin.json")
[ -n "$version" ] || { echo "No version found in plugins/styles/.claude-plugin/plugin.json" >&2; exit 1; }
prompt_version=${version%.*}

# stamp <file> <sed expression>: rewrites the version in a file.
stamp() {
  sed "$2" "$root/$1" > "$root/$1.tmp"
  mv "$root/$1.tmp" "$root/$1"
  grep -qF "$version" "$root/$1" || { echo "No version line found in $1" >&2; exit 1; }
}
stamp plugins/write-prompt/.claude-plugin/plugin.json "s/\"version\": *\"[^\"]*\"/\"version\": \"$version\"/"
stamp plugins/light/.claude-plugin/plugin.json "s/\"version\": *\"[^\"]*\"/\"version\": \"$version\"/"
stamp user-template/prompt-template.md "s/^Version [0-9.]*\.\$/Version $version./"
stamp user-template/short-template.md "s/^Version [0-9.]*\.\$/Version $version./"

# build_style <source file> <plugin folder> <style name> <description>
# Writes plugins/<plugin folder>/output-styles/<style name>.md. In Claude Code the style
# appears as <plugin name>:<style name>. The style applies without a choice by the user. So
# each plugin holds only one style: a forced style blocks the other styles of its plugin.
build_style() {
  dst="$root/plugins/$2/output-styles/$3.md"
  {
    printf '%s\n' '---'
    printf 'name: %s\n' "$3"
    printf 'description: %s Generated from %s; do not edit by hand.\n' "$4" "$1"
    printf '%s\n' 'keep-coding-instructions: true'
    printf '%s\n' 'force-for-plugin: true'
    printf '%s\n' '---'
    printf '\n'
    cat "$root/$1"
  } > "$dst"
  echo "Wrote $dst"
}

build_style system-prompt/general-system-prompt.md styles general "General system prompt v$prompt_version."
build_style system-prompt/core/general-system-prompt-core.md light core "Core of the general system prompt."

# The hook SubagentStart prints this file. Claude Code expects the text inside JSON.
rules_dst="$root/plugins/styles/hooks/subagent-rules.json"
{
  printf '{"hookSpecificOutput":{"hookEventName":"SubagentStart","additionalContext":"'
  awk '{ gsub(/[\\"]/, "\\\\&"); printf "%s\\n", $0 }' "$root/system-prompt/subagent/subagent-rules.md"
  printf '"}}\n'
} > "$rules_dst"
echo "Wrote $rules_dst"

# An installed plugin holds only its own folder, so the licence texts must be inside it.
for plugin in styles light write-prompt; do
  cp "$root/LICENSE" "$root/LICENSE-CODE" "$root/plugins/$plugin/"
done

tpl_src="$root/user-template/prompt-template.md"
tpl_dst="$root/plugins/write-prompt/skills/write-prompt/prompt-template.md"
cp "$tpl_src" "$tpl_dst"
echo "Wrote $tpl_dst"
