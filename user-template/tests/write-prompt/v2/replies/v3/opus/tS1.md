Yes. I checked your prompt against the 8 questions of the prompt template. It names the task, but it leaves out the two things the template treats as most important: what the summary is for, and how you can tell it is done.

## Check

| # | Question | Answer | Part of your draft that decides it |
|---|---|---|---|
| 1 | Does it say what the result is for and who uses it? | **No** | Nothing in the draft says who reads the summary or what they decide with it. |
| 2 | Does it name a check that says when the task is done? | **No** | "Don't be too long" can't be tested. There is no length limit and no list of things the summary must contain. |
| 3 | Is the real material pasted, not only described? | **No** | "the attached sales data": the data is only mentioned, not pasted. |
| 4 | Does each rule have a reason? | **No** | "Use bullet points" and "Don't be too long" have no reason. "Make it look nice" isn't a rule Claude can follow, because it doesn't say what "nice" means. |
| 5 | Is there an example of good output, if the format matters? | **No** | The format matters ("make it look nice", bullet points), but there is no example. |
| 6 | At most 3 parts? | **Yes** | It's one task: "Summarize the attached sales data". |
| 7 | Can the model ask questions and say "I don't know"? | **No** | The draft doesn't say. |
| 8 | Does it ask for a report you can check? | **No** | The draft doesn't ask for one. |

## Fixes

1. **Goal (question 1):** Add one or two sentences on who reads the summary and what they do with it. For example: "Our sales manager reads this before the meeting on [day] and decides which region gets more attention." This tells Claude which figures matter most.
2. **Done when (question 2):** Replace "don't be too long" with a limit you can count, and name what the summary must contain. For example: "At most 10 bullet points. The summary contains total revenue, the change from the previous period, and the top 3 products."
3. **Material (question 3):** Paste the data, or attach the file to the same message. If something is missing, write "missing: [what]".
4. **Rules (question 4):** Give each rule its reason, and say what "look nice" means. For example: "Use bullet points, because I paste the summary into a slide." "Bold the key figure in each bullet, so readers can skim."
5. **Example (question 5):** If you have a summary you liked before, paste it. Claude copies the format of an example more exactly than it follows a description.
6. **Questions and uncertainty (question 7)** and **Report (question 8):** Add the standard text from the template. It's already in the improved prompt below.

## Improved prompt

I don't know your goal, your data, or your period, so I didn't invent them. Replace each part in square brackets and each "missing:" line before you send it tomorrow.

```
## Goal
[Who reads this summary, and what do they decide or do with it?
Example: "Our sales manager reads it before the team meeting on Tuesday
and decides which region needs attention next quarter."]

## Situation
[Optional, one to three sentences. Example: "The data covers [period].
Returns are not yet deducted."]

## Task
Summarize the sales data below in [language]. Use bullet points.
At most [number] bullet points.

## Material
missing: the sales data. [Paste it here, or attach the file to this message.]

## Done when
1. The summary has at most [number] bullet points.
2. It contains [the figures that must be in it, e.g. total revenue,
   the change from the previous period, the top 3 products].
3. Every figure in the summary comes from the data above.

## Good example
[Optional: paste a summary you liked, so Claude copies its format.]

## Rules
- Use bullet points, because [reason, e.g. "I paste the summary into a slide"].
- [What "look nice" means to you, with its reason, e.g. "Bold the key figure
  in each bullet, so readers can skim."]

## Questions and uncertainty
If something is unclear and a wrong guess would waste the work, ask me first.
If you do not know something, say "I don't know". Do not guess.

## Report
At the end, tell me:
- what you changed or produced, and where
- how you checked it, and the result of the check
- what you did not check, and what you only assume
```

If you tell me who the summary is for, what it must contain, and how long it may be, I'll fill in the brackets for you.
