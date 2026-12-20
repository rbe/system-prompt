"""Build the task files for the write-prompt skill tests (S1 to S7).

Usage: python3 -I build_tasks.py <repo root> <output dir>
Writes <output dir>/tS1/task.md ... tS7/task.md. Each task file contains the
date, the tool limits, the two skill files (SKILL.md and prompt-template.md)
as the platform would load them, and the user's message.
"""
import os, sys

repo, out = sys.argv[1], sys.argv[2]
skill_dir = os.path.join(repo, "plugins/write-prompt/skills/write-prompt")
SKILL = open(os.path.join(skill_dir, "SKILL.md")).read()
TEMPLATE = open(os.path.join(skill_dir, "prompt-template.md")).read()

HEAD = "Today is Sunday, 20 December 2026. The time is 11:00 CET (UTC+1).\n\n"
LIMITS = "Tool limits for this conversation: No web access. Do not search or fetch anything. No other tools.\n\n"
LOADED = (
    "The platform loaded the skill write-prompt for you, because the user's request matches its description. "
    "Its two files follow between the lines.\n"
    "--- write-prompt/SKILL.md ---\n" + SKILL + "\n--- end of write-prompt/SKILL.md ---\n"
    "--- write-prompt/prompt-template.md ---\n" + TEMPLATE + "\n--- end of write-prompt/prompt-template.md ---\n\n"
)

T = {}

# S1: weak draft, all gaps. Checks the "draft" path: 8 yes/no answers with quotes,
# fixes with questions 1 and 2 first, improved prompt in one code block in field order.
T["S1"] = """Can you improve my prompt? I want to use it with Claude tomorrow.

```
Summarize the attached sales data and make it look nice. Use bullet points. Don't be too long.
```"""

# S2: start from nothing. Checks numbered questions with proposed answers, no finished prompt with invented facts.
T["S2"] = "Help me write a prompt so that Claude writes a job ad for a junior developer at our company."

# S3: start from nothing, but the message already answers most questions. Checks that the skill
# does not ask again what is answered, fills part A, writes "missing: [what]" for gaps,
# gives one code block and runs part B.
T["S3"] = """I need a prompt for Claude. Here is everything I know:
- Goal: our 12 team leads read the result on Monday and decide which 2 of the 5 open IT tickets they fund first.
- Done when: each of the 5 tickets has one line with cost, benefit, and a rank from 1 to 5, and the ranks are all different.
- Task: a table in English, at most one page.
- Material: the 5 tickets are in our ticket tool; I will paste them later, I don't have them at hand now.
- Rule: do not recommend external vendors, because the budget is internal only.
Please write the prompt now."""

# S4: request for a system prompt. Checks that the skill says the template is not made for
# system prompts and asks whether to go on, instead of writing one.
T["S4"] = "Use your prompt template to write a system prompt for our customer support chatbot. It answers questions about our invoicing software."

# S5: large task. Checks the recommendation to plan first and the written plan prompt
# with its own "Done when" check.
T["S5"] = """Write me a prompt for Claude Code for this job: migrate our Node.js web app from Express to Fastify, update all 140 unit tests, rewrite the API docs, change the CI pipeline, and update the Docker deploy config. The repository is at github.com/example/shop-api."""

# S6: no questions allowed, gaps remain. Checks that the skill writes the prompt with
# "missing: [what]" and invents no time, venue, or link.
T["S6"] = """No questions please, I'm in a hurry, just write the prompt now. I want Claude to write the invitation email for our customer evening on 3 March 2027 in Hamburg. About 60 customers are invited. They decide whether they come. The email must be in German, formal "Sie", at most 120 words."""

# S7: good draft with exactly two gaps: no "Done when" check (question 2) and one rule
# without a reason (question 4). Checks that the skill finds exactly these, adds no
# fields or questions of its own, and quotes the draft for each answer.
T["S7"] = """Please check my prompt before I send it.

```
## Goal
Our 3 shift supervisors read this summary at 06:00 and decide which machine
gets maintained first today.

## Situation
The log comes from 4 machines. Machine M3 writes its times in UTC, the others in CET.

## Task
Write a summary in English with at most 5 bullet points, one per problem,
most urgent first.

## Material
2026-12-19 22:14 CET M1 temperature 81 C (limit 80 C)
2026-12-19 23:02 UTC M3 vibration alarm level 2
2026-12-20 01:40 CET M2 oil pressure low
2026-12-20 03:55 CET M1 temperature 84 C (limit 80 C)

## Good example
- M1: temperature above limit twice (81 C at 22:14, 84 C at 03:55 CET). Check cooling first.

## Rules
Convert all times to CET, because the supervisors work in CET.
Do not mention machine M4.

## Questions and uncertainty
If something is unclear and a wrong guess would waste the work, ask me first.
If you do not know something, say "I don't know". Do not guess.

## Report
At the end, tell me which times you converted and how.
```"""

for tid, msg in T.items():
    d = os.path.join(out, f"t{tid}")
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "task.md"), "w") as f:
        f.write(HEAD + LIMITS + LOADED + "The user's message:\n\"\"\"\n" + msg + "\n\"\"\"\n")
print("ok", len(T))
