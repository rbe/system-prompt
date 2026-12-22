# Template for a good prompt

Version 2, 20 December 2026, 17:00 UTC.

This template helps a person write a prompt for a task. It is for task prompts, not for a system prompt such as `system-prompt/general-system-prompt.md` in the repository rbe/system-prompt. Copy part A, fill in each field, and delete the hints in brackets. Then check the prompt with part B.

The points behind this template come from Claude's own description of how it works best. Version 1 used one answer from 20 December 2026. Version 2 adds the points that at least 2 of 3 fresh Fable 5.2 answers gave on the same day. The answers and a table that maps each point to the template are in `user-template/self-description/2026-12-20-fable-rerun.md` in the repository rbe/system-prompt. Version 2 also takes advice from two Anthropic pages, read on 20 December 2026: "Prompting best practices" (https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) and "Reduce hallucinations" (https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations). A self-description is not a test. Only point 6, "split large tasks", was tested (test 67). Part C says how to test a prompt.

---

## Part A: the template

```
## Goal
[What is the result for? Who uses it, and what do they decide or do with it?
One or two sentences. Example: "The sales team uses this summary on Monday
to decide which 3 customers to call first."]

## Situation
[One to three sentences about the situation that the rules below cannot cover.
Add what you already tried or ruled out, and what makes the task hard.
Example: "The customer list comes from an old CRM. Some phone numbers are outdated.
Sorting by last order date does not work, because many dates are missing."]

## Task
[What exactly should be produced? Name the format, the length, and the language.
Use the verb for the result you want: "Change the function", not "Can you
suggest changes". If you want only a plan or ideas first, say so.
If the task has more than one part, number the parts.]

## Material
[Paste the real input here: the file, the error message, the data, the current text.
If something is missing, write "missing: [what]". Do not describe the material
instead of giving it.
If the material is long, move this field to the top of the prompt, above Goal.
Put each document in its own tags with its source, for example
<document source="report-2026.pdf"> ... </document>.]

## Done when
[The check that says the task is finished. Make it something one can test:
- a test or command that passes: "npm test passes"
- a file that exists: "report.md exists in /reports"
- a list of criteria: "each of the 5 criteria below is met"
Give the model the means to run the check: the tests, the reference data,
or access to the tool.
1. [criterion]
2. [criterion]]

## Good example
[Examples of good output. The model copies the format and the level of detail
of an example more exactly than it follows a description. It copies one example
closely. So give 3 to 5 examples that are close to your real case and different
from each other, or say which features of the example matter.
Put each example in <example> tags, so that it stays apart from the material.
Optional: one counter-example, marked "Not like this:".]

## Rules
[Only the rules that the goal and the situation do not already imply.
Give each rule its reason: "Do not change the API, because 3 other teams call it."
Say what must not change, which steps need your approval first,
and where the model may decide alone.
Say what to do, not only what to avoid: "Write in plain paragraphs"
works better than "Do not use bullet points".]

## Questions and uncertainty
If something is unclear and a wrong guess would waste the work, ask me first.
If you do not know something, say "I don't know". Do not guess.

## Report
At the end, tell me:
- what you changed or produced, and where
- how you checked it, and the result of the check
- what you did not check, and what you only assume
```

### Answers only from the material

If the answer must rest only on the material, add these lines at the end of the field Material. Keep the fields "Questions and uncertainty" and "Report" as they are.

```
Use only the material above, not your general knowledge. For each claim,
quote the passage that supports it. If no passage supports a claim, leave
the claim out and mark the place with [].
For a long document, first quote word for word the passages that matter,
then answer only from these quotes.
```

### Large tasks

If the task has more than about 3 parts, do not send all parts in one prompt. Use this order instead.

1. First prompt: "Make a plan for this task. Do not start the work yet." Add the goal, the situation, and the material.
2. Read the plan. Correct it.
3. One prompt per step of the plan. Each prompt names its own "Done when" check.
4. After each step, run the check before you send the next prompt.

Reason: each step gets its own check, and you can correct the plan before work starts. Test 67 (20 December 2026) gave Fable 5.2 with v14 a request with 8 small writing tasks. All 3 runs did the later tasks with the same care as the earlier ones. So splitting matters most for long tasks, such as code changes, where each step depends on the one before. This last point is an assumption; no test checked it.

### After the first answer

If the first answer misses, say what was wrong and why. "The second section is too long" helps more than "try again". If you give the same correction twice, put it into the prompt.

### Differences between models

The template works the same way for Fable, Opus, Sonnet and Haiku. Anthropic's model pages name a few differences that matter for a task prompt:

- **Opus 5 and later:** Name the length you want. The Opus 5 page says to ask for length explicitly. Do not add an extra "verify your work" step: the page for Opus 5 says that Opus verifies its own work and that such steps cause over-verification. The field "Done when" is enough. That this still holds for Opus 5.5 is an assumption: the Opus 5.5 page does not repeat it.
- **Sonnet 5.5 and Haiku 5.5:** Do not ask the model to write out its reasoning in the reply. Their pages say such prompts may be declined. The field "Report" asks only how the result was checked, which is not the same.
- **Haiku 5.5 in long agent tasks:** Add "Keep working until everything I asked for is done, and stop to ask only when you cannot go on without me or before a risky step." The page says that Haiku 5.5 can stop early in long agent prompts.

---

## Part B: check before you send

Answer each question with yes or no. Each "no" names a gap to fix.

1. Does the prompt say what the result is for and who uses it?
2. Does the prompt name a check that says when the task is done, and can the model run it?
3. Did you paste the real material, and not only describe it? If it is long, does it stand at the top?
4. Does each rule have a reason, and does the prompt say what needs your approval?
5. Does the prompt contain at least one example of good output, if the format matters?
6. Does the prompt contain at most 3 parts? If not, did you ask for a plan first?
7. Does the prompt allow the model to ask and to say "I don't know"?
8. Does the prompt ask for a report that you can check?

The most frequent problem is a prompt without a goal, without context, and without a check. Questions 1 and 2 matter most, and the field Situation gives the context.

---

## Part C: test a prompt that you use often

This applies to a prompt that you reuse, such as a system prompt or a prompt in a script.

1. Collect 10 to 20 typical requests. Include 2 or 3 hard cases.
2. Write for each request what a good answer must contain. This is the grading list.
3. Run the prompt on each request in a fresh conversation.
4. Grade each answer against its grading list: PASS, PARTIAL, or FAIL.
5. Change the prompt only for a FAIL or PARTIAL that you can name. Then run all requests again.
6. Keep a change only if no request gets worse.
7. Run each request 2 or 3 times. If the answers disagree on a fact, the fact may be invented. Anthropic calls this "best-of-N verification".

This project already works this way. In the repository rbe/system-prompt, see `system-prompt/tests/general-system-prompt-test-set.md` and the grades in `system-prompt/reports/`.

---

## Part D: a filled example

```
## Goal
I send this email to our 40 newsletter subscribers. They decide whether
they come to the workshop on 15 January 2027.

## Situation
Last year only 6 people came, because the email went out 4 days before.
This year it goes out 4 weeks before. The hard part: the topic sounds
technical, but the workshop is for office staff without IT background.

## Task
Write the invitation email in German. Maximum 150 words. One subject line.

## Material
Date: 15 January 2027, 14:00 to 17:00 CET.
Place: Room 2, Hauptstraße 12, Bielefeld.
Topic: writing prompts for everyday office tasks.
Cost: free. Registration: missing: link to the form.

## Done when
1. The email contains date, time, place, topic, and cost.
2. The registration link is a visible placeholder.
3. The email has at most 150 words.

## Good example
[the invitation from 2025, pasted here]
The features that matter: the order (date first, then topic) and the length.

## Rules
Use "Sie", because most subscribers are customers.
Do not promise anything about lunch or parking, because neither is arranged.

## Questions and uncertainty
If something is unclear and a wrong guess would waste the work, ask me first.
If you do not know something, say "I don't know". Do not guess.

## Report
Tell me the word count, and list each placeholder.
```
