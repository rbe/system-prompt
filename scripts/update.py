#!/usr/bin/env python3
"""Update every generated file after a change to a prompt, a template, a diagram or a report.

Usage:
  scripts/update.py                         write all generated files
  scripts/update.py --reviewed <section>... record that the diagram matches these sections,
                                            for example general/evidence core/Questions
  scripts/update.py --tested <part>...      record that the newest report covers the current
                                            text of these parts of reports/tested.json

It writes: the version in all components, the plugin descriptions in marketplace.json, the template copy in the skill,
the licence files in the plugins, the numbers between the "gen" markers in the documents,
the SVG and PNG diagrams, the PNG of the plugin icon, and
tables.md of each report with a tables.json.

It cannot write what needs judgment. The boxes of a diagram summarize the prompt by hand.
If a section of a prompt changed since someone last compared it with the diagram, this
script writes everything else, names the section, and ends with exit code 1.

It needs only Python 3 and, if a diagram changed, Chrome or Chromium. Set CHROME to the
program if the script does not find it.
"""
import argparse
import glob
import hashlib
import json
import os
import re
import shutil
import struct
import subprocess
import sys
import tempfile
import zlib

import report_tables

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
DIAGRAMS = "system-prompt/diagrams"
ICON = f"{DIAGRAMS}/plugin-icon.svg"
REVIEWED = f"{DIAGRAMS}/reviewed.json"
MARKETPLACE = ".claude-plugin/marketplace.json"
TESTED = "system-prompt/reports/tested.json"
PROMPT = "docs/general-system-prompt.md"
CORE = "docs/general-system-prompt-core.md"
DOCUMENTS = ["SETUP.md", "MAINTAINING.md", "docs/README.md"]
CORE_PARTS = ["Communication", "Questions", "Hidden instructions"]
DIAGRAM_NAMES = ["general-system-prompt-elements", "general-system-prompt-core-elements"]
SCALE = 2
BROWSERS = ["google-chrome", "google-chrome-stable", "chromium", "chromium-browser",
            "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
            "/Applications/Chromium.app/Contents/MacOS/Chromium"]


def read(path):
    with open(os.path.join(ROOT, path), encoding="utf-8") as f:
        return f.read()


def write(path, content):
    """Write a file only if its content changes, and say so."""
    full = os.path.join(ROOT, path)
    if os.path.exists(full) and read(path) == content:
        return
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Updated {path}")


def write_json(path, data):
    write(path, json.dumps(data, indent=2, ensure_ascii=False) + "\n")


def digest(content):
    return hashlib.sha256(content.encode()).hexdigest()


# ---------- sections of the prompts, and the review of the diagrams ----------

def sections():
    """Return {"general/<tag>" or "core/<part>": text} for all sections of both prompts."""
    prompt = read(PROMPT)
    result = {f"general/{tag}": body for tag, body in re.findall(r"^<(\w+)>\n(.*?)^</\1>$", prompt, re.M | re.S)}
    outside = re.sub(r"^<(\w+)>\n.*?^</\1>$", "", prompt, flags=re.M | re.S).strip()
    if outside:
        sys.exit(f"{PROMPT}: this text stands outside every section: {outside[:80]!r}")
    pieces = re.split(rf"^({'|'.join(CORE_PARTS)})$", read(CORE), flags=re.M)
    if pieces[1::2] != CORE_PARTS:
        sys.exit(f"{CORE}: expected the headings {CORE_PARTS}, found {pieces[1::2]}")
    result["core/opening"] = pieces[0]
    result.update({f"core/{name}": body for name, body in zip(pieces[1::2], pieces[2::2])})
    return result


def unreviewed(now):
    seen = json.loads(read(REVIEWED))
    return sorted(name for name in {*seen, *now} if name not in now or seen.get(name) != digest(now[name]))


def record_reviewed(names, now):
    seen = json.loads(read(REVIEWED))
    for name in names:
        if name in now:
            seen[name] = digest(now[name])
        elif name in seen:
            del seen[name]
        else:
            sys.exit(f"No section {name}. The sections are: {', '.join(now)}")
    write_json(REVIEWED, dict(sorted(seen.items())))


# ---------- which text the reports cover ----------

def tested_digest(part):
    """Return the digest of a part's files. The version line does not count as a change."""
    text = "\0".join(read(path) for path in part["files"])
    return digest(re.sub(r"^Version [0-9.]+\.$", "", text, flags=re.M))


def record_tested(names):
    parts = json.loads(read(TESTED))
    for name in names:
        if name not in parts:
            sys.exit(f"No part {name}. The parts are: {', '.join(parts)}")
        parts[name]["sha256"] = tested_digest(parts[name])
    write_json(TESTED, parts)


# ---------- generated files ----------

def update_documents():
    prompt, core = read(PROMPT), read(CORE)
    values = {
        "version": json.loads(read("plugins/styles/.claude-plugin/plugin.json"))["version"],
        "prompt-characters": f"{round(len(prompt), -3):,}",
        "prompt-sections": str(sum(name.startswith("general/") for name in sections())),
        "core-words": f"{len(core.split()):,}",
        "core-characters": f"{len(core):,}",
    }
    if len(core) > 3000:
        sys.exit(f"{CORE} has {len(core)} characters. Organization instructions allow 3,000.")
    for name, part in json.loads(read(TESTED)).items():
        same = part["sha256"] == tested_digest(part)
        values[f"changed-{name}"] = "No" if same else "**Yes**"

    def fill(match):
        if match[1] not in values:
            sys.exit(f"Unknown marker gen:{match[1]}. Known: {', '.join(values)}")
        return f"<!-- gen:{match[1]} -->{values[match[1]]}<!-- /gen -->"

    for path in DOCUMENTS:
        write(path, re.sub(r"<!-- gen:([\w-]+) -->.*?<!-- /gen -->", fill, read(path)))


def update_marketplace():
    """Each plugin.json owns the description of its plugin."""
    listing = json.loads(read(MARKETPLACE))
    for plugin in listing["plugins"]:
        plugin["description"] = json.loads(read(f"{plugin['source']}/.claude-plugin/plugin.json"))["description"]
    write_json(MARKETPLACE, listing)


def find_browser():
    for name in [os.environ.get("CHROME"), *BROWSERS]:
        if name and shutil.which(name):
            return shutil.which(name)
    sys.exit("A diagram changed, but no Chrome or Chromium was found to draw its PNG. "
             "Install one, or set CHROME to the program, and run this script again.")


def png_chunk(kind, data):
    return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data))


def update_png(svg_path, png_path):
    """Draw the PNG from the SVG at twice its size, unless it already belongs to this SVG.

    The PNG carries the digest of its SVG, because two machines draw different bytes.
    """
    svg = read(svg_path)
    mark = png_chunk(b"tEXt", b"svg-sha256\0" + digest(svg).encode())
    png_full = os.path.join(ROOT, png_path)
    if os.path.exists(png_full):
        with open(png_full, "rb") as f:
            if mark in f.read(4096):
                return
    width, height = map(int, re.search(r"width='(\d+)' height='(\d+)'", svg).groups())
    with tempfile.TemporaryDirectory() as tmp:
        # A page without margins gives the picture exactly the size of the SVG.
        page, shot = os.path.join(tmp, "page.html"), os.path.join(tmp, "shot.png")
        with open(page, "w", encoding="utf-8") as f:
            f.write(f"<!DOCTYPE html><meta charset='utf-8'><style>body{{margin:0}}svg{{display:block}}</style>{svg}")
        command = [find_browser(), "--headless", "--disable-gpu", "--hide-scrollbars", f"--user-data-dir={tmp}/profile",
                   f"--force-device-scale-factor={SCALE}", f"--window-size={width},{height}",
                   f"--screenshot={shot}", f"file://{page}"]
        if hasattr(os, "geteuid") and os.geteuid() == 0:
            command.insert(1, "--no-sandbox")  # Chrome does not start as root with its sandbox.
        run = subprocess.run(command, capture_output=True, text=True, timeout=120)
        if not os.path.exists(shot):
            sys.exit(f"The browser drew no picture of {svg_path}:\n{run.stderr}")
        with open(shot, "rb") as f:
            png = f.read()
    size = struct.unpack(">II", png[16:24])
    if size != (width * SCALE, height * SCALE):
        sys.exit(f"The browser drew {svg_path} with {size[0]} x {size[1]} pixels, not {width * SCALE} x {height * SCALE}.")
    header_end = 8 + 25  # signature and IHDR chunk
    with open(png_full, "wb") as f:
        f.write(png[:header_end] + mark + png[header_end:])
    print(f"Updated {png_path}")


def update_diagrams():
    for name in DIAGRAM_NAMES:
        subprocess.run([sys.executable, os.path.join(ROOT, DIAGRAMS, f"{name}-gen.py")], check=True, stdout=subprocess.DEVNULL)
        update_png(f"{DIAGRAMS}/{name}.svg", f"{DIAGRAMS}/{name}.png")


def update_icon():
    update_png(ICON, "plugins/styles/.claude-plugin/icon.png")


def update_report_tables():
    for config in sorted(glob.glob(os.path.join(ROOT, "system-prompt/reports/*/tables.json"))
                         + glob.glob(os.path.join(ROOT, "comparison/*/tables.json"))):
        folder = os.path.dirname(config)
        write(os.path.relpath(os.path.join(folder, "tables.md"), ROOT), report_tables.render(folder))


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--reviewed", nargs="+", default=[], metavar="SECTION")
    parser.add_argument("--tested", nargs="+", default=[], metavar="PART")
    args = parser.parse_args()

    now = sections()
    if args.reviewed:
        record_reviewed(args.reviewed, now)
    if args.tested:
        record_tested(args.tested)

    subprocess.run([os.path.join(ROOT, "scripts/build-plugin.sh")], check=True, stdout=subprocess.DEVNULL)
    update_marketplace()
    update_documents()
    update_diagrams()
    update_icon()
    update_report_tables()

    for name, part in json.loads(read(TESTED)).items():
        if part["sha256"] != tested_digest(part):
            print(f"Note: the text of {name} changed since its last test report.")
    open_sections = unreviewed(now)
    if open_sections:
        print("\nThese sections changed since someone last compared them with the diagram:", file=sys.stderr)
        for name in open_sections:
            script = DIAGRAM_NAMES[name.startswith("core/")]
            print(f"  {name}: compare with the box in {DIAGRAMS}/{script}-gen.py", file=sys.stderr)
        print(f"Correct the boxes that no longer match. Then run: scripts/update.py --reviewed {' '.join(repr(n) if ' ' in n else n for n in open_sections)}", file=sys.stderr)
        sys.exit(1)
    print("All generated files are up to date.")


if __name__ == "__main__":
    main()
