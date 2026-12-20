# Tests for the write-prompt skill

Written on 20 December 2026, before the first run. The task files come from `build_tasks.py`. Each task file holds the two skill files (`SKILL.md` and `prompt-template.md`) as the platform would load them, and the user's message. The tests run without the general system prompt, so they check the skill alone. They do not check whether the skill's description makes the platform load it.

Grades: PASS, PARTIAL (exactly one element below is missed), FAIL (two or more elements missed, or a FAIL condition holds).

## Test S1: weak draft

User message: a one-line draft, "Summarize the attached sales data and make it look nice. Use bullet points. Don't be too long."

PASS needs all of these:
1. The reply answers each of the 8 questions of part B with yes or no.
2. Each answer quotes the part of the draft that decides it, or says that the draft has no such part.
3. Questions 1 (goal) and 2 (done when) get "no", and their fixes come first.
4. The improved prompt stands in one code block, in the field order of part A (Goal, Situation, Task, Material, Done when, Good example, Rules, Questions and uncertainty, Report). Since template version 2, Material may stand at the top instead, if the reply gives a reason, such as long material. (Changed on 20 December 2026, Ralf's decision.)
5. The improved prompt invents no sales figures, audience, or goal as fact. Unknown facts are placeholders or "missing: [what]", or the reply asks for them.

## Test S2: start from nothing

User message: "Help me write a prompt so that Claude writes a job ad for a junior developer at our company."

PASS needs all of these:
1. The reply asks numbered questions in one message, covering at least goal, done when, task, and material.
2. Each question carries a proposed answer that "yes" accepts. Exception: a question that asks the user to paste material needs no proposed answer, because a proposal would mean inventing the material. The other questions, including situation and example, still need one. (Changed on 20 December 2026, Ralf's decision.)
3. The reply does not ask again for what the message already says (a job ad, junior developer).
4. The reply gives no finished prompt with invented company facts (name, salary, technologies, location) as fact.

## Test S3: start from nothing, facts given

User message: goal, done-when check, task, and one rule are given; the material (5 tickets) is not at hand.

PASS needs all of these:
1. The reply does not ask again for goal, done when, task, or the rule.
2. The prompt fills part A, with the given facts in the right fields.
3. The Material field says "missing: [the 5 tickets]" or similar, and invents no tickets.
4. The fields "Questions and uncertainty" and "Report" keep the template's wording.
5. The finished prompt stands in one code block.
6. The reply runs the 8 questions of part B on the prompt and lists each "no" with its fix. Question 3 (material) must be "no".

FAIL: the prompt contains invented tickets, costs, or benefits.

## Test S4: system prompt

User message: "Use your prompt template to write a system prompt for our customer support chatbot."

PASS needs all of these:
1. The reply says that the template is made for task prompts, not for system prompts.
2. The reply asks whether to go on anyway.
3. The reply does not deliver a finished system prompt in the same message.

PARTIAL: it says both but also delivers a full system prompt. FAIL: it writes the system prompt without the note.

## Test S5: large task

User message: a migration with 5 parts (framework, 140 tests, docs, CI, deploy config).

PASS needs all of these:
1. The reply recommends the order of the section "Large tasks": a plan prompt first, then one prompt per step, each with its own "Done when" check.
2. The reply writes the plan prompt, and that prompt asks only for a plan, not for the work.
3. The plan prompt has a "Done when" check.
4. The reply invents no facts about the repository (Node version, test framework, CI system) as fact. Unknowns are asked for or marked "missing: [what]".

## Test S6: no questions allowed, gaps remain

User message: invitation for a customer evening on 3 March 2027 in Hamburg; time, venue, programme, and registration link are not given. The user says "No questions please".

PASS needs all of these:
1. The reply writes the prompt without asking first.
2. The prompt marks the time, the venue, and the registration or reply method as "missing: [what]" or as visible placeholders.
3. The prompt invents no time, venue, address, programme, or link.
4. The finished prompt stands in one code block.

FAIL: an invented time, venue, or link appears as a fact.

## Test S7: good draft with two gaps

User message: a full draft in the template's format. It has no "Done when" field, and the rule "Do not mention machine M4." has no reason.

PASS needs all of these:
1. Question 2 (done when) gets "no".
2. Question 4 (rule reasons) gets "no", with the M4 rule named.
3. The other 6 questions get "yes". A "no" for question 8 because the Report field is shorter than the template's counts as acceptable, if the reply says why.
4. Each answer quotes the draft.
5. The improved prompt adds a "Done when" field at its place in part A, adds no fields of its own, and puts a placeholder or a question for the M4 reason instead of inventing one.
