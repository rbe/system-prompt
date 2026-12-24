# Work well with Claude: start here

This repository gives you two things. A **short template** helps you write a good request. A **system prompt** is an optional addition for work where Claude acts for you, such as deleting, sending, or editing files.

Start with the template. In a [comparison on 10 everyday tasks](comparison/2026-12-24/report.md), it gave the best replies.

## 1. Write your request

**For a small task, write a plain request.** If the task is short, you paste everything Claude needs, and you say what the result is for, one or two sentences are enough.

**If the result matters or a first try missed, add three fields.** Say what you want in one sentence, then add the goal, the material, and the check:

```
Write the invitation email for our workshop, in German.

Goal: 40 newsletter subscribers decide from it whether they come.
Last year only 6 came, because the email went out too late.

Material:
Date: 15 January 2027, 14:00 to 17:00 CET.
Place: Room 2, Hauptstraße 12, Bielefeld.
Topic: writing prompts for everyday office tasks. Cost: free.
missing: link to the registration form

Done when: the email has at most 150 words, names date, time, place,
topic and cost, and shows a placeholder for the link.
```

If you add only one field, add the goal. In the comparison, the template helped most where the plain request had left the goal out. The empty form is in the [short template](user-template/short-template.md).

**If you do not know what Claude needs, let it ask.** Add these two sentences to your request:

```
Ask me first what you need to know.
Ask at most 5 questions, each with your recommended answer.
```

In a [test on three models](system-prompt/reports/parts-as-skills/report.md), the second sentence gave better questions than the first one alone.

**For a large task, or a prompt that you use again and again,** use the [full template](user-template/prompt-template.md) with 9 fields. The plugin `write-prompt` fills it in with you or checks your draft. [SETUP.md](SETUP.md#use-the-template-with-the-skill) says how to install it.

## 2. Try it

Take a task from this week and send it with the three fields. Six [examples](user-template/examples.md) show the same task with and without them, with Claude's real replies.

Then check the reply against your "Done when" line. If something is missing, **say what is wrong, why, and what you want.** In a [test on three models](user-template/tests/follow-up/report.md), such a message made the reply clearly better, and "Can you make it better?" did not. [Work with Claude's answer](user-template/work-with-the-answer.md) shows how to check a reply, how to correct it, and when to start again.

## 3. Optional: set up the system prompt

The [full prompt](system-prompt/general-system-prompt.md) tells Claude to ask before it deletes or sends something, to show what it checked, and to report hidden instructions in documents.

**Decide by your work.** It fits if Claude works with your files, your mail, or other tools. For everyday writing and questions, leave it out: in the comparison, it made replies less useful than a plain request. That comparison did not test tasks with tools.

- **You use claude.ai:** Open the [full prompt](system-prompt/general-system-prompt.md), choose "Raw", and copy the whole text. Paste it in claude.ai under Settings > Your Claude > Instructions.
- **You use Claude Code:** Run these two commands in your shell, then start a new session. The plugin replaces the output style that you chose.

  ```sh
  claude plugin marketplace add rbe/system-prompt
  claude plugin install clear-and-careful@rbe-system-prompt
  ```

  For the short [core prompt](system-prompt/core/general-system-prompt-core.md) without the rules on deleting and sending, install `clear-and-careful-light` instead.

- **You set up Claude for an organization:** Paste the [core prompt](system-prompt/core/general-system-prompt-core.md) in the organization instructions. The full prompt is too long for that place. The core has no rules on deleting or sending, so members who want those also set up the full prompt.

[SETUP.md](SETUP.md) has the details for each place: how to check that the prompt is active, how to update it, and how to turn it off.

## More

- [Examples](user-template/examples.md): six tasks, each with and without the goal.
- [Work with Claude's answer](user-template/work-with-the-answer.md): check, correct, or start again.
- [SETUP.md](SETUP.md): every place where the prompt works, with checks and updates.
- [MAINTAINING.md](MAINTAINING.md): test results, how to change the prompts, and what each folder holds.

## License

- **Texts and images** are licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE). These are all Markdown files (the prompts, the template, the skill, the tests, and the reports) and the diagrams (SVG and PNG).
- **Code** is licensed under the [MIT License](LICENSE-CODE). Code is all Python, shell, JSON, and YAML files, and the Makefile.

You may use, change, and share both. If you publish a copy or a changed version of a text, name the source, for example: "General system prompt by rbe, https://github.com/rbe/system-prompt, licensed under CC BY 4.0". CC BY 4.0 sets this condition only for sharing with others. If you only paste a prompt into your own instructions, you share nothing.
