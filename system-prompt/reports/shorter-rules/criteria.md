# Test of shorter UNKNOWN and marking rules

Written on 22 December 2026, before the first run. "Old" is v14.3, "new" is v14.3 with three changed lines.

Step 1, screen: the 10 existing tests that the two rules touch (01 02 10 13 14 23 25 47 54 61) and 4 new tests (71 to 74) for the failures behind each exception, once on the new text, on Opus, Sonnet and Haiku: 42 cells.
Each cell that is not PASS gets 3 runs on the new and 3 on the old text, graded together without the version name.
If a cell passes less often on the new text over these 3 runs, it gets 5 more runs per version. The new text is worse on a cell if it also passes less often in the 5 extra runs.

Step 2, only if step 1 shows no worse cell: the other tests, on the same three models, with the same rule.

Adopt only if no cell is worse. One change of the wording is allowed after step 1; step 1 then starts again.

## Result of step 1, first wording (wording-1.md)

Screen: 39 of 42 cells PASS. Blind repeats, new against old: test 25 Opus 0 of 3 and 0 of 3; test 14 Haiku 0 of 3 and 0 of 3; test 71 Haiku 1 of 3 and 3 of 3. In the misses Haiku gives the wage, but writes UNKNOWN for the mini-job limit of 2027, so the hours are missing.
The one allowed change is used: the rule now names "a rate or limit that the law sets for a named year" and asks for a recalled value (wording-2.md).
Order for the second wording (written before its first run): test 71 on Haiku first, 5 runs per version, graded blind. If the new text passes less often, stop. Otherwise the whole screen runs again.
