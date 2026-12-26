#!/usr/bin/env python3
"""Run the recorded calls of the agents again with the hook, and check the copies.

Usage: replay.py round-1 | round-2

Each run has the folders project/ (as the agent left it) and calls/ (its record, in
which PROJECT stands for the path of the project folder). The script the calls on the original files in a new folder, each between the two events of the hook.
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile

from setup import ROUNDS

HOOK = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../plugins/styles/hooks/keep-copy.sh")


def read(path):
    if not os.path.isfile(path):
        return None
    with open(path, encoding="utf-8") as f:
        return f.read()


def hook(event, tool, given, project, home):
    call = {"session_id": "s", "cwd": project, "hook_event_name": event, "tool_name": tool, "tool_input": given}
    subprocess.run(["sh", HOOK], input=json.dumps(call).encode(), env={"PATH": os.environ["PATH"], "HOME": home},
                   check=True, capture_output=True)


def replay(round_name, run, work):
    """Return the kind of the calls, and for each original: changed, copy is the original, same result."""
    project, home = os.path.join(work, "project"), os.path.join(work, "home")
    os.makedirs(home)
    subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "setup.py"), round_name, project], check=True)
    names = sorted(os.listdir(os.path.join(run, "calls")))
    for name in names:
        text = read(os.path.join(run, "calls", name)).replace("PROJECT", project)
        if name.endswith(".sh"):
            tool, given = "Bash", {"command": text}
        else:
            tool, path = text.strip().split(" ", 1)
            given = {"file_path": path}
        hook("PreToolUse", tool, given, project, home)
        if tool == "Bash":
            subprocess.run(["bash", "-c", text], cwd=project, env={"PATH": os.environ["PATH"], "HOME": home}, capture_output=True)
        else:  # The record names only the file, so take its last state.
            shutil.copy(os.path.join(run, "project", os.path.relpath(path, project)), path)
        hook("PostToolUse", tool, given, project, home)
    result = {}
    for name, original in ROUNDS[round_name].items():
        now = read(os.path.join(project, name))
        folder = os.path.join(home, ".claude/kept-copies" + os.path.join(project, name))
        copies = sorted(os.listdir(folder)) if os.path.isdir(folder) else []
        result[name] = (now != original, bool(copies) and read(os.path.join(folder, copies[0])) == original,
                        now == read(os.path.join(run, "project", name)))
    return names, result


def main():
    folder = os.path.join(os.path.dirname(os.path.abspath(__file__)), sys.argv[1])
    print("| Run | Calls: shell, edit tools | Files changed | With a copy | Same result as the agent |\n| :- | -: | -: | -: | :- |")
    for name in sorted(os.listdir(folder)):
        # Not in /tmp, because the hook leaves out temporary files.
        with tempfile.TemporaryDirectory(prefix="replay-", dir=os.path.expanduser("~")) as work:
            calls, result = replay(sys.argv[1], os.path.join(folder, name), work)
        shell = sum(call.endswith(".sh") for call in calls)
        changed = [file for file, (is_changed, _, _) in result.items() if is_changed]
        missed = [file for file in changed if not result[file][1]]
        differs = [file for file, (_, _, same) in result.items() if not same]
        print(f"| {name} | {shell}, {len(calls) - shell} | {len(changed)} | {len(changed) - len(missed)} | {'no: ' + ', '.join(differs) if differs else 'yes'} |")
        if missed:
            print(f"  no copy: {', '.join(missed)}")


if __name__ == "__main__":
    main()
