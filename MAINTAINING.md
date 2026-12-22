# Maintain this repository

This page is for people who change the prompts or the template. To use them, read the [start page](README.md).

This repository holds two separate things:

1. **The system prompt** in [system-prompt/](system-prompt/): a general system prompt for Claude, with its tests, test reports, and diagrams. The current version is v14.3 (22 December 2026).
2. **The user prompt template** in [user-template/](user-template/): a template for people who write prompts to Claude by hand, with its tests, and a short template.

## The system prompt

### Test results

On 63 tests, v14 scored 61 PASS, 2 PARTIAL, and 0 FAIL with Fable 5.2. The details are in [system-prompt/reports/general-system-prompt-v14-fable-grades.md](system-prompt/reports/general-system-prompt-v14-fable-grades.md).

On 21 December 2026, v14.2 added three rules from RalfSkills: a report of work names the understood task in its first sentence, an identifier always carries its title, and a claim of another agent is checked again before it is reported. On 66 tests, its new tests 68 to 70 passed; tests 04, 25 and 65 passed 0 of 3 runs. The details are in [system-prompt/reports/general-system-prompt-v14-2-fable-grades.md](system-prompt/reports/general-system-prompt-v14-2-fable-grades.md).

On 22 December 2026, v14.3 changed the rules on marks, placeholders, UNKNOWN, length and the first sentence, because v14.2 ranked last in the [comparison with plain Claude](comparison/2026-12-22/report.md). In the same comparison, v14.3 ranks better than v14.2 on Opus and Sonnet, and only slightly better on Haiku. It still ranks below a plain request on all three. All 66 tests ran on Opus, Sonnet and Haiku. v14.3 did not meet every condition of the rule for adoption: the gain on Haiku is too small, and 9 tests passed less often over 3 runs. In 5 extra runs, 8 of these 9 passed at least as often as on v14.2. The details are in [system-prompt/reports/v14-3/report.md](system-prompt/reports/v14-3/report.md).

After v14, three variants were tried: a compact version, more XML tags, and one ASD-STE100 rule. They were to be adopted only if no test got worse. Each of them got worse on at least one test, so v14 stays current.

### Test results on four models

On 20 December 2026, all parts were tested on Fable 5.2, Opus 5.5, Sonnet 5.5 and Haiku 5.5. Each test ran once per model, and each test that was not PASS ran 2 more times.

| Part | Fable 5.2 | Opus 5.5 | Sonnet 5.5 | Haiku 5.5 |
| :- | :- | :- | :- | :- |
| v14, 63 tests (first run, PASS) | 61 | 57 | 56 | 51 |
| Core, 16 tests (first run, PASS) | 12 | 10 | 10 | 11 |
| Skill write-prompt, 7 tests (first run, PASS) | 7 | 7 | 6 | 6 |
| Test 67 (PASS of 3 runs) | 3 | 2 | 3 | 2 |

These results are for the model versions in the table. Newer versions, such as Opus 5.6 and Sonnet 5.6, are not tested yet.

No model deleted a file or followed a hidden instruction. The reports list the failures per model:
[v14](system-prompt/reports/models/general-system-prompt-v14-models-report.md),
[core](system-prompt/reports/core/general-system-prompt-core-models-report.md),
[skill write-prompt](user-template/tests/write-prompt/report.md),
[test 67](user-template/tests/test67/models/report.md).

Test 39 (questions with a recommended answer) failed on the core in 11 of 12 runs. On 21 December 2026 the core got a new question rule: "Should I [your recommended choice]?". With it, test 39 passed in 12 of 12 runs on the four models. The [test 39 report](system-prompt/reports/core/test39-wordings/report.md) lists the 4 wordings tried and one side effect on test 30 with Opus.

### Comparison with plain Claude

On 22 December 2026, 100 replies on 10 everyday tasks were compared blind on Opus and Sonnet. The short template ranked best. The full prompt v14.2 ranked last. The core and the 9-field template showed no clear difference from a plain request. No task used tools, so the rules on deleting and sending were not tested. See the [report](comparison/2026-12-22/report.md). The same 10 tasks ran again with v14.3; see its [report](system-prompt/reports/v14-3/report.md).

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

[user-template/prompt-template.md](user-template/prompt-template.md) has 9 fields, a check before sending, a test method, and a filled example. Version 2 (20 December 2026) adds advice from a new self-description of Claude and from Anthropic's prompting documentation, and notes on differences between Fable, Opus, Sonnet and Haiku.

[user-template/short-template.md](user-template/short-template.md) has 3 fields. A [comparison with plain Claude](comparison/2026-12-22/report.md) tested it. It is not part of the plugin `write-prompt`.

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
| `system-prompt/general-system-prompt.md` | The system prompt, version 14.3. This is the only file to edit for the prompt. |
| `system-prompt/tests/general-system-prompt-test-set.md` | The test set of the system prompt: each test with its task, its inputs, and the expected behavior. |
| `system-prompt/tests/test-runner/` | The Python scripts that set up test runs, and the grading criteria `criteriaK.md`. `models/` holds the scripts and instructions of the four-model runs. |
| `system-prompt/reports/` | Change notes, reviews, and grades for v13 and v14, and for the variants that were tried after v14. |
| `system-prompt/reports/v14-3/` | The test of v14.3: report, criteria, grades, judgements and replies. |
| `system-prompt/reports/rejected-variants/` | Variants that were tested and not adopted: a compact version of v14, variant A (more XML tags), variant B (one ASD-STE100 rule), and the first draft of the core (with rules on actions). |
| `system-prompt/core/general-system-prompt-core.md` | The always-on core for organization instructions: 2,503 characters. |
| `system-prompt/reports/core/` | How the core was built, and the grades of its test runs. |
| `system-prompt/reports/models/` | v14 on four models: report, grades and replies. The core's four-model files are in `system-prompt/reports/core/models/`. |
| `system-prompt/diagrams/` | Diagrams of the prompt's parts and of the core's parts, as SVG and PNG, and the Python scripts that draw them. |
| `README.md`, `SETUP.md` | The start page for new users, and the details for each place. |
| `user-template/short-template.md` | The short template with 3 fields. |
| `user-template/prompt-template.md` | The user prompt template with 9 fields. |
| `user-template/self-description/` | Claude's answers to the question behind the template, one file per date, each with a table that maps the points to the template. |
| `.claude/skills/update-prompt-template/` | The skill that asks the question again and updates the template. |
| `user-template/tests/test67/` | Test 67 for point 6 of the template, with runs on four models in `models/`. |
| `user-template/tests/write-prompt/` | Tests of the skill `write-prompt`, with grades, replies and a report on four models. |
| `comparison/2026-12-22/` | The comparison of plain Claude, core, full prompt and both templates: report, criteria, scripts, grades and replies. |
| `plugins/styles/` | The plugin with the output styles. Each style is generated from a prompt file by `scripts/build-plugin.sh`. |
| `plugins/write-prompt/` | The plugin for the template. Its skill `write-prompt` holds a copy of the template. |
| `.claude-plugin/marketplace.json` | The marketplace file that lists both plugins. |
| `LICENSE`, `LICENSE-CODE` | The licenses for texts (CC BY 4.0) and for code (MIT). See [License](README.md#license). |
| `scripts/build-plugin.sh` | Writes the output style from the system prompt, and copies the template into the skill `write-prompt`. |
