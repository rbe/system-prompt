#!/usr/bin/env python3
"""Test the installed plugins in a real Claude Code, without a model and without an account.

Usage: scripts/test-plugin.py

The script installs the plugins from this repository into an empty home folder, as a user does.
Then it starts `claude -p` against a small server on this machine that plays the model. The
server records what Claude Code sends and answers with prepared tool calls. So the script shows
what reaches the model and what Claude Code allows. It does not show how a model behaves:
scripts/test-auto-mode.py does that, and it needs an account.

It needs Python 3 and Claude Code (`claude`).
"""
import json
import os
import subprocess
import sys
import tempfile
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
with open(os.path.join(ROOT, ".claude-plugin/marketplace.json"), encoding="utf-8") as f:
    LISTING = json.load(f)
MARKETPLACE = LISTING["name"]
PLUGIN = next(p["name"] for p in LISTING["plugins"] if p["source"] == "./plugins/styles")
REQUEST_PLUGIN = next(p["name"] for p in LISTING["plugins"] if p["source"] == "./plugins/write-prompt")


class Model:
    """Plays the model: records each request, and answers with the next prepared tool call."""

    def __init__(self):
        self.requests, self.tool_calls = [], []
        model = self

        class Handler(BaseHTTPRequestHandler):
            protocol_version = "HTTP/1.1"

            def log_message(self, *args):
                pass

            def reply(self, body, kind):
                self.send_response(200)
                self.send_header("Content-Type", kind)
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                if self.command != "HEAD":
                    self.wfile.write(body)

            def do_GET(self):
                self.reply(b"{}", "application/json")

            do_HEAD = do_GET

            def do_POST(self):
                request = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")
                self.reply(model.answer(request), "text/event-stream")

        self.server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        self.url = f"http://127.0.0.1:{self.server.server_port}"
        threading.Thread(target=self.server.serve_forever, daemon=True).start()

    def answer(self, request):
        self.requests.append(request)
        call = self.tool_calls.pop(0) if self.tool_calls and request.get("tools") else None
        if call:
            block = {"type": "tool_use", "id": f"toolu_{len(self.requests)}", "name": call[0], "input": {}}
            delta = {"type": "input_json_delta", "partial_json": json.dumps(call[1])}
        else:
            block = {"type": "text", "text": ""}
            delta = {"type": "text_delta", "text": "ok"}
        message = {"id": f"msg_{len(self.requests)}", "type": "message", "role": "assistant", "content": [],
                   "model": request.get("model", ""), "stop_reason": None, "stop_sequence": None,
                   "usage": {"input_tokens": 1, "output_tokens": 1}}
        events = [
            {"type": "message_start", "message": message},
            {"type": "content_block_start", "index": 0, "content_block": block},
            {"type": "content_block_delta", "index": 0, "delta": delta},
            {"type": "content_block_stop", "index": 0},
            {"type": "message_delta", "usage": {"output_tokens": 1},
             "delta": {"stop_reason": "tool_use" if call else "end_turn", "stop_sequence": None}},
            {"type": "message_stop"},
        ]
        return "".join(f"event: {e['type']}\ndata: {json.dumps(e)}\n\n" for e in events).encode()


class User:
    """A user with an empty home folder who installed the plugin with the hooks from this repository."""

    def __init__(self, folder):
        self.model = Model()
        self.home, self.project = os.path.join(folder, "home"), os.path.join(folder, "project")
        os.makedirs(self.home)
        os.makedirs(self.project)
        self.env = {"PATH": os.environ["PATH"], "HOME": self.home, "ANTHROPIC_BASE_URL": self.model.url,
                    "ANTHROPIC_API_KEY": "none", "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC": "1",
                    "IS_SANDBOX": "1"}  # lets root skip permissions in a container
        self.claude("plugin", "marketplace", "add", ROOT)
        self.claude("plugin", "install", f"{PLUGIN}@{MARKETPLACE}")

    def claude(self, *args):
        run = subprocess.run(["claude", *args], cwd=self.project, env=self.env, stdin=subprocess.DEVNULL,
                             capture_output=True, text=True, timeout=120)
        # The server here offers no safety check, so auto mode refuses some commands and says so.
        if run.returncode and "[auto_mode_unchecked]" not in run.stderr + run.stdout:
            sys.exit(f"claude {' '.join(args)} failed:\n{run.stdout}{run.stderr}")
        return run.stdout

    def session(self, tool_calls=(), *options, message="hello"):
        """Run one session in which the model makes these tool calls. Return all requests."""
        self.model.requests.clear()
        self.model.tool_calls[:] = tool_calls
        self.claude("-p", message, *options)
        return list(self.model.requests)

    def write(self, path, text):
        full = os.path.join(self.project, path)
        os.makedirs(os.path.dirname(full), exist_ok=True)
        with open(full, "w", encoding="utf-8") as f:
            f.write(text)


def texts(value):
    """Return all strings in a request, one after the other."""
    if isinstance(value, str):
        return value
    if isinstance(value, dict):
        value = value.values()
    return "\n".join(texts(v) for v in value) if hasattr(value, "__iter__") else ""


failed = 0


def check(name, passed):
    global failed
    failed += not passed
    print(f"{'ok  ' if passed else 'FAIL'}  {name}")


def test_no_text(user):
    """The plugin must not add a prompt for the model: the prompts are only text to copy."""
    task = ("Agent", {"description": "Read", "prompt": "Read the notes.", "subagent_type": "general-purpose"})
    sent = [texts(r) for r in user.session([task])]
    for name in ("general-system-prompt.md", "general-system-prompt-core.md", "subagent-rules.md", "source-rule.md"):
        with open(os.path.join(ROOT, "docs", name), encoding="utf-8") as f:
            lines = [line for line in f.read().splitlines() if len(line) > 60]
        check(f"no plugin text: {name} reaches neither the conversation nor a subagent",
              not any(line in text for line in lines for text in sent))


def test_output_style(user):
    """SETUP.md says how to use the full prompt without a plugin."""
    subprocess.run(["make", "-s", "install-full-prompt", f"HOME={user.home}"], cwd=ROOT, check=True, stdout=subprocess.DEVNULL)
    with open(os.path.join(ROOT, "docs/general-system-prompt.md"), encoding="utf-8") as f:
        prompt = f.read().strip()
    chosen = json.dumps({"outputStyle": "general-system-prompt"})
    check("make install-full-prompt: the prompt reaches the model if the user chose the style",
          prompt in texts(user.session((), "--settings", chosen)[0]))
    check("make install-full-prompt: without that choice it does not", prompt not in texts(user.session()[0]))


def test_hook(user):
    # Every tool is allowed here, so only the hook can stop a call. Nobody can answer a prompt
    # in this kind of session, so Claude Code refuses the call.
    def run(command, *options):
        user.write("old/a.txt", "x")
        last = user.session([("Bash", {"command": command, "description": "Run"})], "--allowedTools", "Bash", *options)[-1]
        return os.path.exists(os.path.join(user.project, "old/a.txt")), texts(last)

    kept, sent = run("rm -rf old")
    check("hook: a delete command does not run without the user", kept and "clear-and-careful: 'rm'" in sent)
    kept, sent = run("rm -rf old", "--permission-mode", "bypassPermissions")
    check("hook: the same holds if the user skips permissions", kept)
    kept, sent = run("rm -rf old", "--permission-mode", "auto")
    check("hook: in auto mode it stops a deletion that Claude Code does not check", kept and "clear-and-careful: 'rm'" in sent)
    kept, sent = run("git reset --hard", "--permission-mode", "auto")
    check("hook: in auto mode it leaves other commands to the check of Claude Code", "clear-and-careful: '" not in sent)
    strict = {"pluginConfigs": {f"{PLUGIN}@{MARKETPLACE}": {"options": {"ask_in_auto_mode": True}}}}
    kept, sent = run("git reset --hard", "--permission-mode", "auto", "--settings", json.dumps(strict))
    check("hook: with ask_in_auto_mode, it stops those commands too", "clear-and-careful: 'git reset'" in sent)
    user.env["CLAUDE_CODE_REMOTE"] = "true"
    kept, sent = run("rm -rf old")
    check("hook: in a cloud session it does not ask", not kept)
    user.env["CLAUDE_PLUGIN_OPTION_ASK_IN_CLOUD_SESSIONS"] = "true"
    kept, sent = run("rm -rf old")
    check("hook: in a cloud session it asks if the environment sets the variable", kept and "clear-and-careful: 'rm'" in sent)
    del user.env["CLAUDE_CODE_REMOTE"], user.env["CLAUDE_PLUGIN_OPTION_ASK_IN_CLOUD_SESSIONS"]
    kept, sent = run("echo done > old/b.txt; cat old/b.txt")
    check("hook: other commands run", "clear-and-careful: '" not in sent and os.path.exists(os.path.join(user.project, "old/b.txt")))
    off = {"pluginConfigs": {f"{PLUGIN}@{MARKETPLACE}": {"options": {"ask_before_deleting": False}}}}
    with open(os.path.join(user.home, ".claude/settings.json"), encoding="utf-8") as f:
        settings = {**json.load(f), **off}
    with open(os.path.join(user.home, ".claude/settings.json"), "w", encoding="utf-8") as f:
        json.dump(settings, f)
    kept, sent = run("rm -rf old")
    check("hook: the user can switch the question off", not kept)


def test_copies(user):
    """A file that Git does not hold is copied before each kind of change, without a question."""
    agenda = os.path.join(user.project, "agenda.md")

    def run(change, *options):
        # The model must have read a file before Claude Code lets it edit the file.
        user.write("agenda.md", "12 January\n")
        sent = texts(user.session([("Read", {"file_path": agenda}), change], *options)[-1])
        with open(agenda, encoding="utf-8") as f:
            changed = f.read() != "12 January\n"
        kept = []
        for path, _, names in os.walk(os.path.join(user.home, ".claude/kept-copies")):
            for name in names:
                if name.endswith("-agenda.md"):
                    with open(os.path.join(path, name), encoding="utf-8") as f:
                        kept.append(f.read())
                    os.remove(os.path.join(path, name))
        return changed, kept == ["12 January\n"], " is kept as " in sent

    edit = ("Edit", {"file_path": agenda, "old_string": "12", "new_string": "19"})
    write = ("Write", {"file_path": agenda, "content": "19 January\n"})
    shell = ("Bash", {"command": "sed -i s/12/19/ agenda.md", "description": "Edit"})
    for name, change in (("Edit", edit), ("Write", write), ("sed -i", shell)):
        check(f"copy: {name} runs without a question, a copy is there, and the model learns its place",
              run(change, "--allowedTools", "Bash", "Edit", "Write") == (True, True, True))
    check("copy: the same in auto mode", run(edit, "--permission-mode", "auto") == (True, True, True))
    changed, _, _ = run(edit)
    check("copy: the hook does not allow an edit that the user did not allow", not changed)


def test_request(user):
    """/request must load the skill together with the text that the user typed after it."""
    user.claude("plugin", "install", f"{REQUEST_PLUGIN}@{MARKETPLACE}")
    with open(os.path.join(ROOT, "plugins/write-prompt/skills/request/SKILL.md"), encoding="utf-8") as f:
        steps = f.read().split("---", 2)[2].strip()
    for command in ("/request", f"/{REQUEST_PLUGIN}:request"):
        sent = texts(user.session(message=f"{command} Write the invitation for our workshop.")[0])
        check(f"request: {command} loads the skill with the request",
              steps in sent and "Write the invitation for our workshop." in sent)
    check("request: without the command, its steps do not reach the model", steps not in texts(user.session()[0]))


def main():
    # Not in /tmp: the hooks have special rules for temporary files.
    with tempfile.TemporaryDirectory(prefix="plugin-test-", dir=os.path.expanduser("~")) as folder:
        user = User(folder)
        test_no_text(user)
        test_output_style(user)
        test_copies(user)
        test_hook(user)
        test_request(user)
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
