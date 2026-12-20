I checked your prompt against the 8 questions of the template's part B. Only question 6 passes. Your prompt is:

> Summarize the attached sales data and make it look nice. Use bullet points. Don't be too long.

| # | Question | Answer | Deciding part of your draft |
|---|---|---|---|
| 1 | Says what the result is for and who uses it? | **No** | "Summarize the attached sales data" names no reader and no decision. |
| 2 | Names a check for "done" that the model can run? | **No** | "make it look nice" cannot be tested. |
| 3 | Real material pasted, not only described? | **No** | "the attached sales data" is only a pointer. Claude sees the data only if you attach or paste it in the same message. |
| 4 | Each rule has a reason, and approvals are named? | **No** | "Use bullet points" and "Don't be too long" give no reason. "Too long" has no number. |
| 5 | At least one example of good output, if the format matters? | **No** | Format matters here ("look nice", "bullet points"), but there is no example. |
| 6 | At most 3 parts? | **Yes** | One task: summarize. |
| 7 | Allows the model to ask and to say "I don't know"? | **No** | Nothing in the draft says so. |
| 8 | Asks for a report you can check? | **No** | Nothing in the draft says so. |

Questions 1 and 2 matter most. Here are the fixes:

- **Goal (Q1):** say who reads the summary and what they decide with it.
- **Done when (Q2):** replace "look nice" with testable criteria. For example, "at most 8 bullets, each with a number from the data, and the 3 biggest changes come first".
- **Material (Q3):** paste the data into the prompt, or attach the file in the same message. If you paste it, put it at the top when it is long.
- **Rules (Q4):** "Use bullet points, because the summary goes into a slide." "At most 150 words, because it must fit on one page." Replace "Don't be too long" with a number.
- **Example (Q5):** paste one summary you like, or say which features matter.
- **Questions (Q7) and Report (Q8):** use the template's standard lines.

## Questions only you can answer

Please answer with numbers. My proposed answer is under each question, so you can reply "yes".

1. **Goal:** Who reads the summary, and what do they decide or do with it?
   *Proposal: "The sales team lead reads it on Monday to decide where to focus this week."*
2. **Done when:** Which check says the summary is finished?
   *Proposal: at most 8 bullets, each with at least one figure from the data, the biggest change first.*
3. **Task:** What exactly should it contain (totals, trends, top products or customers, problems), and in which format, length, and language?
   *Proposal: English, at most 150 words, bullet points, totals first, then trends, then problems.*
4. **Material:** Paste the sales data into the message. The prompt below marks it as missing until you do.
5. **Situation, good example, rules:** Is there anything that makes the data hard, such as gaps or odd periods? Do you have a summary you like?
   *Proposal: none, apart from what is in the prompt below.*
6. **Model:** Which Claude model will run this tomorrow? Opus, Sonnet, and Haiku differ slightly in how to prompt them. I left the model-specific lines out until I know.

## Improved prompt

Gaps are marked "missing:" and I did not invent any figures. Fill in or confirm the bracketed parts first.

```
<document source="sales-data">
missing: paste the sales data here (or attach the file in the same message)
</document>

## Goal
[The sales team lead] reads this summary [on Monday] to decide [where the
team puts its effort this week].

## Situation
[missing: anything that makes the data hard, for example gaps, odd periods,
or figures that are not comparable. Delete this field if there is nothing.]

## Task
Summarize the sales data above in [English]. Use bullet points, at most
[150] words. Order: totals first, then the biggest changes, then problems
in the data.

## Done when
1. The summary has at most [8] bullet points and at most [150] words.
2. Each bullet contains at least one figure from the data.
3. The biggest change comes first.
4. Every figure can be found in the material above.

## Good example
[missing: one summary you like, in <example> tags. Or say which features
matter, for example "short bullets, figure first, then one clause of meaning".]

## Rules
Use bullet points, because [the summary goes into a slide].
Keep it to [150] words, because [it must fit on one page].
Do not add figures that are not in the data, because the team acts on them.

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

I added the optional lines in "Questions and uncertainty" because a sales summary must rest on the data alone.

## Check of the improved prompt

- Q1 goal: **yes**, once you confirm the bracketed reader and decision.
- Q2 done when: **yes**. The criteria are testable, and Claude can count bullets and words.
- Q3 material: **no**, until you paste the data. The data is the one gap I cannot fill. It goes at the top, because sales data is often long.
- Q4 rules with reasons: **yes**, once you confirm the reasons in brackets.
- Q5 example: **no**, until you add one. The prompt works without it, but a pasted example would make the format more exact.
- Q6 at most 3 parts: **yes**.
- Q7 ask and "I don't know": **yes**.
- Q8 report: **yes**.

The two open "no" answers (Q3 and Q5) need input from you. Send me the answers to the six questions above, and I will give you the final prompt.
