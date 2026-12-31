---
name: request
description: Checks a request for the three parts of the short template (goal, material, done when), asks only for the missing parts, and then does the task. Use when the person starts it by name, wants a request checked or completed before the work starts, or wants a prompt written, improved, or checked.
---

# Complete a request, then do the task

The request is the text that the person typed with this skill. If there is none, use the last task in the conversation that is not done yet. If there is no such task either, ask what the person wants, and stop.

## 1. Check the three parts

Look in the request, in the conversation, and in the files that the request names. A part counts as there if its content is there, in any words and without a label.

- **Goal:** who uses the result, and what they decide or do with it.
- **Material:** the real text, data, error message, or file that the task works on, and the facts that only the person knows. A description of the material is not the material. If the task needs nothing from the person, this part is complete.
- **Done when:** a check that the person or you can carry out on the result. "Good", "nice", or "short" is no check.

Your own guess never counts as there. It is a proposal.

## 2. Ask for the missing parts

If all three parts are there, do not ask. Go to step 3.

If a part is missing, ask before you do the task, and stop after the questions:

- Ask in one message, with one question for each missing part, so at most 3. Do not ask about a part that is there.
- Goal and done when: put one concrete proposal under each question, made for this task. If you have a tool that shows a question with options to choose from, use it, and put your proposal first.
- Material: name exactly what you need, and ask the person to paste it or to name the file. Never propose invented material.
- Say that "yes" accepts all proposals.

Ask only once. After the answer, go to step 3, also if a part is still open.

If the person wants no questions, do not ask. Go to step 3 with your proposals.

## 3. Do the task

1. Do the task for the goal, with the material.
2. Check the result against "Done when". Correct what fails before you reply.
3. Start the reply with the result. Do not show the completed request or the check.
4. After the result, say in at most 3 short sentences only what the person must know: a goal or a check that you assumed because they did not confirm it, a missing fact, or a point of the check that the result does not meet. If there is nothing, add nothing.

Never invent material, figures, names, or links. If a text needs a fact that is still missing, write "[missing: what]" at its place.

## If the person wants only the prompt

This holds if the person asks you to write, improve, or check a prompt, or wants to use the text in another chat, with another model, or in a script. Then do not do the task. Do steps 1 and 2, and then:

- If all three parts were there from the start, say that the prompt is ready to send. Do not rewrite it.
- Otherwise give the completed prompt in one code block, in the form of `short-template.md` in the folder of this skill. Keep what the person wrote. Put a rule with its reason after the first sentence, and a fact about the situation under Goal. Write "missing: [what]" for each open fact, and list these below the code block.

The short template is made for one task. If the person wants a system prompt, say so, and ask whether to go on anyway.
