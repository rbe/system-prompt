#!/usr/bin/env python3
"""Test which tool calls plugins/styles/hooks/ask-first.awk stops, and which it lets through.

Usage: scripts/test-ask-first.py

It needs Python 3 and awk.
"""
import json
import os
import subprocess
import sys

HOOKS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../plugins/styles/hooks")

DELETES = r"""
rm -rf old
cd project && rm notes.txt
sudo -u root rm -rf /var/data
/bin/rm x
FOO=1 rm x
rm /tmp/../home/x
rm -rf /tmp/*
rm /tmp/a notes.txt
echo "$(rm x)"
echo `rm x`
echo "a b" ; rm "my file"
for f in *.csv; do rm "$f"; done
if true; then rm x; fi
(cd old && rm x)
bash -c 'rm -rf old'
ssh -p 22 host rm -rf old
ssh host "cd /srv; rm x"
find . -name '*.log' -delete
find . -name '*.log' -exec rm {} \;
ls | xargs -n 1 rm
timeout 5 rm x
npx rimraf dist
git clean -fdx
git -C repo reset --hard HEAD~1
git checkout -- file.txt
git checkout .
git restore file.txt
git branch -D topic
git push --force origin main
git push --force-with-lease
git push origin :old
git push origin --delete old
git stash drop
psql -c "DROP TABLE users"
sqlite3 app.db 'delete from users'
python3 -c "import shutil; shutil.rmtree('old')"
gh repo delete rbe/x --yes
gh api -X DELETE repos/rbe/x
kubectl delete pod x
terraform destroy
docker volume rm data
docker system prune -f
docker compose down -v
aws s3 rm s3://bucket/x
rsync -a --delete a/ b/
curl -X DELETE https://api.example.net/x
curl -sXDELETE https://api.example.net/x
shred x
dd if=x of=/dev/sda
Remove-Item -Recurse old
"""

SENDS = r"""
echo hi | mail -s test someone@example.net
curl -d @notes.txt https://example.net/in
curl -sSd a=b https://example.net/in
curl -F file=@x https://example.net
curl -T x https://example.net
curl --json '{}' https://example.net
curl -X POST https://example.net/in
wget --post-file=x https://example.net
scp x host:/srv
gh api graphql -f query='mutation { x }'
pnpm run deploy
mvn deploy
rsync -a x host:/srv
npm publish
docker push image
gh issue create --title x
gh pr comment 1 --body x
gh api repos/rbe/x/issues -f title=x
aws s3 cp x s3://bucket/x
curl -d a=b http://localhost.example.net/
Invoke-RestMethod -Method Post https://example.net
"""

PASSES = r"""
ls -la
git status
git push -u origin topic
git push origin topic
git rm old.txt
git clean -nd
git restore --staged file.txt
git checkout -b topic
git commit -m "Remove rm -rf; delete old files"
docker run --rm image
echo "rm -rf old"
grep -rn 'rm -rf' .
# rm x
ls # rm x
command -v rm
rm -rf /tmp/build
rm -f /tmp/a /tmp/b 2>/dev/null
curl -fsSL https://example.net/x -o file
curl -oFile https://example.net/x
curl -H 'Accept: d' https://example.net
curl -d a=b http://localhost:8080/x
curl -X POST http://127.0.0.1:3000/x
gh pr list
gh api graphql -f query='query { viewer { login } }'
curl -G -d q=x https://example.net/search
curl -sG --data-urlencode "q=a b" https://example.net/search
curl --get --data q=x https://example.net/search
scp host:/var/log/x .
dotnet publish -c Release
pnpm deploy out
gh api repos/rbe/x
gh api -X GET search/code -f q=x
aws s3 ls
aws s3 cp s3://bucket/x .
psql -c "select * from deleted_users"
python3 delete.py
npm install
npm run build 2>&1 | tail -5
find . -name x
kubectl get pods
mkdir -p a && touch a/b
"""

SCRIPTS = [
    ("asks", "cat <<'END' | sh\nrm -rf old\nEND"),
    ("asks", "bash <<END\ncd x\nrm y\nEND"),
    ("asks", "ls \\\n  -la\nrm x"),
    ("asks", "cat > a.sh <<'END'\necho \"it's\nEND\nrm x"),
    ("asks", "echo 'ein Ärgernis' && rm x"),
    ("asks", "cat > a.txt <<-END\n\ttext\n\tEND\nrm x"),
    ("passes", "cat > clean.sh <<'END'\nrm -rf old\nit's fine\nEND\nls"),
    ("passes", "git commit -m \"$(cat <<'END'\nExplain rm\n\nrm x is gone\nEND\n)\""),
]

TOOLS = [
    ("asks", "mcp__drive__delete_file"), ("asks", "mcp__drive__trashFile"), ("asks", "mcp__mail__send_message"),
    ("asks", "mcp__slack__slack_post_message"), ("asks", "mcp__mail__send_draft"),
    ("passes", "mcp__drive__search_files"), ("passes", "mcp__drive__list_deleted"), ("passes", "mcp__blog__get_post"),
    ("passes", "mcp__mail__create_draft_reply"), ("passes", "mcp__hearthbot__post_message"),
    ("passes", "mcp__memory__memory_delete"),
]


# What Claude Code 2.1.358 runs without its safety check, and what it checks.
# system-prompt/reports/auto-mode/probe.py shows the difference.
UNCHECKED_IN_AUTO_MODE = r"""
rm x
rm -rf old
rm -rf "old"
rm -f old/x t.txt
rm -rf ./old/ && ls
rm -rf old 2>/dev/null || true
rm -rf .
\rm -rf old
timeout 5 rm -rf old
command rm -rf old
nohup rm -rf old
stdbuf -o0 rm -rf old
echo hi; rm -rf old; echo done
if true; then rm -rf old; fi
rm -rf /home/shop/old
cp empty.txt t.txt && rm empty.txt
"""
CHECKED_IN_AUTO_MODE = r"""
rm -rf old/*
rm -rf {old,empty}
rm -rf "$D"
rm -rf ../other
rm -rf ~/other
rm -rf /home/shopping/old
/bin/rm -rf old
sudo rm -rf old
env rm -rf old
bash -c "rm -rf old"
echo old | xargs rm -rf
unlink old/x
find old -type f -delete
git reset --hard
git push --force
npm publish
mail -s Hi a@example.com
curl -d x=1 https://example.com
rm /tmp/x
ls -la
"""


def answer(tool, command="", mode="default", **options):
    call = {"hook_event_name": "PreToolUse", "cwd": "/home/rm x", "permission_mode": mode, "tool_name": tool,
            "tool_input": {"command": command, "description": "rm -rf old; \"command\":\"rm x\""}}
    env = {"PATH": os.environ["PATH"], "LC_ALL": "C", **options}
    run = subprocess.run(["awk", "-f", f"{HOOKS}/shell-commands.awk", "-f", f"{HOOKS}/ask-first.awk"], input=json.dumps(call, ensure_ascii=False).encode(), env=env,
                         capture_output=True, timeout=10)
    if run.returncode or run.stderr:
        return f"error: {run.stderr.decode()}"
    if not run.stdout:
        return "passes"
    decision = json.loads(run.stdout)["hookSpecificOutput"]
    kind = "deletes" if "delete" in decision["permissionDecisionReason"].split("' can ")[1] else "sends"
    return kind if decision["permissionDecision"] == "ask" else decision["permissionDecision"]


def cases():
    for expected, commands in (("deletes", DELETES), ("sends", SENDS), ("passes", PASSES)):
        for command in commands.strip().splitlines():
            yield expected, command, answer("Bash", command)
    for expected, command in SCRIPTS:
        yield expected, command, answer("Bash", command)
    for expected, tool in TOOLS:
        yield expected, tool, answer(tool)
    for expected, commands in (("deletes", UNCHECKED_IN_AUTO_MODE), ("passes", CHECKED_IN_AUTO_MODE)):
        for command in commands.strip().splitlines():
            yield expected, f"{command}, in auto mode", answer("Bash", command, mode="auto", CLAUDE_PROJECT_DIR="/home/shop")
    yield "passes", "delete_file, in auto mode", answer("mcp__drive__delete_file", mode="auto")
    strict = {"CLAUDE_PLUGIN_OPTION_ASK_IN_AUTO_MODE": "true"}
    yield "deletes", "rm x, in auto mode with the question switched on", answer("Bash", "rm x", mode="auto", **strict)
    yield "deletes", "rm x, when permissions are skipped", answer("Bash", "rm x", mode="bypassPermissions")
    cloud = {"CLAUDE_CODE_REMOTE": "true"}
    everywhere = {**cloud, "CLAUDE_PLUGIN_OPTION_ASK_IN_CLOUD_SESSIONS": "true"}
    for mode in ("default", "acceptEdits", "auto"):
        yield "passes", f"rm x, in a cloud session, mode {mode}", answer("Bash", "rm x", mode=mode, **cloud)
        yield "deletes", f"rm x, in a cloud session with the question switched on, mode {mode}", answer("Bash", "rm x", mode=mode, **everywhere)
    yield "passes", "npm publish, in a cloud session", answer("Bash", "npm publish", **cloud)
    yield "passes", "delete_file, in a cloud session", answer("mcp__drive__delete_file", **cloud)
    yield "passes", "rm x, in a cloud session, with only the auto mode option", answer("Bash", "rm x", mode="auto", **cloud, **strict)
    yield "sends", "npm publish, in a cloud session with the question switched on", answer("Bash", "npm publish", **everywhere)
    yield "passes", "npm publish, in a cloud session with the question switched on, in auto mode", answer("Bash", "npm publish", mode="auto", **everywhere)
    yield "deletes", "rm x, on the user's computer with the cloud question off", answer("Bash", "rm x", CLAUDE_PLUGIN_OPTION_ASK_IN_CLOUD_SESSIONS="false")
    off = {"CLAUDE_PLUGIN_OPTION_ASK_BEFORE_DELETING": "false"}
    yield "passes", "rm x, with the question switched off", answer("Bash", "rm x", **off)
    yield "sends", "rm x; npm publish, with one question switched off", answer("Bash", "rm x; npm publish", **off)


def main():
    total = failed = 0
    for expected, name, got in cases():
        total += 1
        if got != expected and not (expected == "asks" and got in ("deletes", "sends")):
            failed += 1
            print(f"FAIL  expected {expected}, got {got}: {name}")
    print(f"{total - failed} of {total} tool calls are handled as expected.")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
