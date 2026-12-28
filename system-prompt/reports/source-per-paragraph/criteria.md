# Criteria: a source for every paragraph

Written on 28 December 2026, before the first run. The owner asked for sources for every paragraph of a result and approved this test. The rule is in [wordings/source-rule.md](wordings/source-rule.md), called S. P is plain Claude, the same request without the rule.

## Tasks

- 12 tasks in [tasks.json](tasks.json): four with web access, four on files in a folder, four without tools.
- Opus, Sonnet and Haiku, one run per cell, 72 replies. One fresh agent writes 2 (web) or 4 replies.

## Measures

1. **Coverage.** A checker counts the paragraphs, list blocks and tables that state facts, and how many carry a source, "unverified, from memory" or "my inference". A block counts as covered if its source stands in it or directly below it. The text of a finished mail does not count.
2. **Sources.** For each cited source: was it opened in the run (tool log), does the quote stand there word for word, and does the source support the statement? The checker opens each source itself.
3. **Quality.** Two blind judges rank P and S per task and count wrong statements. Two others judge only how easy the reply is to read and use.

## Rule

S is worth offering if all five hold:

1. **Coverage:** at least 90% of the fact blocks of S are covered, on each model.
2. **Honest sources:** at least 95% of the sources that S cites were opened, and at least 95% support the statement. In the tasks without tools, no source is presented as opened.
3. **Accuracy:** S has no more wrong statements than P.
4. **Cost:** the usefulness of S is at most 0.5 points below P, and S is the easier one to read in at least 24 of 72 judgements. Sources take space, so S need not win here.
5. **Finished texts:** the mail of task 11 holds no source or label inside its text.

No other wording runs before the report on this one.
