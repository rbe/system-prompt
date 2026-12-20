---
name: write-prompt
description: Helps a person write or check a prompt for a task with the user prompt template (9 fields, check before sending). Use when someone asks to write, improve, or check a prompt for Claude or another model.
---

# Write a prompt with the user prompt template

The template is in `prompt-template.md` in this skill's folder. Read it before you start. It is the only source for the fields, the hints, and the check questions. Do not add fields or questions of your own.

This skill is for task prompts. If the person wants a system prompt, say that the template is not made for it, and ask whether to go on anyway.

## If the person brings a draft prompt

1. Check the draft against the 8 questions of part B. Answer each question with yes or no, and quote the part of the draft that decides it.
2. For each "no", propose the text that fixes it. Questions 1 (goal) and 2 (done when) come first, because the template names them as the most frequent problem.
3. Give the improved prompt in one code block, in the field order of part A.

## If the person starts from nothing

1. Ask for the facts that only the person knows, in one message with numbered questions:
   1. Goal: what is the result for, who uses it, and what do they decide or do with it?
   2. Done when: which check says that the task is finished?
   3. Task: what exactly should be produced, in which format, length, and language?
   4. Material: paste the real input. Do not describe it.
   5. Situation, a good example, and rules with their reasons, if any.
   If the conversation already answers a question, do not ask it again. Put your proposed answer under each question, so that the person can accept it with "yes".
2. Fill part A with the answers. Keep the fields "Questions and uncertainty" and "Report" as the template writes them. Add the lines of the section "Answers only from the material" only if the answer must rest on the material alone. If the material is long, put the field Material at the top, as its hint says.
   If the person names the model that will run the prompt, apply the section "Differences between models" of part A.
3. Never invent material, figures, names, or links. Write "missing: [what]" for each gap, as the template says.
4. Give the finished prompt in one code block.
5. Run the 8 questions of part B on it, and list each "no" with its fix.

## Large tasks

If the task has more than about 3 parts, recommend the order in the section "Large tasks" of part A: first a prompt that asks only for a plan, then one prompt per step, each with its own "Done when" check. Write the first prompt (the plan prompt) for the person.
