#!/bin/sh
# Builds the plugin's output style from system-prompt/general-system-prompt.md.
# Run this after every change to the prompt, then commit both files.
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
