# Reads the JSON input of a hook and splits a shell text in simple commands. ask-first.awk and
# keep-copy.awk load this file with a second -f. Each of them defines run(w, n, i), which gets
# one simple command: the words w[i] to w[n].
# It uses only POSIX awk, so it needs no other program.

BEGIN {
  # Words that can stand before the name of the program.
  LEADING = "^([A-Za-z_][A-Za-z_0-9]*=.*|if|then|else|elif|do|while|until|!|[{])$"
  # Programs that can run a program text from the command line.
  INTERPRETER = "^(python[0-9.]*|node|perl|ruby|deno|bun)$"
}

{ input = input $0 "\n" }

# Returns the text of the first string field with this name. Inside a string every quote is
# escaped, so the pattern cannot match there.
function json_string(s, field,   parts, n, k, part, text, c, end) {
  if (!match(s, "\"" field "\"[ \t\n]*:[ \t\n]*\"")) return ""
  n = split(substr(s, RSTART + RLENGTH), parts, "\\")
  for (k = 1; k <= n; k++) {
    part = parts[k]
    if (k > 1) {
      if (part == "") {  # An escaped backslash: the next part is plain text.
        text = text "\\"
        part = parts[++k]
      } else {
        c = substr(part, 1, 1)
        part = substr(part, 2)
        if (c == "u") { c = unicode(substr(part, 1, 4)); part = substr(part, 5) }
        else if (c == "n" || c == "r") c = "\n"
        else if (c == "t") c = "\t"
        else if (c == "b" || c == "f") c = " "
        text = text c
      }
    }
    end = index(part, "\"")
    if (end) return text substr(part, 1, end - 1)
    text = text part
  }
  return text
}

function unicode(hex,   digits, value) {
  digits = "0123456789abcdef"
  hex = tolower(hex)
  value = (index(digits, substr(hex, 3, 1)) - 1) * 16 + index(digits, substr(hex, 4, 1)) - 1
  return substr(hex, 1, 2) == "00" && value > 31 && value < 127 ? sprintf("%c", value) : "?"
}

# Splits a shell text in simple commands and calls run() for each. It follows quotes,
# $(...), backquotes, comments and here-documents.
function check(s,   w, n, cur, open, c, p, mark, body, line) {
  n = 0; cur = ""; open = 0; mark = ""
  while (s != "" && !found) {
    p = match(s, /[ \t\n;|&()'"`\\$<#]/)
    if (!p) { cur = cur s; open = 1; break }
    if (p > 1) { cur = cur substr(s, 1, p - 1); open = 1 }
    c = substr(s, p, 1)
    s = substr(s, p + 1)
    if (c == "&" && cur ~ />$/) { cur = cur c; continue }  # 2>&1
    if (index(" \t\n;|&()", c)) {
      if (open) w[++n] = cur
      cur = ""; open = 0
      if (c == " " || c == "\t") continue
      if (c == "\n" && mark != "") {
        # The body belongs to the last command of the line: cat <<END | sh
        body = ""
        p = index("\n" s "\n", "\n" mark "\n")
        if (p) {
          body = substr(s, 1, p - 1)
          s = substr(s, p + length(mark) + 1)
        } else while (s != "") {  # <<- allows tabs before the mark.
          p = index(s, "\n")
          line = p ? substr(s, 1, p - 1) : s
          s = p ? substr(s, p + 1) : ""
          sub(/^\t+/, "", line)
          if (line == mark) break
          body = body line "\n"
        }
        w[++n] = body
        mark = ""
      }
      run(w, n, 1)
      n = 0
    } else if (c == "'") {
      p = index(s, "'")
      cur = cur (p ? substr(s, 1, p - 1) : s); open = 1
      s = p ? substr(s, p + 1) : ""
    } else if (c == "\"") {
      open = 1
      while (match(s, /["\\$`]/)) {
        cur = cur substr(s, 1, RSTART - 1)
        c = substr(s, RSTART, 1)
        s = substr(s, RSTART + 1)
        if (c == "\"") break
        if (c == "\\") { cur = cur substr(s, 1, 1); s = substr(s, 2) }
        else { cur = cur "$"; s = substitution(c, s) }
      }
    } else if (c == "\\") {
      if (substr(s, 1, 1) != "\n") { cur = cur substr(s, 1, 1); open = 1 }
      s = substr(s, 2)
    } else if (c == "$" || c == "`") {
      cur = cur "$"; open = 1
      s = substitution(c, s)
    } else if (c == "<") {
      if (substr(s, 1, 2) == "<<") s = substr(s, 3)  # A here-string is a normal word.
      else if (match(s, /^<-?[ \t]*[^ \t\n;|&()<>]+/)) {
        mark = substr(s, 1, RLENGTH)
        s = substr(s, RLENGTH + 1)
        sub(/^<-?[ \t]*/, "", mark)
        gsub(/['"\\]/, "", mark)
      } else { cur = cur c; open = 1 }
    } else if (open) cur = cur c
    else { p = index(s, "\n"); s = p ? substr(s, p) : "" }  # a comment
  }
  if (open) w[++n] = cur
  run(w, n, 1)
}

# Checks the commands inside $(...) or `...` at the start of s, and returns the text after it.
function substitution(c, s,   p, depth, rest) {
  if (c == "`") {
    p = index(s, "`")
    if (!p) return s
    check(substr(s, 1, p - 1))
    return substr(s, p + 1)
  }
  if (substr(s, 1, 1) != "(") return s
  rest = s; p = 0
  while (match(rest, /[()]/)) {
    p += RSTART
    depth += substr(rest, RSTART, 1) == "(" ? 1 : -1
    rest = substr(rest, RSTART + 1)
    if (!depth) break
  }
  check(depth ? substr(s, 2) : substr(s, 2, p - 2))
  return depth ? "" : rest
}

# Returns the index of the first word after position i that matches, or 0.
function word(w, n, i, pattern) {
  for (i++; i <= n; i++) if (w[i] ~ pattern) return i
  return 0
}

# Returns the index of the next word that is no option. The letters name the short options
# that take a value as the next word.
function skip_options(w, n, i, letters) {
  for (i++; i <= n && w[i] ~ /^-/; i++) if (w[i] ~ ("^-[" letters "]$")) i++
  return i
}

function program(text) {
  text = tolower(text)
  sub(/^.*\//, "", text)
  sub(/\.exe$/, "", text)
  return text
}

# Calls run() for the command that this program starts on the same machine. Returns 1 if the
# program is of this kind.
function started_command(w, n, i, name,   j) {
  if (name == "command" && w[i + 1] ~ /^-[vV]/) return 1
  if (name ~ /^(sudo|doas|env|nohup|time|command|exec|builtin|nice|stdbuf|setsid|caffeinate|npx|bunx|xargs)$/)
    run(w, n, skip_options(w, n, i, name == "xargs" ? "InPLdsaE" : "ugpCnSioe"))
  else if (name == "timeout") run(w, n, skip_options(w, n, i, "sk") + 1)
  else if (name ~ /^(sh|bash|zsh|dash|ksh|fish|eval|pwsh|powershell)$/) for (j = i + 1; j <= n; j++) check(w[j])
  else if (name == "find") {
    for (j = i + 1; j <= n; j++) if (w[j] ~ /^-(exec|execdir|ok|okdir)$/) run(w, n, j + 1)
  }
  else return 0
  return 1
}
