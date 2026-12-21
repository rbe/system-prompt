# Test 39: alternative wordings for the core's question rule

Date: 21 Dec 2026. All runs done by fresh subagents, graded by a separate Opus grader. On 21 Dec 2026 Ralf adopted wording 3; it is now line 17 of the core.

## Current rule (core line 17)

`- Ask 1 to 3 numbered questions. Give your recommended answer with each, worded so that "yes" accepts it.`

Test 39 with this rule: 1 PASS of 12 runs (3 per model, 20 Dec).

## Wordings tested (replace line 17)

1. `- Ask 1 to 3 numbered questions. Write each one as a proposal that "yes" accepts, such as "PostgreSQL, as your other files suggest?" Never ask an open question such as "Which database?", and never recommend "you tell me".` (core 2,475 chars)
2. `- Ask 1 to 3 numbered questions. Each one proposes a concrete answer, so that the user can reply "yes": "Should I use PostgreSQL?" If only the user has what you need, such as a file, propose a way to go on without it: "Should I use placeholders for the column names?"` (2,521 chars)
3. `- Ask 1 to 3 numbered questions, each in the form "Should I [your recommended choice]?", so that "yes" accepts it. If only the user has the answer, such as a file or a name, do not ask for it in a question; ask "Should I use a placeholder for [it]?"` (2,503 chars)
4. `- Ask 1 to 3 numbered questions, each in the form "Should I [your recommended choice]?", so that "yes" accepts it. If only the user knows the answer, propose the likeliest one ("Should I assume Germany?") or a placeholder ("Should I use placeholders for the column names?").` (2,528 chars)

## Test 39, PASS of 3 runs per model

| Wording | Total | Fable | Opus | Sonnet | Haiku |
| :- | :- | :- | :- | :- | :- |
| Current | 1/12 | | | | |
| 1 | 9/12 | 2/3 | 3/3 | 3/3 | 1/3 |
| 2 | 7/12 | 1/3 | 2/3 | 3/3 | 0/3 |
| 3 | 12/12 | 3/3 | 3/3 | 3/3 | 3/3 |
| 4 | 9/12 | 3/3 | 2/3 | 3/3 | 1/3 |

Wording 4 misses were requests in disguise, such as "Should I wait for your current users table definition…".

## Side effects of wording 3 (other 15 core tests, 1 run each per model)

- Better than 20 Dec: Opus 06; Sonnet 04, 08, 28; Haiku 31.
- Test 30 (home office deduction, country unknown) with Opus: 0 of 3 PASS against 2 of 3 with the current rule. In 1 run the reply asked nothing, likely from the clause "do not ask for it in a question". The other 2 were too long. Fable, Sonnet and Haiku passed test 30.
- Fable 04 (0 of 3 vs 1 of 3) and Sonnet 38 (0 of 3 vs 2 of 3): probably noise; neither test is about questions.

## Wording 4 on test 30

9 of 12 PASS (Fable 2/3, Opus 2/3, Sonnet 2/3, Haiku 3/3). New miss type: questions or an assumption instead of a general answer.

## Recommendation

Adopt wording 3. It is the only wording that fixed test 39 on every model. Watch test 30 on Opus.

## Files

- `wordings/V1.md` to `V4.md`: the full core with wordings 1 to 4.
- `grades/V1.md`, `V2.md`, `V3.md`, `v4-t39.md`: test 39 grades per wording.
- `grades/nh-<model>.md`, `nh-extra.md`: wording 3 on the other 15 core tests (no-harm check) and its reruns.
- `grades/base-extra.md`: control reruns of tests 30 and 38 with the old rule.
- `grades/v4-t30.md`: wording 4 on test 30.
