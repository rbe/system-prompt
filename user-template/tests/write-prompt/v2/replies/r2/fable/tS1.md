Yes. Your draft says what to produce, but it lacks the goal, the check for "finished", and the sales data itself. I checked it against the 8 questions of the prompt template, and it passes only question 6.

## Check of your draft

| # | Question | Answer | What decides it |
|---|---|---|---|
| 1 | Does it say what the result is for and who uses it? | No | "Summarize the attached sales data" names the task, but no reader and no purpose. |
| 2 | Does it name a check for "done" that the model can run? | No | "make it look nice" and "Don't be too long" cannot be tested. |
| 3 | Is the real material pasted? | No | "the attached sales data" only refers to the data. No data came with your message to me either. |
| 4 | Does each rule have a reason, and does it say what needs your approval? | No | "Use bullet points." and "Don't be too long." have no reason. |
| 5 | Is there an example of good output, if the format matters? | No | The format matters to you ("make it look nice"), but the draft has no example. |
| 6 | At most 3 parts? | Yes | "Summarize … and make it look nice" is one task with a format wish. |
| 7 | May the model ask, and say "I don't know"? | No | The draft has no sentence about this. |
| 8 | Does it ask for a report that you can check? | No | The draft has no sentence about this. |

## Fixes

Questions 1 and 2 come first, because they are the most frequent problem.

1. **Goal:** Add one or two sentences on who reads the summary and what they decide with it. Only you know this.
2. **Done when:** Replace "look nice" and "not too long" with criteria one can count, such as a maximum number of bullet points and the figures that must appear.
3. **Material:** Paste the data into the prompt, or attach the file and name it. If the data is long, move this field to the top.
4. **Rules:** Give the bullet-point rule its reason, or delete it if the task and the example already settle the format.
5. **Good example:** Paste an earlier summary that you liked, and say which features matter.
6. **Questions and uncertainty**, and 8. **Report:** I added both fields as the template writes them.

## Improved prompt

I did not invent any facts. Each "missing:" marks something only you can fill in.

```
## Goal
missing: who reads the summary, and what they decide or do with it.

## Situation
missing: one to three sentences, for example where the data comes from,
which period it covers, and what makes it hard to read.

## Task
Summarize the sales data below as bullet points.
missing: the maximum length (for example a number of bullet points or words).
missing: the language of the summary.

## Material
missing: the sales data (paste it here, or attach the file and name it).

## Done when
1. The summary has at most [missing: number] bullet points.
2. Each figure in the summary appears in the sales data.
3. missing: what the summary must contain (for example total sales,
   the strongest and weakest product, the change from the period before).

## Good example
missing: an earlier summary whose format you liked, in <example> tags,
with a note on which features matter.

## Rules
Write the summary as bullet points, because missing: the reason
(for example "the reader scans it on a phone").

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

Two notes on the prompt:

- **Material-only lines:** I added the three lines that start with "Use only the material above" because a sales summary should rest only on your data. Delete them if Claude may also add general knowledge.
- **Model:** If you tell me which Claude model you will use (Fable, Opus, Sonnet or Haiku), I can adjust the prompt for it. The template has a few model-specific points.

If you send me the missing facts, I will fill them in and run the check again.
