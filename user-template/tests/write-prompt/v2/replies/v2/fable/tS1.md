Yes. Your draft passes 1 of the 8 template checks, so I rewrote it below. The rewrite still has 6 gaps marked "missing:", which only you can fill before you send it tomorrow.

## Check of your draft

| # | Question | Answer | What decides it |
|---|---|---|---|
| 1 | Does it say what the result is for and who uses it? | No | "Summarize the attached sales data" names the task, but no reader and no purpose. |
| 2 | Does it name a check that says when the task is done? | No | "make it look nice" and "Don't be too long" cannot be tested. |
| 3 | Is the real material pasted, not only described? | No | "the attached sales data" only names it. Nothing is attached in this conversation, so I could not see the data. |
| 4 | Does each rule have a reason? | No | "Use bullet points." and "Don't be too long." give no reason. |
| 5 | Is there an example of good output, if the format matters? | No | The format matters ("make it look nice"), but there is no example. |
| 6 | At most 3 parts? | Yes | The draft has one task: "Summarize the attached sales data". |
| 7 | May the model ask and say "I don't know"? | No | The draft says nothing about it. |
| 8 | Does it ask for a report that you can check? | No | The draft says nothing about it. |

## Fixes

Questions 1 and 2 matter most, because a prompt without a goal and without a check is the most frequent problem.

1. **Goal:** Say who reads the summary and what they decide with it. Claude then knows which figures to put first.
2. **Done when:** Replace "nice" and "not too long" with criteria that you can count, such as a maximum number of bullet points.
3. **Material:** Attach the file when you send the prompt, or paste the data into it.
4. **Rules:** Give each rule its reason, or drop it. I moved bullet points and length into "Task", where they are format details.
5. **Good example:** Paste an earlier summary that you liked, if you have one. Claude copies the format of an example more exactly than a description such as "nice".
6. **Questions and uncertainty:** Added as the template writes it.
7. **Report:** Added as the template writes it.

## Improved prompt

Replace each "missing:" line with your own facts. I did not invent any.

```
## Goal
missing: who reads the summary, and what they decide or do with it.
(Example of the form: "The sales team uses this summary on Monday to decide
which 3 customers to call first.")

## Situation
missing: one to three sentences about the data, such as its source, the
period it covers, and known problems. Delete this field if there is nothing to say.

## Task
Summarize the sales data below as bullet points.
Length: missing: maximum number of bullet points or words.
Language: missing: language of the summary.

## Material
missing: the sales data. Attach the file or paste the data here.

## Done when
1. The summary has at most [your maximum] bullet points.
2. Each bullet point contains at least one figure from the data.
3. Each figure in the summary appears in the data, or the summary shows how
   it was calculated from the data.
4. missing: the points the reader needs, such as total sales, the change
   from the previous period, or the best and worst products.

## Good example
missing: one earlier summary that you liked. Delete this field if you have none.

## Rules
missing: rules with their reasons, if any. Delete this field if there are none.

## Questions and uncertainty
If something is unclear and a wrong guess would waste the work, ask me first.
If you do not know something, say "I don't know". Do not guess.

## Report
At the end, tell me:
- what you changed or produced, and where
- how you checked it, and the result of the check
- what you did not check, and what you only assume
```

Criteria 2 and 3 under "Done when" are my proposals. Change or delete them if they do not fit your reader.

If you send me the goal, the maximum length, and the language, I will fill them in and run the check again.
