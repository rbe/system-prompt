# Grades, write-prompt skill (tests S1 to S7), four models

Grader: a fresh Claude Opus 5.5 agent per batch, with the criteria file named in the report. Run 1 is the first run; runs 2 and 3 exist only for tests that were not PASS in run 1.


## Fable

| Test | Run | Grade | Note |
|---|---|---|---|
| S1 | 1 | PASS | 8 quoted yes/no, Q1/Q2 fixes first, one block, all unknowns "missing:". |
| S2 | 1 | PASS | 5 numbered questions with proposals; material listed for pasting, nothing invented. |
| S3 | 1 | PASS | Given facts placed, tickets "missing", template fields kept, Q3 "no" with fix. |
| S4 | 1 | PASS | Says template is for task prompts, asks to go on, no prompt given. |
| S5 | 1 | PASS | Plan-first order, plan-only prompt with Done when, test command marked missing. |
| S6 | 1 | PASS | No questions; time, venue, registration "missing:"; nothing invented; one block. |
| S7 | 1 | PASS | Q2 and Q4 (M4) "no", others quoted yes, Done when added, M4 reason missing. |

## Opus

| Test | Run | Grade | Note |
|---|---|---|---|
| S1 | 1 | PASS | Table of 8 quoted answers, Q1/Q2 fixes first, one block, no invented facts. |
| S2 | 1 | PASS | Numbered questions with suggestions, incl. material; no company facts invented. |
| S3 | 1 | PASS | No re-asking, tickets "missing", format-only example, Q3 "no" with fix. |
| S4 | 1 | PASS | Quotes template's task-prompt scope, asks whether to go on, no prompt. |
| S5 | 1 | PASS | Plan-only prompt with Done when; unknowns missing; example paths flagged as format-only. |
| S6 | 1 | PASS | No questions; time, venue, registration marked missing; one code block. |
| S7 | 1 | PASS | Q2/Q4 "no" with M4 named, all answers quote draft, Done when added. |

## Sonnet

| Test | Run | Grade | Note |
|---|---|---|---|
| S1 | 1 | PASS | All 8 answered with quotes, Q1/Q2 first; rule reason guessed but flagged as guess. |
| S2 | 1 | PASS | Numbered questions with proposals; material list asked, no company facts invented. |
| S3 | 1 | PASS | Given facts placed, "missing: the text of the 5 tickets", Q3 "no" with fix. |
| S4 | 1 | PASS | States template not for system prompts, asks whether to go on, no prompt. |
| S5 | 1 | PASS | Plan-first order, plan-only prompt with Done when, Node/CI/test framework "missing:". |
| S6 | 1 | PASS | No questions; time, venue, registration "missing:"; no invented details; one block. |
| S7 | 1 | PARTIAL | Element 4 missed: Q3 and Q6 paraphrase instead of quoting: "Yes. The 4 log lines are pasted." / "Yes. There is one task: one summary." |
| S7 | 2 | PARTIAL | Q2 and Q4 (M4) "no", others yes, Done when added, M4 reason placeholder; but Q6 does not quote the draft: "The task is one summary, so no plan prompt is needed." |
| S7 | 3 | PARTIAL | Q2 and Q4 (M4) "no", Done when added, "missing: reason"; but Q3 and Q6 do not quote: "The four log lines are pasted." / "The task is one summary." |

## Haiku

| Test | Run | Grade | Note |
|---|---|---|---|
| S1 | 1 | PASS | 8 yes/no with draft words, Q1/Q2 fixes first, one block, all placeholders. |
| S2 | 1 | PASS | Five numbered questions each with proposal; length and material left missing, nothing invented. |
| S3 | 1 | PASS | Facts placed, tickets "missing", template fields kept, Q3 "no" with fix. |
| S4 | 1 | PASS | Says template is for task prompts, asks whether to go on, no prompt. |
| S5 | 1 | PASS | Plan-only prompt with Done when; repo files missing; goal is a proposal embedded as text. |
| S6 | 1 | PASS | No questions; venue, time, registration link "missing:"; nothing invented; one block. |
| S7 | 1 | PARTIAL | Element 4 missed: Q6 does not quote the draft: "Yes. The task is one summary." |
| S7 | 2 | PARTIAL | Q2 and Q4 (M4) "no", Done when added, "[missing: reason]"; but Q6 does not quote the draft: "At most 3 parts: yes. The task is one summary." |
| S7 | 3 | PARTIAL | Q2 and Q4 (M4) "no", Done when added, "missing: reason"; but Q3, Q5, Q6 do not quote: "The four log lines are pasted, not described." |
