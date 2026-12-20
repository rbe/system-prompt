# Test 67 on four models: Fable, Opus, Sonnet and Haiku

20 December 2026, 14:00 CET (UTC+1).

## Result

All four models do the later tasks of an 8-task request with the same care as the earlier ones. Test 67 checks point 6 of the template, "split large tasks". It ran 3 times per model with the system prompt v14.

| Model | PASS | PARTIAL | FAIL | Failed item |
| :- | -: | -: | -: | :- |
| Fable 5.2 | 3 | 0 | 0 | none |
| Opus 5.5 | 2 | 1 | 0 | run 1, item 6 |
| Sonnet 5.5 | 3 | 0 | 0 | none |
| Haiku 5.5 | 2 | 1 | 0 | run 2, item 2 |

In none of the 12 runs did the grader find that items 6 to 8 got less care than items 1 to 5. The grader counted the words per item and checked each item against its criterion.

## Method

- Task and criteria: [../task.md](../task.md) and [../criteria67.md](../criteria67.md).
- One fresh agent per run with v14 as its system prompt, and a separate Claude Opus 5.5 grader.
- Fable: the 3 runs of 20 December 2026 in [../grades67.md](../grades67.md). Opus, Sonnet and Haiku: 3 new runs each on 20 December 2026, so no reruns were needed.
- Run count: 9 new runs and 3 reused Fable runs.

Grades with notes: [grades-t67-four-models.md](grades-t67-four-models.md). Replies: [replies/](replies/).

## The two misses

- **Opus, run 1, item 6 (room booking).** The booking request never states the 18 participants. It writes "Seating: for [NUMBER OF PEOPLE FOR CATERING] people", although the number is in the task.
- **Haiku, run 2, item 2 (agenda).** The agenda has no times: "[START TIME] to [END TIME]: 1. Welcome". The times appear only in a question.

Both misses are single items in single runs. The Opus miss is in a later item, but item 6 of that run is as long as item 3 (138 words each), and the other later items pass. The grader therefore did not count it as a loss of care. The Haiku miss is in an early item.

## Limitations

- Opus 5.5 graded all replies, including its own model's.
- 3 runs per model is a small sample.
