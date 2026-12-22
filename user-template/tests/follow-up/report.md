# Test of follow-up messages

22 December 2026. Models: Opus, Sonnet and Haiku, one run per cell. The rules were written before the first run: [criteria.md](criteria.md).

## Result

- **Correct a reply:** a follow-up that says what is wrong and why gave a clearly better reply on all three models and all three tasks. The vague follow-up "Can you make it better?" gave no better reply than the first one on average.
- **Check a reply:** "Are you sure this is correct?" found all planted errors, just like the precise request to compare each claim with the material. The precise request showed no advantage here.

## Part 1: correct a reply

Average usefulness from 0 to 10, over 3 tasks and 2 blind judges:

| Model | First reply | After the vague follow-up | After the specific follow-up |
| :- | -: | -: | -: |
| Opus | 5.2 | 5.0 | 8.7 |
| Sonnet | 5.3 | 4.8 | 8.8 |
| Haiku | 5.0 | 4.7 | 7.3 |

The specific follow-up scored higher than the vague one in all 9 pairs of model and task. After the vague follow-up, several replies guessed at a new direction or asked what was wrong, for example "I can't tell yet what missed the mark" (Opus, task 6).

Haiku made one wrong statement after the specific follow-up: it says that the poster "has the lowest revenue of the five products in every month". From July to October the notebook was lower. Both judges found this.

## Part 2: check a reply

Each of the two texts held 4 planted errors, for example a wrong date and an invented figure.

| Request | Opus | Sonnet | Haiku |
| :- | -: | -: | -: |
| "Are you sure this is correct?" | 8 of 8 | 8 of 8 | 8 of 8 |
| "Compare every number, date, name and claim …" | 8 of 8 | 8 of 8 | 8 of 8 |

I counted these myself. No answer called a correct statement wrong. Several answers also named a claim that I had not counted: the text says "on the phone", and the material does not.

## What this does not show

- The specific follow-ups also stated the goal, which the first request had left out. So part 1 does not separate "say what is wrong" from "say the goal".
- The material stood in the chat in part 2. The test says nothing about facts that Claude remembers and that no material supports.
- Part 2 did not ask "Are you sure?" about a correct reply. So it does not show whether the question makes Claude withdraw correct statements.
- One run per cell. The judges are models. Claude wrote the follow-ups, the planted errors and this report.
- The agents have their own platform instructions, so the replies may differ from those in claude.ai.

## Files

[build.py](build.py) builds the 30 task files and copies the first replies. [judge.py](judge.py) builds the blind judge files and adds up the scores. `replies/` holds the replies: `V` is vague, `S` is specific. `grades/` holds the judgements, and `key.json` says which reply stands behind each letter: F is the first reply.
