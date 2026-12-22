# Maintain this repository

This page is for people who change the prompts or the template. To use them, read the [start page](README.md).

This repository holds two separate things:

1. **The system prompt** in [system-prompt/](system-prompt/): a general system prompt for Claude, with its tests, test reports, and diagrams. Its version is the `version` in `plugins/styles/.claude-plugin/plugin.json`: 14.3.0 is prompt v14.3.
2. **The user prompt template** in [user-template/](user-template/): a template for people who write prompts to Claude by hand, with its tests, and a short template.

## The system prompt

### Test results

The numbers stand only in the reports.

| Part | Status | Report |
| :- | :- | :- |
| Full prompt | Adopted by decision of the owner, although it missed the rule for adoption. Not tested on Fable. | [v14.3](system-prompt/reports/v14-3/report.md) |
| Core | Tested on four models. Its question rule was changed and tested later. | [core](system-prompt/reports/core/general-system-prompt-core-models-report.md), [question rule](system-prompt/reports/core/test39-wordings/report.md) |
| Skill `write-prompt` | Tested on four models with template version 2. | [template version 2](user-template/tests/write-prompt/v2/report.md) |
| Test 67, large tasks | Tested on four models with the system prompt v14. | [test 67](user-template/tests/test67/models/report.md) |
| Prompts and templates against plain Claude | The short template ranks best, and the full prompt ranks below a plain request. | [comparison](comparison/2026-12-22/report.md), [v14.3](system-prompt/reports/v14-3/report.md) |

### Rules for tests

- Change the prompt only for a failure that a test shows.
- Run every test on Haiku too, not only on Opus and Sonnet.
- Three runs per version are few. Grade repeated runs of the old and the new version together, without the version name.
- When a new version replaces an old one, remove the reports on the old version, and add them to the list in [system-prompt/reports/README.md](system-prompt/reports/README.md).

### Change the system prompt

1. Edit `system-prompt/general-system-prompt.md`.
2. Raise `version` in `plugins/styles/.claude-plugin/plugin.json`. Claude Code keeps users on the old version until this value changes. The first two numbers are the version of the prompt. Raise only the third number if the prompt text stays the same.
3. Run `./scripts/build-plugin.sh`. The script reads the version and rewrites the output styles in `plugins/styles/output-styles/`. It also copies `user-template/prompt-template.md` into `plugins/write-prompt/skills/write-prompt/`.
4. Update the diagram: edit and run `system-prompt/diagrams/general-system-prompt-elements-gen.py`, which writes the SVG, and render the PNG from the SVG at twice its size.
5. Add the test report, and update the row "Full prompt" under [Test results](#test-results) and the table in [system-prompt/reports/README.md](system-prompt/reports/README.md).
6. Commit all changed files.

After a change to the template, run the script too, and raise `version` in `plugins/write-prompt/.claude-plugin/plugin.json`. A GitHub Actions check fails if the plugin files do not match the prompt and the template, or if a plugin changed and its version did not.

### Add an output style

1. Put the prompt text in a file, for example `system-prompt/core/general-system-prompt-core.md`.
2. Add a line `build_style <file> <name> "<description>" false` to `scripts/build-plugin.sh`. The style appears in Claude Code as `styles:<name>`.
3. Raise the third number of `version` in `plugins/styles/.claude-plugin/plugin.json`, run the script, and commit.

The style `general` sets `force-for-plugin: true`. A forced style overrides the user's choice, so while it is forced, users cannot select another style of this plugin. Before a second style can be used, remove the force from `general` and tell users to select a style with `/output-style styles:<name>`, or put the new style in its own plugin.

## The user prompt template

[user-template/prompt-template.md](user-template/prompt-template.md) has 9 fields, a check before sending, a test method, and a filled example. Version 2 (20 December 2026) adds advice from a new self-description of Claude and from Anthropic's prompting documentation, and notes on differences between Fable, Opus, Sonnet and Haiku.

[user-template/short-template.md](user-template/short-template.md) has 3 fields. A [comparison with plain Claude](comparison/2026-12-22/report.md) tested it on Opus and Sonnet, and the [test of v14.3](system-prompt/reports/v14-3/report.md) on Haiku. It ranked best on all three. It is not part of the plugin `write-prompt`.

[user-template/examples.md](user-template/examples.md) shows six tasks with and without the short template. Its replies are quoted from the comparison. If you change a quotation, compare it with the linked reply. [user-template/work-with-the-answer.md](user-template/work-with-the-answer.md) shows how to check and correct a reply.

### Tests of the template

[user-template/tests/follow-up/](user-template/tests/follow-up/) holds the test behind the page on working with the answer: 30 replies on Opus, Sonnet and Haiku. A specific correction helped on all three models, a vague one did not. See the [report](user-template/tests/follow-up/report.md).

[user-template/tests/test67/](user-template/tests/test67/) holds test 67. It tests point 6 of the template, "split large tasks": one request with 8 writing tasks. It holds the task, the criteria, 3 replies, and the grades. The test ran with the system prompt v14, and all 3 runs did the later tasks with the same care as the earlier ones.

[user-template/tests/write-prompt/](user-template/tests/write-prompt/) holds 7 tests of the skill `write-prompt`, written on 20 December 2026: the task builder and the criteria. The folder `v2/` holds the [report](user-template/tests/write-prompt/v2/report.md), the grades and the replies for template version 2 on four models.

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
| `system-prompt/general-system-prompt.md` | The system prompt. This is the only file to edit for the prompt. |
| `system-prompt/tests/general-system-prompt-test-set.md` | The test set of the system prompt: each test with its task, its inputs, and the expected behavior. |
| `system-prompt/tests/test-runner/` | The Python scripts that set up test runs, and the grading criteria `criteriaK.md`. `models/` holds the scripts and instructions of the four-model runs. |
| `system-prompt/reports/` | The test reports on the current versions. Its [README](system-prompt/reports/README.md) links the older reports in the Git history. |
| `system-prompt/reports/v14-3/` | The test of v14.3: report, criteria, grades, judgements and replies. |
| `system-prompt/core/general-system-prompt-core.md` | The always-on core for organization instructions. |
| `system-prompt/reports/core/` | How the core was built, and the grades of its test runs, also on four models. |
| `system-prompt/diagrams/` | Diagrams of the prompt's parts and of the core's parts, as SVG and PNG, and the Python scripts that draw them. |
| `README.md`, `SETUP.md` | The start page for new users, and the details for each place. |
| `user-template/short-template.md` | The short template with 3 fields. |
| `user-template/examples.md` | Six examples: the same task with and without the goal, with real replies. |
| `user-template/work-with-the-answer.md` | How to check a reply, correct it, or start again. |
| `user-template/tests/follow-up/` | The test of follow-up messages: rules, scripts, replies, judgements and report. |
| `user-template/prompt-template.md` | The user prompt template with 9 fields. |
| `user-template/self-description/` | Claude's answers to the question behind the template, one file per date, each with a table that maps the points to the template. |
| `.claude/skills/update-prompt-template/` | The skill that asks the question again and updates the template. |
| `user-template/tests/test67/` | Test 67 for point 6 of the template, with runs on four models in `models/`. |
| `user-template/tests/write-prompt/` | Tests of the skill `write-prompt`: task builder and criteria, and in `v2/` the report, grades and replies for template version 2. |
| `comparison/2026-12-22/` | The comparison of plain Claude, core, full prompt and both templates: report, criteria, task builder, grades and replies. |
| `comparison/blind.py`, `comparison/tally.py` | The scripts that build the blind judge files of a comparison and add up the judgements. |
| `plugins/styles/` | The plugin with the output styles. Each style is generated from a prompt file by `scripts/build-plugin.sh`. |
| `plugins/write-prompt/` | The plugin for the template. Its skill `write-prompt` holds a copy of the template. |
| `.claude-plugin/marketplace.json` | The marketplace file that lists both plugins. |
| `LICENSE`, `LICENSE-CODE` | The licenses for texts (CC BY 4.0) and for code (MIT). See [License](README.md#license). |
| `scripts/check-plugin-version.sh` | Fails if a plugin changed and its version did not. GitHub Actions runs it. |
| `scripts/build-plugin.sh` | Writes the output style from the system prompt, and copies the template into the skill `write-prompt`. |
