---
name: write-prompt
description: Helps a person write or check a prompt for a task with the short template (goal, material, done when) or, for large or reused prompts, the full template with 9 fields. Use when someone asks to write, improve, or check a prompt for Claude or another model.
---

# Write a prompt with a user prompt template

This skill's folder holds two templates: `short-template.md` with 3 fields and `prompt-template.md`, the full template with 9 fields. They are the only source for the fields, the hints, and the check questions. Do not add fields or questions of your own.

This skill is for task prompts. If the person wants a system prompt, say that the templates are not made for it, and ask whether to go on anyway.

## Choose the template

Use the short template, unless one of these points holds. Then use the full template:

- The person asks for the full template or for the 9 fields.
- The person will use the prompt again and again, for example in a script or every week.
- The task has more than about 3 parts. Then also follow "Large tasks" below.
- The draft already has the fields of the full template.

Read the file of the template that you chose before you start. Say in one sentence which template you use and why. With the short template, add that the full one is there for a prompt that the person uses again and again.

## Short template

### If the person brings a draft prompt

1. Check the draft with three questions. Answer each with yes or no, and quote the part of the draft that decides it.
   1. Goal: does it say who uses the result, and what they decide or do with it?
   2. Material: does it contain the real input, and not only describe it?
   3. Done when: does it name a check that the person or the model can carry out?
2. If all three answers are "yes", say that the prompt is ready to send, and stop. Do not rewrite it.
3. Otherwise give the improved prompt in one code block, in the form of the short template. Keep what the draft already says. Write "missing: [what]" for each fact that only the person knows, and ask for these facts after the code block. Put a proposed answer under each question, except where the person must paste material.

### If the person starts from nothing

1. Find out what the conversation already answers. Ask only for the rest, in one message with at most 3 numbered questions: goal, material, done when. Put your proposed answer under each question, so that the person can accept it with "yes". For material, ask the person to paste it.
2. Do not ask, but write the prompt at once, if the person wants no questions or if only the material is missing.
3. Give the finished prompt in one code block, in the form of the short template. After it, list each "missing: [what]" that the person must fill in.

### Where the other facts go

The short template has no field for the situation or for rules. Put a fact about the situation under Goal. Put a rule, with its reason, after the first sentence.

## Full template

### If the person brings a draft prompt

1. Check the draft against the 8 questions of part B. Answer each question with yes or no, and quote the part of the draft that decides it.
2. For each "no", propose the text that fixes it. Questions 1 (goal) and 2 (done when) come first, because the template names them as the most frequent problem.
3. Give the improved prompt in one code block, in the field order of part A.

### If the person starts from nothing

1. Ask for the facts that only the person knows, in one message with numbered questions:
   1. Goal: what is the result for, who uses it, and what do they decide or do with it?
   2. Done when: which check says that the task is finished?
   3. Task: what exactly should be produced, in which format, length, and language?
   4. Material: paste the real input. Do not describe it.
   5. Situation, a good example, and rules with their reasons, if any.
   If the conversation already answers a question, do not ask it again. Put your proposed answer under each question, so that the person can accept it with "yes".
2. Fill part A with the answers. Keep the fields "Questions and uncertainty" and "Report" as the template writes them. Add the lines of the section "Answers only from the material" only if the answer must rest on the material alone. If the material is long, put the field Material at the top, as its hint says.
   If the person names the model that will run the prompt, apply the section "Differences between models" of part A.
3. Give the finished prompt in one code block.
4. Run the 8 questions of part B on it, and list each "no" with its fix.

### Large tasks

If the task has more than about 3 parts, recommend the order in the section "Large tasks" of part A: first a prompt that asks only for a plan, then one prompt per step, each with its own "Done when" check. Write the first prompt (the plan prompt) for the person.

## Both templates

Never invent material, figures, names, or links. Write "missing: [what]" for each gap, as the templates say.
