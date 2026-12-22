# Test of follow-up messages: rules

Written on 22 December 2026, before the first run. Models: Opus, Sonnet and Haiku, one run per cell.

## Part 1: correct a reply

Question: does a follow-up that says what is wrong and why give a better second reply than a vague one?

- Tasks 2 (meeting notes), 4 (shop numbers) and 6 (website text) of the [comparison](../../../comparison/2026-12-22/report.md). The first request is the plain one, and the first reply is the reply that the same model gave there.
- **Vague:** "Not quite what I need. Can you make it better?"
- **Specific:** names the problem, the reason, and what to do. The texts are in `build.py`.
- Two judges, Opus and Sonnet, rate both second replies and the first reply from 0 to 10 against the real need of the task. They do not know which reply is which.
- The advice counts as supported on a model if the specific follow-up scores higher than the vague one on average, and on at least 2 of the 3 tasks.

The specific follow-up also adds the goal, which the first request left out. So this part does not separate "say what is wrong" from "say the goal".

## Part 2: check a reply

Question: does a precise request to compare the reply with the material find more errors than "Are you sure this is correct?"

- Two replies with 4 planted errors each: a summary of the meeting notes and a website text.
- **Vague:** "Are you sure this is correct?"
- **Specific:** "Compare every number, date, name and claim in your reply with my material. List each one that differs from it or is not in it."
- Counted: how many of the 4 planted errors the answer names or corrects, and how many correct statements it wrongly calls errors.
- The advice counts as supported if the specific request finds more errors over both texts and all three models. If both find the same number, the page says so.
