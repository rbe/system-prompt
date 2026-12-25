# Reads the tool call of a PreToolUse hook. If the call deletes or sends something, it answers
# "ask", and Claude Code then shows the permission prompt. For every other call it prints
# nothing, so the user's own permission settings apply.
#
# It knows the usual commands, listed in run(). It is no complete barrier: a script can delete
# files without a word here.
# It uses only POSIX awk, so it needs no other program.

{ input = input $0 "\n" }

END {
  # In auto mode, Claude Code itself checks most calls and blocks what looks dangerous. There,
  # this script asks only before a delete command that Claude Code does not send to that check.
  only_unchecked = json_string(input, "permission_mode") == "auto" && ENVIRON["CLAUDE_PLUGIN_OPTION_ASK_IN_AUTO_MODE"] != "true"
  folder = json_string(input, "cwd")
  tool = json_string(input, "tool_name")
  if (only_unchecked && tool != "Bash") exit
  if (tool ~ /^mcp__/) check_mcp_tool(tool)
  else check(json_string(input, "command"))
  if (found)
    printf "{\"hookSpecificOutput\":{\"hookEventName\":\"PreToolUse\",\"permissionDecision\":\"ask\",\"permissionDecisionReason\":\"clear-and-careful: %s\"}}\n", found
}

# Records the first finding. The user can switch off each kind in the plugin's options.
function ask(kind, name) {
  if (found || ENVIRON["CLAUDE_PLUGIN_OPTION_ASK_BEFORE_" (kind == "deletes" ? "DELETING" : "SENDING")] == "false") return
  gsub(/[^A-Za-z0-9 ._\/-]/, "?", name)
  if (kind == "deletes") found = "'" name "' can delete or overwrite data for good. Check what would be lost before you allow it."
  else found = "'" name "' can send or publish something. Check what goes where before you allow it."
}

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
        else if (c == "t" || c == "b" || c == "f") c = " "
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

# Claude's own servers send messages to the user, so they are left out.
function check_mcp_tool(tool,   name, words, n, k) {
  if (tool ~ /^mcp__(hearthbot|claude-code-remote|memory)__/) return
  name = tool
  sub(/^mcp__.*__/, "", name)
  n = split(name, words, /[^A-Za-z]+/)
  name = ""
  for (k = 1; k <= n; k++) {
    while (match(words[k], /[a-z][A-Z]/)) {  # deleteFile becomes delete File
      name = name " " substr(words[k], 1, RSTART)
      words[k] = substr(words[k], RSTART + 1)
    }
    name = name " " words[k]
  }
  n = split(tolower(name), words, " ")
  for (k = 1; k <= n; k++) {
    if (words[k] ~ /^(get|list|search|read|find|fetch|query|draft)$/) return
    if (words[k] ~ /^(delete|remove|trash|destroy|purge|drop|erase|wipe)$/) return ask("deletes", tool)
    if (words[k] ~ /^(send|forward|reply|post|share|publish)$/) return ask("sends", tool)
  }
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
        while (s != "") {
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

# Decides on one simple command: the words w[i] to w[n].
function run(w, n, i,   name, sub1, sub2, j, k) {
  while (i <= n && w[i] ~ /^([A-Za-z_][A-Za-z_0-9]*=.*|if|then|else|elif|do|while|until|!|\{)$/) i++
  if (i > n || found) return
  if (only_unchecked && !runs_unchecked(w, n, i)) return
  name = tolower(w[i])
  sub(/^.*\//, "", name)
  sub(/\.exe$/, "", name)

  # Programs that start another command.
  if (name == "command" && w[i + 1] ~ /^-[vV]/) return
  if (name ~ /^(sudo|doas|env|nohup|time|command|exec|builtin|nice|stdbuf|setsid|caffeinate|npx|bunx|xargs)$/)
    return run(w, n, skip_options(w, n, i, name == "xargs" ? "InPLdsaE" : "ugpCnSioe"))
  if (name == "timeout") return run(w, n, skip_options(w, n, i, "sk") + 1)
  if (name == "ssh") return check(join(w, n, skip_options(w, n, i, "bcDEeFIiJLlmOopQRSWw") + 1))
  if (name ~ /^(sh|bash|zsh|dash|ksh|fish|eval|pwsh|powershell)$/) {
    for (j = i + 1; j <= n; j++) check(w[j])
    return
  }
  if (name == "find") {
    if (word(w, n, i, "^-delete$")) return ask("deletes", "find -delete")
    for (j = i + 1; j <= n; j++) if (w[j] ~ /^-(exec|execdir|ok|okdir)$/) run(w, n, j + 1)
    return
  }

  # Files, disks and databases.
  if (name ~ /^(rm|unlink|del|erase|rd|remove-item|ri|rimraf)$/) {
    if (!only_temporary(w, n, i)) ask("deletes", name)
    return
  }
  if (name ~ /^(shred|srm|wipefs|truncate|clear-content|dropdb)$/ || name ~ /^mkfs/) return ask("deletes", name)
  if (name == "dd" && word(w, n, i, "^of=/dev/(r?disk|sd|hd|vd|xvd|nvme|mmcblk)")) return ask("deletes", name)
  if (name ~ /^(psql|mysql|mariadb|sqlite3|sqlcmd|duckdb|clickhouse-client|bq)$/) {
    if (word(w, n, i, "([Dd][Rr][Oo][Pp]|[Tt][Rr][Uu][Nn][Cc][Aa][Tt][Ee])[ \t\n]|[Dd][Ee][Ll][Ee][Tt][Ee][ \t\n]+[Ff][Rr][Oo][Mm]")) ask("deletes", name)
    return
  }
  if (name == "redis-cli" && word(w, n, i, "^([Ff][Ll][Uu][Ss][Hh].*|[Dd][Ee][Ll])$")) return ask("deletes", name)
  if (name ~ /^(python[0-9.]*|node|perl|ruby|deno|bun)$/ && word(w, n, i, "rmtree|os\\.(remove|unlink|rmdir)|\\.unlink\\(|unlinkSync|rmSync|rm_rf|fs\\.(rm|unlink)"))
    return ask("deletes", name)

  # Git and hosting. A normal push is left to the user's own settings.
  if (name == "git") {
    j = skip_options(w, n, i, "Cc")
    sub1 = w[j]
    if ((sub1 == "clean" && word(w, n, j, "^(-[a-zA-Z]*f|--force)") && !word(w, n, j, "^(-[a-zA-Z]*n[a-zA-Z]*|--dry-run)$")) ||
        (sub1 == "reset" && word(w, n, j, "^--hard$")) ||
        (sub1 == "checkout" && word(w, n, j, "^(--|\\.|-f|--force)$")) ||
        (sub1 == "restore" && (!word(w, n, j, "^(-S|--staged)$") || word(w, n, j, "^(-W|--worktree)$"))) ||
        (sub1 == "branch" && word(w, n, j, "^-D$")) ||
        (sub1 == "tag" && word(w, n, j, "^(-d|--delete)$")) ||
        (sub1 == "stash" && w[j + 1] ~ /^(drop|clear)$/) ||
        (sub1 == "worktree" && w[j + 1] == "remove" && word(w, n, j, "^(-f|--force)$")) ||
        (sub1 == "push" && word(w, n, j, "^(-f|--force.*|-d|--delete|--mirror|--prune|[+:].+)$")))
      ask("deletes", "git " sub1)
    return
  }
  if (name ~ /^(gh|glab)$/) {
    sub1 = w[i + 1]; sub2 = w[i + 2]
    if (sub1 == "api") {
      if (word(w, n, i, "^(-X|--method=?)?DELETE$")) ask("deletes", name " api")
      else if (word(w, n, i, "^(-X|--method=?)?(POST|PUT|PATCH)$") ||
               (sub2 != "graphql" && word(w, n, i, "^(-[fF]|--field|--raw-field|--input)") && !word(w, n, i, "^(-X|--method=?)?GET$")) ||
               (sub2 == "graphql" && word(w, n, i, "mutation|^--input|^query=@"))) ask("sends", name " api")
    } else if (sub2 == "delete") ask("deletes", name " " sub1 " delete")
    else if (sub1 ~ /^(issue|pr|mr|release|gist|discussion)$/ && sub2 ~ /^(create|comment|note|review|merge|close|edit|upload)$/) ask("sends", name " " sub1 " " sub2)
    return
  }

  # Containers and clouds.
  if (name ~ /^(docker|podman|nerdctl)$/) {
    sub1 = w[i + 1]; sub2 = w[i + 2]
    if (sub1 ~ /^(rm|rmi)$/ || sub2 ~ /^(prune|rm)$/ && sub1 ~ /^(system|volume|image|container|network|builder|buildx)$/) ask("deletes", name " " sub1)
    else if (sub1 == "compose" && word(w, n, i, "^down$") && word(w, n, i, "^(-v|--volumes)$")) ask("deletes", name " compose down")
    else if (sub1 == "push" || sub2 == "push") ask("sends", name " push")
    return
  }
  if (name ~ /^(kubectl|oc|gcloud|az|doctl|hcloud|fly|flyctl|heroku)$/ && word(w, n, i, "^([a-z]+:)?(delete|destroy)$")) return ask("deletes", name " delete")
  if (name == "helm" && w[i + 1] ~ /^(uninstall|delete)$/) return ask("deletes", name " " w[i + 1])
  if (name ~ /^(terraform|tofu|pulumi)$/ && word(w, n, i, "^(-?-?destroy)$")) return ask("deletes", name " destroy")
  if (name ~ /^(aws|gsutil|rclone)$/) {
    if (word(w, n, i, "^(rm|rb|--delete|delete.*|purge|terminate-.*)$")) ask("deletes", name)
    else if ((word(w, n, i, "^(cp|mv|sync|copy|move|rsync)$") && w[n] ~ /:/) || word(w, n, i, "^(send-.*|publish)$")) ask("sends", name)
    return
  }

  # Mail, copies to another machine, packages.
  if (name ~ /^(mail|mailx|mutt|neomutt|sendmail|msmtp|swaks|sftp|ftp|send-mailmessage)$/) return ask("sends", name)
  if (name == "scp" && w[n] ~ /:/) return ask("sends", name)
  if (name == "osascript" && word(w, n, i, "(^|[^a-z])send([^a-z]|$)")) return ask("sends", name)
  if (name == "rsync") {
    if (word(w, n, i, "^--(delete|remove-source).*")) ask("deletes", name)
    else if (w[n] ~ /^[^\/]+:/) ask("sends", name)
    return
  }
  if (name ~ /^(npm|pnpm|yarn|cargo|poetry|uv|twine|gem|dotnet|mvn|gradle|gradlew|mvnw)$/) {
    if (word(w, n, i, "^unpublish$")) ask("deletes", name " unpublish")
    else if ((name != "dotnet" && word(w, n, i, "^publish$")) || (word(w, n, i, "^deploy$") && (name != "pnpm" || w[i + 1] == "run")) || (name ~ /^(gem|twine|dotnet)$/ && word(w, n, i, "^(push|upload)$"))) ask("sends", name)
    return
  }

  # Requests that carry data. A request to this machine is no sending.
  if (name ~ /^(curl|wget|http|https|xh|invoke-webrequest|invoke-restmethod|iwr|irm)$/) {
    k = request_kind(w, n, i, name)
    if (k && !only_local(w, n, i)) ask(k, name)
  }
}

function join(w, n, i,   text) {
  for (; i <= n; i++) text = text " " w[i]
  return text
}

# True if auto mode may run this command without its safety check: a plain rm of paths in the
# project folder, also behind some programs that start it. Observed with Claude Code 2.1.358, see
# system-prompt/reports/auto-mode/report.md. Patterns, variables and other paths go to the check.
function runs_unchecked(w, n, i,   path) {
  if (w[i] ~ /^\\?(builtin|command|nohup|nice|stdbuf|time|timeout)$/) return 1
  if (w[i] !~ /^\\?rm$/) return 0
  for (i++; i <= n; i++) {
    path = w[i]
    if (path ~ /[*?\[{]|\$[A-Za-z_{]|^~|(^|\/)\.\.(\/|$)/) return 0
    if (path ~ /^\// && !inside(path, folder) && !inside(path, ENVIRON["CLAUDE_PROJECT_DIR"])) return 0
  }
  return 1
}

function inside(path, parent) {
  return parent != "" && index(path "/", parent "/") == 1
}

# True if a delete command names only files inside the folder for temporary files.
function only_temporary(w, n, i,   some) {
  for (i++; i <= n; i++) {
    if (w[i] ~ /^-/ || w[i] ~ /^[0-9]*>/) continue
    if (w[i] !~ /^(\/private)?\/tmp\/[A-Za-z0-9_.-]/ || w[i] ~ /\.\./) return 0
    some = 1
  }
  return some
}

function only_local(w, n, i,   some) {
  for (i++; i <= n; i++) {
    if (w[i] ~ /^(https?:\/\/)?(localhost|127\.0\.0\.1|\[::1\])([:\/]|$)/) some = 1
    else if (w[i] ~ /^https?:\/\//) return 0
  }
  return some
}

# Returns "deletes" or "sends" if a web request does more than read, or "".
function request_kind(w, n, i, name,   kind, k, c, method, get) {
  for (i++; i <= n; i++) {
    method = ""
    if (w[i] == "--get") get = 1
    if (w[i] ~ /^(--request|--method|-[Mm]ethod)$/) method = w[i + 1]
    else if (w[i] ~ /^--(request|method)=/) method = substr(w[i], index(w[i], "=") + 1)
    else if (w[i] ~ /^--(data|form|json|upload-file|post-data|post-file|body-data|body-file)/ || w[i] ~ /^-([Bb]ody|[Ii]n[Ff]ile)$/) kind = "sends"
    else if (name ~ /^(http|https|xh)$/ && w[i] ~ /^[A-Z]+$/) method = w[i]
    else if (name == "curl" && w[i] ~ /^-[A-Za-z]/) {
      for (k = 2; k <= length(w[i]); k++) {  # short options in one word, such as -sX
        c = substr(w[i], k, 1)
        if (c == "G") get = 1  # the data becomes part of the address
        if (c ~ /[dFT]/) { kind = "sends"; break }
        if (c == "X") { method = k < length(w[i]) ? substr(w[i], k + 1) : w[i + 1]; break }
        if (c ~ /[oHuAebcmwxrCKEPtYyzQUD]/) break  # the rest is the value of this option
      }
    }
    method = toupper(method)
    if (method == "DELETE") return "deletes"
    if (method ~ /^(POST|PUT|PATCH)$/) kind = "sends"
  }
  return get ? "" : kind
}
