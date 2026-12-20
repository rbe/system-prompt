Yes. Your draft passes 1 of the 8 checks in the prompt template, and the two biggest gaps are that it names no goal and no check for "finished". I cannot fill those gaps for you, so the improved prompt below marks them as "missing".

## Check of your draft

| # | Question | Answer | Deciding part of the draft |
|---|---|---|---|
| 1 | Does it say what the result is for and who uses it? | No | "Summarize the attached sales data" names no reader and no purpose. |
| 2 | Does it name a check that says when the task is done? | No | "make it look nice" and "Don't be too long" cannot be tested. |
| 3 | Is the real material pasted, not only described? | No, not yet | "the attached sales data": no file reached me, so the draft only points to it. If you attach the file tomorrow, this becomes a yes. |
| 4 | Does each rule have a reason? | No | "Use bullet points. Don't be too long." gives no reason for either rule. |
| 5 | Is there an example of good output, if the format matters? | No | "make it look nice" shows that the format matters, but there is no example. |
| 6 | At most 3 parts? | Yes | "Summarize … and make it look nice" is one task with a format wish. |
| 7 | May the model ask and say "I don't know"? | No | The draft says nothing on this. |
| 8 | Does it ask for a report you can check? | No | The draft says nothing on this. |

## Fixes

1. **Goal (most important):** say who reads the summary and what they decide with it. The goal tells Claude which figures matter.
2. **Done when (most important):** replace "nice" and "not too long" with things you can count, such as a word limit and the figures that must appear.
3. **Material:** attach the file or paste the data into the prompt, and say which period it covers.
4. **Rules:** give each rule its reason, for example why you want bullet points.
5. **Good example:** paste an earlier summary that you liked, if you have one.
6. **Questions and uncertainty:** add the two standard sentences from the template.
7. **Report:** add the standard report request from the template.

## Improved prompt

Replace each "missing:" entry before you send it. I did not invent any of these facts.

```
## Goal
missing: who reads the summary, and what they decide or do with it

## Situation
missing: one to three sentences on the data, for example its source,
the period it covers, and any known problems with it

## Task
Summarize the sales data below as bullet points.
Length: missing: maximum number of bullet points or words.
Language: missing: language of the summary.

## Material
missing: the sales data (attach the file or paste it here)

## Done when
1. The summary consists of bullet points.
2. The summary has at most missing: limit bullet points or words.
3. missing: the figures or findings that the summary must contain
4. Each figure in the summary appears in the sales data.

## Good example
missing: an earlier summary that you liked (delete this field if you have none)

## Rules
Use bullet points, because missing: reason, for example "the reader scans it on a phone".
Keep it short, because missing: reason.

## Questions and uncertainty
If something is unclear and a wrong guess would waste the work, ask me first.
If you do not know something, say "I don't know". Do not guess.

## Report
At the end, tell me:
- what you changed or produced, and where
- how you checked it, and the result of the check
- what you did not check, and what you only assume
```

Criterion 4 under "Done when" is my addition; delete it if you do not want it.

## What I need from you

If you answer these, I will fill in the gaps and give you the finished prompt:

1. Who reads the summary, and what do they decide with it?
2. Which period and which products or regions does the data cover?
3. How long may the summary be, and in which language?
4. Which figures must it contain, for example total revenue or top customers?
5. Do you have an earlier summary that you liked?
