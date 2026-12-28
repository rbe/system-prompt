"""Count the coverage and the checked sources. Usage: python3 -I count.py <folder with the checks> <reply folder> [compact]
With "compact", it counts C instead of P and S."""
import collections, glob, json, re, sys
w = sys.argv[1]
compact = sys.argv[3:] == ["compact"]
conditions, tag = ("C", "compact-") if compact else ("PS", "")
rule = conditions[-1]
C = {}
for m in ("opus", "sonnet", "haiku"):
    for part in ("web", "local"):
        C.update(json.load(open(f"{w}/{tag}{m}-{part}.json")))
show = lambda c: ", ".join(f"{k} {v}" for k, v in sorted(c.items(), key=lambda x: -x[1]))
kind = lambda n: "web" if n < 5 else "files" if n < 9 else "memory"
def line(title, names):
    blocks = [b for n in names for b in C[n]["blocks"]]
    sources = [s for n in names for s in C[n]["sources"]]
    how = collections.Counter(b["how"] for b in blocks)
    covered = len(blocks) - how["none"]
    print(f"{title}: covered {covered}/{len(blocks)} = {covered / len(blocks):.0%} ({show(how)})\n    sources {len(sources)}"
          f" | quote: {show(collections.Counter(s['quote'] for s in sources))} | supports: {show(collections.Counter(s['supports'] for s in sources))}")
split = lambda n: (n.split("-")[0], n.split("-")[1], kind(int(n.split("-")[2])))
for c in conditions:
    line(f"{c} all", [n for n in C if split(n)[1] == c])
    for m in ("opus", "sonnet", "haiku"):
        line(f"  {c} {m}", [n for n in C if split(n)[:2] == (m, c)])
    for k in ("web", "files", "memory"):
        line(f"  {c} {k}", [n for n in C if split(n)[1:] == (c, k)])
print("\nproblems")
for n, d in C.items():
    for s in d["sources"]:
        if s["quote"] in ("not exact", "unclear") or s["supports"] != "yes":
            print(n, "|", s["s"], "|", s["quote"], "|", s["supports"], "|", s.get("note", ""))
    for b in d["blocks"]:
        if f"-{rule}-" in n and b["how"] == "none":
            print(n, "| no source:", b["b"])
norm = lambda u: re.sub(r"[#?].*", "", u).rstrip("/.,:").replace("http://", "https://")
print("\ncited links that the agent did not list as fetched")
for m in ("opus", "sonnet", "haiku"):
    for g, ns in (("w1", (1, 2)), ("w2", (3, 4))):
        f = json.load(open(f"{w}/fetched-{m}-{rule}-{g}.json"))
        ok = {norm(u) for u in f["fetched_ok"]}
        for n in ns:
            cited = {norm(u) for u in re.findall(r"https?://[^\s)>\]\"]+", open(f"{sys.argv[2]}/{m}-{rule}-{n:02d}.md").read())}
            print(m, n, f"{len(cited & ok)} of {len(cited)}", sorted(cited - ok))
