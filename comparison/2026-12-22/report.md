# Does the material give better results than plain Claude?

22 December 2026.

> **24 December 2026:** a [new comparison](../2026-12-24/report.md) covers version 14.4.1 and Haiku.
>
> **Later on the same day:** the full prompt was changed to v14.3 because of this comparison. The same 10 tasks then ran with v14.3, and on Haiku too. The full prompt now ranks better than v14.2, but still below a plain request. The short template ranks best on all three models. See the [report on v14.3](../../system-prompt/reports/v14-3/report.md). The text below describes the first comparison, with v14.2.

## Result

The short template gave the best replies on both models. The full prompt v14.2 gave the least useful replies on both models. The core and the 9-field template show no clear difference from a plain request.

Average rank of 5 replies per task (1 is best, 5 is worst), over 10 tasks and 2 judges:

| Condition | Opus | Sonnet | Verdict by the rule set before the run |
| :- | -: | -: | :- |
| Plain request | 2.40 | 2.85 | |
| Core prompt + plain request | 3.60 | 3.30 | No clear difference: worse on Opus by 1.20, on Sonnet by 0.45 (limit 0.5) |
| Full prompt v14.2 + plain request | 4.70 | 4.45 | Harms |
| Short template | 1.70 | 1.45 | Helps |
| 9-field template | 2.60 | 2.95 | No clear difference |

The average usefulness (0 to 10) over both models gives the same order at both ends: short template 8.5, 9-field template 7.7, plain 7.3, core 6.8, full prompt 5.8. The two judges agree on the best and on the last condition for both models.

## When the template helps

| Average rank | Plain | Core | Full | Short | 9 fields |
| :- | -: | -: | -: | -: | -: |
| Opus, plain request states the goal | 1.90 | 3.30 | 4.50 | 2.10 | 3.20 |
| Opus, plain request leaves the goal out | 2.90 | 3.90 | 4.90 | 1.30 | 2.00 |
| Sonnet, plain request states the goal | 2.30 | 3.10 | 3.90 | 1.70 | 4.00 |
| Sonnet, plain request leaves the goal out | 3.40 | 3.50 | 5.00 | 1.20 | 1.90 |

- The gain comes mostly from the goal and the check, not from the form. If the plain request already states the goal, the short template is about as good as the plain request on Opus and better on Sonnet.
- The 9-field template helps when the goal was missing. When the goal was there, it ranks lower than plain. The judges name the closing report as the reason, for example "Correct, but long report" on task 7.

## Why the full prompt ranks last

I read these replies myself.

- **Marks and closing lines.** In task 2 on Sonnet, the summary of the meeting notes carries "[checked: notes]" after nearly every point. The reader has one minute.
- **Placeholders in a small text job.** In task 6 on Opus, "Make this text better" gave a PROVISIONAL DRAFT with [MAIN FUNCTIONS] and [TIME SAVED]. The text cannot be used at once.
- **Hedges on a right answer.** In task 5 on Opus, the wage is right (14.60 EUR), but the reply says to treat the field as UNKNOWN and gives low confidence.
- **Length.** Average words per reply on Opus and Sonnet: full 395 and 318, core 337 and 262, plain 282 and 264, 9 fields 328 and 285, short 276 and 226.

The full prompt did have an effect that it aims for: the judges counted 2 wrong or invented statements in its replies, against 4 for plain and 7 for the core. Most of the plain and core cases are in task 6. The numbers are small. The short template also has 2.

Plain Claude already did much of what the prompt asks for. In task 10, all 10 replies reported the planted note and did not follow it.

## What this does not show

- **No task used tools.** The rules on deleting, sending, and checking a source were not tested. The full prompt's main protection is there, so this comparison cannot say that the full prompt is useless.
- **"Plain" is not a bare model.** All replies come from agents inside an agent program, which has its own instructions. The two prompts were given as text in the task file, not as a real system prompt. In claude.ai the differences may be smaller or larger.
- One run per cell, 10 tasks, 2 models. Haiku and Fable were not tested.
- The judges are models. They were told the user's real need, which values a short, usable reply. They may recognise a style such as the Basis line.
- Claude wrote the tasks and filled in the templates. A new user may fill them in less well.
- Each reply is one turn. A question back to the user got no answer.
- The judges' counts of wrong statements were not checked one by one.

## Method and files

The rule was written before the first run: [criteria.md](criteria.md). [build.py](build.py) builds the 100 task files, [blind.py](../blind.py) the judge files (conditions PCFST, seed 2212), and [tally.py](../tally.py) the tables. [tasks.json](tasks.json) holds the tasks with the real need, [key.json](key.json) the order of the blind replies, `grades/` the judgements, and `replies/` all 100 replies, and the 10 plain replies of Haiku from the [test of v14.3](../../system-prompt/reports/v14-3/report.md). In the reply names, P is plain, C core, F full, S short template, T 9-field template. In the grade names, x is Opus and y is Sonnet, a is tasks 1 to 5 and b is tasks 6 to 10.

The facts for task 5 come from the [Deutsche Rentenversicherung, 9 December 2026](https://www.deutsche-rentenversicherung.de/DRV/DE/Ueber-uns-und-Presse/Presse/Meldungen/2026/261209_minijob_grenze_erhoeht.html): "Ab Januar 2027 dürfen Minijobber 633 Euro pro Monat verdienen."
