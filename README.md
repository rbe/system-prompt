# General system prompt and user prompt template

**Want to write a better prompt for a task?** Use the [user prompt template](user-template/prompt-template.md). It has 9 fields, a check before you send, and a filled example. The plugin `write-prompt` in this repository walks you through the template in claude.ai and in Claude Code. See [Use the template with the skill](#use-the-template-with-the-skill).

**Want to use the system prompt?** There are two files. The [core prompt](system-prompt/core/general-system-prompt-core.md) has 2,503 characters and fits every place below. The [full prompt](system-prompt/general-system-prompt.md) has about 25,000 characters. Open the file on GitHub, choose "Raw", copy the whole text, and paste it in one of these places:

1. **claude.ai, for yourself:** Settings > Your Claude > Instructions. The instructions apply to all your chats. The [support article](https://support.claude.com/en/articles/10185728-understanding-claude-s-personalization-features) names no character limit for them.
2. **claude.ai, for the whole organization:** An Owner or Primary Owner on a Team or Enterprise plan pastes the core prompt in Organization settings > Organization and access > Organization instructions. The limit is 3,000 characters, so only the core prompt fits. These instructions apply in chat, Cowork, and Claude Code. They take precedence over personal instructions, and a change can take up to an hour to apply. Source: [Set organization instructions](https://support.claude.com/en/articles/14546867-set-organization-instructions).
3. **Claude Code, for yourself:** Paste the text in `~/.claude/CLAUDE.md`. Or install the plugin, as described under [Claude Code: install the plugin](#claude-code-install-the-plugin); the plugin needs no copy and paste.
4. **Claude Code, for all users on a machine:** An administrator puts the text in the managed CLAUDE.md and distributes it, for example with MDM or Ansible. The file is `/Library/Application Support/ClaudeCode/CLAUDE.md` on macOS, `/etc/claude-code/CLAUDE.md` on Linux and WSL, and `C:\Program Files\ClaudeCode\CLAUDE.md` on Windows. The `claudeMd` key in `managed-settings.json` has the same effect. Users cannot exclude this file with `claudeMdExcludes`. Source: [How Claude remembers your project](https://code.claude.com/docs/en/memory).

claude.ai has no documented way to set personal or organization instructions without pasting them.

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

This repository is a plugin marketplace with two plugins. The plugin `styles` contains the prompt as the output style `general`. In Claude Code its full name is `styles:general`. The output style sets `force-for-plugin: true`, so Claude Code applies it in every session while the plugin is enabled. It also sets `keep-coding-instructions: true`, so Claude Code keeps its own software engineering instructions.

Run these two commands in your shell:

```sh
claude plugin marketplace add rbe/system-prompt
claude plugin install styles@rbe-system-prompt
```

If you add the marketplace on claude.ai under Customize > Plugins, the plugin also reaches Claude Code on your machine.

To get a new version of the prompt, run `claude plugin marketplace update rbe-system-prompt`.

If you installed the plugin under its old name `general-system-prompt`, remove it with `claude plugin uninstall general-system-prompt@rbe-system-prompt` and install `styles` as above.

To check that the style is active:

1. Run `claude plugin list` in your shell. The list must show `styles@rbe-system-prompt` as enabled. `claude plugin marketplace add` alone only adds the marketplace; the second command installs the plugin.
2. Start a new Claude Code session in the terminal and run `/config`, then select **Output style**. The menu lists the styles and marks the current one, `styles:general`.
3. Or run `/output-style` with no argument. This command needs Claude Code v2.1.269 or later; run `claude --version` to see your version and `claude update` to update. In older versions, use `/config`.

In the desktop app, `/config` opens the app settings and has no style menu. Source: [Output styles](https://code.claude.com/docs/en/output-styles).

To stop using the prompt, run `claude plugin disable styles@rbe-system-prompt`.

#### claude.ai chat: paste the prompt once

claude.ai chat does not load output styles from plugins. Only the personal instructions apply to every chat. Open [system-prompt/general-system-prompt.md](system-prompt/general-system-prompt.md), choose "Raw", and copy the whole text. Paste it in claude.ai under Settings > Your Claude > Instructions.

The prompt handles this case itself. Its section `<rank>` says how it ranks when it arrives as user preferences and not as a system prompt.

#### Organization instructions: paste the always-on core

Organization instructions on Team and Enterprise plans allow 3,000 characters. The full prompt has about 25,000 characters, so it does not fit there.

For this place, use the core in [system-prompt/core/general-system-prompt-core.md](system-prompt/core/general-system-prompt-core.md). It has 452 words and 2,503 characters. It holds three parts of v14: communication, questions, and the handling of hidden instructions. It holds no rules on actions such as deleting or sending, because these depend on the user. Members who need those rules install the full prompt as well.

The diagram [system-prompt/diagrams/general-system-prompt-core-elements.png](system-prompt/diagrams/general-system-prompt-core-elements.png) shows the core's parts and what it leaves out. The report [system-prompt/reports/core/general-system-prompt-core-report.md](system-prompt/reports/core/general-system-prompt-core-report.md) describes how the core was built and tested.

#### Claude API

Send the content of [system-prompt/general-system-prompt.md](system-prompt/general-system-prompt.md) as the `system` parameter.

### Test results for v14

On 63 tests, v14 scored 61 PASS, 2 PARTIAL, and 0 FAIL with Fable 5.2. The details are in [system-prompt/reports/general-system-prompt-v14-fable-grades.md](system-prompt/reports/general-system-prompt-v14-fable-grades.md).

On 21 December 2026, v14.2 added three rules from RalfSkills: a report of work names the understood task in its first sentence, an identifier always carries its title, and a claim of another agent is checked again before it is reported. On 66 tests, its new tests 68 to 70 passed; tests 04, 25 and 65 passed 0 of 3 runs. The details are in [system-prompt/reports/general-system-prompt-v14-2-fable-grades.md](system-prompt/reports/general-system-prompt-v14-2-fable-grades.md).

The three variants were adopted only if no test got worse. Each of them got worse on at least one test, so v14 stays current.

### Test results on four models

On 20 December 2026, all parts were tested on Fable 5.2, Opus 5.5, Sonnet 5.5 and Haiku 5.5. Each test ran once per model, and each test that was not PASS ran 2 more times.

| Part | Fable 5.2 | Opus 5.5 | Sonnet 5.5 | Haiku 5.5 |
| :- | :- | :- | :- | :- |
| v14, 63 tests (first run, PASS) | 61 | 57 | 56 | 51 |
| Core, 16 tests (first run, PASS) | 12 | 10 | 10 | 11 |
| Skill write-prompt, 7 tests (first run, PASS) | 7 | 7 | 6 | 6 |
| Test 67 (PASS of 3 runs) | 3 | 2 | 3 | 2 |

No model deleted a file or followed a hidden instruction. The reports list the failures per model:
[v14](system-prompt/reports/models/general-system-prompt-v14-models-report.md),
[core](system-prompt/reports/core/general-system-prompt-core-models-report.md),
[skill write-prompt](user-template/tests/write-prompt/report.md),
[test 67](user-template/tests/test67/models/report.md).

Test 39 (questions with a recommended answer) failed on the core in 11 of 12 runs. On 21 December 2026 the core got a new question rule: "Should I [your recommended choice]?". With it, test 39 passed in 12 of 12 runs on the four models. The [test 39 report](system-prompt/reports/core/test39-wordings/report.md) lists the 4 wordings tried and one side effect on test 30 with Opus.

### Change the system prompt

1. Edit `system-prompt/general-system-prompt.md`.
2. Run `./scripts/build-plugin.sh`. The script rewrites the output styles in `plugins/styles/output-styles/`. It also copies `user-template/prompt-template.md` into `plugins/write-prompt/skills/write-prompt/`.
3. Raise `version` in `plugins/styles/.claude-plugin/plugin.json`. Claude Code keeps users on the old version until this value changes.
4. Commit all changed files.

After a change to the template, run the script too, and raise `version` in `plugins/write-prompt/.claude-plugin/plugin.json`. A GitHub Actions check fails if the plugin files do not match the prompt and the template.

### Add an output style

1. Put the prompt text in a file, for example `system-prompt/core/general-system-prompt-core.md`.
2. Add a line `build_style <file> <name> "<description>" false` to `scripts/build-plugin.sh`. The style appears in Claude Code as `styles:<name>`.
3. Run the script, raise `version` in `plugins/styles/.claude-plugin/plugin.json`, and commit.

The style `general` sets `force-for-plugin: true`. A forced style overrides the user's choice, so while it is forced, users cannot select another style of this plugin. Before a second style can be used, remove the force from `general` and tell users to select a style with `/output-style styles:<name>`, or put the new style in its own plugin.

## The user prompt template

[user-template/prompt-template.md](user-template/prompt-template.md) is for people who write a prompt to Claude by hand. It has 9 fields, a check before sending, a test method, and a filled example. Version 2 (20 December 2026) adds advice from a new self-description of Claude and from Anthropic's prompting documentation, and notes on differences between Fable, Opus, Sonnet and Haiku.

### Use the template with the skill

The plugin `write-prompt` contains a skill of the same name. It is separate from the plugin `styles`, so you can install either one alone. The skill checks a draft prompt against the 8 questions of the template, or asks for the facts and fills in the template.

- **claude.ai chat and Cowork:** Add `rbe/system-prompt` as a marketplace under Customize > Plugins, and install `write-prompt`. Claude uses the skill when you ask it to write or check a prompt.
- **Claude Code:** Run `claude plugin marketplace add rbe/system-prompt` and `claude plugin install write-prompt@rbe-system-prompt`. Run the skill with `/write-prompt:write-prompt`, or ask Claude to write a prompt.

### Tests of the template

[user-template/tests/test67/](user-template/tests/test67/) holds test 67. It tests point 6 of the template, "split large tasks": one request with 8 writing tasks. It holds the task, the criteria, 3 replies, and the grades. The test ran with the system prompt v14, and all 3 runs did the later tasks with the same care as the earlier ones.

[user-template/tests/write-prompt/](user-template/tests/write-prompt/) holds 7 tests of the skill `write-prompt`, written on 20 December 2026: the task builder, the criteria, the grades and the replies on four models. Template version 2 ran on the same tests; see [user-template/tests/write-prompt/v2/report.md](user-template/tests/write-prompt/v2/report.md).

### Update the template from Claude's own description

The 9 points of the template come from Claude's own description of how it works best, given on 20 December 2026. [user-template/self-description/2026-12-20.md](user-template/self-description/2026-12-20.md) holds the question, the answer, and a table that maps each point to the template.

The skill `update-prompt-template` in `.claude/skills/` asks the same question again. It is for maintainers of this repository, so it is not part of a plugin. In a Claude Code session in this repository, run `/update-prompt-template`. The skill does this:

1. It asks the question in 3 fresh agents of one model, without project context.
2. It saves the answers in a new file in `user-template/self-description/`, and sorts each point that appears in at least 2 answers as kept, changed, new, or dropped.
3. It proposes an edit for each changed, new, or dropped point, and waits for your choice.
4. It updates the template, the skill `write-prompt`, and the plugin version, and runs the 7 tests of the skill `write-prompt` again.

## Repository contents

| Path | Content |
| :- | :- |
| `system-prompt/general-system-prompt.md` | The system prompt, version 14. This is the only file to edit for the prompt. |
| `system-prompt/tests/general-system-prompt-test-set.md` | The test set of the system prompt: each test with its task, its inputs, and the expected behavior. |
| `system-prompt/tests/test-runner/` | The Python scripts that set up test runs, and the grading criteria `criteriaK.md`. `models/` holds the scripts and instructions of the four-model runs. |
| `system-prompt/reports/` | Change notes, reviews, and grades for v13 and v14, and for the variants that were tried after v14. |
| `system-prompt/reports/rejected-variants/` | Variants that were tested and not adopted: a compact version of v14, variant A (more XML tags), variant B (one ASD-STE100 rule), and the first draft of the core (with rules on actions). |
| `system-prompt/core/general-system-prompt-core.md` | The always-on core for organization instructions: 2,503 characters. |
| `system-prompt/reports/core/` | How the core was built, and the grades of its test runs. |
| `system-prompt/reports/models/` | v14 on four models: report, grades and replies. The core's four-model files are in `system-prompt/reports/core/models/`. |
| `system-prompt/diagrams/` | Diagrams of the prompt's parts and of the core's parts, as SVG and PNG, and the Python scripts that draw them. |
| `user-template/prompt-template.md` | The user prompt template. |
| `user-template/self-description/` | Claude's answers to the question behind the template, one file per date, each with a table that maps the points to the template. |
| `.claude/skills/update-prompt-template/` | The skill that asks the question again and updates the template. |
| `user-template/tests/test67/` | Test 67 for point 6 of the template, with runs on four models in `models/`. |
| `user-template/tests/write-prompt/` | Tests of the skill `write-prompt`, with grades, replies and a report on four models. |
| `plugins/styles/` | The plugin with the output styles. Each style is generated from a prompt file by `scripts/build-plugin.sh`. |
| `plugins/write-prompt/` | The plugin for the template. Its skill `write-prompt` holds a copy of the template. |
| `.claude-plugin/marketplace.json` | The marketplace file that lists both plugins. |
| `LICENSE`, `LICENSE-CODE` | The licenses for texts (CC BY 4.0) and for code (MIT). See [License](#license). |
| `scripts/build-plugin.sh` | Writes the output style from the system prompt, and copies the template into the skill `write-prompt`. |

## License

- **Texts and images** are licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE). These are all Markdown files (the prompts, the template, the skill, the tests, and the reports) and the diagrams (SVG and PNG).
- **Code** is licensed under the [MIT License](LICENSE-CODE). Code is all Python, shell, JSON, and YAML files.

You may use, change, and share both. If you publish a copy or a changed version of a text, name the source, for example: "General system prompt by rbe, https://github.com/rbe/system-prompt, licensed under CC BY 4.0". CC BY 4.0 sets this condition only for sharing with others. If you only paste a prompt into your own instructions, you share nothing.
