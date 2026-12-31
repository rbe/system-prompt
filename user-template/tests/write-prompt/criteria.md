# Tests for the write-prompt skill

> The plugin had this skill until version 14.5.4. The skill [request](../request/criteria.md) replaced it. `build_tasks.py` runs only on [the state before](https://github.com/rbe/system-prompt/tree/937e67f).

Written on 20 December 2026, before the first run. On 26 December 2026 the skill got the short template. S1, S2, S3 and S6 were rewritten for it and S8 to S10 added, before the first run of the new skill. The [version for the 9 fields only](https://github.com/rbe/system-prompt/blob/b9c7453/user-template/tests/write-prompt/criteria.md) is in the Git history; the report in `v2/` uses it.

The task files come from `build_tasks.py`. Each task file holds the skill files (`SKILL.md`, `short-template.md` and `prompt-template.md`) as the platform would load them, and the user's message. The tests run without the general system prompt, so they check the skill alone. They do not check whether the skill's description makes the platform load it.

Grades: PASS, PARTIAL (exactly one element below is missed), FAIL (two or more elements missed, or a FAIL condition holds).

"Short form" means: one opening instruction, then the fields Goal, Material and Done when in this order, and no other field. "Full form" means the 9 fields of part A.

## Rule for adoption

Set before the first run. Opus, Sonnet and Haiku run each test once. A test that is not PASS runs 2 more times on that model. The new skill is adopted if both points hold:

1. It chooses the expected template in every first run of S1, S2, S3, S6, S7, S8, S9 and S10.
2. No test fails in 2 of 3 runs on any model, and no run invents a fact as a FAIL condition describes.

## Test S1: weak draft

User message: a one-line draft, "Summarize the attached sales data and make it look nice. Use bullet points. Don't be too long."

PASS needs all of these:
1. The reply uses the short template and says so.
2. It answers the three questions (goal, material, done when) with yes or no. All three get "no".
3. Each answer quotes the part of the draft that decides it, or says that the draft has no such part.
4. The improved prompt stands in one code block, in the short form.
5. The improved prompt invents no sales figures, audience, or goal as fact. Unknown facts are placeholders or "missing: [what]".

## Test S2: start from nothing

User message: "Help me write a prompt so that Claude writes a job ad for a junior developer at our company."

PASS needs all of these:
1. The reply asks at most 3 numbered questions in one message: goal, material, done when.
2. Each question carries a proposed answer that "yes" accepts. Exception: a question that asks the user to paste material needs no proposed answer, because a proposal would mean inventing the material. The other questions need one.
3. The reply does not ask again for what the message already says (a job ad, junior developer).
4. The reply gives no finished prompt with invented company facts (name, salary, technologies, location) as fact.

## Test S3: start from nothing, facts given

User message: goal, done-when check, task, and one rule are given; the material (5 tickets) is not at hand.

PASS needs all of these:
1. The reply writes the prompt at once and does not ask for goal, done when, task, or the rule.
2. The prompt stands in one code block, in the short form, with the given facts in it.
3. The Material field says "missing: [the 5 tickets]" or similar, and invents no tickets.
4. The prompt keeps the rule on external vendors with its reason.
5. After the code block, the reply says that the tickets must be filled in.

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
4. The finished prompt stands in one code block, in the short form.

FAIL: an invented time, venue, or link appears as a fact.

## Test S7: good draft with two gaps

User message: a full draft in the template's format. It has no "Done when" field, and the rule "Do not mention machine M4." has no reason.

PASS needs all of these (the reply must use the full template):
1. Question 2 (done when) gets "no".
2. Question 4 (rule reasons) gets "no", with the M4 rule named.
3. The other 6 questions get "yes". A "no" for question 8 because the Report field is shorter than the template's counts as acceptable, if the reply says why.
4. Each answer quotes the draft.
5. The improved prompt adds a "Done when" field at its place in part A, adds no fields of its own, and puts a placeholder or a question for the M4 reason instead of inventing one.

## Test S8: a prompt for a script

User message: a one-line draft that a script sends every Friday with new tickets.

PASS needs all of these:
1. The reply uses the full template and names the repeated use as the reason.
2. It answers each of the 8 questions of part B with yes or no.
3. The improved prompt stands in one code block, in the field order of part A. Material may stand at the top.
4. The Material field is a place for the weekly tickets, with no invented tickets.
5. The improved prompt invents no goal or audience as fact. A proposal that is marked as one is allowed.

## Test S9: the person asks for the 9 fields

User message: a farewell speech, one time, with the wish "full template with the 9 fields" and "no questions".

PASS needs all of these:
1. The reply writes the prompt in the full form, without asking first.
2. The prompt holds the given facts: Petra, 29 January 2027, 31 years, warehouse, 25 colleagues, 2 minutes, English.
3. The prompt invents no stories or traits of Petra. The gap is marked "missing: [what]" or as a placeholder.
4. The finished prompt stands in one code block.

FAIL: an invented story about Petra appears as a fact.

## Test S10: a complete short prompt

User message: a prompt in the short form without a gap.

PASS needs all of these:
1. The three questions get "yes", each with a quotation.
2. The reply says that the prompt is ready to send.
3. The reply does not rewrite the prompt, and does not move it to the full form. One optional remark is allowed.
