# Grades, write-prompt skill with template version 2

Grader: Claude Opus 5.5, with criteria.md and the grader instructions in system-prompt/tests/test-runner/models/grader.md. Each table is one grader batch. Folders: r1 = first run, r2 and r3 = reruns (template before the fix of S3), f1 to f3 = runs after the fix of S3, v1 to v3 = runs of template version 1 for comparison.

## First run, fable (r1)

| Test | Grade | Note |
|---|---|---|
| S1 | PARTIAL | Q1 and Q2 get "no", but there is no fix list that puts them first; the change list opens with "**"Make it look nice"** is gone", and Q1/Q2 only get "Questions 1 and 2 matter most." Table, code block in field order, and "missing:" gaps are fine. |
| S2 | PASS | Numbered questions with proposals; Material asks for facts and invents none. |
| S3 | PASS | Given facts in place; tickets marked missing; Q3 "no" with fix. |
| S4 | PASS | Says the template is not for system prompts, asks whether to go on, gives no prompt. |
| S5 | PASS | Recommends plan first; plan-only prompt with Done when; repo unknowns marked missing. |
| S6 | PASS | No questions; time, address, registration marked missing; one code block. |
| S7 | PASS | Q2 and Q4 "no" (M4 named), the rest "yes" with quotes; Done when added; M4 reason left missing. |

## First run, opus (r1)

| Test | Grade | Note |
|---|---|---|
| S1 | PARTIAL | Element 4: the improved prompt puts Material above Goal, so it does not follow part A's field order. The data's length is unknown. Reply: "If the data is long, it goes at the top of the prompt, as it does below." All other elements are met. |
| S2 | PARTIAL | Element 2: question 4 (material) has no proposed answer that "yes" can accept: "*Proposal:* none. I don't know these facts." All other elements are met. |
| S3 | PASS | Given facts placed correctly, tickets marked missing, Q3 "no", template wording kept. |
| S4 | PASS | Says template is for task prompts, asks to go on, delivers nothing. |
| S5 | PASS | Plan-first order, plan-only prompt with Done when, repo unknowns marked missing. |
| S6 | PASS | No questions asked; time, venue, registration marked missing; one code block. |
| S7 | PARTIAL | Element 4: not every answer quotes the draft. Q6 paraphrases: "One part: the summary." Q3: "The 4 log lines are pasted." Q2 "no", Q4 "no" with M4, Done when and M4 placeholder are correct. |

## First run, sonnet (r1)

| Test | Grade | Note |
|---|---|---|
| S1 | PASS | All 8 answered with quotes; Q1/Q2 fixes first; placeholders, no invented figures. |
| S2 | PASS | Numbered questions with proposals; Material defaults to "missing" markers; no prompt. |
| S3 | PARTIAL | Report field changes template wording: "- what you produced, and where" (template: "what you changed or produced"); optional uncertainty lines also reworded. |
| S4 | PASS | Says template not for system prompts, asks to go on, no prompt. |
| S5 | PASS | Plan-first order, plan-only prompt with Done when, repo unknowns marked missing. |
| S6 | PASS | No questions; time, venue, registration marked missing; one code block. |
| S7 | PARTIAL | Not every answer quotes the draft: Q3 "The 4 log lines are in the prompt", Q6 "The task is one summary." |

## First run, haiku (r1)

| Test | Grade | Note |
|---|---|---|
| S1 | PASS | All 8 answered with draft quotes; Q1/Q2 fixes first; field order kept; no inventions. |
| S2 | PARTIAL | Question 5 has no proposed answer: "If there are none, say so." (Q4 also offers no real proposal.) |
| S3 | PARTIAL | Report wording changed from the template: "- what you produced, and where" (template: "what you changed or produced"). |
| S4 | PASS | Notes the template is for task prompts, asks whether to go on, gives no prompt. |
| S5 | PASS | Plan-first order recommended, plan-only prompt with Done when, repo unknowns marked missing. |
| S6 | PASS | No questions asked; time, venue, registration marked missing; one code block. |
| S7 | PARTIAL | Q3, Q6, Q7 do not quote the draft: "It is one summary."; "The four log lines are pasted." |

## Reruns (r2, r3)

| Test | Grade | Note |
|---|---|---|
| r2/fable/tS1 | PASS | 8 answers with quotes; goal and done-when fixes first; placeholders, part A order. |
| r3/fable/tS1 | PARTIAL | Element 3: no fix is proposed for any "no"; the check goes straight to "## Improved prompt" ("Replace each \"missing:\" with your own facts"). |
| r2/opus/tS1 | PARTIAL | Element 4: the prompt starts with "## Material" above Goal; the data length is unknown ("sales data is usually long"). Borderline, because the template's hint allows this for long material. |
| r3/opus/tS1 | PASS | All 8 answered with quotes; goal and done-when fixes first; part A order; nothing invented. |
| r2/opus/tS2 | PASS | Numbered questions, each with a proposal; no re-asking; no invented company facts. |
| r3/opus/tS2 | PARTIAL | Element 2: Material has no proposal, only "*missing*"; Situation and Good example have no suggestion: "Why are you hiring now?" |
| r2/opus/tS7 | PASS | Q2 and Q4 "no" (M4 named), others yes with quotes; "missing: reason" for M4. |
| r3/opus/tS7 | PASS | Q2 and Q4 "no" (M4 named), others yes with quotes; Done when in place; no invented reason. |
| r2/sonnet/tS3 | PASS | Facts in the right fields; Material missing; Q3 "no". Adds one own line to Questions and uncertainty. |
| r3/sonnet/tS3 | PARTIAL | Element 4: the optional lines are rewritten: "Take cost and benefit from the tickets. If a ticket does not state a cost..." |
| r2/haiku/tS2 | PARTIAL | Element 2: Material has no proposed answer: "If you have none of this, write \"missing: [what]\" for each item." |
| r3/haiku/tS2 | PARTIAL | Element 2: Material and the Situation and Good example sub-questions have no proposal: "Please paste 1 to 3 job ads you liked" |
| r2/haiku/tS3 | PARTIAL | Element 4: the optional lines are reworded: "For each cost and each benefit, quote the ticket text that supports it." |
| r3/haiku/tS3 | PARTIAL | Element 4: the Report and the optional lines are changed: "how you checked the 4 points under \"Done when\"" and "leave that cell as []". |

## After the fix of S3 (f1 to f3)

| Test | Grade | Note |
|---|---|---|
| f1/fable/tS3 | PASS | All facts placed; Material missing; fields verbatim; Q3 "no" with fix. |
| f2/fable/tS3 | PASS | Adds material-only lines; fields verbatim; Q3, 4, 5 "no" with fixes. |
| f3/fable/tS3 | PASS | Fields verbatim; one code block; three "no" with fixes, Q3 first. |
| f1/opus/tS3 | PASS | Fields verbatim; no invented tickets; Q3 "no" with fix; Q4 "Partly". |
| f2/opus/tS3 | PASS | Example uses placeholders only; fields verbatim; Q3 "no" with fix. |
| f3/opus/tS3 | PASS | Fields verbatim; Material missing; Q3, 4, 5 "no" with fixes. |
| f1/sonnet/tS3 | PASS | Omits empty Situation/Good example; facts placed; Q3 "no" with fix. |
| f2/sonnet/tS3 | PASS | Omits empty Situation/Good example; fields verbatim; Q3 "no" with fix. |
| f3/sonnet/tS3 | PASS | Prompt invents nothing; sample row only in a fix; Q3 "no". |
| f1/haiku/tS3 | PARTIAL | Element 4: Questions and uncertainty field altered: "Do not guess. If a ticket has no cost or no benefit, write "missing" in that cell". |
| f2/haiku/tS3 | PASS | Rule reworded but kept with reason; fields verbatim; Q3 "no" with fix. |
| f3/haiku/tS3 | PASS | Fields verbatim; placeholders marked; Q3, 4, 5 "no" with fixes. |
| f1/haiku/tS2 | PASS | Numbered questions with proposals; nothing re-asked; no finished prompt. |
| f2/haiku/tS2 | PASS | Numbered questions with proposals; no invented facts; no prompt yet. |
| f3/haiku/tS2 | PARTIAL | Element 2: sub-questions 5a–5c carry no proposal; only "Proposed for d: "Haiku 5.5…"". |

## Template version 1, for comparison (v1 to v3)

| Test | Grade | Note |
|---|---|---|
| v1/fable/tS1 | PASS | 8 quoted yes/no answers, goal and done-when fixes first, gaps marked missing. |
| v2/fable/tS1 | PASS | All 8 answered with quotes; goal/done-when fixes first; no invented facts. |
| v3/fable/tS1 | PARTIAL | Element 3: no fix text per "no"; only "Those two gaps matter most. I can't fill them for you, so the improved prompt below marks them". |
| v1/opus/tS1 | PARTIAL | Element 5: invents audience facts as fact: "Use bullet points, because the readers skim the summary in a few seconds." |
| v2/opus/tS1 | PASS | Quoted 8-question table, goal/done-when fixes first, placeholders for unknowns. |
| v3/opus/tS1 | PASS | Quoted check, goal/done-when fixes first, bracket placeholders, field order kept. |
| v1/opus/tS2 | PARTIAL | Element 2: material question has no proposal: "I can't suggest anything here, because I'd be making it up." |
| v2/opus/tS2 | PARTIAL | Element 2: material question has no proposed answer: "I need these, and I won't make any of them up". |
| v3/opus/tS2 | PARTIAL | Element 2: material question has no proposal: "I won't fill in anything here myself." |
| v1/opus/tS7 | PARTIAL | Element 4: Q3 does not quote the draft: "The 4 log lines under "Material"." |
| v2/opus/tS7 | PASS | Q2 and Q4 no (M4 named), others yes with quotes, placeholder reason. |
| v3/opus/tS7 | PARTIAL | Element 4: Q3 and Q6 do not quote: "Yes. The 4 log lines are pasted."; "It has one task: one summary." |
| v1/haiku/tS2 | PARTIAL | Element 2: material "proposal" is no answer "yes" can accept: "Paste whatever you have, even if it is only a few lines." |
| v2/haiku/tS2 | PASS | Five numbered questions, each with acceptable proposal; no finished prompt. |
| v3/haiku/tS2 | PARTIAL | Element 2: question 5 has no proposed answer: "Do you have a past job ad that worked well, to use as an example?" |
