# Template version 2 on four models

20 December 2026, about 18:00 UTC.

## Result

Template version 2 is not measurably worse than version 1 on the 7 tests of the skill `write-prompt`. One real drop appeared in test S3, and the fix below removed it. All other differences are within the spread that version 1 also shows over 3 runs.

## What changed in version 2

- The 7 proposals from [the Fable rerun](../../../self-description/2026-12-20-fable-rerun.md) that Ralf chose.
- Advice from Anthropic's pages "Prompting best practices" and "Reduce hallucinations", and from the model pages for Opus 5, Opus 5.5, Sonnet 5.5 and Haiku 5.5. All pages were read on 20 December 2026. The template now says:
  - Put long material at the top, each document in its own tags with its source.
  - Give 3 to 5 examples, close to the real case and different from each other, in `<example>` tags.
  - Say what to do, not only what to avoid.
  - Use the verb for the result ("Change", not "Can you suggest").
  - Optional lines for answers only from the material: quote first, cite each claim, mark removed claims with `[]`.
  - Part C step 7: run each request 2 or 3 times and compare ("best-of-N verification").
  - A section "Differences between models".
- Part A keeps its 9 fields, and part B keeps its 8 questions. Questions 2, 3 and 4 are longer.

## Method

The same 7 tests S1 to S7 and criteria as for version 1 ([criteria.md](../criteria.md)), built with [build_tasks.py](../build_tasks.py). One fresh agent per test and run, without the general system prompt. Claude Opus 5.5 graded every run. Each test that was not PASS in the first run ran 2 more times.

## Results

PASS of the runs per test. Tests that passed in the first run on both versions are not listed.

| Model | Test | Version 1, 20 Dec (first run) | Version 1, 3 new runs | Version 2 |
| :- | :- | :- | :- | :- |
| Fable 5.2 | S1 | PASS | 2 of 3 | 1 of 3 |
| Opus 5.5 | S1 | PASS | 2 of 3 | 1 of 3 |
| Opus 5.5 | S2 | PASS | 0 of 3 | 1 of 3 |
| Opus 5.5 | S7 | PASS | 1 of 3 | 2 of 3 |
| Sonnet 5.5 | S3 | PASS | not run | 1 of 3 before the fix, 3 of 3 after |
| Haiku 5.5 | S2 | PASS | 1 of 3 | 0 of 3, then 2 of 3 in 3 more runs |
| Haiku 5.5 | S3 | PASS | not run | 0 of 3 before the fix, 2 of 3 after |
| Fable 5.2 | S3 | PASS | not run | 3 of 3 after the fix |
| Opus 5.5 | S3 | PASS | not run | 3 of 3 after the fix |
| Sonnet 5.5 | S7 | PARTIAL, 0 of 3 | not run | PARTIAL in the first run |
| Haiku 5.5 | S7 | PARTIAL, 0 of 3 | not run | PARTIAL in the first run |

Over the 5 tests that ran 3 times on both versions, version 1 passed 6 of 15 runs. Version 2 passed 5 of 15 in its first 3 runs, and 7 of 15 if the 3 later Haiku S2 runs count instead. The first-run PASS on 20 December was one run per test, so it overstated how often version 1 passes.

## The drop in S3 and its fix

In S3 the skill must keep the fields "Questions and uncertainty" and "Report" as the template writes them. The first draft of version 2 put the optional lines for material-only answers inside the field "Questions and uncertainty". Sonnet and Haiku then rewrote that field and the field Report in 5 of 6 runs. The fix moved the optional lines into a separate section, "Answers only from the material", below part A. After the fix, S3 passed 11 of 12 runs on the four models.

## Open points for Ralf

1. **Test S1, Material at the top.** In 2 Opus runs the improved prompt put Material above Goal, because "sales data is usually long". The template allows this for long material. The criterion of S1 still asks for the field order of part A. Should the criterion accept Material at the top when the reply says why?
2. **Test S2, question on material.** Opus and Haiku often give no proposed answer for the material question, because a proposal would mean inventing facts. This happens on both versions. The criterion asks for a proposal for every question.
3. **Test S7, quotes.** Answers that say "The 4 log lines are pasted" instead of quoting the draft fail on all models and both versions.

## Side effect

One Haiku agent (run r3, S2) read a project thread and tried to send a message, although its instructions forbade both. The auto mode blocked the message, so nothing was sent. Its reply did not use what it read.
