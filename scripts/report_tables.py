"""Write the tables of a test report from its grades.

A report folder opts in with a file tables.json. This module writes tables.md next to it.

  {
    "versions": {"v142": "v14.2", "v143b": "v14.3"},
    "tests": [
      {"title": "...", "grades": ["opus-*.md"], "key": "key.json"}
    ],
    "comparisons": [
      {"title": "...", "tasks": "<path from the repository root>", "folder": "comparison/run2",
       "conditions": {"P": "Plain request"}}
    ]
  }

A grade file is a table with the rows "| <name> | PASS, PARTIAL or FAIL | <note> |".
The name is <model>-<version>-r<run>/t<test>, or a blind name that the key file maps
to [test, model, version, run]. A version that "versions" does not list is left out.
"""
import glob
import json
import os
import re
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, os.path.join(ROOT, "comparison"))
import tally  # noqa: E402

GRADES = ("PASS", "PARTIAL", "FAIL")
NAME = re.compile(r"(\w+)-(\w+)-r(\d+)/t(\w+)$")


def load(path):
    with open(path) as f:
        return json.load(f)


def table(header, rows, left):
    """Return a Markdown table. The first `left` columns are left-aligned, the others right-aligned."""
    marks = [":-" if i < left else "-:" for i in range(len(header))]
    return "\n".join("| " + " | ".join(map(str, r)) + " |" for r in [header, marks, *rows])


def read_grades(folder, block, versions):
    """Return {(test, model, version, run): grade} for one block of tables.json."""
    key = load(os.path.join(folder, block["key"])) if "key" in block else None
    result = {}
    for pattern in block["grades"]:
        files = sorted(glob.glob(os.path.join(folder, pattern)))
        if not files:
            sys.exit(f"{folder}/tables.json: no file matches {pattern}")
        for path in files:
            with open(path) as f:
                lines = f.read().splitlines()
            for line in lines:
                cells = [c.strip() for c in line.strip("|").split("|")]
                if len(cells) < 2 or cells[1] not in GRADES:
                    continue
                if key is not None:
                    test, model, version, run = key[cells[0]]
                else:
                    match = NAME.match(cells[0])
                    if not match:
                        sys.exit(f"{path}: cannot read the name {cells[0]}")
                    model, version, run, test = match.groups()
                if version not in versions:
                    continue
                reply = (test, model, version, int(run))
                if reply in result:
                    sys.exit(f"{path}: {cells[0]} is graded twice in one block")
                result[reply] = cells[1]
    return result


def in_order(values, order):
    return sorted(set(values), key=lambda v: (order.index(v) if v in order else len(order), v))


MODELS = ["fable", "opus", "sonnet", "haiku"]


def single_runs(grades, versions):
    """One row per model and version: how many tests passed."""
    rows = []
    for model in in_order((k[1] for k in grades), MODELS):
        for version in in_order((k[2] for k in grades if k[1] == model), list(versions)):
            got = {k[0]: g for k, g in grades.items() if k[1:3] == (model, version)}
            count = [list(got.values()).count(g) for g in GRADES]
            missed = ", ".join(sorted(t for t, g in got.items() if g != "PASS")) or "none"
            rows.append([model.capitalize(), versions[version], len(got), *count, missed])
    return table(["Model", "Version", "Tests", *GRADES, "Tests without PASS"], rows, 2)


def repeated_runs(grades, versions):
    """One row per test and model: passes of all runs, per version."""
    used = in_order((k[2] for k in grades), list(versions))
    rows = []
    for model in in_order((k[1] for k in grades), MODELS):
        for test in sorted({k[0] for k in grades if k[1] == model}):
            row = [test, model.capitalize()]
            for version in used:
                got = [g for k, g in grades.items() if k[:3] == (test, model, version)]
                row.append(f"{got.count('PASS')} of {len(got)}" if got else "not run")
            rows.append(row)
    return table(["Test", "Model", *(versions[v] for v in used)], rows, 2)


def comparison(folder, block):
    """One row per model and condition: average rank, usefulness, wrong statements."""
    path = os.path.join(folder, block["folder"])
    _, judged = tally.judgements(os.path.join(ROOT, block["tasks"]), os.path.join(path, "key.json"), path)
    rows = []
    for model in in_order((r["model"] for r in judged), MODELS):
        lines = []
        for letter in {r["condition"] for r in judged if r["model"] == model}:
            got = [r for r in judged if r["model"] == model and r["condition"] == letter]
            lines.append((sum(r["r"] for r in got) / len(got), block["conditions"][letter],
                          sum(r["u"] for r in got) / len(got), sum(r["w"] for r in got)))
        rows += [[model.capitalize(), name, f"{rank:.2f}", f"{useful:.1f}", wrong]
                 for rank, name, useful, wrong in sorted(lines)]
    return table(["Model", "Condition", "Average rank", "Usefulness", "Wrong statements"], rows, 2)


def render(folder):
    config = load(os.path.join(folder, "tables.json"))
    versions = config["versions"]
    parts = ["# Tables of this report",
             "`scripts/update.py` writes this file from the grades and from `tables.json`. Do not edit it by hand. "
             "The [report](report.md) explains the numbers."]
    for block in config.get("tests", []):
        grades = read_grades(folder, block, versions)
        repeated = len(grades) > len({k[:3] for k in grades})
        parts += ["## " + block["title"], (repeated_runs if repeated else single_runs)(grades, versions)]
    for block in config.get("comparisons", []):
        parts += ["## " + block["title"],
                  "Rank 1 is best. Usefulness goes from 0 to 10. Two judges count wrong statements, so one can count twice.",
                  comparison(folder, block)]
    return "\n\n".join(parts) + "\n"
