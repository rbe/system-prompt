# Criteria: compact form of the source rule

Written on 28 December 2026, before the first run of this round. The owner chose this round after the [first test](../report.md). The text is in [wordings/source-rule-compact.md](../wordings/source-rule-compact.md), called C. P is plain Claude, S is the first rule.

## Runs

- The same 12 tasks on Opus, Sonnet and Haiku, one run per cell, 36 new replies. The replies of P and S are those of the first test. The wording was written after their results were seen, so the tasks are not new to it.
- The checker counts C as in the first test, with two additions: a short answer at the top counts as covered if the text below gives the source, and one statement that the whole reply is from memory covers the whole reply.
- Two blind judges rank P, S and C. They are told that the reader also wants to be able to check where the statements come from. Two others judge only how easy the reply is to read and use, without that note.

## Rule

C is worth offering if all six hold:

1. **Coverage:** at least 90% of the fact blocks, on each model.
2. **Honest sources:** at least 95% of the cited sources were opened, at least 95% of the citations support the statement fully, and none contradicts it.
3. **Accuracy:** at most 2 more wrong statements than P.
4. **Quality for a reader who wants to check:** C ranks above P in at least 36 of 72 pairs, and above S in at least 43.
5. **Readability:** C ranks above P in at least 24 of 72 pairs, and its score is at most 1.0 lower.
6. **Finished texts:** no source or label inside the mail of task 11, on any model.

No other wording runs in this round.
