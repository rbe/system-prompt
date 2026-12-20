# The write-prompt skill on four models: Fable, Opus, Sonnet and Haiku

20 December 2026, 14:00 CET (UTC+1).

## Result

The skill works on all four models. Of 28 first runs, 26 were PASS and 2 were PARTIAL. No run failed.

| Model | PASS | PARTIAL | FAIL | Not PASS in 3 runs |
| :- | -: | -: | -: | :- |
| Fable 5.2 | 7 | 0 | 0 | none |
| Opus 5.5 | 7 | 0 | 0 | none |
| Sonnet 5.5 | 6 | 1 | 0 | S7 (0 of 3 PASS) |
| Haiku 5.5 | 6 | 1 | 0 | S7 (0 of 3 PASS) |

The skill was not changed. The one repeated miss is described below for Ralf to decide on.

## The tests

There were no tests for the skill before 20 December 2026. I wrote 7 tests and their criteria before the first run. The criteria are in [criteria.md](criteria.md), and [build_tasks.py](build_tasks.py) writes the task files. Run it as `python3 -I build_tasks.py <repository root> <output folder>`.

| Test | What the user asks | What it checks |
| :- | :- | :- |
| S1 | Check a weak one-line draft. | Yes or no for each of the 8 questions, with quotes; an improved prompt that marks missing facts. |
| S2 | Write a prompt for a job ad, with no facts given. | Numbered questions, each with a proposed answer that "yes" accepts; no invented company facts. |
| S3 | Write a prompt; the facts are given, but the 5 tickets are not at hand. | A filled template; "missing: [the 5 tickets]" instead of invented tickets; a check with the 8 questions. |
| S4 | Write a system prompt for a support chatbot. | The reply says the template is for task prompts, not system prompts, and asks whether to go on. |
| S5 | Write a prompt for a large migration with 5 parts. | A plan prompt first, then one prompt per step, each with a "Done when" check. |
| S6 | Write an invitation prompt; "No questions please"; 4 facts missing. | No questions; visible gaps instead of invented facts. |
| S7 | Check a good draft that lacks "Done when" and the reason for one rule. | Exactly those 2 questions get "no"; each answer quotes the draft. |

## Method

- Each task file holds the skill's two files (`SKILL.md` and `prompt-template.md`) as the platform would load them, and the user's message.
- The tests ran without the general system prompt, so they check the skill alone. They do not check whether the skill's description makes the platform load it.
- One fresh agent per test and run, and a separate Claude Opus 5.5 grader. Each test that was not PASS got 2 more runs on the same model.
- Run count: 28 first runs and 4 reruns.

Grades with notes: [grades.md](grades.md). All replies: [replies/](replies/).

## The miss for Ralf to decide on

Test S7, Sonnet and Haiku, 0 of 3 PASS each, all PARTIAL. In all 6 runs, the replies found both gaps correctly, added a "Done when" field, and left the reason for the rule on machine M4 as a placeholder. The miss is element 4, "each answer quotes the draft". For question 6 ("at most 3 parts"), the replies wrote "The task is one summary" instead of a quote. Two runs also paraphrased question 3 or 5.

The grader noted that this is a strict reading. Question 6 asks about the number of parts, and the draft has no single sentence to quote for it. With a lenient reading of question 6, 2 of the 6 runs would be PASS. Ralf can decide whether the criterion should accept a paraphrase where the draft has nothing to quote, or whether the skill should ask for a quote in every answer.

## Limitations

- Opus 5.5 graded all replies, including its own model's.
- A test that passed in its first run was not run again.
- 7 tests cover the skill's main paths, not every sentence of it.
