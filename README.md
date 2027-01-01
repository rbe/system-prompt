# Work well with Claude: start here

This repository gives you two things. A **short template** helps you write a good request, and the command `/request` fills it in with you. A **plugin for Claude Code** asks you before a command on your computer deletes or sends something, and keeps a copy before Claude changes a file that Git does not hold.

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

**For a large task, or a prompt that you use again and again,** copy the [full template](user-template/prompt-template.md) with 9 fields.

### Or let Claude check your request

With the plugin `write-prompt`, you need no form. Type `/request` before a normal request:

```
/request Write the invitation email for our workshop on 15 January.
```

Claude checks whether the goal, the material and the check are there. It asks only for what is missing, with a proposal that you can accept with "yes". Then it does the task. If nothing is missing, it starts at once.

Install it in your shell, then start a new session:

```sh
claude plugin marketplace add rbe/system-prompt
claude plugin install write-prompt@rbe-system-prompt
```

[SETUP.md](SETUP.md#let-claude-check-your-request) says how to use it in claude.ai and how to get only the finished prompt.

## 2. Try it

Take a task from this week and send it with the three fields. Six [examples](user-template/examples.md) show the same task with and without them, with Claude's real replies.

Then check the reply against your "Done when" line. If something is missing, **say what is wrong, why, and what you want.** In a [test on three models](user-template/tests/follow-up/report.md), such a message made the reply clearly better, and "Can you make it better?" did not. [Work with Claude's answer](user-template/work-with-the-answer.md) shows how to check a reply, how to correct it, and when to start again.

## 3. Optional: get asked before Claude deletes or sends

If you use Claude Code, run these two commands in your shell, then start a new session:

```sh
claude plugin marketplace add rbe/system-prompt
claude plugin install clear-and-careful@rbe-system-prompt
```

Claude Code then asks you before a command on your computer deletes or sends something. Before Claude changes a file that Git does not hold, the plugin saves a [copy](SETUP.md#copies-before-changes), without a question. In auto mode, the plugin asks only before deletions that Claude Code does not check itself. In cloud sessions, it asks [only if you switch that on](SETUP.md#questions-in-cloud-sessions). [SETUP.md](SETUP.md#questions-before-deleting-and-sending) explains this. To change the [options](SETUP.md#options), run `/plugin configure clear-and-careful@rbe-system-prompt` in a session.

**The system prompts of this repository are now text to copy.** No plugin applies them any more, because in the comparison the full prompt made everyday replies less useful than a plain request. If Claude works with your files, your mail, or other tools, they can still fit. [docs/](docs/README.md) holds them with their test results.

## More

- [Examples](user-template/examples.md): six tasks, each with and without the goal.
- [Work with Claude's answer](user-template/work-with-the-answer.md): check, correct, or start again.
- [docs/](docs/README.md): the full and the core system prompt, and a rule that makes Claude show its sources, as text to copy with their test results.
- [Local models](comparison/local-models.md): results for Gemma 4 and Qwen 3.8, and how to test a model on your own machine.
- [SETUP.md](SETUP.md): the plugins, their options and updates, and every place where a prompt works.
- [MAINTAINING.md](MAINTAINING.md): test results, how to change the prompts, and what each folder holds.

## License

- **Texts and images** are licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE). These are all Markdown files (the prompts, the template, the skill, the tests, and the reports) and the diagrams (SVG and PNG).
- **Code** is licensed under the [MIT License](LICENSE-CODE). Code is all Python, shell, JSON, and YAML files, and the Makefile.

You may use, change, and share both. If you publish a copy or a changed version of a text, name the source, for example: "General system prompt by rbe, https://github.com/rbe/system-prompt, licensed under CC BY 4.0". CC BY 4.0 sets this condition only for sharing with others. If you only paste a prompt into your own instructions, you share nothing.
