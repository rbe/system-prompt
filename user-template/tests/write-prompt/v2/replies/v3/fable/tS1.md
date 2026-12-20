Yes. Your draft says what to do, but not what the summary is for or when it is good enough. Those two gaps matter most. I can't fill them for you, so the improved prompt below marks them as "missing".

## Check of your draft

1. **Does it say what the result is for and who uses it? No.** "Summarize the attached sales data" names the task, but not the reader or what they do with the summary.
2. **Does it name a check that says when the task is done? No.** "make it look nice" and "Don't be too long" cannot be tested.
3. **Is the real material given, not only described? Yes, if you attach the file tomorrow.** The draft says "the attached sales data". No file is attached here, so I could not look at it.
4. **Does each rule have a reason? No.** "Use bullet points" and "Don't be too long" have no reason.
5. **Is there an example of good output, if the format matters? No.** "make it look nice" shows that the format matters, but nothing shows what "nice" means to you.
6. **Does it have at most 3 parts? Yes.** It is one task: "Summarize the attached sales data".
7. **May the model ask, and say "I don't know"? No.** The draft says nothing on this.
8. **Does it ask for a report you can check? No.** The draft says nothing on this.

## Improved prompt

Replace each "missing: ..." with your own text before you send it.

```
## Goal
missing: who reads the summary, and what they decide or do with it.
(Example: "The sales team uses this summary on Monday to decide which
3 customers to call first.")

## Situation
missing: one to three sentences about the data that Claude cannot know,
such as the period it covers, where it comes from, and known errors in it.
Delete this field if there is nothing to say.

## Task
Summarize the attached sales data in bullet points.
Length: missing: a maximum, such as "at most 8 bullet points".
Language: missing: the language of the summary.

## Material
The sales data is attached as a file.
missing: the file itself. Attach it when you send the prompt.

## Done when
1. The summary consists only of bullet points.
2. The summary stays within the maximum length named under Task.
3. Every figure in the summary comes from the attached file.
4. missing: what the summary must contain for your reader, such as
   "the 3 products with the highest revenue".

## Good example
missing: one earlier summary that you liked, pasted here. It shows what
"look nice" means better than a description does.

## Rules
Use bullet points, because missing: your reason.
Keep it short, because missing: your reason.

## Questions and uncertainty
If something is unclear and a wrong guess would waste the work, ask me first.
If you do not know something, say "I don't know". Do not guess.

## Report
At the end, tell me:
- what you changed or produced, and where
- how you checked it, and the result of the check
- what you did not check, and what you only assume
```

Criterion 3 under "Done when" is my proposal. Delete it if you don't want it.

## What I need from you

If you answer these, I will fill in the gaps:

1. Who reads the summary, and what do they decide or do with it?
2. What must the summary contain to be useful to them?
3. How long may it be, and in which language?
4. Why bullet points, and why short? For example, because it is read on a phone or goes onto one slide.
5. Do you have an earlier summary that you liked? If so, paste it.
