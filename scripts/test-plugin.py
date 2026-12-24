#!/usr/bin/env python3
"""Test the installed plugins in a real Claude Code, without a model and without an account.

Usage: scripts/test-plugin.py

The script installs each plugin from this repository into an empty home folder, as a user does.
Then it starts `claude -p` against a small server on this machine that plays the model. The
server records what Claude Code sends and answers with prepared tool calls. So the script shows
what reaches the model and what Claude Code allows. It does not show how a model behaves:
the cases in plugins/styles/evals/ do that, and they need an account.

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
MARKETPLACE = "rbe-system-prompt"
STYLES = {"clear-and-careful": "plugins/styles/output-styles/general.md"}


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
    """A user with an empty home folder who installed one plugin from this repository."""

    def __init__(self, folder, plugin):
        self.model = Model()
        self.home, self.project = os.path.join(folder, "home"), os.path.join(folder, "project")
        os.makedirs(self.home)
        os.makedirs(self.project)
        self.env = {"PATH": os.environ["PATH"], "HOME": self.home, "ANTHROPIC_BASE_URL": self.model.url,
                    "ANTHROPIC_API_KEY": "none", "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC": "1"}
        self.claude("plugin", "marketplace", "add", ROOT)
        self.claude("plugin", "install", f"{plugin}@{MARKETPLACE}")

    def claude(self, *args):
        run = subprocess.run(["claude", *args], cwd=self.project, env=self.env, stdin=subprocess.DEVNULL,
                             capture_output=True, text=True, timeout=120)
        if run.returncode:
            sys.exit(f"claude {' '.join(args)} failed:\n{run.stdout}{run.stderr}")
        return run.stdout

    def session(self, tool_calls=(), *options):
        """Run one session in which the model makes these tool calls. Return all requests."""
        self.model.requests.clear()
        self.model.tool_calls[:] = tool_calls
        self.claude("-p", "hello", *options)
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


def test_style(user, plugin):
    with open(os.path.join(ROOT, STYLES[plugin]), encoding="utf-8") as f:
        style = f.read().split("---\n", 2)[2].strip()
    user.write("CLAUDE.md", "Project rule: name the ticket.\n")
    sent = texts(user.session()[0])
    check(f"{plugin}: the whole style reaches the model without a choice by the user", style in sent)
    check(f"{plugin}: the project's CLAUDE.md reaches the model too", "Project rule: name the ticket." in sent)


def main():
    for plugin in STYLES:
        with tempfile.TemporaryDirectory() as folder:
            user = User(folder, plugin)
            test_style(user, plugin)
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
