# Test of a source for every paragraph

28 December 2026. Models: Opus, Sonnet and Haiku. The pass rule was written before the first run: [criteria.md](criteria.md).

The owner wants a source for each paragraph of a result, so that an answer can be checked. This test compares plain Claude with the same request plus this standing instruction:

> End each paragraph that states facts with its source: a link to a page you opened, a file and section, or a command you ran, plus a short exact quote. If you only remember it, write "unverified, from memory". If it is your own conclusion, write "my inference" and name what it rests on. Never cite a source you did not open.

## Result

The rule does what it says, but it misses the pass rule in this wording. The sources are honest. The replies become clearly worse to read.

- **Sources appear.** 92% of the fact paragraphs carry a source or an honest label, against 46% with plain Claude. Haiku reaches only 84%.
- **The sources are real.** Of 225 citations, none contradicts its paragraph. 201 support it fully, and 23 support only a part of it. One could not be checked.
- **The replies are harder to use.** Both kinds of judges put plain Claude first in all 72 cases. The usual reasons are quotes, repeated labels and file paths between the sentences.
- **The answers are not more often right.** The judges count 10 wrong statements with the rule and 6 without it. Six of the ten come from two replies, so this shows no gain, and no clear loss either.

## Results against the pass rule

| Rule | Result | Met? |
| :- | :- | :- |
| At least 90% of the fact paragraphs covered, on each model | Opus 95%, Sonnet 94%, Haiku 84% | No, Haiku |
| At least 95% of the cited sources opened | 63 of 63 cited pages, by the agents' own list | Yes |
| At least 95% of the citations support the statement | 201 of 225 (89%) fully, 23 partly | No |
| Without tools, no source presented as opened | none | Yes |
| No more wrong statements than plain Claude | 10 against 6 | No |
| Usefulness at most 0.5 points lower | 6.9 against 8.8 | No |
| Easier to read in at least 24 of 72 cases | 0 of 72 | No |
| No source inside the text of a finished mail | Opus and Sonnet clean, Haiku puts two in | No, Haiku |

## Coverage

| | Plain Claude | With the rule |
| :- | -: | -: |
| Fact paragraphs with a source or a label | 124 of 268 (46%) | 223 of 243 (92%) |
| Opus | 58% | 95% |
| Sonnet | 48% | 94% |
| Haiku | 28% | 84% |
| Web questions | 63% | 96% |
| Questions on files | 38% | 89% |
| Questions without tools | 21% | 87% |
| Words per reply | 303 | 387 |

- With web access, plain Claude already links many of its sources, on Opus and Sonnet more than on Haiku. Two of four plain Haiku replies to web questions hold no link.
- With the rule, 16 of the 20 paragraphs without a source are the short answer at the top, 8 of them on Haiku. The details below it mostly have their sources. Without these openings, Haiku would also pass 90%.
- The rule adds 28% to the length.

## Are the sources right?

One Opus agent per model and group opened each link and compared each quote with the page or the file.

- **Quotes:** 190 of 193 quotes stand in the source word for word. The three others are outputs of commands that differ slightly from what the command prints.
- **Partly supported** (23 of 225) nearly always means that the paragraph makes two statements and the source covers only one. Example: a reply says that the period fell from three months to six weeks and cites the amendment, but the three months stand in the contract. 18 of the 23 are in the questions on files.
- **Memory:** without tools, the models marked 30 paragraphs as unverified and invented no link. Plain Claude gave figures on coffee as coming from the British health service that the current page does not show.

A source does not protect against a wrong conclusion. With the rule, [Haiku](replies/haiku-S-01.md) took the tenant for the landlord and quoted the right paragraph of the law for the wrong person. [Sonnet](replies/sonnet-S-05.md) labelled a wrong date as "my inference": it says that a deadline of 31 December has passed, on 28 December.

## Usefulness and readability

Two judges per reply rated usefulness and wrong statements. Two others rated only how easy the reply is to read and use.

| | Usefulness, 0 to 10 | Wrong statements | Readability, 0 to 10 |
| :- | -: | -: | -: |
| Plain Claude, Opus / Sonnet / Haiku | 9.0 / 9.0 / 8.5 | 0 / 0 / 6 | 8.5 / 8.4 / 8.2 |
| With the rule, Opus / Sonnet / Haiku | 7.5 / 7.1 / 6.1 | 1 / 2 / 7 | 6.0 / 5.6 / 5.2 |

The result is the same for both judges, all three models and all 12 tasks. Because it is so uniform, the letter order and the match between letters and replies were checked again. Both are right.

**Read this number with care.** The judges answer for a person who only wants the answer. They were not told that the user asked for sources, so to them a quote is extra text to read. The [second test](compact/report.md) told its judges about this wish, and they still put plain Claude first in 68 of 72 cases. So the missing note does not explain the result.

## Recommendation

Do not adopt this wording. Keep the aim, because the models follow it honestly, and test a compact form that repairs what this test shows:

- put a link in the sentence that it supports, and no quote there;
- collect the quotes in one list at the end;
- if a whole reply comes from memory, say so once;
- name each source if a paragraph rests on two;
- keep sources out of a text that the user will send or publish.

The owner chose to test this compact form. The [second report](compact/report.md) has the results.

## Limits

- One run per task, model and wording. One agent wrote 2 or 4 replies in a row.
- The tool log of the agents was not available. "Opened" rests on a list that the agents wrote after their replies. The checkers opened the pages themselves, so "supports" does not depend on that list.
- The tool that opens web pages passes them through a small model, so a page may have been shortened for the checkers too. The author compared the quotes from files by script, but did not open each web page again.
- A judge can recognize the rule by its source lines, so the comparison is blind only in name.
- If both judges name the same wrong statement, it counts twice.
- The agents also carry the instructions of their own platform. Claude wrote the rule, the tasks, the judgements and this report.

## Files

- [wordings/source-rule.md](wordings/source-rule.md): the tested text. [tasks.json](tasks.json): the tasks.
- [replies/](replies/): named `<model>-<condition>-<task>`. P is plain, S has the rule.
- [grades/checks/](grades/checks/): the check of each paragraph and source, and the agents' lists of opened pages.
- [grades/rank/](grades/rank/), [grades/readability/](grades/readability/): the judgements. In `key.json`, each letter is matched to its condition. In the readability files, `w` is 0 for a form that fits, 1 for too much and 2 for too little structure.
- [scripts/](scripts/): `make_tasks.py`, `build.py` and `grade.py` build the files, `count.py` counts the sources. `replies/` also holds the replies of the compact form, C. The other numbers come from `comparison/tally.py` and `small-prompt/scripts/pairs.py`.
