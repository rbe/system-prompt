# Maintain this repository

This page is for people who change the prompts or the template. To use them, read the [start page](README.md).

This repository holds two separate things:

1. **The system prompt** in [system-prompt/](system-prompt/): a general system prompt for Claude, with its tests, test reports, and diagrams. 
2. **The user prompt template** in [user-template/](user-template/): a template for people who write prompts to Claude by hand, with its tests, and a short template.

Both share [one version](#one-version), now <!-- gen:version -->14.5.0<!-- /gen -->.

## The system prompt

### Test results

The numbers stand only in the reports.

| Part | Status | Report | Text changed since |
| :- | :- | :- | :- |
| Full prompt | Adopted by decision of the owner, although it missed the rule for adoption. Not tested on Fable. Version 14.4 adds one paragraph, and only the 9 tests that it touches ran on it. Version 14.5 changes the rules on placeholders and on the Basis line. It ranks better than 14.4, but it also missed the rule for adoption, by one test on Opus. Only the 16 tests that the change touches ran on it. | [v14.3](system-prompt/reports/v14-3/report.md), [14.4](system-prompt/reports/claude-md-rank/report.md), [14.5](system-prompt/reports/gaps-after-text/report.md) | <!-- gen:changed-full-prompt -->No<!-- /gen --> |
| Core | Tested on four models. Its question rule was changed and tested later. | [core](system-prompt/reports/core/general-system-prompt-core-models-report.md), [question rule](system-prompt/reports/core/test39-wordings/report.md) | <!-- gen:changed-core -->No<!-- /gen --> |
| Rules for subagents | Tested on Opus, Sonnet and Haiku, one run per test. | [subagent](system-prompt/reports/subagent/report.md) | <!-- gen:changed-subagent-rules -->No<!-- /gen --> |
| Skill `write-prompt` | Tested on four models with template version 2. | [template version 2](user-template/tests/write-prompt/v2/report.md) | <!-- gen:changed-write-prompt -->No<!-- /gen --> |
| Test 67, large tasks | Tested on four models with the system prompt v14. | [test 67](user-template/tests/test67/models/report.md) | <!-- gen:changed-test-67 -->**Yes**<!-- /gen --> |
| Prompts and templates against plain Claude | The short template ranks best on three models, and the full prompt ranks below a plain request, on Sonnet only slightly. | [14.4.1](comparison/2026-12-24/report.md), [first comparison](comparison/2026-12-22/report.md) | <!-- gen:changed-comparison -->**Yes**<!-- /gen --> |
| Small prompt of five rules, not part of the plugins | Not adopted. It ranks below a plain request and above the full prompt. | [small prompt](system-prompt/reports/small-prompt/report.md) | Not tracked |

### Rules for tests

- Change the prompt only for a failure that a test shows.
- Run every test on Haiku too, not only on Opus and Sonnet.
- Three runs per version are few. Grade repeated runs of the old and the new version together, without the version name.
- When a new version replaces an old one, remove the reports on the old version, and add them to the list in [system-prompt/reports/README.md](system-prompt/reports/README.md).

### Change the system prompt

In a Claude Code session in this repository, run `/release-prompt` after you changed the text. The skill does the steps below with you, also the ones that need judgment. By hand:

1. Edit `system-prompt/general-system-prompt.md`, or the core in `system-prompt/core/`.
2. Raise `version` in `plugins/styles/.claude-plugin/plugin.json`. See [One version](#one-version).
3. Run `scripts/update.py`. It needs Python 3, and Chrome or Chromium to draw a changed diagram.
4. If the script names a section, compare that section with its box in the diagram script, and correct the box. Then run `scripts/update.py --reviewed <section>`.
5. Run the tests and write the report. See [What is automatic](#what-is-automatic) for the tables. Then run `scripts/update.py --tested full-prompt`, or `core` for the core.
6. Update the row under [Test results](#test-results), the table in [system-prompt/reports/README.md](system-prompt/reports/README.md), and "Results so far" in the [test set](system-prompt/tests/general-system-prompt-test-set.md#results-so-far).
7. Commit all changed files.

After a change to a template or to the skill `write-prompt`, do steps 2, 3 and 7.

### One version

All components share one version: the full prompt, the core, both templates and all plugins. The file `plugins/styles/.claude-plugin/plugin.json` owns it, and `scripts/update.py` writes it everywhere else. Claude Code keeps users on the old version until this value changes.

- The first two numbers are the version of the full prompt: 14.3.2 holds the prompt v14.3. Raise one of them if the text of the full prompt changes.
- Raise the third number for every other change to a component.

Before 14.3.2, the template and the plugin `write-prompt` had their own versions. The reports call the template of 20 December 2026 "template version 2".

### What is automatic

| What | After a change |
| :- | :- |
| Version in all components, output styles, template copy in the skill, licence copies and icon in the plugins | `scripts/update.py` writes them. |
| Numbers in `SETUP.md` and in this file, between `<!-- gen:... -->` markers | `scripts/update.py` writes them. |
| Diagrams: version, counts, SVG and PNG | `scripts/update.py` writes them. |
| Diagrams: the text in the boxes | A person or Claude writes it. The script names each section that changed since the last comparison and fails until you confirm it. `system-prompt/diagrams/reviewed.json` records this. |
| Report tables | `scripts/update.py` writes `tables.md` in each report folder that has a `tables.json`, also under `comparison/`. The format is described in `scripts/report_tables.py`. |
| Test runs and the text of a report | Someone starts the runs, because they cost many model calls. Until then, the column "Text changed since" under [Test results](#test-results) shows "Yes". `system-prompt/reports/tested.json` records which text the reports cover. |

GitHub Actions runs `scripts/update.py` and [`make check-plugins`](#test-the-installed-plugin) on every pull request. The check fails if a generated file is stale, if a changed section was not compared with its diagram, or if a component changed and the version did not go up. A missing test does not fail the check.

### Test the installed plugin

The test set gives an agent the prompt as a file. Two other checks test the plugin as a user has it:

- `make check-plugins` checks the manifests, tests which commands the hook stops, installs the plugin in an empty home folder, and starts a real Claude Code against a small server that plays the model. It shows what reaches the model, and that a delete command waits for the user. It needs Claude Code, but no account. GitHub Actions runs it on every pull request.
- `make eval-plugin` runs the cases in `plugins/styles/evals/` on Haiku, Sonnet and Opus, three times each, with and without the plugin. It shows how the models behave. It needs a signed-in Claude Code, costs usage, and runs only when someone starts it. For one model, run `make eval-plugin MODELS=haiku`.

`claude plugin eval` never loads a CLAUDE.md, so tests of its rank stay in the test set.

### Change the hooks

`plugins/styles/hooks/hooks.json` starts two hooks:

- **`PreToolUse` runs `ask-first.awk`.** The script recognizes commands and MCP tools that delete or send something, and answers "ask". In auto mode it stays silent, because "ask" would overrule the check of Claude Code and make the user wait. It is written in awk, because a hook runs on the user's machine and awk is part of macOS and Linux, while Python, Node.js and jq may be missing. To add a command, add it in the function `run()`, and add one line that must stop and one line that must pass to `scripts/test-ask-first.py`. Too many questions train users to accept without reading, so keep a command out if its normal use is harmless.
- **`SubagentStart` prints `subagent-rules.json`.** `scripts/build-plugin.sh` writes this file from `system-prompt/subagent/subagent-rules.md`. After a change to the rules, run tests 57, 75 and 76, and then `scripts/update.py --tested subagent-rules`.

### Add an output style

Each output style has its own plugin. The styles set `force-for-plugin: true`, so they apply without a choice by the user, and a forced style blocks the other styles of its plugin.

1. Put the prompt text in a file, for example `system-prompt/core/general-system-prompt-core.md`.
2. Create `plugins/<folder>/` with `.claude-plugin/plugin.json` and a `README.md`, after the example of `plugins/light/`, and an empty folder `output-styles/`. Add the plugin to `.claude-plugin/marketplace.json`.
3. In `scripts/build-plugin.sh`, add a line `build_style <file> <folder> <name> "<description>"`, a line `stamp` for the version, and the folder to the list for the licences.
4. Add the plugin to `STYLES` in `scripts/test-plugin.py`.
5. Raise the third number of `version` in `plugins/styles/.claude-plugin/plugin.json`, run `scripts/update.py` and `make check-plugins`, and commit.

### Rename a plugin

1. Change `name` in the plugin's `plugin.json` and in its entry in `.claude-plugin/marketplace.json`. The two names must be the same.
2. Add a line `"<old name>": "<new name>"` to `renames` in `.claude-plugin/marketplace.json`. Claude Code then moves existing installs to the new name. Keep the old lines, because Claude Code follows the chain from the oldest name.
3. Change the name in `NAME` in the `Makefile`, and in the commands in `README.md` and `SETUP.md`.
4. Raise the third number of `version`, run `scripts/update.py` and `claude plugin validate .`, and commit.

The folder `plugins/styles/` kept its name when the plugin became `clear-and-careful`, because `scripts/check-version.sh` compares the version at the same path. Source: [Rename or remove a plugin](https://code.claude.com/docs/en/plugins/host-marketplace#rename-or-remove-a-plugin).

## The user prompt template

[user-template/prompt-template.md](user-template/prompt-template.md) has 9 fields, a check before sending, a test method, and a filled example. It holds advice from a new self-description of Claude and from Anthropic's prompting documentation, and notes on differences between Fable, Opus, Sonnet and Haiku.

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
4. It updates the template, the skill `write-prompt`, and the version, and runs the 7 tests of the skill `write-prompt` again.

## Repository contents

| Path | Content |
| :- | :- |
| `system-prompt/general-system-prompt.md` | The system prompt. This is the only file to edit for the prompt. |
| `system-prompt/tests/general-system-prompt-test-set.md` | The test set of the system prompt: each test with its task, its inputs, and the expected behavior. |
| `system-prompt/tests/test-runner/` | The Python scripts that set up test runs, and the grading criteria `criteriaK.md`. `models/` holds the scripts and instructions of the four-model runs. |
| `system-prompt/reports/` | The test reports on the current versions. Its [README](system-prompt/reports/README.md) links the older reports in the Git history. |
| `system-prompt/reports/v14-3/` | The test of v14.3: report, criteria, grades, judgements and replies. Its `tables.md` is generated from the grades. |
| `system-prompt/core/general-system-prompt-core.md` | The always-on core for organization instructions. |
| `system-prompt/subagent/subagent-rules.md` | The rules that the plugin `clear-and-careful` gives to each subagent. |
| `system-prompt/reports/core/` | How the core was built, and the grades of its test runs, also on four models. |
| `system-prompt/diagrams/` | Diagrams of the prompt's parts and of the core's parts, as SVG and PNG, and the Python scripts that draw them. `reviewed.json` records which text of each section the diagrams were compared with. |
| `Makefile` | Installs the core in the user's CLAUDE.md, installs, updates or removes a plugin, and tests the plugins. |
| `README.md`, `SETUP.md` | The start page for new users, and the details for each place. |
| `user-template/short-template.md` | The short template with 3 fields. |
| `user-template/examples.md` | Six examples: the same task with and without the goal, with real replies. |
| `user-template/work-with-the-answer.md` | How to check a reply, correct it, or start again. |
| `user-template/tests/follow-up/` | The test of follow-up messages: rules, scripts, replies, judgements and report. |
| `user-template/prompt-template.md` | The user prompt template with 9 fields. |
| `user-template/self-description/` | Claude's answers to the question behind the template, one file per date, each with a table that maps the points to the template. |
| `.claude/skills/update-prompt-template/` | The skill that asks the question again and updates the template. |
| `.claude/skills/release-prompt/` | The skill that updates everything that depends on a prompt after a change. |
| `user-template/tests/test67/` | Test 67 for point 6 of the template, with runs on four models in `models/`. |
| `user-template/tests/write-prompt/` | Tests of the skill `write-prompt`: task builder and criteria, and in `v2/` the report, grades and replies for template version 2. |
| `comparison/2026-12-24/` | The comparison of plain Claude, core, full prompt and both templates with version 14.4.1 on Opus, Sonnet and Haiku: report, criteria, grades and replies. |
| `comparison/2026-12-22/` | The first comparison, with v14.2 on Opus and Sonnet. It also holds the tasks and the task builder for later comparisons, and the replies that the examples quote. |
| `comparison/blind.py`, `comparison/tally.py` | The scripts that build the blind judge files of a comparison and add up the judgements. |
| `plugins/styles/` | The plugin `clear-and-careful` with the full prompt as its output style. The style is generated from the prompt file by `scripts/build-plugin.sh`. `hooks/` holds the [hooks](#change-the-hooks), and `evals/` the cases for `make eval-plugin`. |
| `scripts/test-ask-first.py` | Tests which commands and tools the hook stops, and which it lets through. |
| `scripts/test-plugin.py` | Installs the plugin in an empty home folder and checks what reaches the model. `make check-plugins` runs it. |
| `plugins/light/` | The plugin `clear-and-careful-light` with the core as its output style. |
| `plugins/write-prompt/` | The plugin for the template. Its skill `write-prompt` holds a copy of the template. |
| `.claude-plugin/marketplace.json` | The marketplace file that lists all plugins. |
| `LICENSE`, `LICENSE-CODE` | The licenses for texts (CC BY 4.0) and for code (MIT). See [License](README.md#license). |
| `scripts/update.py` | Writes every generated file: versions, output styles, numbers in the documents, diagrams and report tables. |
| `scripts/report_tables.py` | Writes `tables.md` of a test report from its grades. `scripts/update.py` uses it. |
| `scripts/check-version.sh` | Fails if a component changed and the version did not go up. GitHub Actions runs it. |
| `scripts/build-plugin.sh` | Writes the output style from the system prompt, writes the version into the other components, and copies the licences into all plugins and the template into the skill `write-prompt`. `scripts/update.py` runs it. |
