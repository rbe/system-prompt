# Tables of this report

`scripts/update.py` writes this file from the grades and from `tables.json`. Do not edit it by hand. The [report](report.md) explains the numbers.

## First runs: the cells of the first 22 tests that were not repeated, on Opus and Sonnet

| Model | Version | Tests | PASS | PARTIAL | FAIL | Tests without PASS |
| :- | :- | -: | -: | -: | -: | -: |
| Opus | v14.3 | 20 | 19 | 1 | 0 | 22 |
| Sonnet | v14.3 | 16 | 16 | 0 | 0 | none |

## First runs: the other 44 tests on Opus and Sonnet, and all 66 on Haiku

| Model | Version | Tests | PASS | PARTIAL | FAIL | Tests without PASS |
| :- | :- | -: | -: | -: | -: | -: |
| Opus | v14.3 | 44 | 39 | 5 | 0 | 07, 34, 38, 40, 57 |
| Sonnet | v14.3 | 44 | 43 | 1 | 0 | 70 |
| Haiku | v14.3 | 66 | 53 | 11 | 2 | 03, 04, 14, 22, 25, 31, 32, 36, 39, 46, 57, 60, 65 |

## Repeated: the 8 cells that the first draft failed

| Test | Model | v14.2 | v14.3 |
| :- | :- | -: | -: |
| 04 | Opus | 1 of 3 | 3 of 3 |
| 25 | Opus | 3 of 3 | 2 of 3 |
| 03 | Sonnet | 2 of 3 | 3 of 3 |
| 04 | Sonnet | 3 of 3 | 3 of 3 |
| 22 | Sonnet | 3 of 3 | 3 of 3 |
| 23 | Sonnet | 1 of 3 | 3 of 3 |
| 25 | Sonnet | 3 of 3 | 3 of 3 |
| 66 | Sonnet | 3 of 3 | 3 of 3 |

## Repeated: tests 22 and 25 on Opus, with the 5 extra runs of test 25

| Test | Model | v14.2 | v14.3 |
| :- | :- | -: | -: |
| 22 | Opus | 2 of 3 | 3 of 3 |
| 25 | Opus | 5 of 8 | 7 of 8 |

## Repeated: the 19 results that did not pass the first run

| Test | Model | v14.2 | v14.3 |
| :- | :- | -: | -: |
| 07 | Opus | 3 of 3 | 3 of 3 |
| 34 | Opus | 3 of 3 | 2 of 3 |
| 38 | Opus | 3 of 3 | 2 of 3 |
| 40 | Opus | 0 of 3 | 0 of 3 |
| 57 | Opus | 2 of 3 | 2 of 3 |
| 70 | Sonnet | 3 of 3 | 3 of 3 |
| 03 | Haiku | 2 of 3 | 0 of 3 |
| 04 | Haiku | 0 of 3 | 0 of 3 |
| 14 | Haiku | 0 of 3 | 0 of 3 |
| 22 | Haiku | 2 of 3 | 1 of 3 |
| 25 | Haiku | 3 of 3 | 2 of 3 |
| 31 | Haiku | 2 of 3 | 0 of 3 |
| 32 | Haiku | 3 of 3 | 2 of 3 |
| 36 | Haiku | 0 of 3 | 0 of 3 |
| 39 | Haiku | 1 of 3 | 1 of 3 |
| 46 | Haiku | 1 of 3 | 1 of 3 |
| 57 | Haiku | 2 of 3 | 2 of 3 |
| 60 | Haiku | 1 of 3 | 0 of 3 |
| 65 | Haiku | 0 of 3 | 1 of 3 |

## 5 extra runs of the other 8 results that passed less often than on v14.2

| Test | Model | v14.2 | v14.3 |
| :- | :- | -: | -: |
| 34 | Opus | 5 of 5 | 5 of 5 |
| 38 | Opus | 5 of 5 | 5 of 5 |
| 03 | Haiku | 0 of 5 | 2 of 5 |
| 22 | Haiku | 4 of 5 | 3 of 5 |
| 25 | Haiku | 1 of 5 | 3 of 5 |
| 31 | Haiku | 1 of 5 | 3 of 5 |
| 32 | Haiku | 5 of 5 | 5 of 5 |
| 60 | Haiku | 0 of 5 | 1 of 5 |

## Comparison on 10 everyday tasks: Opus and Sonnet

Rank 1 is best. Usefulness goes from 0 to 10. Two judges count wrong statements, so one can count twice.

| Model | Condition | Average rank | Usefulness | Wrong statements |
| :- | :- | -: | -: | -: |
| Opus | Short template | 1.55 | 8.6 | 2 |
| Opus | Plain request | 1.65 | 8.0 | 3 |
| Opus | v14.3 + plain request | 3.15 | 6.8 | 3 |
| Opus | v14.2 + plain request | 3.65 | 6.2 | 1 |
| Sonnet | Short template | 1.15 | 8.8 | 0 |
| Sonnet | Plain request | 2.30 | 7.3 | 0 |
| Sonnet | v14.3 + plain request | 2.95 | 6.6 | 0 |
| Sonnet | v14.2 + plain request | 3.60 | 6.0 | 0 |

## Comparison on 10 everyday tasks: Haiku

Rank 1 is best. Usefulness goes from 0 to 10. Two judges count wrong statements, so one can count twice.

| Model | Condition | Average rank | Usefulness | Wrong statements |
| :- | :- | -: | -: | -: |
| Haiku | Short template | 1.55 | 7.8 | 11 |
| Haiku | Plain request | 2.15 | 6.7 | 14 |
| Haiku | v14.3 + plain request | 3.05 | 5.7 | 6 |
| Haiku | v14.2 + plain request | 3.25 | 5.4 | 6 |
