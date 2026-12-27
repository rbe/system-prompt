"""Print the average rank, the usefulness and the wrong statements per condition of a comparison.
If the conditions include P (the plain request), also print the difference in rank from P.

Usage: python3 -I tally.py <tasks.json> <key.json> <folder with the judgements>
Example: python3 -I tally.py 2026-12-22/tasks.json 2026-12-22/key.json 2026-12-22/grades

The models and the conditions come from key.json, which blind.py writes.
"""
import json
import sys

MODELS = {"x": "opus", "y": "sonnet", "z": "haiku"}
JUDGES = ("opus", "sonnet")


def load(path):
    with open(path) as f:
        return json.load(f)


def judgements(tasks_file, key_file, folder):
    """Return one row per judged reply, with its model, judge, task, condition and grades."""
    kind = {t["n"]: t["kind"] for t in load(tasks_file)}
    rows = []
    for case, order in load(key_file).items():
        name, n = case.split("-")
        n = int(n)
        for judge in JUDGES:
            grades = load(f"{folder}/{name}-{judge}.json")[str(n)]
            ranks = sorted(grades[letter]["r"] for letter in order)
            assert ranks == list(range(1, len(order) + 1)), (case, judge)
            for letter, condition in order.items():
                rows.append(dict(model=MODELS[name[0]], judge=judge, n=n, condition=condition, kind=kind[n], **grades[letter]))
    return kind, rows


def main(tasks_file, key_file, folder):
    kind, rows = judgements(tasks_file, key_file, folder)
    conditions = sorted({r["condition"] for r in rows})

    def show(title, **wanted):
        cells = []
        for c in conditions:
            got = [r for r in rows if r["condition"] == c and all(r[k] == v for k, v in wanted.items())]
            rank = sum(r["r"] for r in got) / len(got)
            useful = sum(r["u"] for r in got) / len(got)
            cells.append(f"{c}: {rank:.2f}/{useful:.1f}/{sum(r['w'] for r in got):2d}")
        print(f"{title:34}", *cells)

    print("average rank / usefulness / sum of wrong statements")
    for model in dict.fromkeys(r["model"] for r in rows):
        show(model, model=model)
        for judge in JUDGES:
            show(f"  judge {judge}", model=model, judge=judge)
        for k in dict.fromkeys(kind.values()):
            show(f"  {k}", model=model, kind=k)
    show("all")
    for n in kind:
        show(f"task {n} {kind[n]}", n=n)
    if "P" in conditions:
        show_difference(rows, conditions, kind)


def show_difference(rows, conditions, tasks):
    """Print how far each condition ranks from P, and on how many tasks it ranks better or worse."""
    print("rank minus rank of P / tasks better / tasks worse")
    for model in dict.fromkeys(r["model"] for r in rows):
        def rank(condition, n):
            return sum(r["r"] for r in rows if (r["model"], r["n"], r["condition"]) == (model, n, condition)) / len(JUDGES)

        cells = []
        for c in conditions:
            if c == "P":
                continue
            diffs = [rank(c, n) - rank("P", n) for n in tasks]
            cells.append(f"{c}: {sum(diffs) / len(diffs):+.2f}/{sum(d < 0 for d in diffs)}/{sum(d > 0 for d in diffs)}")
        print(f"{model:34}", *cells)


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    main(*sys.argv[1:])
