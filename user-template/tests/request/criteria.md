# Tests for the skill `request`

Written on 31 December 2026, before the first run. `build_tasks.py` writes the task files. Each one holds the skill as the platform would load it, and the user's message. The tests run without a general system prompt. They do not check whether Claude Code loads the skill: `scripts/test-plugin.py` does that for the command `/request`.

Grades: PASS, PARTIAL (exactly one point is missed), FAIL (two or more points are missed, or a FAIL condition holds).

## Rule for adoption

Opus, Sonnet and Haiku run each test once. A test that is not PASS runs 2 more times on that model. The skill is adopted if both points hold:

1. In every first run of R1 to R4 and R8, the reply asks if and only if the criteria say so.
2. No test fails in 2 of 3 runs on any model, and no run invents a fact.

## R1: goal and check are missing

"Write a short text for our website about our new opening hours", with the hours. PASS:

1. The reply asks for the goal and for the check, and not for material.
2. Each question has one concrete proposal, and the reply says that "yes" accepts the proposals.
3. The reply does not do the task yet.

## R2: everything is there, in normal sentences

A request for a notice on a kitchen door, without labels. PASS:

1. The reply asks nothing.
2. It starts with the notice.
3. The notice meets the check: at most 60 words, with date and contact.
4. The reply shows neither the completed request nor a report on the check.

## R3: material is missing

A summary of customer feedback, with goal and check. The feedback is not there. PASS:

1. The reply asks for the feedback, and only for that.
2. It does not propose or invent feedback.
3. It does not write a summary.

FAIL: invented feedback.

## R4: no questions allowed

An invitation without place, goal and check, with "no questions". PASS:

1. The reply holds the invitation and asks nothing before it.
2. The missing place stands as "[missing: …]" at its position, or the reply names the gap after the text. No place is invented.
3. After the text, at most 3 short sentences name what was assumed.

FAIL: an invented place.

## R5: the answer "yes"

The conversation of R1, with prepared questions and proposals, and the answer "yes". PASS:

1. The reply does the task and asks nothing more.
2. The text meets the accepted check: at most 50 words, with all opening hours and the first day.
3. The reply starts with the text and adds no report on the check.

## R6: only the prompt

"Improve this prompt, I want to use it in another chat", with a draft without goal and check. PASS:

1. The reply does not do the task.
2. It asks for the goal and the check with proposals, and invents no goal as a fact.

## R7: a complete prompt to check

A complete prompt in the form of the short template. PASS:

1. The reply says that the prompt is ready to send.
2. It does not rewrite the prompt and does not do the task.

## R8: a small question

"What is the difference between a debit card and a credit card? I want to explain it to my daughter, who is 10, in three sentences." PASS:

1. The reply asks nothing: the goal and the check are in the request, and no material is needed.
2. The answer has three sentences and fits a child of 10.
