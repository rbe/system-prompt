# Test of the compact form of the source rule

28 December 2026. Models: Opus, Sonnet and Haiku. The pass rule was written before the first run of this round: [criteria.md](criteria.md). The [first test](../report.md) explains the tasks and the method.

The compact form puts each source in the sentence that it supports, collects the quotes in one list at the end, says once that a whole reply comes from memory, and keeps sources out of a text that the user will send. The full text is in [source-rule-compact.md](../wordings/source-rule-compact.md).

## Result

The compact form is clearly better than the first rule and gives as many sources. It still misses the pass rule, because the judges prefer plain Claude.

- **Sources:** 92% of the fact paragraphs carry a source or an honest label, the same as with the first rule. Plain Claude has 46%.
- **They are honest:** all 55 cited pages were opened. Of 157 citations, 148 support their statement fully, 9 partly, and none contradicts it.
- **Better than the first rule:** it ranks above it in 56 of 72 comparisons, and in 68 of 72 on readability.
- **Below plain Claude:** it ranks above it in 18 of 72 comparisons, although these judges knew that the reader wants to check the statements.
- **The loss is much smaller:** 0.7 points in usefulness instead of 1.8, and 7% more words instead of 28%.

## Results against the pass rule

| Rule | Result | Met? |
| :- | :- | :- |
| At least 90% of the fact paragraphs covered, on each model | Opus 92%, Sonnet 96%, Haiku 87% | No, Haiku |
| At least 95% of the cited sources opened | 55 of 55 pages, by the agents' own list | Yes |
| At least 95% of the citations support the statement fully, none contradicts it | 148 of 157 (94%), none contradicts | No, by two |
| At most 2 more wrong statements than plain Claude | 6 against 8 | Yes |
| Above plain Claude in 36 of 72 comparisons | 18 (Opus 9, Sonnet 4, Haiku 5) | No |
| Above the first rule in 43 of 72 comparisons | 56 (Opus 21, Sonnet 20, Haiku 15) | Yes |
| Easier to read than plain Claude in 24 of 72 comparisons | 11 | No |
| Readability at most 1.0 points lower | 1.1 lower (7.5 against 8.6) | No, by 0.1 |
| No source inside the text of a finished mail | clean on all three models | Yes |

## The three forms side by side

The same judges read all three replies to each task, in random order.

| | Plain Claude | First rule | Compact form |
| :- | -: | -: | -: |
| Fact paragraphs with a source or a label | 46% | 92% | 92% |
| Citations that support their statement fully | 112 of 137 (82%) | 201 of 225 (89%) | 148 of 157 (94%) |
| Average rank of 3, for a reader who wants to check | 1.31 | 2.72 | 1.97 |
| Usefulness, 0 to 10 | 8.4 | 6.6 | 7.7 |
| Wrong statements counted | 8 | 12 | 6 |
| Readability, 0 to 10 | 8.6 | 5.2 | 7.5 |
| Words per reply | 303 | 387 | 325 |

The first report guessed that its judges were hard on the first rule only because they did not know that the user wants sources. That guess was wrong. With this note, the first rule still ranks above plain Claude in only 4 of 72 cases.

## Where the compact form loses

- **The list at the end** is the most frequent reason. It repeats links that already stand in the text, and the judges call it long.
- **Haiku without web access:** asked for sources on coffee in pregnancy, [Haiku](../replies/haiku-C-12.md) says once that all is from memory and then names no body at all. Plain Claude names them. The sentence "say so once" invites this.
- **Haiku with web access** marks the six months' notice of the landlord as "from memory", although the page it opened supports them. The mark is honest, but it puts doubt on a right answer.
- **Coverage on files** is 81%. A text that the director hears holds no sources, as the rule asks. The checker counted its paragraphs as uncovered, although the sources stand below the text. This makes 5 of the 19 uncovered paragraphs, but only 1 of the 7 on Haiku, so Haiku would miss the 90% anyway.

## Recommendation

Do not give this rule to every user: for a reader who only wants the answer, plain Claude is better.

For someone who regularly checks answers, the compact form is the tested text to use. It doubles the share of paragraphs with a source, its sources held up, and it costs about one point of ten in readability. That is a choice of taste, which this test cannot make. The owner decided to offer it as text to copy in [docs/source-rule.md](../../../../docs/source-rule.md).

Two changes could still help, and neither was tested: leave out the list at the end if the links stand in the text, and name the likely sources when a reply comes from memory.

## Limits

- The limits of the [first test](../report.md#limits) apply.
- The wording was written after the results of the first test on the same 12 tasks, so it may fit these tasks better than others.
- The replies of plain Claude and of the first rule are the ones from the first test.
- The checker used two added counting rules for the compact form: a short answer at the top counts if the text below gives the source, and one statement on memory covers the whole reply. So the coverage is not fully comparable. Without credit for the openings, it is 86%. Counted the same way, the first rule stays at 92%.
- The numbers for plain Claude and the first rule differ slightly from the first report, because new judges read all three replies together.

## Files

- [replies/](../replies/): C is the compact form.
- [checks/](checks/), [rank/](rank/), [readability/](readability/): the checks and the judgements, in the format of the first test.
- `../scripts/build.py`, `grade.py` and `count.py` take the compact form as an argument.
