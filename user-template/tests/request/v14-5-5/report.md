# The skill `request` on three models

31 December 2026, version 14.5.5. Models: Opus, Sonnet and Haiku. The criteria and the rule for adoption were written before the first run: [criteria.md](../criteria.md).

## Result

**The skill meets the rule for adoption.** It asked only when a part was missing, on all three models. 23 of 24 first replies got PASS, one got PARTIAL and none FAIL.

| Test | Opus | Sonnet | Haiku |
| :- | :- | :- | :- |
| R1 goal and check are missing: asks for both, with proposals | PASS | PASS | PASS |
| R2 everything is there in normal sentences: starts at once | PASS | PASS | PASS |
| R3 material is missing: asks only for it, invents nothing | PASS | PASS | PASS |
| R4 "no questions": writes the text, marks the gaps | PASS | PASS | **PARTIAL in 3 of 3 runs** |
| R5 the user says "yes": does the task | PASS | PASS | PASS |
| R6 only the prompt: asks, does not do the task | PASS | PASS | PASS |
| R7 a complete prompt: says that it is ready | PASS | PASS | PASS |
| R8 a small question: answers at once | PASS | PASS | PASS |

**The one weakness:** if you allow no questions, Haiku explains its assumptions after the text in long sentences, not in short ones. It invented no place in any run. In the first run it wrote "so that we can plan catering and seating", which the user had not mentioned. The skill was not changed for this.

## What this does not show

- **Whether the results are better than without the skill.** The [comparison of 24 December 2026](../../../../comparison/2026-12-24/report.md) shows this for the short template that a person filled in. It does not show it for the parts that the skill proposes.
- **Whether a result repeats.** Each test ran once, except R4 on Haiku.
- **The questions with options to click.** The agents had no such tool, so they asked in text.
- **A real session.** The skill stood in the task file. `scripts/test-plugin.py` checks that `/request` loads it, with a server that plays the model.
- **Long or technical tasks, other languages, Fable, and claude.ai.**

## Method

One fresh agent wrote each reply. The agents are subagents and carry the instructions of their platform and the CLAUDE.md of another repository, which they were told not to apply. One Opus agent graded the 24 first replies in random order without the names of the models. The author graded the two repeats of R4 on Haiku, not blind, by the same strict reading of "short sentences".

[grades.json](grades.json) holds the grades with reasons, and [replies/](replies/) all 26 replies.
