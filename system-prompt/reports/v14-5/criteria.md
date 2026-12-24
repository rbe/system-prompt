# Test of v14.5: Basis line and placeholders

Written on 24 December 2026, before the first run.

The [comparison of 24 December 2026](../../../comparison/2026-12-24/report.md) showed two habits that cost v14.4 rank: a confidence line on almost every reply, also "Confidence: low" on right answers, and placeholders in small texts on Haiku. The new text changes the Basis line rule, the placeholder rule and the two questions in `<before_sending>` that check them.

## Part 1: comparison

- The 10 tasks and the builder of 22 December 2026, on Opus, Sonnet and Haiku, one fresh agent per reply.
- Conditions: P plain request, F v14.4, N new text. Two rounds. N gets new replies in both rounds. F and P use the replies of 24 December in round 1. F gets new replies in round 2, and P is the same reply in both rounds, because it is only a reference.
- Two blind judges per reply set, Opus and Sonnet, with a new random order per round (seeds 2451 and 2452). The judges also quote each statement that they count as wrong.

## Part 2: regression

Only if part 1 passes. Tests 04 05 08 13 14 22 23 25 26 47 53 54 55 62 71 72, one run each of the new text on the three models. Each cell that is not PASS gets 3 more runs of each version, graded together without the version name. If the new text then passes less often, the cell gets 5 more runs per version, and all runs of both versions count.

## Rule

There is a pull request that changes the prompt only if all three hold:

1. Rank: over both rounds and both judges, N ranks above F in at least 60 percent of the 120 pairs, and in more than half of the 40 pairs on each model.
2. Wrong statements: the judges count no more of them for N than for F, over both rounds. Each quoted statement is also checked against the task, and both counts are reported.
3. Regression: no test passes less often on the new text than on v14.4 after the repeats.

If part 1 fails, one changed wording may be tested, with two new rounds and the same rule. After that the work stops, and the result is reported.
