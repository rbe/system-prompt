Yes. I checked your draft against the 8 questions in the template's check list. It fails 7 of them. The biggest gaps are that it doesn't say what the summary is for, and it gives no way to tell when the summary is done. Only you can fill those in, so the improved prompt below has marked gaps where your facts go.

## Check of your draft

| # | Question | Answer | Deciding part of the draft |
|---|---|---|---|
| 1 | Does it say what the result is for and who uses it? | **No** | Only "Summarize the attached sales data". It names no reader and no decision. |
| 2 | Does it name a check for "done" that the model can run? | **No** | "make it look nice" and "Don't be too long" can't be tested. |
| 3 | Is the real material pasted, and at the top if it's long? | **No** | "the attached sales data": the data isn't in the prompt. |
| 4 | Does each rule have a reason, and does it say what needs your approval? | **No** | "Use bullet points." and "Don't be too long." have no reasons. |
| 5 | Is there an example of good output, if the format matters? | **No** | The format matters to you ("make it look nice", "bullet points"), but there's no example. |
| 6 | Does it have at most 3 parts? | **Yes** | It's one task: "Summarize". |
| 7 | Can the model ask questions and say "I don't know"? | **No** | The draft doesn't mention it. |
| 8 | Does it ask for a report you can check? | **No** | The draft doesn't mention it. |

## Fixes, most important first

1. **Goal (question 1).** Add who reads the summary and what they decide with it. My suggestion, which you can confirm or change: *"[Who, e.g. the sales team / my manager] reads this summary on [when] to decide [what, e.g. which products or regions need attention]."* The goal tells Claude which numbers matter. Without it, Claude has to guess.
2. **Done when (question 2).** Replace "make it look nice" and "don't be too long" with checks you can test, such as a maximum word count, the metrics that must appear, and that every figure matches the data. My suggestions are in the prompt below.
3. **Material (question 3).** Paste the data itself into the prompt, inside `<document>` tags, or attach the file in the same message. If the data is long, it goes at the top of the prompt, as it does below.
4. **Rules (question 4).** Give each rule a reason, and turn "Don't be too long" into a number. For example: *"Use bullet points, because the summary is read on a phone between meetings."* Only you know the real reason.
5. **Example (question 5).** If you have an earlier summary that you liked, paste it in. If not, the improved prompt tells Claude which features matter.
6. **Questions and report (questions 7 and 8).** Add the template's standard text. It lets Claude ask instead of guessing, and it asks Claude to report which figures it computed and what it assumed. For sales data, that lowers the risk of invented numbers.

## Improved prompt

Replace everything marked `missing:` or in square brackets before you send it.

```
## Material
<document source="[file name of the sales data]">
missing: the sales data itself. Paste it here, or attach the file in this message.
</document>

## Goal
missing: who reads the summary and what they decide or do with it.
Suggestion: "[My manager / the sales team] reads this summary on [day] to
decide [which products or regions need attention next month]."

## Situation
missing: anything the data doesn't show. For example: which period the data
covers, what was unusual in this period, and what you're comparing against
(last month, last year, a target).

## Task
Summarize the sales data above in English, in at most [missing: number, e.g. 200]
words. Use a short heading, then bullet points. Start with the 3 most important
findings for the goal above.

## Done when
1. The summary has at most [missing: number] words.
2. It contains [missing: the figures you need, e.g. total revenue, change
   compared with the previous period, top 3 products, weakest region].
3. Each figure in the summary can be found in or computed from the data above.
4. The 3 most important findings come first.

## Good example
<example>
missing: an earlier summary you liked, if you have one.
</example>
If you have none: what matters is a short heading, one bullet per finding,
each bullet beginning with the figure, and at most one line per bullet.

## Rules
Use bullet points, because [missing: reason, e.g. the readers skim the
summary on their phones].
Use only the figures in the data, and don't estimate missing values,
because [missing: reason, e.g. decisions are based on these numbers].
If you compute a figure (a total, a percentage), say that you computed it.

## Questions and uncertainty
If something is unclear and a wrong guess would waste the work, ask me first.
If you do not know something, say "I don't know". Do not guess.
Use only the material above, not your general knowledge. If the data does
not support a claim, leave the claim out and mark the place with [].

## Report
At the end, tell me:
- what you produced
- how you checked it, and the result of the check (word count, figures checked)
- what you did not check, and what you only assume
```

I added the optional line "Use only the material above" because a sales summary should rest only on your data.

## Check of the improved prompt

Once you fill in the gaps, all 8 questions are answered "yes". Until then, these are still open:

- **Question 1 (goal):** fill in the reader and the decision.
- **Question 2 (done when):** fill in the word count and the figures you need.
- **Question 3 (material):** paste or attach the data.
- **Question 4 (rules):** fill in the reasons. Also add anything Claude must not decide alone, if there is something.
- **Question 5 (example):** optional, but an earlier summary helps more than a description.

One question: which Claude model will you use tomorrow (Opus, Sonnet, Haiku or Fable)? The template has a few small adjustments for each model. Naming the length, as the prompt now does, matters most for Opus.
