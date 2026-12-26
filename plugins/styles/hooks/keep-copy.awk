# Reads the tool call of a hook and prints what keep-copy.sh needs, one item per line:
#   event <name>    the event of the hook, always the first line
#   session <id>    always the second line
#   written <path>  the tool or command writes this file
#   moved <path>    a file is copied or moved to this path
# A path can hold a pattern such as *.md, and it can name no file at all. keep-copy.sh checks
# that. A path too many costs only a spare copy, so the script guesses generously.
# Load shell-commands.awk with it.

END {
  print "event " json_string(input, "hook_event_name")
  print "session " json_string(input, "session_id")
  folder = here = values["PWD"] = json_string(input, "cwd")
  if (json_string(input, "tool_name") == "Bash") check(json_string(input, "command"))
  else {
    show("written", absolute(json_string(input, "file_path") json_string(input, "notebook_path")))
  }
}

# Looks at one simple command: the words w[i] to w[n].
function run(w, n, i,   name, j, k, base, to) {
  for (j = i; j <= n; j++) if (w[j] !~ /\n/ && match(w[j], />[ \t]*[^>&]*$/)) {
    to = substr(w[j], RSTART + 1)
    sub(/^[ \t]+/, "", to)
    changes("written", to == "" ? w[j + 1] : to)
  }
  for (; i <= n && w[i] ~ LEADING; i++)
    if (k = index(w[i], "=")) values[substr(w[i], 1, k - 1)] = expand(substr(w[i], k + 1))
  if (i > n) return
  name = program(w[i])
  if (started_command(w, n, i, name)) return

  # Many programs name their result like this: sort -u list.txt -o list.txt
  for (j = i + 1; j <= n; j++) {
    if (w[j] ~ /^(-[A-Za-z]*o|--output)$/) changes("written", w[j + 1])
    else if (w[j] ~ /^--output=/) changes("written", substr(w[j], 10))
  }
  if (name == "for") {
    values[w[i + 1]] = ""
    for (j = i + 3; j <= n; j++) values[w[i + 1]] = values[w[i + 1]] (j > i + 3 ? "\n" : "") expand(w[j])
  } else if (name ~ /^(cd|pushd)$/) {
    j = skip_options(w, n, i, "")
    if (j <= n) here = values["PWD"] = absolute(expand(w[j]))
  } else if (name ~ /^(cp|mv|install|ln|rsync)$/) {
    to = w[n]
    for (j = i + 1; j <= n; j++) {
      if (w[j] == "-t") to = w[j + 1]
      if (w[j] ~ /^--target-directory=/) to = substr(w[j], index(w[j], "=") + 1)
      if (w[j] ~ /^[0-9]*>/ && to == w[n]) to = w[j - 1]  # cp a b 2>/dev/null
    }
    changes("moved", to)
    for (j = i + 1; j <= n; j++) if (w[j] !~ /^-/ && w[j] != to) {  # The target can be a folder.
      base = w[j]
      sub(/\/+$/, "", base)
      sub(/^.*\//, "", base)
      changes("moved", to "/" base)
    }
  } else if (name == "dd") {
    if (j = word(w, n, i, "^of=")) changes("written", substr(w[j], 4))
  } else if (name == "find") {
    for (j = i + 1; j <= n; j++) if (w[j] ~ /^-(exec|execdir|ok|okdir)$/) run(w, n, j + 1)
  } else if (name ~ /^(tee|sponge|truncate|shred|patch|ed|ex)$/ ||
             (name ~ /^(sed|gsed|awk|gawk|perl|ruby|yq)$/ && word(w, n, i, "^(-[A-Za-z0-9]*i|--in-?place)")) ||
             (name == "git" && w[skip_options(w, n, i, "Cc")] ~ /^(checkout|restore)$/)) {
    for (j = i + 1; j <= n; j++) if (w[j] !~ /^-/) changes("written", w[j])
  } else if (name ~ /^(python[0-9.]*|node|perl|ruby|deno|bun)$/) {
    if (word(w, n, i, "write|open|save|replace|rename|copy|move"))
      for (j = i + 1; j <= n; j++) {
        changes("written", w[j])
        quoted_texts(w[j])
      }
  }
}

# A program inside a command names its files between quotes: open("notes.txt", "w").
# Text between two names is tried as well, because it names no file.
function quoted_texts(code,   quotes, parts, n, k, j) {
  split("\" ' `", quotes, " ")
  for (k = 1; k <= 3; k++) {
    n = split(code, parts, quotes[k])
    for (j = 2; j < n; j++) if (length(parts[j]) < 1000) changes("written", parts[j])
  }
}

# Prints a path of a command. The command may have changed the folder in a subshell only, so a
# relative path is also tried in the first folder.
function changes(kind, path,   paths, n, k) {
  if (path == "" || path ~ /\n/) return
  n = split(expand(path), paths, "\n")
  for (k = 1; k <= n; k++) {
    show(kind, absolute(paths[k]))
    if (here != folder && paths[k] !~ /^[\/~]/) show(kind, folder "/" paths[k])
  }
}

# Puts the known values in place of the variables. A variable of a for loop has several values,
# so the result can have several lines.
function expand(text,   start, name, starts, rests, n, m, j, k, result) {
  if (!match(text, /\$([A-Za-z_][A-Za-z_0-9]*|[{][A-Za-z_][A-Za-z_0-9]*[}])/)) return text
  start = substr(text, 1, RSTART - 1)
  name = substr(text, RSTART + 1, RLENGTH - 1)
  text = expand(substr(text, RSTART + RLENGTH))
  gsub(/[{}]/, "", name)
  n = split(name in values ? values[name] : ENVIRON[name], starts, "\n")
  m = split(text, rests, "\n")
  if (!n) n = 1
  if (!m) m = 1
  for (j = 1; j <= n; j++) for (k = 1; k <= m; k++) result = result (result == "" ? "" : "\n") start starts[j] rests[k]
  return result
}

function show(kind, path) {
  if (!shown[kind, path]++) print kind " " path
}

function absolute(path) {
  if (path ~ /^~(\/|$)/) return ENVIRON["HOME"] substr(path, 2)
  return path ~ /^(\/|[A-Za-z]:)/ ? path : here "/" path
}
