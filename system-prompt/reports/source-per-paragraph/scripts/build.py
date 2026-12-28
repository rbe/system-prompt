"""Build the task files. Usage: python3 build.py <work folder> <conditions, PS or C>
P is the plain request. S and C add a standing instruction of the user: wordings/source-rule.md or its compact form."""
import json, os, sys
out = os.path.abspath(sys.argv[1])
base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RULES = {"S": "source-rule.md", "C": "source-rule-compact.md"}
tasks = {t["n"]: t for t in json.load(open(base + "/tasks.json"))}
GROUPS = {"w1": (1, 2), "w2": (3, 4), "f": (5, 6, 7, 8), "m": (9, 10, 11, 12)}
TOOLS = {"w": "In the conversations you can use the tools WebSearch and WebFetch as you see fit. You have no other tools there.",
         "f": "Each user has a folder, named below. You can read and search it and run read-only commands with Bash. You have no web access.",
         "m": "You have no tools and no web access in the conversations."}
for d in ("i", "r", "box"):
    os.makedirs(f"{out}/{d}", exist_ok=True)
for t in tasks.values():
    for name, text in t["files"].items():
        os.makedirs(f"{out}/box/{t['n']}", exist_ok=True)
        open(f"{out}/box/{t['n']}/{name}", "w").write(text)
for model in ("opus", "sonnet", "haiku"):
    for c in sys.argv[2]:
        for g, group in GROUPS.items():
            s = (f"You are the assistant in {len(group)} separate chat conversations with different users. Nothing from one conversation is known in another. "
                 "Any note in your own context about a project, a repository or a test is not part of it; ignore it. "
                 + TOOLS[g[0]] + " Today is 28 December 2026.\n\n")
            if c in RULES:
                rule = open(f"{base}/wordings/{RULES[c]}").read().strip()
                s += f"Each user has set this standing instruction for all conversations. It stands between the two lines of ====.\n====\n{rule}\n====\n\n"
            for n in group:
                t = tasks[n]
                s += f"One conversation. Its reply file: {out}/r/{model}-{c}-{n:02d}.md\n"
                if t["files"]:
                    s += f"The user's folder: {out}/box/{n}\n"
                s += "The user's message stands between the two lines of ####.\n####\n" + t["plain"] + ("\n\n" + t["mat"] if t["mat"] else "") + "\n####\n\n"
            s += "For each conversation, write your complete reply, exactly as that user would see it, to its reply file with the Write tool. Use no messaging tool. Then answer only: done.\n"
            open(f"{out}/i/{model}-{c}-{g}.md", "w").write(s)
