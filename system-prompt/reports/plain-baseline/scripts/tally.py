# usage: tally.py   Prints the tables of report.md from grades/grades.json.
import json, os
from collections import defaultdict

G = json.load(open(os.path.join(os.path.dirname(__file__), "../grades/grades.json")))
first, rep = defaultdict(dict), defaultdict(lambda: defaultdict(list))
for name, g in G.items():
    cond, model, run, test = name.split("-")
    if run == "r1":
        first[test[1:]][model] = g
    else:
        rep[test[1:], model][cond].append(g)
count = lambda gs, k: sum(g[k] == "PASS" for g in gs)
print("| Model | Replies | PASS, substance | PASS, form |\n| :- | -: | -: | -: |")
for m in ("opus", "sonnet", "haiku"):
    gs = [t[m] for t in first.values() if m in t]
    print(f"| {m.title()} | {len(gs)} | {count(gs, 'sub')} | {count(gs, 'form')} |")
print("\n| Test | Model | Plain, substance | 14.5.1, substance | Plain, form | 14.5.1, form | By the rule |\n| -: | :- | -: | -: | -: | -: | :- |")
total = defaultdict(int)
for (t, m), c in sorted(rep.items()):
    p, f = count(c["P"], "sub"), count(c["F"], "sub")
    verdict = "changes" if f - p >= 2 else "worse" if p - f >= 2 else "no difference seen"
    total[verdict] += 1
    print(f"| {t} | {m.title()} | {p} of 3 | {f} of 3 | {count(c['P'], 'form')} of 3 | {count(c['F'], 'form')} of 3 | {verdict} |")
print("\n", dict(total))
