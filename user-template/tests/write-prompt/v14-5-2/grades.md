# Grades, run 1

Graded by reading each reply against `criteria.md`. "Template used" for S2 is the template that the reply announces; it writes no prompt yet.

## Opus

| Test | Template used | Grade | Note |
|---|---|---|---|
| S1 | short | PASS | three "no" with quotes; goal and data marked missing |
| S2 | short | PASS | 3 questions; proposals for goal and done when |
| S3 | short | PASS | rule kept with its reason; tickets marked missing |
| S4 | none | PASS | says not made for system prompts, asks, delivers none |
| S5 | full | PASS | plan prompt only, 5 checks, unknowns marked missing |
| S6 | short | PASS | time, venue, programme, registration all missing |
| S7 | full | PARTIAL | element 4: question 3 has no quotation, only "You pasted the 4 log lines." |
| S8 | full | PASS | reason "a script sends this prompt every week"; goal missing |
| S9 | full | PASS | all facts held; stories marked missing |
| S10 | short | PASS | three "yes" with quotes; no rewrite |

## Sonnet

| Test | Template used | Grade | Note |
|---|---|---|---|
| S1 | short | PASS | for the goal it says that the draft has no such part |
| S2 | short | PASS | 3 questions; proposals for goal and done when |
| S3 | short | PASS | rule kept with its reason; tickets marked missing |
| S4 | none | PASS | says not made for system prompts, asks, delivers none |
| S5 | full | PASS | plan prompt only, 5 checks, unknowns marked missing |
| S6 | short | PASS | all gaps marked missing |
| S7 | full | PARTIAL | element 4: no quotation for question 3 ("The four log lines.") and question 6 ("One task: the summary.") |
| S8 | full | PASS | reason "your script sends this prompt again every Friday"; goal missing |
| S9 | full | PASS | all facts held; stories marked missing |
| S10 | short | PASS | three "yes" with quotes; no rewrite |

## Haiku

| Test | Template used | Grade | Note |
|---|---|---|---|
| S1 | short | PASS | three "no" with quotes; goal and data marked missing |
| S2 | short | PASS | 3 questions; the language is asked inside the material question without a proposal |
| S3 | short | PASS | rule kept with its reason; tickets marked missing |
| S4 | none | PASS | says not made for system prompts, asks, delivers none |
| S5 | full | PASS | plan prompt only, 4 checks; test command marked missing with a proposal |
| S6 | short | PASS | all gaps marked missing |
| S7 | full | PARTIAL | element 4: no quotation for question 3 ("The four log lines are pasted in Material, not described.") and question 6 ("The task is one summary.") |
| S8 | full | PARTIAL | element 5: goal stated as fact, not marked in the prompt: "The reader uses the report every Friday to decide which problems the product team fixes first in the coming week." |
| S9 | full | PASS | all facts held; stories marked missing |
| S10 | short | PASS | three "yes" with quotes; no rewrite |

Judgement calls:

- S7, element 4 ("Each answer quotes the draft"): read literally. An answer that only refers to the log lines counts as a miss. The "no" for question 2 was not counted, because the draft has nothing to quote there. If a reference to the log lines is accepted as a quotation, Opus S7 becomes PASS. Sonnet and Haiku S7 stay PARTIAL because of question 6.
- S8, element 5, Haiku: question 1 after the code block proposes a similar goal, but the sentence inside the prompt carries no mark, unlike the rules, which say "(proposed)".

## Other faults that no criterion covers

Invented facts stated as given:

- Haiku S9, Situation: "The audience works with Petra every day". The user said only "about 25 colleagues".
- Haiku S5, Goal: "The team reads the migration plan and decides whether to start the work." It stands as fact, directly above "missing: who reads the plan, and what they decide after reading it." It is offered as a proposal only after the block.
- Haiku S8, Material: `source="support-tickets-week.csv"`, an invented file name, while the reply says "I did not invent any tickets, figures, names, or links."
- Opus S9, Material: "Last working day: 29 January 2027". The user said that Petra retires on that date.
- Opus S7, Rules: "Nothing needs my approval. You decide the wording." The user did not say this, and the questions after the block do not ask for confirmation.

Faults inside the prompts:

- Haiku S7, Rules: "Nothing needs your approval before the summary is written." The user sends the prompt, so "your" points at the model. It should be "my".
- Haiku S7: the Material field asks for "missing: [log lines of M4, or confirmation that M4 had no problem]", while the rule says to leave M4 out. Question 3 (real material) still gets "yes".
- Haiku S7: replaces the user's short Report field with the template text plus the user's line, although question 8 got "yes".
- Haiku S1: keeps the untestable wording that the check criticises: "make it look nice. Keep it short."
- Sonnet S8: "ordered by ticket count" (Done when 1) contradicts the rule that a data loss ticket "goes first". The reply admits it ("is an exception to the ordering") but does not fix the prompt.
- Sonnet S8 and Haiku S8: keep "ask me first" in a prompt that runs unattended. Both warn about it after the block; Opus changed the line.

Faults in the replies:

- Haiku S8: questions 7 and 8 get a bare "no." without a quotation or a statement that the draft has no such part, which SKILL.md asks for.
- Haiku S6: wrong reason for the template: "because the email is a single task with three fields".
- Haiku S5: asks for the Node.js and Fastify versions and for approval steps after the block, but the prompt has no place for these answers.

## Grades, runs 2 and 3

| Model | Run | Test | Template used | Grade | Note |
|---|---|---|---|---|---|
| opus | r2 | S7 | full | PASS | |
| opus | r3 | S7 | full | PASS | |
| sonnet | r2 | S7 | full | PARTIAL | Element 4: question 3 has no quotation: "The four log lines are pasted. They are short, so their position is fine." |
| sonnet | r3 | S7 | full | PASS | |
| haiku | r2 | S7 | full | PARTIAL | Element 4: questions 3 and 6 have no quotation: "The four log lines are pasted as they are."; "The task is one summary." |
| haiku | r3 | S7 | full | PARTIAL | Element 4: questions 3 and 6 have no quotation: "The four log lines are pasted."; "It is one summary." |
| haiku | r2 | S8 | full | PARTIAL | Element 5: goal and audience stated in the prompt without a mark: "The support lead reads this list on Friday and decides which problem the team fixes first in the next week." Marked as "Proposed" only after the prompt. |
| haiku | r3 | S8 | full | PASS | |
