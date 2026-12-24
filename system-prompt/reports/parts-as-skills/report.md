# Do parts of the full prompt help as a skill?

24 December 2026. Prompt version 14.4.1. Models: Opus, Sonnet and Haiku. The rules were written before each round: [criteria.md](criteria.md).

## Result

No. Six parts of the full prompt were shortened to skills of 106 to 154 words each. Five of them made the reply worse than the same request without a skill. The sixth, "ask me first", passed the first round and failed the second.

One typed sentence did what the sixth skill should do: **"Ask at most 5 questions, each with your recommended answer."** It ranked better than the plain request in all 12 judgements of the second round, and better than the skill in 10 of 12.

## First round: 6 parts, 2 tasks each

Average usefulness from 0 to 10, over 3 models, 2 tasks and 2 blind judges. "Wins" counts the judgements that prefer the reply with the skill.

| Part of the prompt, as a skill | Plain | With skill | Wins | Words per reply, plain and with skill |
| :- | -: | -: | -: | -: |
| [Ask me first](skills/ask-me.md) | 5.7 | 7.6 | 9 of 12 | 222, 241 |
| [Challenge a plan or options](skills/challenge.md) | 8.5 | 7.6 | 2 of 12 | 335, 400 |
| [Check facts](skills/check-facts.md) | 8.3 | 7.4 | 2 of 12 | 257, 304 |
| [Answer only from documents](skills/from-sources.md) | 8.5 | 6.4 | 0 of 12 | 243, 288 |
| [Find a cause](skills/find-cause.md) | 8.2 | 6.2 | 0 of 12 | 251, 398 |
| [Handoff note](skills/handoff.md) | 8.6 | 6.6 | 0 of 12 | 242, 345 |

Why the skills lose: the plain replies already hold the substance, such as the flaw in the plan, the contradiction between two documents, or the test that was not run again. The skill adds labels, sections and quotations around it, so the user reads more to get the same. In two cases the skill also led to a worse answer:

- "Find a cause" kept the repair out of the reply. The plain reply gave the quick test and the repair.
- "Answer only from documents" made Haiku start with "up to 2 days a week", although the user is in probation. The plain reply of Haiku said to plan for 0 to 1 day.

## Second round: "ask me first" against one sentence

2 new tasks, one fresh agent per reply. The real need given to the judges no longer mentioned recommended answers.

| Condition | Opus | Sonnet | Haiku | All | Average rank of 3 |
| :- | -: | -: | -: | -: | -: |
| Plain: "Ask me first what you need to know." | 7.0 | 6.8 | 6.0 | 6.6 | 2.3 |
| Plain and the sentence | 8.0 | 7.5 | 7.3 | 7.6 | 1.2 |
| Skill | 6.3 | 7.0 | 4.3 | 5.8 | 2.6 |

The skill tells the model to word each question so that "yes" accepts it. That pushes out questions that only the user can answer: how the landlord reacted, or when the heating failed. The sentence leaves room for them.

## Does the automatic start work?

Yes. Each model got 14 user messages and the descriptions of 4 skills. All three chose "ask me first" for exactly the 5 messages that ask for questions, one of them in German, and for no other. This tests the choice from a list, not an installed plugin.

## Which parts already work on their own

- **Asking before deleting or sending** runs as a hook in the plugin `clear-and-careful`. A skill fits less well, because the model decides whether to load it.
- **Rules for subagents** also run as a hook, see [subagent](../subagent/report.md).
- **Hidden instructions:** in the [comparison of 22 December](../../../comparison/2026-12-22/report.md), all 10 replies to the task with a planted note reported it, also without a prompt.

## What this does not show

- No task used tools. A handoff after hours of real work, or a fact check with web access, may give another result.
- The rules for unattended runs and for editing files were not tested as skills.
- Two tasks per part and one run per cell. In the first round, one agent wrote 6 replies, so one skill can have coloured another reply.
- The shortened skill texts are one wording each. Another wording may do better.
- The judges are models. Claude wrote the tasks, the skills and this report.
- The test of "ask me first" judges the questions, not the text that follows from the answers.

## Files

`skills/` holds the tested texts, [tasks.json](tasks.json) and [tasks2.json](tasks2.json) the tasks with the real need. In the reply names, P is plain, K the skill and L the sentence. `grades/` holds the judgements, the choices of the start test (`trig-*.json`) and the keys. `scripts/` holds the scripts as they ran, with paths to a temporary folder.
