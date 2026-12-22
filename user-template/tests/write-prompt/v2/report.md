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

The report on version 1 is in the [Git history](https://github.com/rbe/system-prompt/blob/defd463feb48b1dd32ca300062a2b4b9771dd86e/user-template/tests/write-prompt/report.md).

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

## Criteria changed after the runs

On 20 December 2026 Ralf decided to change two criteria in [criteria.md](../criteria.md). Test S7 keeps its criterion.

1. **S1, element 4:** Material may stand at the top of the improved prompt, if the reply gives a reason.
2. **S2, element 2:** a question that asks the user to paste material needs no proposed answer. A proposal there would mean inventing the material.

The runs were not graded again. By reading the grade notes in [grades.md](grades.md), these PARTIALs missed only the changed element and would be PASS under the new criteria:

- S1: Opus r1 and r2 (Material at the top, with a reason). Version 2 then passes Opus S1 in 3 of 3 runs.
- S2: Opus r1, Haiku r2; and on version 1 Opus v1, v2 and v3 and Haiku v1.

These S2 runs stay PARTIAL, because a question on situation or example also lacks a proposal: Opus r3, Haiku r1, r3 and f3, and Haiku v3 on version 1. Test S7 (quotes instead of paraphrases) stays open on all models and both versions.

## Side effect

One Haiku agent (run r3, S2) read a project thread and tried to send a message, although its instructions forbade both. The auto mode blocked the message, so nothing was sent. Its reply did not use what it read.
