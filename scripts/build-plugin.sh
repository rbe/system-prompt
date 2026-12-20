#!/bin/sh
# Builds the plugin's output style from system-prompt/general-system-prompt.md,
# and copies user-template/prompt-template.md into the plugin write-prompt.
# Run this after every change to the prompt or the template, then commit the results.
set -eu
root=$(cd "$(dirname "$0")/.." && pwd)
src="$root/system-prompt/general-system-prompt.md"
dst="$root/plugins/general-system-prompt/output-styles/general-system-prompt.md"
{
  printf '%s\n' '---'
  printf '%s\n' 'name: general-system-prompt'
  printf '%s\n' 'description: General system prompt v14. Generated from system-prompt/general-system-prompt.md; do not edit by hand.'
  printf '%s\n' 'keep-coding-instructions: true'
  printf '%s\n' 'force-for-plugin: true'
  printf '%s\n' '---'
  printf '\n'
  cat "$src"
} > "$dst"
echo "Wrote $dst"
tpl_src="$root/user-template/prompt-template.md"
tpl_dst="$root/plugins/write-prompt/skills/write-prompt/prompt-template.md"
cp "$tpl_src" "$tpl_dst"
echo "Wrote $tpl_dst"
