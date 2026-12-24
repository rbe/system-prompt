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

## Result of wording 1, and plan for wording 2 (written before the first run of wording 2)

The Haiku replies of round 2 were judged first, so round 2 has two judge files: seed 2452 for Haiku and seed 2453 for Opus and Sonnet.

Rank passes: the new text wins 89 of 120 pairs (Opus 33 of 40, Sonnet 24 of 40, Haiku 32 of 40). Wrong statements fail: 21 for the new text, 18 for v14.4. Six of the 21 come from one Opus reply to task 6, which adds claims to the user's text, such as "free" for a "non-binding" consultation. Part 1 fails.

Wording 2 adds one sentence to the placeholder rule: an improved text claims nothing that the user's text does not claim. It gets 60 new replies in two rounds (seeds 2461 and 2462). F uses the replies that exist: those of 24 December in the first round and those of round 2 above in the second. On Opus and Sonnet, the judges found no wrong statement in them, so this does not favour the new text. The rule stays the same. This is the last wording.
