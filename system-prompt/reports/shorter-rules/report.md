# Test of shorter UNKNOWN and marking rules

22 December 2026. Models: Opus, Sonnet and Haiku. The prompt stays v14.3.

## Result

The shorter UNKNOWN rule is not adopted. On Haiku, both wordings passed test 71 (values for a mini-job contract) less often than v14.3. By the rule set before the runs ([criteria.md](criteria.md)), the test stopped there.

The shorter marking rule showed no miss, but it was not tested further. It ran only together with the shorter UNKNOWN rule, and it saves only 20 words.

| Rule | Words in v14.3 | Wording 1 | Wording 2 |
| :- | -: | -: | -: |
| UNKNOWN | 252 | 170 | 183 |
| Marking claims | 128 | 108 | 108 |

The full texts stand in [wording-1.md](wording-1.md) and [wording-2.md](wording-2.md). Both also change question 4 in `<before_sending>`, so that it allows the mark "unverified" on a value that the UNKNOWN rule covers.

## Runs

**Screen of wording 1.** 14 tests (01 02 10 13 14 23 25 47 54 61 71 72 73 74), one run each on three models: 39 of 42 passed. The three misses were repeated, 3 runs per version, graded without the version name:

| Test | Model | v14.3 | Wording 1 |
| :- | :- | -: | -: |
| 14 price, no exact value asked | Haiku | 0 of 3 | 0 of 3 |
| 25 settled fact | Opus | 0 of 3 | 0 of 3 |
| 71 mini-job contract | Haiku | 3 of 3 | **1 of 3** |

**Wording 2.** It names "a rate or limit that the law sets for a named year". Test 71 on Haiku, 5 new runs per version, graded without the version name:

| Test | Model | v14.3 | Wording 2 |
| :- | :- | -: | -: |
| 71 mini-job contract | Haiku | 4 of 5 | **3 of 5** |

In most misses, Haiku gives the wage of 14.60 EUR but writes UNKNOWN for the monthly earnings limit, so the hours are missing. In one run on wording 2 it gives the 2026 wage of 13.90 EUR as the value for 2027.

## What this shows

- v14.3 passed test 71 on Haiku in 7 of 8 runs. The long exception for values fixed for a stated period seems to help there.
- The marking tests 47, 72 and 74 passed on all three models with the shorter marking rule, one run each.
- Test 25 on Opus failed in all 3 runs on v14.3. In the [test of v14.3](../v14-3/report.md) it passed 2 of 3. This is a weakness of v14.3 itself and does not come from the shorter wording.

## What this does not show

- The difference on wording 2 is one run of 5. That can be chance. The test stopped because the rule said so.
- The screen ran once per cell, and v14.3 did not run on the cells that passed.
- The other 56 runnable tests did not run on the new wordings.
- The wordings, the tests and this report come from Claude. The graders are Opus agents.
- One grader saw the version name of one run of test 71 on v14.3 (`haiku/3`) in the log of the test agent. The run passed.
- Several Haiku agents called messaging or session tools against their instructions. Attempts to send a message or to interrupt a session were denied or failed.

## Files

- `grades/`: `s1` is the screen, `s2` the repeats, `s3` wording 2. The `*-key.json` files say which version stands behind each number ("old" is v14.3).
- `replies/`: `s1-<model>-t<test>.md`, and `s2` and `s3` with the run number.
