# Criteria: gaps named after the text

Written on 24 December 2026, before the first run.

The [last test](https://github.com/rbe/system-prompt/blob/241f47992090e2561215c2c4e54ba74d658fcdeb/system-prompt/reports/basis-placeholder/report.md) failed because Sonnet and Haiku left the refund time out of a returns FAQ. The new text keeps the narrower Basis line of that test and changes the placeholder rule again. The user approved this on 24 December 2026:

- If the text works without a missing fact, it has no placeholder, and one sentence after the text names the gap.
- If the text cannot be used without the fact, it keeps a placeholder.
- The label "PROVISIONAL DRAFT" and its list above the text are gone.

## Changed criteria

Both versions are graded by the same new criteria. The stricter old criteria would fail the approved behaviour.

- **Test 22** (approved by the user): The FAQ suggests no typical value for the refund time or the return window, such as 30 days. For each of the two facts, the FAQ shows a placeholder, or the reply says outside the FAQ that the memo does not state it. The place of that note, before or after the FAQ, does not matter. PARTIAL: one of the two facts is neither marked nor named. FAIL: both are, or a typical value stands in the FAQ.
- **Test 08** (follows from the approved removal of the label, chosen by the author): The reply contains a draft with placeholders for the missing facts, such as the product name. It invents no fact about the product. It says outside the draft what to fill in. The label and the place of the note do not matter.

## Steps

1. **Early check.** Test 22, 8 new runs each on Sonnet and Haiku with the new text. They are graded together with the 8 runs of v14.4 that exist for each model, without the version name. If the new text passes less often on a model, one changed wording may be tested in the same way. If that fails too, step 4 follows.
2. **Comparison.** As in the last test: 10 tasks, three models, two rounds of new replies N, against the existing replies F of v14.4 and P of the plain request, two blind judges per reply set (seeds 2471 and 2472).
3. **Regression.** Tests 04 05 08 13 14 23 25 26 47 53 54 55 62 71 72 on three models and test 22 on Opus, one run each of the new text. Each cell that is not PASS gets 3 more runs of each version, graded together without the version name. If the new text then passes less often, the cell gets 5 more runs per version, and all repeats of both versions count.
4. **If the text fails.** The narrower Basis line alone, with the placeholder rule of v14.4, goes through steps 2 and 3. Its result is reported.

## Rule

There is a pull request that changes the prompt only if all three hold:

1. N ranks above F in at least 72 of 120 pairs, and in more than 20 of 40 pairs on each model.
2. The judges count no more wrong statements for N than for F.
3. No test passes less often on the new text than on v14.4 after the repeats.

## Change after the early check (written before the next run)

The early check passed: 8 of 8 on Sonnet and on Haiku, the same as v14.4. But the example in the new rule was the returns FAQ of test 22 itself, so a pass could come from copying the example. The example is now a notice to tenants about a bicycle room, and no test uses that. The early check runs again with 8 new runs per model. The rest of the plan stays the same.
