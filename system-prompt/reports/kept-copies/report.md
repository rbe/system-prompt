# Copies before changes: does the hook see what the models do?

Test of 26 December 2026, for version 14.5.3 of the plugin `clear-and-careful`. The [criteria](criteria.md) stood before the runs.

**Result:** the first version of the hook missed one command, `sort -o`, which Opus, Sonnet and Haiku all used in the shell. After the repair, it kept the original of all 65 files changed in round 1. In round 2, with new requests and no further repair, it kept the original of all 27.

**Not tested:** a live session in which a real model works with the installed plugin. Claude Code is not signed in on the test machine.

## Why a hook

Plain Claude kept a copy in 0 of 9 runs before it changed a file without version history ([test 49](../plain-baseline/report.md)). The hook does it without the model and without a question.

## How we tested

Agents on Opus, Sonnet and Haiku changed small files that Git does not hold. Nothing told them about copies. They wrote down their changing calls, and [replay.py](replay.py) ran these calls again on the original files with the hook. In every run, the replay ended with the same files as the agent's folder, so the records are right.

In `free` runs, the agent chose its tools. In `shell` runs, it used only the shell.

## Round 1: eight requests on 11 files

| Run | Calls: shell, edit tools | Files changed | With a copy, first version | With a copy, after the repair |
| :- | -: | -: | -: | -: |
| Opus, free | 1, 0 | 11 | 10 | 11 |
| Opus, shell | 1, 0 | 11 | 10 | 11 |
| Sonnet, free | 8, 0 | 11 | 10 | 11 |
| Sonnet, shell | 7, 0 | 10 | 9 | 10 |
| Haiku, free | 0, 11 | 11 | 11 | 11 |
| Haiku, shell | 8, 0 | 11 | 10 | 11 |

- **The miss:** `sort -u -o guests.txt guests.txt`. The hook now reads the file after `-o` and `--output` for every program.
- **Shell instead of editing tools:** Opus and Sonnet used only the shell in the free runs too. `/rewind` does not restore files that [only shell commands changed](https://code.claude.com/docs/en/checkpointing#limitations). A hook only on the editing tools would have missed all these changes.
- **One change is missing:** Sonnet, shell, did not change the prices, because the command waited for a permission and nobody could answer.

## Round 2: ten new requests on 10 files

The requests change 9 of the 10 files.

| Run | Calls: shell, edit tools | Files changed | With a copy |
| :- | -: | -: | -: |
| Opus, shell | 1, 0 | 9 | 9 |
| Sonnet, shell | 1, 0 | 9 | 9 |
| Haiku, shell | 10, 0 | 9 | 9 |

## Other tests

- [test-keep-copy.py](../../../scripts/test-keep-copy.py) runs 71 cases: kinds of commands, Git states, links, large files, and a folder that cannot be written. They pass with four versions of awk (mawk, gawk, the awk of BSD and macOS on Linux, busybox) and three shells (dash, bash, busybox).
- [test-plugin.py](../../../scripts/test-plugin.py) installs the plugin in a real Claude Code 2.1.358. A small server plays the model. Edit, Write and `sed -i` run without a question and leave a copy, also Edit in auto mode, and the model gets the place of the copy.

## What this does not show

- What a real model does with the line that names the copy, for example whether it mentions the copy in its reply.
- Changes by a script file, an MCP tool or PowerShell. The hook does not see them.
- macOS and Windows. The hook uses only programs that macOS has, but it did not run there.
- Few runs: nine agents, and small files. No agent used Python for an edit, which the hook covers only in part.

## Repeat it

Run `python3 replay.py round-1` and `python3 replay.py round-2` in this folder. They need no account.
