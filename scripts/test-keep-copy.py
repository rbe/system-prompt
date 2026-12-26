#!/usr/bin/env python3
"""Test which files plugins/styles/hooks/keep-copy.sh copies before a tool call, and which not.

Usage: scripts/test-keep-copy.py

Each case works in a new folder with its own home folder. The Bash commands really run there, so
the test compares the copy with the file from before the command. It needs Python 3, awk and Git.
"""
import json
import os
import subprocess
import sys
import tempfile

HOOK = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../plugins/styles/hooks/keep-copy.sh")
OLD = "Date: 12 January\n"
EDIT_WITH_PYTHON = "python3 - <<'END'\np = 'agenda.md'\ns = open(p).read()\nopen(p, 'w').write(s.replace('12', '19'))\nEND"

# Every command changes agenda.md, which no Git repository holds.
CHANGES = r"""
sed -i 's/12/19/' agenda.md
sed -i.bak -e 's/12/19/' ./agenda.md
sed --in-place 's/12/19/' "agenda.md"
sed -E -i "s/12/19/" "$PWD/agenda.md"
perl -pi -e 's/12/19/' agenda.md
echo new > agenda.md
echo new >agenda.md
echo new>agenda.md
echo new >> agenda.md
echo new 2>/dev/null 1>agenda.md
echo new | tee agenda.md
echo new | tee -a agenda.md >/dev/null
sed 's/12/19/' agenda.md > new.md && mv new.md agenda.md
cp other.md agenda.md
cp -f other.md agenda.md 2>/dev/null
mkdir -p in && cp other.md in/agenda.md && cp in/agenda.md .
mkdir -p in && cp other.md in/agenda.md && mv -t . in/agenda.md
cd sub && sed -i 's/12/19/' ../agenda.md
(cd sub && ls) && sed -i 's/12/19/' agenda.md
sed -i 's/12/19/' *.md
for f in *.md; do sed -i 's/12/19/' "$f"; done
for f in other.md agenda.md; do echo new > ${f}; done
F=agenda.md; sed -i 's/12/19/' "$F"
D=$PWD; echo new > "$D/agenda.md"
bash -c "sed -i 's/12/19/' agenda.md"
find . -name x -o -name agenda.md | head -1; env A=1 sed -i 's/12/19/' agenda.md
python3 -c "open('agenda.md', 'w').write('new')"
python3 -c 'from pathlib import Path; Path("agenda.md").write_text("new")'
node -e 'require("fs").writeFileSync("agenda.md", "new")'
truncate -s 3 agenda.md
(cat agenda.md; echo a) > in.md; sort -u -o agenda.md in.md
sort -ru agenda.md other.md -o agenda.md
sort --output=agenda.md other.md
printf new | dd of=agenda.md 2>/dev/null
"""
SCRIPTS = ["cat > agenda.md <<'END'\nnew\nEND", "cat <<END > agenda.md\nit's new\nEND", EDIT_WITH_PYTHON,
           "python3 <<'END'\n# don't lose it\nf = \"agenda.md\"\nopen(f, 'w').write('new')\nEND"]

NO_CHANGES = r"""
cat agenda.md
grep -n 'a > b' agenda.md
sed 's/12/19/' agenda.md
sed -n 1p agenda.md 2>/dev/null
cp agenda.md new.md
wc -l < agenda.md > count.txt
python3 -c "print('agenda.md')"
ls -la 2>&1 | head -3
echo 'sed -i s/a/b/ agenda.md'
"""


class Session:
    """A project folder and a home folder, and the tool calls of one session in them."""

    def __init__(self, root, **options):
        # The hook leaves out /tmp, so the folder must be elsewhere.
        self.folder = tempfile.TemporaryDirectory(prefix="keep-copy-test-", dir=root)
        self.home, self.project = os.path.join(self.folder.name, "home"), os.path.join(self.folder.name, "my \"pröject\" $x")
        os.makedirs(self.home)
        os.makedirs(os.path.join(self.project, "sub"))
        self.env = {"PATH": os.environ["PATH"], "HOME": self.home, **options}
        self.id = "session-1"
        self.write("agenda.md", OLD)
        self.write("other.md", "other\n")

    def write(self, name, text):
        with open(os.path.join(self.project, name), "w", encoding="utf-8") as f:
            f.write(text)

    def git(self, *args):
        subprocess.run(["git", "-c", "user.name=T", "-c", "user.email=t@example.com", "-c", "commit.gpgsign=false", *args],
                       cwd=self.project, env=self.env, check=True, capture_output=True)

    def hook(self, event, tool, given):
        call = {"session_id": self.id, "cwd": self.project, "hook_event_name": event, "tool_name": tool, "tool_input": given}
        run = subprocess.run(["sh", HOOK], input=json.dumps(call, ensure_ascii=False).encode(), env=self.env,
                             capture_output=True, timeout=60)
        if run.returncode or run.stderr:
            sys.exit(f"The hook failed on {given}: {run.stderr.decode()}")
        return json.loads(run.stdout) if run.stdout else {}

    def bash(self, command):
        answer = self.hook("PreToolUse", "Bash", {"command": command})
        subprocess.run(["bash", "-c", command], cwd=self.project, env=self.env, capture_output=True, check=False)
        self.hook("PostToolUse", "Bash", {"command": command})
        return answer

    def edit(self, name, text, tool="Write"):
        given = {"content": text, "file_path": os.path.join(self.project, name)}
        answer = self.hook("PreToolUse", tool, given)
        self.write(name, text)
        self.hook("PostToolUse", tool, given)
        return answer

    def copies(self, name="agenda.md"):
        """Return the texts of all copies of this file, the oldest first."""
        texts = []
        for path, _, names in sorted(os.walk(os.path.join(self.home, ".claude/kept-copies"))):
            for copy in sorted(names):
                if copy.endswith("-" + name):
                    with open(os.path.join(path, copy), encoding="utf-8") as f:
                        texts.append(f.read())
        return texts


def cases(new):
    for command in [*CHANGES.strip().splitlines(), *SCRIPTS]:
        s = new()
        answer = s.bash(command)
        with open(os.path.join(s.project, "agenda.md"), encoding="utf-8") as f:
            changed = f.read() != OLD
        yield f"copy before: {command}", changed and s.copies() == [OLD] and "agenda.md" in answer.get("systemMessage", "")
    for command in NO_CHANGES.strip().splitlines():
        s = new()
        yield f"no copy before: {command}", s.bash(command) == {} and not s.copies()

    s = new()
    answer = s.edit("agenda.md", "new")
    yield "Write: a copy", s.copies() == [OLD]
    yield "the answer takes no decision on the permission", "permissionDecision" not in json.dumps(answer)
    copy = answer["systemMessage"].split(" is kept as ")[1]
    yield "the message names the copy, also with special signs in the path", os.path.isfile(copy)
    yield "only the user can read the copy", os.stat(os.path.dirname(copy)).st_mode & 0o077 == 0
    yield "a second edit in the session: no second copy", s.edit("agenda.md", "newer", "Edit") == {} and s.bash("echo 1 > agenda.md") == {} and s.copies() == [OLD]
    s.write("agenda.md", "by the user\n")
    s.edit("agenda.md", "again")
    yield "the user changed the file in between: a second copy", sorted(s.copies()) == sorted([OLD, "by the user\n"])
    s.id = "session-2"
    s.edit("agenda.md", "next day")
    yield "a new session: a copy of the state it found", "again" in s.copies()

    s = new()
    s.id = "session-1"
    s.edit("agenda.md", "new")
    s.write("agenda.md", OLD)
    s.id = "session-2"
    answer = s.edit("agenda.md", "new")
    yield "the same content is not kept twice", s.copies() == [OLD] and "already kept" in answer["systemMessage"]

    s = new()
    yield "a file that Claude created: no copy", s.edit("fresh.md", "1") == {} and s.edit("fresh.md", "2") == {}
    s = new()
    s.bash("mv agenda.md renamed.md")
    s.edit("renamed.md", "new")
    yield "a file of the user that Claude moved first: a copy", s.copies("renamed.md") == [OLD]
    s = new()
    s.write("a[1].md", OLD)
    s.edit("a[1].md", "new")
    yield "a file name with pattern signs: a copy", s.copies("a[1].md") == [OLD]
    s = new()
    s.hook("PreToolUse", "NotebookEdit", {"notebook_path": os.path.join(s.project, "agenda.md"), "new_source": "x"})
    yield "NotebookEdit: a copy", s.copies() == [OLD]
    s = new()
    os.symlink("agenda.md", os.path.join(s.project, "link.md"))
    s.edit("link.md", "new")
    yield "a link: a copy of the file behind it", s.copies() == [OLD]
    s = new()
    s.write("empty.md", "")
    yield "an empty file: no copy", s.edit("empty.md", "new") == {}
    s = new()
    s.write("agenda.md", "x" * 10485761)
    yield "a file over 10 MB: no copy, and a message", "larger than 10 MB" in s.edit("agenda.md", "x" * 10485762)["systemMessage"] and not s.copies()
    s = new()
    for number in range(103):
        s.write(f"{number}.txt", f"{number}\n")
    answer = s.bash("sed -i s/1/2/ *.txt")
    yield "more than 100 files: 100 copies, and a message", "more than 100" in answer["systemMessage"] and answer["systemMessage"].count(" is kept as ") == 100
    s = new()
    with open(os.path.join(s.home, ".claude"), "w", encoding="utf-8"):
        pass  # a file in place of the folder, so nothing can be written there
    yield "no copy possible: a message, and the call goes on", "failed" in s.edit("agenda.md", "new")["systemMessage"]
    s = new(CLAUDE_PLUGIN_OPTION_KEEP_COPIES="false")
    yield "switched off: no copy", s.edit("agenda.md", "new") == {} and not s.copies()

    def repository():
        s = new()
        s.git("init", "-q")
        s.write(".gitignore", "secret.env\n")
        s.git("add", "agenda.md", ".gitignore")
        s.git("commit", "-q", "-m", "x")
        return s
    s = repository()
    yield "Git: a committed file: no copy", s.edit("agenda.md", "new") == {} and s.bash("sed -i s/new/newer/ agenda.md") == {}
    s = repository()
    s.write("agenda.md", "not committed\n")
    s.edit("agenda.md", "new")
    yield "Git: a file with changes that are not committed: a copy", s.copies() == ["not committed\n"]
    s = repository()
    s.write("agenda.md", "not committed\n")
    s.bash("git checkout -- agenda.md")
    yield "Git: the same before git checkout -- file", s.copies() == ["not committed\n"]
    s = repository()
    s.edit("other.md", "new")
    yield "Git: a file that is not added: a copy", s.copies("other.md") == ["other\n"]
    s = repository()
    s.write("secret.env", "KEY=1\n")
    s.bash("echo KEY=2 > secret.env")
    yield "Git: an ignored file: a copy", s.copies("secret.env") == ["KEY=1\n"]
    s = new()
    s.git("init", "-q")
    s.edit("agenda.md", "new")
    yield "Git: a repository without a commit: a copy", s.copies() == [OLD]


def main():
    total = failed = 0
    with tempfile.TemporaryDirectory(prefix="keep-copy-", dir=os.path.expanduser("~")) as root:
        for name, passed in cases(lambda **options: Session(root, **options)):
            total += 1
            if not passed:
                failed += 1
                print(f"FAIL  {name}")
    print(f"{total - failed} of {total} cases are handled as expected.")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
