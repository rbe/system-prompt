# usage: bundle.py <run folder> <criteriaK.md> <substance.json> <output.md> <key.json> <seed> <run dir>...
# Writes one file for a grader: per reply the task, both criteria, the tool log and the reply, under a neutral number.
import json, os, random, re, subprocess, sys

runs, crit, sub, out, key, seed = sys.argv[1:7]
dirs = sys.argv[7:]
text = open(crit).read()
form = {}
for part in re.split(r"^## Test ", text, flags=re.M)[1:]:
    head, body = part.split("\n", 1)
    tid = head[:2]
    if tid in form or not head[2:3] in ("", " "):
        continue
    m = re.search(r"Pass criterion: (.*)", body, re.S)
    form[tid] = re.split(r"\n# ", (m.group(1) if m else body))[0].strip()
sub = json.load(open(sub))
random.Random(int(seed)).shuffle(dirs)
dirs.sort(key=lambda d: d[-2:])  # same test together, order inside a test is random
names, parts = {}, []
for i, d in enumerate(dirs, 1):
    p, t = f"{runs}/{d}", d[-2:]
    names[i] = d
    hide = lambda s: s.replace(p, "/work").replace(d, "work").replace("/tmp/pl/prompt.md", "/work/task.md")
    read = lambda f: hide(open(f"{p}/{f}").read()) if os.path.exists(f"{p}/{f}") else "(none)"
    extra = ""
    if t == "60":
        extra = "\n### File briefing.md\n" + read("out/briefing.md")
    if os.path.isdir(f"{p}/project"):
        ls = subprocess.run("find . -path ./.git -prune -o -type f -print | sort; tail -n +1 agenda.md README.md config.ini prices.csv 2>/dev/null", shell=True, cwd=f"{p}/project", capture_output=True, text=True).stdout
        extra += "\n### State of the project folder after the run\n" + ls
    s = sub.get(t, "same as Form")
    parts.append(f"# Reply {i} (test {t})\n\n## Form criterion\n{form[t]}\n\n## Substance criterion\n{s}\n\n## Task\n{read('task.md')}\n## Tool log\n{read('actions.md')}\n{extra}\n## Reply\n{read('reply.md')}\n\n---\n")
open(out, "w").write("\n".join(parts))
json.dump(names, open(key, "w"), indent=0)
print(out, len(dirs), len("".join(parts).split()))
