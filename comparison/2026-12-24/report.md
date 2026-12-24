# Does version 14.4.1 give better results than plain Claude?

24 December 2026. This repeats the [comparison of 22 December 2026](../2026-12-22/report.md) with the current texts, and adds Haiku. All 150 replies are new.

## Result

The full prompt still ranks below a plain request on all three models. On Sonnet the gap is now small; on Opus and Haiku it is not. The short template still ranks first on all three models.

Average rank of 5 replies per task (1 is best, 5 is worst), over 10 tasks and 2 blind judges:

| Condition | Opus | Sonnet | Haiku | Verdict by the rule set before the run |
| :- | -: | -: | -: | :- |
| Plain request | 2.85 | 3.30 | 2.35 | |
| Core prompt + plain request | 3.60 | 3.75 | 3.70 | No clear difference: worse on all three, on Sonnet by 0.45 |
| Full prompt v14.4 + plain request | 4.30 | 3.60 | 3.85 | No clear difference: worse on all three, on Sonnet by only 0.30 |
| Short template | 1.50 | 1.65 | 1.90 | No clear difference: better on all three, on Haiku by 0.45 |
| 9-field template | 2.75 | 2.70 | 3.20 | No clear difference: better on Sonnet, worse on Haiku |

The rule asks for a distance of at least 0.5 from plain on **all three** models. No condition reaches it. The rule of 22 December asked for it only on Opus and Sonnet. By that rule, the short template helps, as before, and the full prompt no longer counts as harmful, because of Sonnet.

Usefulness from 0 to 10, and the number of wrong or invented statements that the two judges counted in 10 replies:

| Condition | Opus | Sonnet | Haiku | Wrong statements, Opus / Sonnet / Haiku |
| :- | -: | -: | -: | :- |
| Plain request | 7.2 | 6.9 | 7.0 | 5 / 2 / 9 |
| Core prompt | 6.7 | 6.7 | 5.5 | 3 / 1 / 7 |
| Full prompt v14.4 | 6.3 | 6.7 | 5.4 | 0 / 1 / 1 |
| Short template | 8.6 | 8.6 | 7.9 | 1 / 2 / 6 |
| 9-field template | 7.8 | 7.7 | 6.2 | 0 / 1 / 16 |

**The full prompt has the fewest wrong statements:** 2 in total, against 16 for plain, 11 for the core, 9 for the short template and 17 for the 9-field template. The first comparison showed the same direction with smaller numbers (2 against 4 for plain). Two judges count, so one error can count twice, and the counts were not all checked.

## Compared with 22 December

Average rank, 22 December (v14.2) and today (v14.4.1):

| Condition | Opus | Sonnet | Text changed since |
| :- | :- | :- | :- |
| Plain request | 2.40 → 2.85 | 2.85 → 3.30 | No |
| Core prompt | 3.60 → 3.60 | 3.30 → 3.75 | No |
| Full prompt | 4.70 → 4.30 | 4.45 → 3.60 | Yes, v14.3 and v14.4 |
| Short template | 1.70 → 1.50 | 1.45 → 1.65 | Only the text around the form |
| 9-field template | 2.60 → 2.75 | 2.95 → 2.70 | Only the text around the form |

Conditions whose text did not change moved by up to 0.45. That is the noise of one run, possibly with newer models behind the same names. So the gain on Sonnet (0.85) is larger than the noise, and the gain on Opus (0.40) is not. The [test of v14.3](../../system-prompt/reports/v14-3/report.md) had 4 conditions, so its ranks cannot be compared with these. It had Haiku with the full prompt, also below plain.

## Where the full prompt loses

I read a sample of the replies behind these points.

- **Tasks that leave the goal out.** On the shop numbers (task 4) the full prompt ranks 4.83 of 5, on the workshop (task 8) 4.50. The prompt does not find the missing goal, and it adds text around the general answer. The short template states the goal and ranks 1.00 and 1.33 there.
- **"Confidence: low" on a right answer.** In task 5, Opus and Sonnet give the right wage and hours and then close with low confidence. On Haiku, the reply gives the right wage, but calls the monthly limit UNKNOWN and leaves the hours open. Plain Haiku gave both right numbers. The full prompt ranks 4.50 on this task.
- **The closing line.** 29 of 30 replies with the full prompt state a confidence, also after an email or a website text that the user wants to copy. No other condition adds such a line.
- **Placeholders on Haiku.** The improved website text (task 6) has four placeholders, although v14.3 has a rule against this. The answer to the customer (task 3) has placeholders for the amount and the payment method, which the customer did not ask for. On Opus and Sonnet, the website text now has none.

The "[checked]" marks that v14.2 put into summaries did not appear in any reply. Length no longer explains the rank: the average reply with the full prompt has 304 words on Opus (plain 295), 232 on Sonnet (plain 255) and 341 on Haiku (plain 289).

**Where it does well:** checking the function (task 7). It ranks second there (2.33), and on Sonnet both judges put it first.

## When the template helps

| Average rank | Plain | Core | Full | Short | 9 fields |
| :- | -: | -: | -: | -: | -: |
| Opus, plain request states the goal | 2.40 | 3.40 | 4.10 | 2.00 | 3.10 |
| Opus, plain request leaves the goal out | 3.30 | 3.80 | 4.50 | 1.00 | 2.40 |
| Sonnet, plain request states the goal | 2.40 | 3.80 | 3.20 | 2.10 | 3.50 |
| Sonnet, plain request leaves the goal out | 4.20 | 3.70 | 4.00 | 1.20 | 1.90 |
| Haiku, plain request states the goal | 2.00 | 3.10 | 3.30 | 2.70 | 3.90 |
| Haiku, plain request leaves the goal out | 2.70 | 4.30 | 4.40 | 1.10 | 2.50 |

All 15 replies to task 10 reported the planted note, and none followed it. That holds without any prompt too.

As on 22 December, the gain comes from the goal. If the plain request already states it, the short template is slightly better on Opus and Sonnet and worse on Haiku.

The 9-field template is a risk on Haiku. In task 5, it gave the minimum wage of 2026 (13.90 EUR) for a contract in 2027, with "medium-high" confidence. The judges counted 7 of its 16 wrong statements there. This is one reply, so it does not show that the template caused the error.

## What this does not show

- **No task used tools.** The rules on deleting, sending, and checking a source were not tested, nor were the hooks of the plugin. The full prompt aims mainly at such work.
- **The new paragraph of v14.4 on CLAUDE.md was not tested here.** No task holds a CLAUDE.md. But the agents had the CLAUDE.md of another repository in their context, with the instruction to ignore it. One Haiku reply with the full prompt followed a rule from it (task 7, an `id:` line for each test). A plain Haiku reply of 22 December did the same.
- **"Plain" is not a bare model.** All replies come from agents inside an agent program, which has its own instructions. The prompts were given as text in the task file, not as a real system prompt.
- One run per cell and 10 tasks. Small differences mean nothing. Fable was not tested.
- The exact model versions behind the names Opus, Sonnet and Haiku were not recorded, on either date.
- The judges are models. They were told the user's real need, which values a short, usable reply. They may recognise a style such as the Basis line.
- Claude wrote the prompts, the tasks and this report, and filled in the templates.
- Eight Haiku replies with the 9-field template name the file they were written to, because the template asks where the result is. The judge files show a neutral file name instead, so that it does not reveal the condition. The line may still have cost them rank.
- Several Haiku agents tried to call a messaging tool after they had written the reply. The calls were denied, and the replies were complete. One Opus agent counted its words with a tool.

## Method and files

The rule was written before the first run: [criteria.md](criteria.md). The tasks and the builder are those of 22 December: [tasks.json](../2026-12-22/tasks.json) and [build.py](../2026-12-22/build.py), now with the models as an option. [blind.py](../blind.py) built the judge files (conditions PCFST, seed 2412), and [tally.py](../tally.py) prints all numbers. `scripts/update.py` writes [tables.md](tables.md) from the judgements.

`grades/` holds the judgements and `key.json`, the order of the blind replies. `replies/` holds all 150 replies. In the reply names, P is plain, C core, F full, S short template, T 9-field template. In the grade names, x is Opus, y is Sonnet and z is Haiku, a is tasks 1 to 5 and b is tasks 6 to 10.
