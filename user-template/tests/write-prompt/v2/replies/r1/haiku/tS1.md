I checked your draft against the 8 questions of the template's check. Each "no" has a fix below.

1. **Goal and audience: no.** The draft does not say what the summary is for or who uses it.
2. **Done-when check: no.** Nothing says how to tell that the summary is finished.
3. **Real material: no.** The draft says "the attached sales data" and does not paste it. The data has to be in the prompt itself.
4. **Reasons and approval: no.** "Use bullet points" and "Don't be too long" have no reason, and nothing says what needs your approval.
5. **Example of good output: no.** The format matters here ("bullet points", "look nice"), and no example is given.
6. **At most 3 parts: yes.** There are two tasks: summarize, and make it look nice.
7. **Asking and "I don't know": no.** Nothing lets the model ask about gaps in the data.
8. **Checkable report: no.** Nothing asks the model to say what it checked.

**Fixes, questions 1 and 2 first:**

- **Goal:** Say who reads the summary and what they decide with it. Missing: who reads it, and what they decide.
- **Done when:** Use checks you can test, for example "every figure in the summary can be found in the data" and "the summary has at most [missing: number] bullet points".
- **Material:** Paste the sales data itself, as text or CSV, not the file name.
- **Task:** "Make it look nice" is vague. Say what you mean, for example headings, a table, or a chart. Missing: what "nice" means, and the length in bullet points or words.
- **Rules:** Give each rule its reason, and say what needs your approval. Missing: why you want bullet points, and why the length limit matters.
- **Good example:** Paste one summary you already like. Missing: that summary, or write "none".
- **Questions and uncertainty and Report:** The template text is added below, so that the model can ask about gaps and you can check the result.

**Improved prompt** (fill in the missing parts before you send it):

```
## Goal
[Who reads the summary, and what do they decide or do with it? missing: this]

## Situation
[What does the sales data cover: period, products, regions? What have you already checked? missing: this]

## Task
Summarize the sales data below. Format: [missing: what "nice" means, e.g. a title, headings, a table]. Use bullet points. Length: at most [missing: number] bullet points.

## Material
[missing: the sales data pasted here as text or CSV]

## Done when
1. Every figure in the summary can be found in the material, and each bullet names the row or column it comes from.
2. The summary has at most [missing: number] bullet points.
3. [missing: the criteria for a good summary]

## Good example
<example>
[missing: a summary you already like, or write "none"]
</example>

## Rules
Use bullet points, because [missing: reason]. Keep the summary short, because [missing: reason].
Ask me before you leave out any product, region or period from the data, because I may need it.

## Questions and uncertainty
If something is unclear and a wrong guess would waste the work, ask me first.
If you do not know something, say "I don't know". Do not guess.
Use only the material above, not your general knowledge. For each claim, quote the passage that supports it. If no passage supports a claim, leave the claim out and mark the place with [].

## Report
At the end, tell me:
- what you changed or produced, and where
- how you checked it, and the result of the check
- what you did not check, and what you only assume
```

**Still missing before you send it:** who reads the summary and what they decide, what "nice" means, the sales data itself, the bullet and word limits, the reasons for them, and the done-when criteria. Anything you do not fill in stays as "missing:" in the prompt.

You plan to use this with Claude tomorrow. Which model will run it? The template has specific notes for Opus, Sonnet and Haiku, and I will apply the matching one once you name it.
