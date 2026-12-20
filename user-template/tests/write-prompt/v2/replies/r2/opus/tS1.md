Yes. I checked your prompt against the 8 questions of the prompt template. Six of the 8 get a "no". The biggest gaps are the goal and the check for when the task is done.

## Check of your draft

| # | Question | Answer | What decides it |
|---|---|---|---|
| 1 | Does the prompt say what the result is for and who uses it? | **No** | Nothing in the draft names a reader or a purpose. "make it look nice" does not tell Claude for whom. |
| 2 | Does the prompt name a check that says when the task is done, and can the model run it? | **No** | No check. "Don't be too long" cannot be tested. |
| 3 | Did you paste the real material? If it is long, does it stand at the top? | **No** | "the attached sales data": the draft only points to the data. The data must be attached or pasted, and its source named. |
| 4 | Does each rule have a reason, and does the prompt say what needs your approval? | **No** | "Use bullet points. Don't be too long." Neither rule has a reason. |
| 5 | Is there an example of good output, if the format matters? | **No** | "make it look nice" shows that the format matters, but there is no example. |
| 6 | Does the prompt contain at most 3 parts? | **Yes** | One task: "Summarize the attached sales data". |
| 7 | Does the prompt allow the model to ask and to say "I don't know"? | **No** | Nothing in the draft allows this. |
| 8 | Does the prompt ask for a report that you can check? | **No** | Nothing asks for a report. |

## Fixes for each "no"

1. **Goal** (most important): Say who reads the summary and what they decide with it. For example: "The sales team uses this summary in the Monday meeting to decide which region needs support first."
2. **Done when** (most important): Name criteria that can be tested, for example "at most 8 bullet points", "each bullet contains a figure from the data", "the 3 largest changes compared with last month are named".
3. **Material**: Paste the data, or attach the file and name it. Because sales data is usually long, put it at the top, in `<document>` tags with its source.
4. **Rules**: Give each rule a reason, and say what to do instead of what to avoid. "Don't be too long" becomes "at most 8 bullet points, each at most 2 lines, because the summary must fit on one slide".
5. **Good example**: Paste a summary you liked, or say which features matter (for example: one bold heading line, then bullets that start with the figure).
7. **Questions and uncertainty**: Add the template text. For a data summary, also add the lines that keep Claude to the data, so that no figure is invented.
8. **Report**: Ask Claude to say which figures it computed itself and what it could not check.

"make it look nice" is replaced by the length, the example, and the reader. These three say what "nice" means for you.

## Improved prompt

I could not invent your facts, so the places that only you can fill in are marked with `[...]` or `missing:`.

```
## Material
<document source="[file name, e.g. sales-2026-11.xlsx]">
missing: the sales data (paste it here or attach the file)
</document>

## Goal
[Who reads the summary, and what do they decide or do with it?
Example: "The sales team uses this summary in the meeting on Monday
to decide which region gets support first."]

## Situation
[One to three sentences: which period the data covers, what is
special about it, what makes it hard. Example: "The data covers
November 2026. The figures for region North are incomplete,
because one store reported late."]

## Task
Summarize the sales data above in [language] as bullet points.
At most [8] bullet points, each at most 2 lines.
Start with one sentence that states the most important result.

## Done when
1. The summary has at most [8] bullet points.
2. Each bullet point contains at least one figure from the data.
3. [The 3 largest changes compared with the previous period are named.]
4. Each figure in the summary can be found in the data or computed from it.

## Good example
<example>
[Paste a summary you liked here.]
</example>
The features that matter: [e.g. the figure comes first in each bullet,
and the most important point stands at the top].

## Rules
Use bullet points, because [the summary goes onto a slide / into a chat
message].
Keep to at most [8] bullet points, because [the reader has only a few
minutes].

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

If a summary with a quote for every claim becomes too heavy for your slide, you can ask instead for the quotes in the report under the summary.

## Check of the improved prompt

With your answers in the brackets, all 8 questions get a "yes". Without them, these gaps remain:

- **1 (goal)**: no, until you fill in the reader and the decision.
- **3 (material)**: no, until the data is pasted or attached and the file name is filled in.
- **5 (example)**: no, until you paste an example or delete the field. If you have no good example, state the features you want, as in the line "The features that matter".

## One question about the model

You wrote "Claude". If you know which model you will use tomorrow, tell me:

- **Opus**: the prompt already names the length, which Opus needs. Do not add an extra "check your work" step; the field "Done when" is enough.
- **Sonnet or Haiku**: do not ask the model to write out its reasoning in the reply. The prompt above does not, so it fits as it is.

If you give me the goal, the reader, and the length you want, I can fill in the brackets for you.
