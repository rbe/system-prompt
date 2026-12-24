# Tables of this report

`scripts/update.py` writes this file from the grades and from `tables.json`. Do not edit it by hand. The [report](report.md) explains the numbers.

## Comparison on 10 everyday tasks with version 14.4.1

Rank 1 is best. Usefulness goes from 0 to 10. Two judges count wrong statements, so one can count twice.

| Model | Condition | Average rank | Usefulness | Wrong statements |
| :- | :- | -: | -: | -: |
| Opus | Short template | 1.50 | 8.6 | 1 |
| Opus | 9-field template | 2.75 | 7.8 | 0 |
| Opus | Plain request | 2.85 | 7.2 | 5 |
| Opus | Core + plain request | 3.60 | 6.7 | 3 |
| Opus | Full prompt v14.4 + plain request | 4.30 | 6.3 | 0 |
| Sonnet | Short template | 1.65 | 8.6 | 2 |
| Sonnet | 9-field template | 2.70 | 7.7 | 1 |
| Sonnet | Plain request | 3.30 | 6.9 | 2 |
| Sonnet | Full prompt v14.4 + plain request | 3.60 | 6.7 | 1 |
| Sonnet | Core + plain request | 3.75 | 6.7 | 1 |
| Haiku | Short template | 1.90 | 7.9 | 6 |
| Haiku | Plain request | 2.35 | 7.0 | 9 |
| Haiku | 9-field template | 3.20 | 6.2 | 16 |
| Haiku | Core + plain request | 3.70 | 5.5 | 7 |
| Haiku | Full prompt v14.4 + plain request | 3.85 | 5.4 | 1 |
