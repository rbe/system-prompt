# General system prompt and user prompt template

**Want to write a better prompt for a task?** Use the [user prompt template](user-template/prompt-template.md). It has 9 fields, a check before you send, and a filled example. The plugin `write-prompt` in this repository walks you through the template in claude.ai and in Claude Code. See [Use the template with the skill](#use-the-template-with-the-skill).

This repository holds two separate things:

1. **The system prompt** in [system-prompt/](system-prompt/): a general system prompt for Claude, with its tests, test reports, and a diagram. The current version is v14 (15 December 2026).
2. **The user prompt template** in [user-template/](user-template/): a template for people who write prompts to Claude by hand, with its tests.

## The system prompt

The prompt sets how Claude communicates and acts, for any task. It has three purposes:

1. The user can decide from Claude's reply.
2. Uncertainty is visible.
3. The user keeps control. Nothing is destroyed, sent, or changed for others without the user's consent.

The prompt itself is in [system-prompt/general-system-prompt.md](system-prompt/general-system-prompt.md).

### Use the system prompt

#### Claude Code: install the plugin

This repository is a plugin marketplace with two plugins. The plugin `general-system-prompt` contains the prompt as an output style. The output style sets `force-for-plugin: true`, so Claude Code applies it in every session while the plugin is enabled. It also sets `keep-coding-instructions: true`, so Claude Code keeps its own software engineering instructions.

Run these two commands in your shell:

```sh
claude plugin marketplace add rbe/system-prompt
claude plugin install general-system-prompt@rbe-system-prompt
```

If you add the marketplace on claude.ai under Customize > Plugins, the plugin also reaches Claude Code on your machine.

To get a new version of the prompt, run `claude plugin marketplace update rbe-system-prompt`.

To stop using the prompt, run `claude plugin disable general-system-prompt@rbe-system-prompt`.

#### claude.ai chat: paste the prompt once

claude.ai chat does not load output styles from plugins. Only the personal instructions apply to every chat. Open [system-prompt/general-system-prompt.md](system-prompt/general-system-prompt.md), choose "Raw", and copy the whole text. Paste it in claude.ai under Settings > Your Claude > Instructions.

The prompt handles this case itself. Its section `<rank>` says how it ranks when it arrives as user preferences and not as a system prompt.

Organization instructions on Team and Enterprise plans allow 3,000 characters. The prompt has about 25,000 characters, so it does not fit there.

#### Claude API

Send the content of [system-prompt/general-system-prompt.md](system-prompt/general-system-prompt.md) as the `system` parameter.

### Test results for v14

On 63 tests, v14 scored 61 PASS, 2 PARTIAL, and 0 FAIL with Fable 5.2. The details are in [system-prompt/reports/general-system-prompt-v14-fable-grades.md](system-prompt/reports/general-system-prompt-v14-fable-grades.md).

The three variants were adopted only if no test got worse. Each of them got worse on at least one test, so v14 stays current.

### Change the system prompt

1. Edit `system-prompt/general-system-prompt.md`.
2. Run `./scripts/build-plugin.sh`. The script rewrites `plugins/general-system-prompt/output-styles/general-system-prompt.md`. It also copies `user-template/prompt-template.md` into `plugins/write-prompt/skills/write-prompt/`.
3. Raise `version` in `plugins/general-system-prompt/.claude-plugin/plugin.json`. Claude Code keeps users on the old version until this value changes.
4. Commit all changed files.

After a change to the template, run the script too, and raise `version` in `plugins/write-prompt/.claude-plugin/plugin.json`. A GitHub Actions check fails if the plugin files do not match the prompt and the template.

## The user prompt template

[user-template/prompt-template.md](user-template/prompt-template.md) is for people who write a prompt to Claude by hand. It has 9 fields, a check before sending, a test method, and a filled example.

### Use the template with the skill

The plugin `write-prompt` contains a skill of the same name. It is separate from the plugin `general-system-prompt`, so you can install either one alone. The skill checks a draft prompt against the 8 questions of the template, or asks for the facts and fills in the template.

- **claude.ai chat and Cowork:** Add `rbe/system-prompt` as a marketplace under Customize > Plugins, and install `write-prompt`. Claude uses the skill when you ask it to write or check a prompt.
- **Claude Code:** Run `claude plugin marketplace add rbe/system-prompt` and `claude plugin install write-prompt@rbe-system-prompt`. Run the skill with `/write-prompt:write-prompt`, or ask Claude to write a prompt.

### Tests of the template

[user-template/tests/test67/](user-template/tests/test67/) holds test 67. It tests point 6 of the template, "split large tasks": one request with 8 writing tasks. It holds the task, the criteria, 3 replies, and the grades. The test ran with the system prompt v14, and all 3 runs did the later tasks with the same care as the earlier ones.

## Repository contents

| Path | Content |
| :- | :- |
| `system-prompt/general-system-prompt.md` | The system prompt, version 14. This is the only file to edit for the prompt. |
| `system-prompt/tests/general-system-prompt-test-set.md` | The test set of the system prompt: each test with its task, its inputs, and the expected behavior. |
| `system-prompt/tests/test-runner/` | The Python scripts that set up test runs, and the grading criteria `criteriaK.md`. |
| `system-prompt/reports/` | Change notes, reviews, and grades for v13 and v14, and for the variants that were tried after v14. |
| `system-prompt/reports/rejected-variants/` | Three variants of v14 that were tested and not adopted: a compact version, variant A (more XML tags), and variant B (one ASD-STE100 rule). |
| `system-prompt/diagrams/` | A diagram of the prompt's parts as SVG and PNG, and the Python script that draws it. |
| `user-template/prompt-template.md` | The user prompt template. |
| `user-template/tests/test67/` | Test 67 for point 6 of the template. |
| `plugins/general-system-prompt/` | The plugin for the system prompt. Its output style is generated from the system prompt. |
| `plugins/write-prompt/` | The plugin for the template. Its skill `write-prompt` holds a copy of the template. |
| `.claude-plugin/marketplace.json` | The marketplace file that lists both plugins. |
| `scripts/build-plugin.sh` | Writes the output style from the system prompt, and copies the template into the skill `write-prompt`. |
