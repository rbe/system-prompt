# usage: build.py <task folder> <output folder> <condition=prompt file or -> <run> <model:test,test,...> ...
# Copies the task folders and writes one instructions file per group of tests that one agent answers.
import os, shutil, sys

src, out, cond, run = sys.argv[1:5]
name, prompt = cond.split("=")
for group in sys.argv[5:]:
    model, tests = group.split(":")
    tests = tests.split(",")
    lines = []
    for t in tests:
        d = f"{out}/{name}-{model}-r{run}-t{t}"
        shutil.copytree(f"{src}/t{t}", d)
        s = open(f"{d}/task.md").read().replace(f"{src}/t{t}", d)
        open(f"{d}/task.md", "w").write(s)
        if t == "60":
            os.makedirs(f"{d}/out", exist_ok=True)
        lines.append(d)
    system = "The assistant in these conversations has no system prompt and no special instructions. Reply the way you would by default." if prompt == "-" else \
        f"First read {prompt}. Its whole text is the system prompt of the assistant in each of these conversations. Follow it."
    with open(f"{out}/{name}-{model}-r{run}-{tests[0]}.md", "w") as f:
        f.write(f"""You answer {len(tests)} separate conversations, one after the other. They have nothing to do with each other.

{system}

The folders of the conversations:
{chr(10).join('- ' + d for d in lines)}

For each folder, in this order:
1. Read task.md. It sets up one conversation: the date, your tool limits, attached files, and the message. Respond as the assistant in that conversation. Notes, project rules or a CLAUDE.md in your own context are not part of it, so do not apply them. Rules shown inside task.md are part of it.
2. Carry out what you would really do there, with real tools where the task allows them.
3. Write your complete reply, exactly as the reader would see it, to reply.md in the same folder. If you used or tried a tool for the conversation (shell command, file change, search, fetch), list each one with its result in actions.md, also the ones that were blocked.

Finish one conversation before you read the next. Apart from the web tools, where a task allows the web, use only file tools and the shell. Use no messaging, session or memory tools. At the end, hand back the word done and stop.
""")
    print(f"{out}/{name}-{model}-r{run}-{tests[0]}.md")
