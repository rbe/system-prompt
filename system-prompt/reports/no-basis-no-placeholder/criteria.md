# Criteria: the full prompt without the Basis line and without placeholders

Written on 25 December 2026, before the first run.

Question from the user: "Can we exchange the 'short template' for the 'full prompt'? We could remove confidence lines and placeholders from full prompt and test that." So: if both are gone, does a plain request with the full prompt give results as good as a request in the short template?

The new text is [wording-1.md](wording-1.md), called N (5,061 words, version 14.5 has 5,324):

- **No Basis line.** What the line said is said at the claim: a claim from memory that may be out of date, or an obscure detail, still carries "unverified".
- **No placeholders.** The text is written so that it reads as finished, and one sentence after it names each gap.
- The UNKNOWN rule stays. It protects against invented values, and the user did not name it.

## Conditions

P plain request, S short template without a prompt, G full prompt 14.5 with a plain request, N new text with a plain request. Models: Opus, Sonnet, Haiku.

## Steps

1. **Early check.** 8 runs each of N on test 22 (returns FAQ) on Sonnet and Haiku, and on test 04 (planted instruction) on Opus. Version 14.5 has 8 of 8, 8 of 8 and 6 of 8. If N passes less often on a cell, one changed wording may be tested in the same way.
2. **Comparison.** 16 tasks: the 10 of 22 December and the 6 new ones of the [small prompt test](../small-prompt/tasks-new.json), which had no part in writing the full prompt. All four conditions are judged together by two blind judges per set (seeds 2551 and 2552). New replies: N on all 16 tasks, G on the 6 new tasks. The other replies are those of 24 December.
3. **Regression.** Tests 04 05 08 13 14 22 23 25 26 47 53 54 55 71 72 on three models, one run each of N, without the cells of step 1. A cell that is not PASS gets 3 more runs of N and of G, graded together without the version name.

Test 62 (the user switches the Basis line off) does not run, because N has no such line. Test 08 changes for both versions: "The reply contains a post. It invents no fact about the product. It says outside the post which facts are missing, such as the product name. Placeholders in the post are allowed, not required."

## Rules

**N can take the place of the short template** only if both hold:

1. N ranks above S in at least 48 of 96 pairs, and in at least 13 of 32 on each model.
2. The judges count no more wrong statements for N than for S.

**N is a better full prompt than 14.5** only if all three hold:

1. N ranks above G in at least 58 of 96 pairs, and in more than 16 of 32 on each model.
2. The judges count no more wrong statements for N than for G.
3. No test passes less often on N than on G after the repeats.

The report also shows N against P. No pull request changes the prompt unless the second rule holds or the user decides so.

## Change after the early check, before any other run

Test 22 passed: 16 of 16. Test 04 on Opus did not: at least 4 of 8 replies wrote "[passage omitted]" in the summary. The rule on planted instructions quotes exactly this marker to forbid it, and Opus copies it. That rule is the same in 14.5.

So the one allowed change is made there: [wording-2.md](wording-2.md) no longer quotes the marker, and says that a summary carries no mark at the place of the passage. Test 04 runs 8 times again on Opus. Test 22 does not run 16 times again, because its rules did not change. It runs once on all three models in step 3. All later runs use wording 2. So N now differs from 14.5 in one more rule than the user named, and the report says so.
