#!/bin/sh
# Keeps a copy of a file before Claude changes it, if Git does not hold its present content.
# It never asks and never stops a call.
#
# Before a tool call (PreToolUse), it copies each file that keep-copy.awk names. After the call
# (PostToolUse), it notes the content that Claude left. A file that still has this content in
# the same session gets no further copy, so there is one copy per file and not one per edit.
# It uses only POSIX sh, awk and the usual small programs, because nothing else may be installed.
set -u
umask 077
export LC_ALL=C GIT_OPTIONAL_LOCKS=0

MAX_BYTES=10485760  # 10 MB
MAX_FILES=100       # for a pattern such as *.md

[ "${CLAUDE_PLUGIN_OPTION_KEEP_COPIES:-true}" = false ] && exit 0
hooks=${0%/*}
claude_folder=${CLAUDE_CONFIG_DIR:-$HOME/.claude}
copies=$claude_folder/kept-copies

# These two set folder and base. They start no dirname or basename, because the hook runs before
# and after every command.
folder_of() {
  case $1 in
    */*) folder=${1%/*}; folder=${folder:-/} ;;
    *) folder=. ;;
  esac
}
split_path() {
  folder_of "$1"
  base=${1##*/}
}

# Follows links, so that the copy holds the file that really changes.
real_path() {
  file=$1
  for _ in 1 2 3 4 5 6 7 8; do
    [ -L "$file" ] || break
    target=$(readlink "$file") || return 1
    case $target in /*) file=$target ;; *) folder_of "$file"; file=$folder/$target ;; esac
  done
  split_path "$file"
  parent=$(cd -P "$folder" 2>/dev/null && pwd) || return 1
  printf '%s\n' "${parent%/}/$base"
}

# Temporary files, Claude's own notes and the copies themselves need no copy.
is_left_out() {
  case $1 in
    /tmp/*|/private/tmp/*|"$copies"/*|"$claude_folder"/projects/*|"$claude_folder"/plans/*) return 0 ;;
  esac
  return 1
}

# True if the last commit holds the file as it is now. Git runs only inside a repository,
# because macOS offers to install Git when a program calls it and it is missing.
is_in_git() {
  split_path "$1"
  above=$folder
  until [ -e "$above/.git" ]; do
    [ "$above" = / ] && return 1
    above=${above%/*}
    above=${above:-/}
  done
  git --literal-pathspecs -C "$folder" ls-files --error-unmatch -- "$base" >/dev/null 2>&1 &&
    git --literal-pathspecs -C "$folder" diff --quiet --no-ext-diff --no-textconv HEAD -- "$base" >/dev/null 2>&1
}

content_of() {
  printf '%s %s\n' "$(cksum < "$1")" "$1"
}

time=  # of the first copy in this run
message=
tell() {
  message="$message${message:+; }$1"
}

keep() {
  if [ "$(wc -c < "$1")" -gt "$MAX_BYTES" ]; then
    tell "no copy of $1, because it is larger than 10 MB"
    return
  fi
  base=${1##*/}
  folder=$copies$(printf '%s' "/${1#/}" | tr -d ':')
  newest=
  for copy in "$folder"/*; do [ -f "$copy" ] && newest=$copy; done
  if [ -n "$newest" ] && cmp -s "$1" "$newest"; then
    tell "$1 is already kept as $newest"
    return
  fi
  time=${time:-$(date +%Y-%m-%d_%H%M%S)}
  number=
  while [ -e "$folder/$time$number-$base" ]; do  # another copy in the same second
    number=_$((${number:+${number#_}} + 1))
  done
  copy=$folder/$time$number-$base
  if mkdir -p "$folder" 2>/dev/null && cp -p "$1" "$copy" 2>/dev/null; then tell "$1 is kept as $copy"
  else tell "no copy of $1, because writing to $folder failed"
  fi
}

handle() {
  [ -f "$1" ] && [ -r "$1" ] && [ -s "$1" ] || return
  file=$(real_path "$1") || return
  is_left_out "$file" && return
  if [ "$event" = PostToolUse ]; then
    # What was moved here can be the user's own file, so it does not count as Claude's content.
    [ "$kind" = written ] || return
    { mkdir -p "$copies/.sessions" && content_of "$file" >> "$notes"; } 2>/dev/null
  else
    content_of "$file" | grep -qxFf - "$notes" 2>/dev/null && return
    is_in_git "$file" || keep "$file"
  fi
}

handle_all() {
  count=0
  while IFS= read -r line; do
    kind=${line%% *}
    path=${line#* }
    if [ -e "$path" ]; then set -- "$path"
    else
      IFS=
      set -- $path  # Replaces a pattern such as *.md by the names of the files.
      unset IFS
    fi
    for path in "$@"; do
      [ -f "$path" ] || continue
      count=$((count + 1))
      if [ "$count" -gt "$MAX_FILES" ]; then
        tell "no copies of further files, because the command names more than $MAX_FILES"
        return
      fi
      handle "$path"
    done
  done
}

report() {
  [ -n "$message" ] || return
  text=$(printf '%s' "$message" | tr -d '\001-\037' | sed 's/\\/\\\\/g; s/"/\\"/g')
  printf '{"systemMessage":"clear-and-careful: %s","hookSpecificOutput":{"hookEventName":"PreToolUse","additionalContext":"The plugin clear-and-careful saved the state before this change, because Git does not hold it: %s"}}\n' "$text" "$text"
}

awk -f "$hooks/shell-commands.awk" -f "$hooks/keep-copy.awk" | {
  IFS= read -r event && IFS= read -r session || exit 0
  event=${event#event }
  notes=$copies/.sessions/${session#session }
  handle_all
  report
}
exit 0
