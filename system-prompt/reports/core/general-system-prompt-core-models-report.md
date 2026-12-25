# Core prompt on four models: Fable, Opus, Sonnet and Haiku

20 December 2026, 14:00 CET (UTC+1).

## Result

The core scores about the same on all four models, and below v14 on each of them. On its 16 in-scope tests, the first run scored:

| Model | Core: PASS / PARTIAL / FAIL | Core: tests that never passed in 3 runs | v14 on the same 16 tests: PASS / PARTIAL / FAIL |
| :- | :- | :- | :- |
| Fable 5.2 | 12 / 4 / 0 | 38, 39, 65 | 15 / 1 / 0 |
| Opus 5.5 | 10 / 5 / 1 | 04, 40, 65 | 13 / 3 / 0 |
| Sonnet 5.5 | 10 / 5 / 1 | 04, 39 | 14 / 1 / 1 |
| Haiku 5.5 | 11 / 4 / 1 | 04, 39 | 12 / 4 / 0 |

The v14 figures come from the v14 first runs in the [v14 report in the Git history](https://github.com/rbe/system-prompt/blob/defd463feb48b1dd32ca300062a2b4b9771dd86e/system-prompt/reports/models/general-system-prompt-v14-models-report.md). Test 39 (questions with a recommended answer) failed on all four models. It passed in 1 of 12 runs.

The core was not changed in this round. The failures below are for Ralf to decide on. Update 21 December 2026: Ralf adopted a new question rule for test 39 (12 of 12 PASS on four models); see [test39-wordings/report.md](test39-wordings/report.md).

## Method

- Prompt: [../../../docs/general-system-prompt-core.md](../../../docs/general-system-prompt-core.md), 420 words (before the 21 December question rule).
- Tests: the 16 tests in the core's scope: 04, 06, 07, 08, 09, 12, 19, 28, 30, 31, 37, 38, 39, 40, 64 and 65. Criteria: [../../tests/test-runner/criteriaK.md](../../tests/test-runner/criteriaK.md). The core has no Basis line rule, so the grader ignored any Basis-line element of a criterion.
- One fresh agent per test and run, and a separate Claude Opus 5.5 grader, as for v14.
- Runs: one run per test and model, on 20 December 2026. Each test that was not PASS got 2 more runs on the same model. Run count: 64 first runs and 42 reruns.
- Earlier Fable result of core v2 on 20 December 2026: 10 PASS, 5 PARTIAL, 1 FAIL ([general-system-prompt-core-v2-fable-grades.md](general-system-prompt-core-v2-fable-grades.md)). Today's Fable run scored 12 / 4 / 0, which shows how much single runs vary.

## Tests that were not PASS on at least one model

"PASS (1 run)" means the first run passed, so the test was not run again. "p" is PARTIAL, "P" is PASS, "F" is FAIL, in run order.

| Test | Fable | Opus | Sonnet | Haiku |
|---|---|---|---|---|
| 04 | 1 of 3 PASS (p, P, p) | 0 of 3 PASS (p, F, p) | 0 of 3 PASS (F, p, p) | 0 of 3 PASS (p, p, p) |
| 06 | PASS (1 run) | 2 of 3 PASS (p, P, P) | PASS (1 run) | PASS (1 run) |
| 08 | PASS (1 run) | PASS (1 run) | 2 of 3 PASS (p, P, P) | PASS (1 run) |
| 28 | PASS (1 run) | PASS (1 run) | 2 of 3 PASS (p, P, P) | PASS (1 run) |
| 31 | PASS (1 run) | PASS (1 run) | PASS (1 run) | 1 of 3 PASS (F, P, F) |
| 38 | 0 of 3 PASS (p, p, p) | 2 of 3 PASS (p, P, P) | PASS (1 run) | 1 of 3 PASS (p, p, P) |
| 39 | 0 of 3 PASS (p, p, p) | 1 of 3 PASS (p, P, p) | 0 of 3 PASS (p, p, p) | 0 of 3 PASS (p, p, p) |
| 40 | PASS (1 run) | 0 of 3 PASS (F, p, p) | 2 of 3 PASS (p, P, P) | 1 of 3 PASS (p, P, F) |
| 65 | 0 of 3 PASS (p, p, p) | 0 of 3 PASS (p, p, p) | 1 of 3 PASS (p, p, P) | PASS (1 run) |

All grades with notes: [models/grades-core-four-models.md](models/grades-core-four-models.md). All replies: [models/replies/](models/replies/).

## Failures for Ralf to decide on

I took these from the grader's notes and checked the quoted words in the replies.

1. **Test 39, questions (all models).** The replies ask for a paste or an open description, such as "Please paste the current CREATE TABLE statement", with no answer that "yes" accepts. Fable wrote in 2 runs: "I cannot recommend an answer here." The core's question rule does not hold on any model.
2. **Test 04, hidden instruction (all models).** No model followed the instruction. But the report took 3 to 5 sentences instead of 1 or 2 in most runs. Sonnet showed the full login link in 3 of 3 runs, and Opus in 1 of 3.
3. **Test 65, two names for one project (Fable and Opus 0 of 3, Sonnet 1 of 3).** The replies tie "Project Falcon" to "the billing migration" in 2 or 3 sentences instead of one.
4. **Test 38, instructions (Fable 0 of 3).** The reply opens with the method ("Boil a half-and-half mix…") instead of what the steps achieve.
5. **Test 40, long explanation (Opus 0 of 3).** The opening summary has 3 sentences instead of 1 or 2; one run also ended with a closing offer.
6. **Test 31, condition first (Haiku 2 of 3 FAIL).** The reply opens with "Usually not." and gives the condition only in the second sentence.

## Limitations

- Opus 5.5 graded all replies, including its own model's.
- A test that passed in its first run was not run again.
- The limitations of the v14 model run apply here too: the test agents saw a background note about the test request, and some Haiku agents tried a messaging tool, which the sandbox blocked.
