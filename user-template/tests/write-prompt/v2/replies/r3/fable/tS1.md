Yes. Your draft names the task, but it lacks the goal and a check for "finished", which are the two gaps that matter most. I can't fill them for you, so the improved prompt below marks each gap with "missing:".

## Check of your draft

1. **Does it say what the result is for and who uses it? No.** The draft says only "Summarize the attached sales data".
2. **Does it name a check for "done" that the model can run? No.** "Don't be too long" and "make it look nice" cannot be tested.
3. **Is the real material pasted, not only described? No, not yet.** The draft says "the attached sales data", and no file is attached here. If you attach the file tomorrow, this becomes a yes.
4. **Does each rule have a reason, and does it say what needs your approval? No.** "Use bullet points" and "Don't be too long" give no reason.
5. **Is there an example of good output, if the format matters? No.** The format matters to you ("make it look nice"), but the draft shows no example.
6. **Does it have at most 3 parts? Yes.** "Summarize … and make it look nice" is one task.
7. **Does it allow the model to ask and to say "I don't know"? No.** The draft says nothing about this.
8. **Does it ask for a report that you can check? No.** The draft says nothing about this.

## Improved prompt

Replace each "missing:" with your own facts before you send it.

```
## Goal
missing: what the summary is for, who reads it, and what they decide or do with it

## Situation
missing: where the data comes from, which period it covers, and what makes it
hard to summarize (for example gaps or duplicate rows)

## Task
Summarize the sales data below as a list of bullet points.
Length: missing: maximum number of bullet points or words
Language: missing: language of the summary
Layout: missing: what "look nice" means to you, for example "one heading,
then one bullet point per finding, each with its figure"

## Material
missing: the sales data (attach the file or paste it here)

## Done when
1. The summary has at most missing: number bullet points.
2. Each figure in the summary appears in the sales data.
3. missing: what the summary must contain, for example the total, the
   strongest and the weakest product, and the change from the period before

## Good example
missing: one earlier summary that you liked, in <example> tags, with a line
that says which of its features matter

## Rules
Use bullet points, because missing: reason (for example "the readers scan it
on a phone").
missing: anything that must stay out, with its reason (for example customer
names)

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

- **Material:** if the sales data is long, move the field Material to the top, above Goal.
- **Last three lines of "Questions and uncertainty":** I added them because a sales summary should rest only on your data. Delete them if Claude may also use general knowledge.

## What I need from you

If you answer these, I will fill in the gaps and give you the finished prompt:

1. Who reads the summary, and what do they decide or do with it?
2. How long may it be, and in which language?
3. What must it contain, and what does "look nice" mean to you?
4. Do you have an earlier summary that you liked?
5. Which Claude model will you use (Fable, Opus, Sonnet or Haiku)? The template has a few extra points for some models.
