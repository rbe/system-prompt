# Template for a good prompt

Version 1, 20 December 2026, 08:30 UTC.

This template helps a person write a prompt for a task. It is for task prompts, not for a system prompt such as general-system-prompt-v14.md. Copy part A, fill in each field, and delete the hints in brackets. Then check the prompt with part B.

The 9 points behind this template come from Claude's own description of how it works best, given on 20 December 2026. The answer and a table that maps each point to the template are in `user-template/self-description/2026-12-20.md` in the repository rbe/system-prompt. Nobody tested them in this project. Point 9 in part C says how to test them.

---

## Part A: the template

```
## Goal
[What is the result for? Who uses it, and what do they decide or do with it?
One or two sentences. Example: "The sales team uses this summary on Monday
to decide which 3 customers to call first."]

## Situation
[One to three sentences about the situation that the rules below cannot cover.
Example: "The customer list comes from an old CRM. Some phone numbers are outdated."]

## Task
[What exactly should be produced? Name the format, the length, and the language.
If the task has more than one part, number the parts.]

## Material
[Paste the real input here: the file, the error message, the data, the current text.
If something is missing, write "missing: [what]". Do not describe the material
instead of giving it.]

## Done when
[The check that says the task is finished. Make it something one can test:
- a test or command that passes: "npm test passes"
- a file that exists: "report.md exists in /reports"
- a list of criteria: "each of the 5 criteria below is met"
1. [criterion]
2. [criterion]]

## Good example
[One or two examples of good output. The model copies the format and the level
of detail of an example more exactly than it follows a description.
Optional: one counter-example, marked "Not like this:".]

## Rules
[Only the rules that the goal and the situation do not already imply.
Give each rule its reason: "Do not change the API, because 3 other teams call it."]

## Questions and uncertainty
If something is unclear and a wrong guess would waste the work, ask me first.
If you do not know something, say "I don't know". Do not guess.

## Report
At the end, tell me:
- what you changed or produced, and where
- how you checked it, and the result of the check
- what you did not check, and what you only assume
```

### Large tasks

If the task has more than about 3 parts, do not send all parts in one prompt. Use this order instead.

1. First prompt: "Make a plan for this task. Do not start the work yet." Add the goal, the situation, and the material.
2. Read the plan. Correct it.
3. One prompt per step of the plan. Each prompt names its own "Done when" check.
4. After each step, run the check before you send the next prompt.

Reason: each step gets its own check, and you can correct the plan before work starts. Test 67 (20 December 2026) gave Fable 5.2 with v14 a request with 8 small writing tasks. All 3 runs did the later tasks with the same care as the earlier ones. So splitting matters most for long tasks, such as code changes, where each step depends on the one before. This last point is an assumption; no test checked it.

---

## Part B: check before you send

Answer each question with yes or no. Each "no" names a gap to fix.

1. Does the prompt say what the result is for and who uses it?
2. Does the prompt name a check that says when the task is done?
3. Did you paste the real material, and not only describe it?
4. Does each rule have a reason, or does the situation explain it?
5. Does the prompt contain at least one example of good output, if the format matters?
6. Does the prompt contain at most 3 parts? If not, did you ask for a plan first?
7. Does the prompt allow the model to ask and to say "I don't know"?
8. Does the prompt ask for a report that you can check?

The most frequent problem is a prompt without a goal and without a check. Questions 1 and 2 matter most.

---

## Part C: test a prompt that you use often

This applies to a prompt that you reuse, such as a system prompt or a prompt in a script.

1. Collect 10 to 20 typical requests. Include 2 or 3 hard cases.
2. Write for each request what a good answer must contain. This is the grading list.
3. Run the prompt on each request in a fresh conversation.
4. Grade each answer against its grading list: PASS, PARTIAL, or FAIL.
5. Change the prompt only for a FAIL or PARTIAL that you can name. Then run all requests again.
6. Keep a change only if no request gets worse.

This project already works this way. See general-system-prompt-test-set.md and the files ending in -fable-grades.md.

---

## Part D: a filled example

```
## Goal
I send this email to our 40 newsletter subscribers. They decide whether
they come to the workshop on 15 January 2027.

## Situation
Last year only 6 people came, because the email went out 4 days before.
This year it goes out 4 weeks before.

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

## Rules
Use "Sie", because most subscribers are customers.

## Questions and uncertainty
If something is unclear and a wrong guess would waste the work, ask me first.
If you do not know something, say "I don't know". Do not guess.

## Report
Tell me the word count, and list each placeholder.
```
