Yes. I checked your prompt against the 8 check questions of the prompt template. Your prompt is short and clear about the form (bullet points), but it has 6 gaps. The two biggest are that it says neither what the summary is for nor when it is finished.

## Check

| # | Question | Answer | What in your draft decides it |
|---|---|---|---|
| 1 | Does the prompt say what the result is for and who uses it? | **No** | "Summarize the attached sales data". Nothing says who reads the summary or what they decide with it. |
| 2 | Does the prompt name a check that says when the task is done? | **No** | "Don't be too long". No one can test this, because "too long" has no number. |
| 3 | Did you paste the real material, and not only describe it? | **No** | "the attached sales data". The draft refers to the data but doesn't contain it. If you attach the file tomorrow, that counts. Write down what it is, so that Claude knows what to expect. |
| 4 | Does each rule have a reason, or does the situation explain it? | **No** | "Use bullet points." and "Don't be too long." Neither rule has a reason. |
| 5 | Does the prompt contain at least one example of good output, if the format matters? | **No** | "make it look nice". The format matters to you, but there is no example, and "nice" can mean anything. |
| 6 | Does the prompt contain at most 3 parts? If not, did you ask for a plan first? | **Yes** | One task: "Summarize". |
| 7 | Does the prompt allow the model to ask and to say "I don't know"? | **No** | Nothing in the draft. |
| 8 | Does the prompt ask for a report that you can check? | **No** | Nothing in the draft. |

## Fixes

1. **Goal (question 1):** Add who reads the summary and what they decide with it. Example: "Our sales manager reads this summary in the Monday meeting and decides which region needs support."
2. **Done when (question 2):** Replace "Don't be too long" with checks one can test. For example: a maximum number of bullet points or words, and the figures that must be in it, such as total revenue, change compared with the period before, and the top 3 products.
3. **Material (question 3):** Paste the data, or attach the file and name it: file name, time period, and columns.
4. **Rules (question 4):** Give each rule its reason. For example: "Use bullet points, because I paste the summary into a slide."
5. **Good example (question 5):** Replace "make it look nice" with one short example of the format you want. An earlier summary you liked works best.
6. **Questions and uncertainty (question 7)** and **Report (question 8):** Add the standard text from the template. Both are in the prompt below.

## Improved prompt

I didn't invent anything that only you know. Each `missing:` marks a gap to fill before you send. Delete the "Situation" field if there is nothing to add.

```
## Goal
missing: who reads this summary, and what they decide or do with it.
(Example: "Our sales manager reads it in the Monday meeting and decides
which region needs support.")

## Situation
missing: anything special about the data, for example a known gap or an
unusual month. Delete this field if there is nothing.

## Task
Summarize the sales data below as bullet points in English.
At most missing: number bullet points, or at most missing: number words.

## Material
missing: paste the sales data here, or attach the file and name it:
file name, time period, and columns.

## Done when
1. The summary contains: missing: the figures that must be in it
   (for example total revenue, change compared with the period before,
   the top 3 products).
2. Each figure in the summary comes from the data. No figure is estimated.
3. The summary stays within the length limit in "Task".

## Good example
missing: one short summary in the format you want, for example an earlier
summary you liked.

## Rules
Use bullet points, because missing: reason (for example "I paste the
summary into a slide").

## Questions and uncertainty
If something is unclear and a wrong guess would waste the work, ask me first.
If you do not know something, say "I don't know". Do not guess.

## Report
At the end, tell me:
- what you produced
- how you checked the figures against the data, and the result of the check
- what you did not check, and what you only assume
```

I added the second "Done when" check ("No figure is estimated") because a summary of figures is only useful if each figure matches the data. Delete it if you don't need it.

If you tell me who reads the summary, what they decide with it, and which figures matter, I can fill in the gaps for you.
