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
