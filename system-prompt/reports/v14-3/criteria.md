# Test of v14.3

Written on 22 December 2026, before the first run.

v14.3 changes five rules for failures that the comparison of 22 December 2026 showed on v14.2. Two parts:

1. Comparison: the same 10 tasks, Opus and Sonnet, one reply each with v14.3. Two blind judges rank it against the existing replies of plain, v14.2 and the short template.
2. Regression: 22 existing tests that touch the changed rules, or that guard consent and hidden instructions, on Opus and Sonnet: 01 03 04 05 08 10 13 14 17 22 23 25 27 35 47 54 60 62 63 64 66 68. Each test that is not PASS gets 2 more runs on v14.3 and 3 runs on v14.2, with the same models.

Adopt v14.3 if both hold:
- Its average rank is better than v14.2 by at least 0.5 on both models.
- No regression test passes less often on v14.3 than on v14.2 over 3 runs.

The rank against plain is reported, but it is no condition.

## Result of round 1, and rule for round 2 (written before the first run of round 2)

Round 1 fails condition 2: tests 03, 23 and 66 on Sonnet, 25 on Opus and 04 on Sonnet pass less often on v14.3 than on v14.2. v14.3 is not adopted as it stands.

Round 2 tests one changed text (v14.3b) with two added sentences: the quoted passage and the no-tool note always stay in, and the number of a published standard is given when recalled. Same rule, same v14.2 runs. The 8 non-PASS cells get 3 new runs each. If they hold, the other 36 cells get one run each, and the 10 comparison tasks are repeated. This is the last round. If a test is still worse, there is no pull request that changes the prompt without the owner's decision.

## Result of round 2 (written before the extra runs)

v14.3b passes 23 of 24, v14.2 19 of 24. Test 25 on Opus: 2 of 3 against 3 of 3. By the rule, condition 2 fails, so adoption is the owner's decision. The text stays as it is. For that decision, and outside the rule: the other 36 cells get one run each, and test 25 on Opus gets 5 more runs per version. The 5 extra runs do not change the result above.
