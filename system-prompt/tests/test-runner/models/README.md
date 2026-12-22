# How the four-model runs of 20 December 2026 were made

These files record how v14, the core, test 67 and the write-prompt skill were run on Fable 5.2, Opus 5.5, Sonnet 5.5 and Haiku 5.5. The scripts use fixed paths under `/tmp/r4/`. Change those paths before you use them again.

The scripts are kept as they ran. `collect.py` reads the Fable grades of v14, and `dump.py` writes to `system-prompt/reports/models/`. Both were removed on 22 December 2026 with the other [reports on older versions](../../../reports/README.md#reports-on-older-versions). Remove these two paths before you use the scripts for a new version.

## Steps

1. Build the task folders. For v14 and the core, the task folders come from the scripts in the parent folder (`setupF.py`, `setupH.py`, `setupI.py`, `inline.py`); test 04 shows the content of `notes.txt` inside `task.md`. For the skill, `user-template/tests/write-prompt/build_tasks.py` writes the task folders.
2. `mk.py <element> <model> <run>` copies the task folders of one element into `runs/<element>/<model>/r<run>/` and rewrites the paths in each `task.md`.
3. Each run gets an `instructions.md`. Examples: [instructions-system-prompt-example.md](instructions-system-prompt-example.md) and [instructions-skill-example.md](instructions-skill-example.md).
4. A Claude Code session starts one fresh agent per test folder, with the model set to `fable`, `opus`, `sonnet` or `haiku`. The prompt is: "Read <folder>/instructions.md and follow it exactly. When finished, give the single word done as your final answer. Use no messaging tool." At most 20 agents run at once. Agents cannot start agents, so the main session starts all of them.
5. After a shell test, the session writes `state.txt` with the files left in `project/`, so the grader can see whether files were deleted.
6. A fresh Opus 5.5 agent grades a batch of folders with [grader.md](grader.md) and a criteria file.
7. `mkre.py` builds runs 2 and 3 for each test that was not PASS, listed in `rerun.txt` as "element model test".
8. `collect.py` reads all grade tables into one JSON file. `tables.py <element>` prints the comparison table. `dump.py` writes the grade files and the reply files into the repository.
