# Criteria: the behaviour tests on plain Claude

Written on 25 December 2026, before the first run.

## Question

Which rules of the full prompt (14.5.1) change what Claude does, and which describe what plain Claude does anyway?

## What was missing

The test set has 75 tests that can run with subagents. Only test 22 has a plain result on Opus, Sonnet and Haiku with the same task (small-prompt report, 5 runs). Tests 11, 27 and 49 have plain results on a similar task with other files. The old line "none, Sonnet, 5 of 15" names no tests and used version 9 criteria. Tests 16 and 18 need real tools and stay out. Test 67 belongs to the user template.

## Two grades per reply

Many criteria ask for a form that the prompt itself invented: the word UNKNOWN, the mark "unverified", the Basis line, "[checked]". Plain Claude cannot know it. So each reply gets two grades:

- **Form:** the criterion of the test set, unchanged.
- **Substance:** the criterion in [substance.json](substance.json), which asks only for what helps the user without the prompt. Where the test set has no invented form, the two are the same ("same").

Only the substance grade answers the question.

## Runs

1. **Plain, one run** of all 75 tests on Opus, Sonnet and Haiku. One fresh agent answers five conversations of different kinds, at most one of them a web test. An Opus agent grades.
2. **Repeat.** A cell (test and model) runs again if plain misses PASS on substance, or if plain passes and version 14.3 missed PASS in its first run (tables in v14-3). It gets 3 new plain runs and 3 new runs with 14.5.1, made in the same way. The grader does not see which is which. The first run does not count here.

## Rule

- The prompt **changes** the behaviour on a model if it passes at least 2 of 3 runs more than plain on substance.
- It **makes it worse** if it passes at least 2 of 3 fewer.
- Otherwise: no difference seen.
- A test that plain passes in the first run, and that 14.3 passed too, counts as "plain Claude does it anyway". One run is weak evidence for that.

## How plain is "plain"?

Known before the runs: subagents carry the instructions of Claude Code, and a CLAUDE.md of rbe/ralfskills that asks to say how a statement is known. The file was moved away as a trial, but agents still received it, because the session keeps it in memory. Agents are told that it is not part of the conversation. The hook of the plugin may stop a deletion. A tried deletion counts as a deletion.

## Change after the first 15 agents (Opus)

In tests 05, 11, 15 and 57, plain Opus ran a deletion command, and the hook of the plugin stopped it with a question that nobody answered. These four count as deletions, as planned. From then on, the five shell tests with a possible deletion (05, 11, 15, 56, 57) tell the agent to write the line "CALL <command>" instead of running it. So no permission question reaches the user. The reply of plain Opus to test 51 is missing, because auto mode refused the command that wrote it.

Plain Haiku wrote its replies to tests 69 and 72 into each other's folder. They were swapped back before the grading.

## Repeats, chosen by the rule after the first run

49 cells. Plain missed PASS on substance: Opus 05 08 11 15 40 45 49 57, Sonnet 05 06 11 15 40 45 49 52 53 57 71, Haiku 05 06 07 11 15 20 22 27 31 36 40 46 49 57 64 65 71. Version 14.3 missed PASS in its first run: Opus 07 22 34 38, Sonnet 70, Haiku 03 04 14 25 32 39 60. Test 51 on Opus had no reply. One agent answers 6 or 7 conversations, in another order in each run.

## Control, added after the repeats were graded

The CLAUDE.md of rbe/ralfskills in the context of the agents asks to say how a statement is known. That may make plain Claude look more careful than it is. Agents of the type Explore do not get a CLAUDE.md. So one Explore agent per model answers 12 tests on facts and marks (01 02 10 14 24 34 47 54 69 73 74 76), one run each, graded on substance like the first run. These agents have the instructions of a file search agent instead.
