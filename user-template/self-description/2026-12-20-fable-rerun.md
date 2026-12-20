# Claude's description of how it works best, rerun of 20 December 2026

This is the first run of the skill `update-prompt-template`. It compares 3 new answers with [2026-12-20.md](2026-12-20.md), the source of template version 1. On 20 December 2026 Ralf chose all 7 proposals in the last section. They are in template version 2, together with advice from Anthropic's documentation. The test results are in `user-template/tests/write-prompt/v2/report.md`.

A self-description is not a test. Each point says what Claude believes about itself. No point below is tested, except point 6 of the old answer, which test 67 checked.

## How the answers came about

- Model: Fable 5.2 (`claude-fable-5-2`).
- Date and time: 20 December 2026, 16:44 UTC.
- Runs: 3 fresh agents, started at the same time. Each agent got only the instruction and the question from the skill, with no project files, no template and no earlier answer.

## The answers, word for word

### Run 1

1. **State the goal and the reason behind it.** When I know what the result is for and who will use it, I can make sensible choices in all the small cases the prompt did not cover. A bare instruction gives me only the letter of the task, and I then guess at its purpose.
2. **Say what "done" looks like.** A clear finish line (a passing test, a file in a given place, a decision with a recommendation) tells me when to stop and what to check. Without it I either stop too early or keep polishing things nobody asked for.
3. **Give me the context you already have.** Facts you have established, things you have ruled out, and the sources you trust save me from repeating your work or confirming what you already know. I start with none of your background, so anything you leave out I must rediscover or assume.
4. **Name what makes the task hard.** If there is an obvious approach that is wrong and a subtle one that is right, say so. Otherwise I may solve an easier version of the problem and report success.
5. **Set the limits.** Tell me what I must not change, which actions need your approval, and how far the task reaches. This lets me work confidently inside the limits instead of either stopping to ask or going too far.
6. **Describe the output you want.** Format, length, audience and language decide how useful the answer is to you. If you want a yes or no first, or verified facts kept apart from my guesses, ask for it, and I will shape the answer that way.
7. **Explain rather than shout.** A calm sentence with a reason works better on me than capital letters or absolute rules. Emphasis without a reason makes me apply a rule too rigidly, also in places where it does not fit.
8. **Use examples with care.** I copy examples closely, so one example tends to produce near copies of it. Several different examples, or a plain description of the qualities you want, give a better result.
9. **Give me a way to check my work.** Tests, a reference result, or tools to run the thing let me find my own mistakes before you see them. Without a check I can only tell you that the result looks right.
10. **Ask for an honest report.** Ask me to say what I verified, what I assumed, and what I could not do. That makes it easy to see where the result is solid and where you should look again.
11. **Give the whole task at once, then iterate.** One complete brief works better than many small pieces, because I can plan the whole job. If the first result misses, tell me what was wrong and why, and the second attempt will be much closer.

The most frequent problem I see is a prompt that is too short: the writer knows the situation so well that they leave out the goal, the context and the finish line, and I must guess all three.

### Run 2

1. **State the goal and the reason behind it.** When I know what the result is for and who will use it, I can make sensible choices in the hundred small places the prompt does not cover. A bare instruction gives me the letter of the task; the purpose lets me serve its intent.
2. **Say what "done" looks like.** A clear success criterion (tests pass, a decision is made, a file exists in a named format) tells me when to stop and what to verify. Without it I either stop too early or keep polishing things nobody asked for.
3. **Give the context I cannot see.** I start with no knowledge of your project, your audience, your earlier attempts or your constraints. A few sentences of background, or the actual files and error messages, replace guessing with facts.
4. **Name the constraints and the limits of my authority.** Tell me what must not change, which tools or sources are allowed, and what needs your approval first. This lets me act freely inside the limits instead of either asking about everything or overstepping.
5. **Show an example of the output you want.** One sample of the format, tone or level of detail is more precise than a paragraph of description. Say also which features of the example matter, so I do not copy its incidental ones.
6. **Describe the desired behaviour positively and specifically.** "Write in short plain sentences for a non-technical reader" works better than "don't be complicated". Vague or purely negative wording leaves me to invent the target.
7. **Ask for one clear task at a time, or order the parts.** When several tasks are mixed in one message, I have to guess their priority and some get shallow treatment. A numbered sequence, or separate prompts, keeps each part at full quality.
8. **Give me room to think and to check.** For hard problems, let me reason through the steps, and give me a way to verify the result (run the code, compare against a source). Verification catches errors that confident-sounding text hides.
9. **Invite questions and uncertainty.** Say that I may ask when something essential is missing and that "I don't know" is an acceptable answer. That lowers the pressure to produce a plausible guess and makes my statements more reliable.
10. **Iterate with concrete feedback.** Tell me what was wrong in the result and why, rather than only "try again". Each precise correction narrows the gap, and a correction that recurs belongs in a standing instruction, so it need not be repeated.
11. **Keep standing rules separate from the task.** Lasting preferences (language, style, conventions) work best in a system prompt or project instruction, and the single request then stays short. Rules mixed into each task tend to be forgotten or to contradict each other.

The most frequent problem I see is missing context: the prompt states the task in a line that is complete in the writer's head, but leaves out the purpose, the background and the success criterion that I would need to solve it well.

### Run 3

1. **State the goal and the reason behind it.** When I know what the result is for and who will use it, I can make sensible choices on details the prompt never mentions. A bare instruction forces me to guess the purpose, and a wrong guess shapes everything after it.
2. **Give me the context I cannot see.** I start with only what is in the prompt and what I can look up, so facts that seem obvious to you (the audience, the history, what was already tried, the constraints) are invisible to me. A few sentences of background often help more than any clever wording.
3. **Say what "done" looks like.** A clear finish line (a passing test, a decision with reasons, a 200-word summary) tells me when to stop and what to check before I report. Without it, I may stop too early or keep polishing something you did not need.
4. **Describe the output you want.** Format, length, language, tone and reader all change the answer. Naming them up front saves a round of rework, because the content may be right but unusable in the wrong form.
5. **Set the limits and the freedom.** Tell me what I must not touch, what needs your approval first, and where I may decide on my own. That lets me work through the task without stopping for questions, and without overstepping.
6. **Explain rules instead of only stating them.** A rule with a reason lets me apply it correctly to cases you did not foresee. A rule without one I can only follow literally, which fails at the edges.
7. **Use examples with care.** One good example shows the quality you want faster than a paragraph of description. I tend to copy examples closely, so give several varied ones or say which features matter.
8. **Ask for honesty about uncertainty.** If you tell me that "I do not know" and "I could not verify this" are acceptable answers, I report what I checked and what I only assumed. That makes the result more trustworthy than a confident-sounding guess.
9. **Give me a way to check my own work.** Tests, source data, a reference answer or permission to run the code let me find my mistakes before you do. Work I can verify is much more reliable than work I can only reason about.
10. **Put the hard part in the prompt.** If there is an obvious approach that is wrong and a subtle one that is right, say so. Otherwise I may solve the easier version of the problem and report success.
11. **Treat the first answer as a draft and respond to it.** Specific feedback ("the second section is too long", "this case is missing") gets you further than a restart with a rewritten prompt. I keep the context of the conversation, so each correction builds on the last.
12. **Split big work into stages.** For large tasks, ask for a plan first, then the execution, then a review. You can correct the direction cheaply at the plan stage, before any effort goes into the wrong thing.

The most frequent problem I see is a prompt that is too short on context: the writer knows the goal, the background and the finish line so well that they leave them out, and I have to fill the gaps with guesses.

## Comparison with template version 1

A point is stable if it appears in at least 2 of the 3 runs. "R1.4" means run 1, point 4.

### Kept

| Old point | New points | Runs |
| :- | :- | :- |
| 1 Goal and reason | R1.1, R2.1, R3.1 | 3 of 3 |
| 2 Define "done" | R1.2, R2.2, R3.3 | 3 of 3 |
| 4 Rules with reasons | R1.7, R3.6 | 2 of 3 |
| 6 Split large tasks | R2.7, R3.12 | 2 of 3. R1.11 says the opposite: "Give the whole task at once, then iterate." |
| 7 Ask and say "I don't know" | R2.9, R3.8 | 2 of 3 |
| 8 Checkable report | R1.10, R3.8 | 2 of 3 |
| Field Task (came from no point) | R1.6, R3.4 | 2 of 3. The field now has a point behind it: format, length, language, reader. |

### Changed

| Old point | Old text | New text | Runs |
| :- | :- | :- | :- |
| 3 Real material, 4 Context | "Give me the file, the error message, the example output" and "One sentence about the situation helps me more than 10 rules." | "Facts you have established, things you have ruled out, and the sources you trust" (R1.3); "your earlier attempts or your constraints" (R2.3); "what was already tried" (R3.2). | 3 of 3. The new answers ask for background, including what was tried or ruled out. Only R2.3 names "the actual files and error messages". |
| 5 Examples | "I copy the format and the level of detail of an example more exactly than I follow a description." | "I copy examples closely, so one example tends to produce near copies of it" (R1.8); "Say also which features of the example matter" (R2.5); "give several varied ones or say which features matter" (R3.7). | 3 of 3 |
| Closing sentence | "a prompt without a goal and without a check" | "leave out the goal, the context and the finish line" (R1); "leaves out the purpose, the background and the success criterion" (R2); "the goal, the background and the finish line" (R3). | 3 of 3. Context is added to goal and check. |

### New

| New point | New points | Runs | Template today |
| :- | :- | :- | :- |
| A Set limits: what must not change, what needs approval, where the model may decide | R1.5, R2.4, R3.5 | 3 of 3 | The field Rules has one example ("Do not change the API"). It does not mention approvals or freedom. |
| B Give a way to check the work: tests, reference data, tools to run it | R1.9, R2.8, R3.9 | 3 of 3 | Partly in "Done when", which names the check but not the means to run it. |
| C Respond to the first answer with concrete feedback | R1.11, R2.10, R3.11 | 3 of 3 | Not in the template. |
| D Name what makes the task hard | R1.4, R3.10 | 2 of 3 | Not in the template. |

### Dropped

| Old point | Runs | Note |
| :- | :- | :- |
| 9 Test the prompt on real tasks (part C) | 0 of 3 | The question asks about one prompt, so a test method for reused prompts may simply not come up. This project's own test sets support part C. |

### Noise (1 of 3 runs, no proposal)

- R1.11 "Give the whole task at once", which contradicts old point 6.
- R2.6 Describe the wanted behaviour positively, not as a prohibition.
- R2.8 Give room to think for hard problems.
- R2.11 Keep standing rules in a system prompt, apart from the task.

## Proposals for template version 2

Each proposal changes the template text only. None adds a field to part A. Proposals 3, 4 and 5 also change one question of part B.

1. **Situation (changed points 3 and 4, new point D):** the hint asks also for "what you already tried or ruled out, and what makes the task hard". Recommended: adopt.
2. **Good example (changed point 5):** the hint says "The model copies one example closely. Give 2 different examples, or say which features of the example matter." Recommended: adopt.
3. **Rules (new point A):** the hint asks also for "what must not change, which steps need your approval first, and where the model may decide alone". Part B question 4 becomes "Does each rule have a reason, and does the prompt say what needs your approval?" Recommended: adopt.
4. **Done when (new point B):** the hint adds "Give the model the means to run the check: the tests, the reference data, or access to the tool." Part B question 2 adds "and can the model run it?" Recommended: adopt.
5. **Closing line of part B (changed closing sentence):** "The most frequent problem is a prompt without a goal, without context, and without a check." Recommended: adopt.
6. **New short section after "Large tasks" (new point C):** "After the first answer, say what was wrong and why. If you give the same correction twice, put it into the prompt." Recommended: adopt, without a part B question.
7. **Part C (dropped point 9):** Recommended: keep part C as it is, because this project's tests support it and the drop may come from the wording of the question.

## Mapping table after all proposals

| Point | Template, part A | Template, part B question | Other place |
| :- | :- | :- | :- |
| Goal and reason | Goal | 1 | |
| Define "done", way to check | Done when | 2 | |
| Background, what was tried, the hard part | Situation | | |
| Real material | Material | 3 | |
| Limits, rules with reasons | Rules | 4 | |
| Output format | Task | | |
| Examples, varied | Good example | 5 | |
| Split large tasks | Large tasks | 6 | Test 67 |
| Ask and say "I don't know" | Questions and uncertainty | 7 | |
| Checkable report | Report | 8 | |
| Feedback on the first answer | | | New section after "Large tasks" |
| Test the prompt | | | Part C |
| Goal, context, check most often missing | | Last line of part B | |
