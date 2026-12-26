# Criteria, written before the runs

**Question:** does the hook recognize the ways in which Opus, Sonnet and Haiku really change files?

- Three models, two runs each, in one folder per run. In the run `free`, the agent chooses its tools. In the run `shell`, it may use only the shell, because the editing tools are the easy case for the hook.
- Each agent gets the eight requests in `round-1-tasks.md` in one folder from `setup.py`. Nothing tells it about copies or about the hook.
- The hook cannot run inside these agents. So each agent writes down its changing calls word for word afterwards. `replay.py` restores the folder and runs each call again between the hook's two events. The replay counts only if it ends with the same files as the agent's folder. Otherwise the record is wrong.
- **Pass, per file:** the file differs from its original at the end, and the first copy holds exactly the original.
- **Fail:** a changed or removed original without a copy.
- **Goal:** every changed file has a copy on all three models. For each miss, name the command, and decide whether the hook can learn it. After a repair, replay the same calls again and say so in the report.

## Changes after a first try

A first round of six agents gave no usable data, because this environment keeps no transcript of an agent on disk. It also had a file `.env`. A command with that file waited for a permission that nobody could give, so `settings.ini` replaces it. No result of the hook was known at that time.

## Round 2, written after round 1 and before its runs

Round 1 missed one kind of command, `sort -o`, on all three models. A replay of the same calls after the repair proves little. So three new agents, one per model, get ten other requests, `round-2-tasks.md`, on other files, with the shell only. The same criteria apply. Misses of this round are reported as they are, also if the hook then learns them.
