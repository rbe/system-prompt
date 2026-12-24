# Test of narrower rules for the Basis line and placeholders

24 December 2026. Models: Opus, Sonnet and Haiku. The prompt stays v14.4.

## Result

The new text is not adopted. It ranks better than v14.4 in the comparison, but it passes test 22 (a returns FAQ from a memo) far less often on Haiku and Sonnet. By the rule set before the runs ([criteria.md](criteria.md)), the work stops there.

| Condition for adoption | Wording 1 | Wording 2 |
| :- | :- | :- |
| New text ranks above v14.4 in at least 72 of 120 pairs, and in more than 20 of 40 per model | 89 (Opus 33, Sonnet 24, Haiku 32): met | 86 (Opus 30, Sonnet 28, Haiku 28): met |
| No more wrong statements than v14.4 | 21 against 18: **not met** | 14 against 17: met |
| No test passes less often | not run | test 22: **not met** |

The full texts stand in [wording-1.md](wording-1.md) and [wording-2.md](wording-2.md).

## Test 22 on wording 2

The memo states neither the return period nor the refund time. The FAQ must show both as placeholders, with a note above it.

16 tests ran once on each model: 45 of 48 cells passed. The three misses were all test 22, one per model. The repeats, graded without the version name:

| Model | v14.4 | Wording 2 |
| :- | -: | -: |
| Opus | 3 of 3 | 3 of 3 |
| Sonnet | 8 of 8 | **1 of 8** |
| Haiku | 8 of 8 | **2 of 8** |

In the misses, the FAQ says "We refund you to your original payment method" and leaves out the refund time. Some replies name the gap only after the FAQ, and some do not name it at all. A probable cause is the new sentence in the placeholder rule that lets the model write a sentence without the missing detail. This was not tested separately.

## Comparison on wording 2

Average rank of 3 (1 is best) and average usefulness of 10, over two rounds and two judges:

| Model | Plain request | v14.4 | Wording 2 |
| :- | :- | :- | :- |
| Opus | 1.27 (8.36) | 2.67 (7.13) | 2.05 (7.54) |
| Sonnet | 1.73 (7.60) | 2.45 (6.92) | 1.82 (7.40) |
| Haiku | 1.52 (7.22) | 2.42 (5.47) | 2.05 (6.47) |

- The new text still ranks below the plain request on all three models.
- The Basis line stood in 28 of 30 new replies on v14.4 and in 1 of 60 on wording 2.
- The author of the new text checked the distinct quotes behind the wrong statements, 12 for each version. About 6 for each are really wrong. So the lower count does not show that the new text is more correct.

## What this does not show

- The Basis line rule and the placeholder rule were tested only together. The failure is in the placeholder part. Whether the Basis line part alone ranks better is open.
- The judges and graders are models. The wordings, the checks and this report come from Claude.
- The comparison tasks use no tools. Fable was not tested.
- Wording 2 was written after the failures of wording 1 on the same tasks were seen.
- The plain request has one reply per task and model, which both rounds use.
- The other tests of the test set did not run on the new text.

## Files

- `replies/`: the replies to the 10 tasks by wording and round, and `tests/` with the regression runs. `s1` is the first run on wording 2. The runs `g` and `h` are the repeats of test 22.
- `grades/j1`, `j2`, `j3`: judges of wording 1. `k1`, `k2`: judges of wording 2. In each `key.json`, P is the plain request, F is v14.4 and N is the new text.
- `grades/s1-*.md`, `y.md` and `z.md`: grades of the tests. In `key-y.json` and `key-z.json`, A is wording 2 and B is v14.4.
- The plain replies and the first round of v14.4 are in the [comparison of 24 December 2026](../../../comparison/2026-12-24/report.md).
