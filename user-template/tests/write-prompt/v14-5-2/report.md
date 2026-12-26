# The skill write-prompt with two templates

26 December 2026. Version 14.5.2.

## Result

The skill now uses the short template by default and the full template only when a reason for it holds. It meets the rule for adoption, which stands in [criteria.md](../criteria.md) and was set before the first run:

1. **Choice of the template:** it was right in all 24 first runs that this point covers, on Opus, Sonnet and Haiku.
2. **Faults:** no run got FAIL. 26 of 30 first runs got PASS and 4 got PARTIAL.

## What changed in the skill

| Case | Template |
| :- | :- |
| Everything else | Short: goal, material, done when |
| The person asks for the 9 fields | Full |
| The prompt is used again and again, for example in a script | Full |
| The task has more than about 3 parts | Full, with a plan prompt first |
| The draft already has the fields of the full template | Full |

With the short template, the skill asks at most 3 questions, not 5. It checks a draft with 3 questions, not 8. If a draft has all three fields, it says that the prompt is ready and does not rewrite it. The steps for the full template did not change.

The reason for this default is the [comparison of 24 December 2026](../../../../comparison/2026-12-24/report.md): the short template ranked best on all three models.

## Method

10 tests: S1 to S7, with new criteria for S1, S2, S3 and S6, and the new tests S8 to S10. One fresh agent per run on Opus, Sonnet and Haiku, without the general system prompt. Each test that was not PASS ran 2 more times on that model. That makes 38 replies. An Opus agent that did not write the skill graded them. The notes are in [grades.md](grades.md), the replies in `replies/<run>/<model>/`.

## Results

PASS of the runs. All other tests got PASS in their one run on all three models.

| Test | Opus | Sonnet | Haiku |
| :- | :- | :- | :- |
| S7, draft with 9 fields and two gaps | 2 of 3 | 1 of 3 | 0 of 3 |
| S8, prompt for a weekly script | 1 of 1 | 1 of 1 | 1 of 3 |

- **S7:** all misses are the same. The skill must quote the draft for each of the 8 answers, and the reply describes the pasted log lines or the task instead. All 9 runs found both gaps. The [report on template version 2](../v2/report.md) shows the same miss, so the short template did not cause it.
- **S8 on Haiku:** two runs wrote a guessed reader and purpose into the prompt as a fact, and marked it as a proposal only in the questions below. Check the field Goal if you use the skill on Haiku.

The grader also noted faults that no criterion covers. The most useful one: on Sonnet and Haiku, the prompt for the weekly script keeps the line "ask me first", although nobody can answer. Both replies warn about it. Opus changed the line.

## What this test does not show

- Whether the prompts that the skill writes give better replies than those of the old skill. The comparison above tested templates that were filled in by hand.
- Whether Claude loads the skill for a request. The skill files stood in the task.
- Fable. It did not run.
- Stable rates. A test with one PASS ran only once.
