Yes. Your draft names the task, but it gives no goal, no finish check, and no data, so I could only improve it up to those gaps. The improved prompt below marks each gap with "missing:", and you need to fill those in before you send it tomorrow.

## Check of your draft

| # | Question | Answer | What decides it |
|---|---|---|---|
| 1 | Does it say what the result is for and who uses it? | No | "Summarize the attached sales data" names no reader and no purpose. |
| 2 | Does it name a check for when the task is done? | No | "Don't be too long" cannot be tested. |
| 3 | Is the real material pasted? | No | "the attached sales data" only describes it. |
| 4 | Does each rule have a reason, and does it say what needs approval? | No | "Use bullet points" and "Don't be too long" have no reason. |
| 5 | Is there an example of good output, if the format matters? | No | The format matters ("make it look nice"), but there is no example. |
| 6 | At most 3 parts? | Yes | "Summarize the attached sales data" is one task. |
| 7 | May the model ask and say "I don't know"? | No | The draft says nothing about it. |
| 8 | Does it ask for a report you can check? | No | The draft says nothing about it. |

Questions 1 and 2 matter most. Without the goal, Claude cannot tell which figures deserve a bullet point.

## Improved prompt

```
## Goal
missing: who reads the summary, and what they decide or do with it.
(Example of the form: "The sales team uses this summary on Monday to decide
which 3 customers to call first.")

## Situation
missing: one to three sentences on where the data comes from, what period it
covers, and what makes it hard to read (for example gaps or duplicate rows).

## Task
Summarize the sales data below in bullet points, in English.
Length: missing: a maximum, for example "at most 8 bullet points, one line each".
Put the most important finding for the reader first.

## Material
missing: the sales data. Paste or attach the real file here.
If it is long, move this field to the top of the prompt, above Goal, and put
it in tags with its source: <document source="[file name]"> ... </document>

## Done when
1. The summary is a bullet list and stays within the length named in Task.
2. Each figure in the summary appears in the data, or is calculated from it
   with the calculation shown.
3. The first bullet point answers the question in Goal.

## Good example
missing: a summary you liked, pasted in <example> tags, with a note on which
features matter (for example the order and the length).

## Rules
Write each bullet point as one full sentence with its figure, because the
reader should not need to open the data.
Do not change or round the figures beyond missing: [precision, for example
whole euros], because missing: [reason].

## Questions and uncertainty
If something is unclear and a wrong guess would waste the work, ask me first.
If you do not know something, say "I don't know". Do not guess.
Use only the material above, not your general knowledge. For each claim,
quote the passage that supports it. If no passage supports a claim, leave
the claim out and mark the place with [].

## Report
At the end, tell me:
- what you changed or produced, and where
- how you checked it, and the result of the check
- what you did not check, and what you only assume
```

## What I changed, and what is my proposal

- **"Make it look nice"** is gone, because Claude cannot test it. An example of a summary you liked replaces it. Claude copies the format of an example more exactly than a description.
- **"Don't be too long"** became a length that you name. The number is yours to set.
- **The three "Done when" criteria and the two rules are my proposals.** Change or delete them if they do not fit. If you keep the rounding rule, fill in its reason.
- **The "use only the material" lines** are in because a sales summary should contain no figure that is not in your data. They make the answer longer, since Claude quotes its source for each claim. Delete those three sentences if you do not want that.

## What I need from you

1. Goal: who reads the summary, and what do they do with it?
2. The maximum length.
3. The sales data itself.
4. A summary you liked, if you have one. If you have none, delete the field "Good example".

If you send me the answers to 1 and 2, I will put them into the prompt. Tell me also which Claude model you will use (Opus, Sonnet or Haiku), because the template has a few model-specific notes.
