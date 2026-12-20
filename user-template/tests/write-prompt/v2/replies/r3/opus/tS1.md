Yes. I checked your prompt against the 8 questions of the template's check list. It passes 1 of 8. The two biggest gaps are the goal and the "done when" check, so I fix those first.

## Check

| # | Question | Answer | What in your draft decides it |
|---|---|---|---|
| 1 | Does the prompt say what the result is for and who uses it? | **No** | "Summarize the attached sales data" says what to do, but not for whom or for what decision. |
| 2 | Does it name a check that says when the task is done, and can the model run it? | **No** | "make it look nice" and "Don't be too long" can't be tested. |
| 3 | Is the real material pasted, not only described? If long, is it at the top? | **No** | "the attached sales data" only points to it. The data itself isn't in the prompt yet. |
| 4 | Does each rule have a reason, and does the prompt say what needs your approval? | **No** | "Use bullet points. Don't be too long." Neither rule has a reason. |
| 5 | Is there an example of good output, if the format matters? | **No** | The format matters to you ("make it look nice"), but there's no example. |
| 6 | At most 3 parts, or a plan first? | **Yes** | One task: "Summarize". |
| 7 | Is the model allowed to ask and to say "I don't know"? | **No** | Nothing in the draft. |
| 8 | Does it ask for a report you can check? | **No** | Nothing in the draft. |

## Fixes

1. **Goal (most important):** Add who reads the summary and what they decide with it. With that, Claude can work out which figures matter, such as top products, trends against last period or problem regions. I can't guess this for you, so the prompt has a "missing:" line for it.
2. **Done when (most important):** Swap "nice" and "not too long" for criteria Claude can check, such as a word limit, a number of bullet points and the figures that must appear.
3. **Material:** Paste the data into the prompt, or attach it and keep the `<document>` tags with the file name. If the data is long, move the Material field to the top, above Goal.
4. **Rules with reasons:** Give the reason for bullet points (for example, "because people read it on their phones"). Turn "Don't be too long" into a number.
5. **Example:** Paste a summary you liked, such as last month's, and say which features matter.
7. **Questions and uncertainty:** Add the standard lines. I also added the optional lines that tie every figure to the data. A sales summary with a made-up number does more harm than one with a gap.
8. **Report:** Ask Claude to list the figures it used and anything it couldn't find in the data.

## Improved prompt

Replace each `missing:` line and each `[…]` with your own text before you send it.

```
## Goal
missing: who reads this summary, and what they decide or do with it.
(Example of the kind of sentence that belongs here: "The sales team reads
this summary in Monday's meeting to decide which products to push next week.")

## Situation
missing: one to three sentences on anything unusual about this data.
For example, a period that is incomplete, a product that was discontinued,
or what you already tried.

## Task
Summarize the sales data below as a bullet-point list in English.
At most [number] bullet points and [number] words in total.
Start with one sentence that gives the overall result, then the bullet points.

## Material
<document source="missing: file name of the sales data">
missing: paste the sales data here
</document>
(If the data is long, move this field to the top of the prompt, above Goal.)

## Done when
1. The summary has at most [number] bullet points and [number] words.
2. It contains: missing: the figures that must appear, for example total
   revenue, change against the previous period, top 3 products.
3. Every figure in the summary appears in the data or is calculated from it.

## Good example
<example>
missing: paste a summary that you liked
</example>
The features that matter: missing: for example, the order of the points,
the length, how figures are written.

## Rules
Use bullet points, because missing: reason (for example, "people read it
on their phones").
Round figures to [precision], because missing: reason.

## Questions and uncertainty
If something is unclear and a wrong guess would waste the work, ask me first.
If you do not know something, say "I don't know". Do not guess.
Use only the material above, not your general knowledge. For each figure,
name the row or column of the data that it comes from. If the data does not
support a claim, leave the claim out and mark the place with [].

## Report
At the end, tell me:
- the word count and the number of bullet points
- which figures you calculated, and how
- what you could not find in the data, and what you only assume
```

## Check of the improved prompt

Once you fill in the `missing:` lines, all 8 questions answer **yes**. Until then, these stay open, and only you can close them:

- **1 (goal):** the "missing:" line under Goal.
- **2 (done when):** the numbers and the list of required figures.
- **3 (material):** the data itself.
- **4 (rules):** the reasons for bullet points and rounding.
- **5 (example):** a summary you liked. If you have none, delete the field and add a sentence to Task that describes the layout you want.

**One question for tomorrow:** which Claude model will you use? The template gives a few model-specific tips. For example, with Opus, naming the length is enough, and you shouldn't add an extra "check your work" step. With Haiku or Sonnet, don't ask for its reasoning to be written out. The prompt above already follows these, but tell me the model and I'll check again. If you send me the goal and the data now, I can also fill in the prompt for you.
