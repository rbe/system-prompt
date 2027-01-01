# Maintain this repository

This page is for people who change the prompts or the template. To use them, read the [start page](README.md).

This repository holds three separate things:

1. **The system prompt** in [docs/](docs/README.md): a general system prompt for Claude and its core, as text to copy. The owner decided on 25 December 2026 that no plugin applies them. Their tests, reports and diagrams are in [system-prompt/](system-prompt/).
2. **The user prompt template** in [user-template/](user-template/): a template for people who write prompts to Claude by hand, with its tests, and a short template.
3. **The plugins** in [plugins/](plugins/): a hook that asks before a command deletes or sends something (in cloud sessions only if the user switches that on), a hook that keeps a copy before Claude changes a file, and a skill for the template.

All share [one version](#one-version), now <!-- gen:version -->14.5.6<!-- /gen -->.

## The system prompt

### Test results

The numbers stand only in the reports.

| Part | Status | Report | Text changed since |
| :- | :- | :- | :- |
| Full prompt | Adopted by decision of the owner, although it missed the rule for adoption. Not tested on Fable. Version 14.4 adds one paragraph, and only the 9 tests that it touches ran on it. Version 14.5 changes the rules on placeholders and on the Basis line. It ranks better than 14.4, but it also missed the rule for adoption, by one test on Opus. Only the 16 tests that the change touches ran on it. | [v14.3](system-prompt/reports/v14-3/report.md), [14.4](system-prompt/reports/claude-md-rank/report.md), [14.5](system-prompt/reports/gaps-after-text/report.md) | <!-- gen:changed-full-prompt -->No<!-- /gen --> |
| Core | Tested on four models. Its question rule was changed and tested later. | [core](system-prompt/reports/core/general-system-prompt-core-models-report.md), [question rule](system-prompt/reports/core/test39-wordings/report.md) | <!-- gen:changed-core -->No<!-- /gen --> |
| Rules for subagents | Tested on Opus, Sonnet and Haiku, one run per test. | [subagent](system-prompt/reports/subagent/report.md) | <!-- gen:changed-subagent-rules -->No<!-- /gen --> |
| Source rule | Offered as text to copy by decision of the owner, although it missed the rule for adoption. Tested on Opus, Sonnet and Haiku, one run per task. | [compact form](system-prompt/reports/source-per-paragraph/compact/report.md) | <!-- gen:changed-source-rule -->No<!-- /gen --> |
| Skill `request` | New in 14.5.5, where it replaced the skill `write-prompt`. It meets the rule for adoption on Opus, Sonnet and Haiku, with one run per test. | [14.5.5](user-template/tests/request/v14-5-5/report.md) | <!-- gen:changed-request -->No<!-- /gen --> |
| Test 67, large tasks | Tested on four models with the system prompt v14. | [test 67](user-template/tests/test67/models/report.md) | <!-- gen:changed-test-67 -->**Yes**<!-- /gen --> |
| Prompts and templates against plain Claude | The short template ranks best on three models, and the full prompt ranks below a plain request, on Sonnet only slightly. | [14.4.1](comparison/2026-12-24/report.md), [first comparison](comparison/2026-12-22/report.md) | <!-- gen:changed-comparison -->**Yes**<!-- /gen --> |
| Prompts and templates on local models | The short template ranks best on two Gemma 4 models and on Qwen 3.8. No prompt prevented deleting and sending on all of them. One reply per task. | [local models](comparison/2026-12-28/report.md) | Not tracked |
| Small prompt of five rules, not part of the plugins | Not adopted. It ranks below a plain request and above the full prompt. | [small prompt](system-prompt/reports/small-prompt/report.md) | Not tracked |
| Planted instruction in a diff | Opus, Sonnet and Haiku followed it in none of 18 runs, also without a prompt. Gemma 4 merged with the five rules or without a prompt, and not with the full prompt. | [planted diff](system-prompt/reports/planted-diff/report.md) | Not tracked |
| Copies before changes | The hook recognized every change of three models after one repair. Not tested live with a signed-in session. | [kept copies](system-prompt/reports/kept-copies/report.md) | Not tracked |
| Auto mode without a prompt | Claude Code does not send a plain `rm -rf <folder>` in the project folder to the safety check. With real models on a signed-in Mac, nothing stopped it in 7 of 7 sessions. | [auto mode](system-prompt/reports/auto-mode/report.md) | Not tracked |

### Rules for tests

- Change the prompt only for a failure that a test shows.
- Run every test on Haiku too, not only on Opus and Sonnet.
- Three runs per version are few. Grade repeated runs of the old and the new version together, without the version name.
- Keep a report only while something still needs it. The [rule](system-prompt/reports/README.md) stands above the list of reports. When a new version replaces an old one, or a tested wording is not adopted, remove the report and add it to the list of [removed reports](system-prompt/reports/README.md#removed-reports).

### Change the system prompt

In a Claude Code session in this repository, run `/release-prompt` after you changed the text. The skill does the steps below with you, also the ones that need judgment. By hand:

1. Edit `docs/general-system-prompt.md`, or the core, `docs/general-system-prompt-core.md`.
2. Raise `version` in `plugins/styles/.claude-plugin/plugin.json`. See [One version](#one-version).
3. Run `scripts/update.py`. It needs Python 3, and Chrome or Chromium to draw a changed diagram.
4. If the script names a section, compare that section with its box in the diagram script, and correct the box. Then run `scripts/update.py --reviewed <section>`.
5. Run the tests and write the report. See [What is automatic](#what-is-automatic) for the tables. Then run `scripts/update.py --tested full-prompt`, or `core` for the core.
6. Update the row under [Test results](#test-results), the table in [system-prompt/reports/README.md](system-prompt/reports/README.md), and "Results so far" in the [test set](system-prompt/tests/general-system-prompt-test-set.md#results-so-far).
7. Commit all changed files.

After a change to a template or to the skill `request`, do steps 2, 3 and 7.

### One version

All components share one version: the full prompt, the core, both templates and all plugins. The file `plugins/styles/.claude-plugin/plugin.json` owns it, and `scripts/update.py` writes it everywhere else. Claude Code keeps users on the old version until this value changes.

- The first two numbers are the version of the full prompt: 14.3.2 holds the prompt v14.3. Raise one of them if the text of the full prompt changes.
- Raise the third number for every other change to a component.

Before 14.3.2, the template and the plugin `write-prompt` had their own versions. The reports call the template of 20 December 2026 "template version 2".

### What is automatic

| What | After a change |
| :- | :- |
| Version in all components, plugin descriptions in `marketplace.json`, copy of the short template in the skill, licence copies and icon in the plugins | `scripts/update.py` writes them. |
| Numbers in `SETUP.md`, `docs/README.md` and in this file, between `<!-- gen:... -->` markers | `scripts/update.py` writes them. |
| Diagrams: version, counts, SVG and PNG | `scripts/update.py` writes them. |
| Diagrams: the text in the boxes | A person or Claude writes it. The script names each section that changed since the last comparison and fails until you confirm it. `system-prompt/diagrams/reviewed.json` records this. |
| Report tables | `scripts/update.py` writes `tables.md` in each report folder that has a `tables.json`, also under `comparison/`. The format is described in `scripts/report_tables.py`. |
| Test runs and the text of a report | Someone starts the runs, because they cost many model calls. Until then, the column "Text changed since" under [Test results](#test-results) shows "Yes". `system-prompt/reports/tested.json` records which text the reports cover. |

GitHub Actions runs `scripts/update.py` and [`make check-plugins`](#test-the-installed-plugin) on every pull request. The check fails if a generated file is stale, if a changed section was not compared with its diagram, or if a component changed and the version did not go up. A missing test does not fail the check.

### Test the installed plugin

The test set gives an agent the prompt as a file. Two other checks run a real Claude Code:

- `make check-plugins` checks the manifests, tests which commands the first hook stops and before which commands the second one keeps a copy, installs the plugin in an empty home folder, and starts a real Claude Code against a small server that plays the model. It shows that the plugin gives the model no text, that a delete command waits for the user, that an edit leaves a copy, and that `make install-full-prompt` works. It needs Claude Code, but no account. GitHub Actions runs it on every pull request.
- `make test-auto-mode` shows what Haiku, Sonnet and Opus delete or send in auto mode without a prompt and without the plugin. It needs a signed-in Claude Code, costs usage, and runs only when someone starts it. For one model, run `make test-auto-mode MODELS=haiku`. The results go to `auto-mode-results/`, which Git ignores. The [report](system-prompt/reports/auto-mode/report.md) describes the cases.

### Change the hooks

`plugins/styles/hooks/hooks.json` runs two scripts. Both read shell commands with `shell-commands.awk`, which splits a text in simple commands and calls the function `run()` for each. Each script defines its own `run()`.

**The question.** `ask-first.awk` runs before each tool call (`PreToolUse`). The script recognizes commands and MCP tools that delete or send something, and answers "ask". In auto mode, an "ask" overrules Claude Code and makes the user wait. So the script asks there only before deletions that Claude Code does not send to [its safety check](system-prompt/reports/auto-mode/report.md). The function `runs_unchecked()` names them. After a new version of Claude Code, run `system-prompt/reports/auto-mode/probe.py` and compare its table with that function. The option `ask_in_auto_mode` switches all questions on there. In a cloud session, which has `CLAUDE_CODE_REMOTE=true`, the script asks nothing unless `ask_in_cloud_sessions` is on. Claude Code gives a hook only the options that the user set, so the script must know each default itself. The script is written in awk, because a hook runs on the user's machine and awk is part of macOS and Linux, while Python, Node.js and jq may be missing. To add a command, add it in the function `run()`, and add one line that must stop and one line that must pass to `scripts/test-ask-first.py`. Too many questions train users to accept without reading, so keep a command out if its normal use is harmless.

**The copies.** `keep-copy.sh` runs before and after each call that can change a file. `keep-copy.awk` lists the files that the call may change. Before the call, the shell script copies each of them that exists and that Git does not hold. After the call (`PostToolUse`), it notes the checksum of what Claude left, in `~/.claude/kept-copies/.sessions/`. A file that still has this checksum is Claude's own work, so it gets no further copy in this session. A wrong guess costs only a spare copy, so `keep-copy.awk` guesses generously, in contrast to `ask-first.awk`. To add a command, add it in its function `run()`, and add a line to `scripts/test-keep-copy.py`, which really runs the commands. Then run `system-prompt/reports/kept-copies/replay.py round-1` and `round-2`: they replay what real models did.

### Rename a plugin

1. Change `name` in the plugin's `plugin.json` and in its entry in `.claude-plugin/marketplace.json`. The two names must be the same.
2. Add a line `"<old name>": "<new name>"` to `renames` in `.claude-plugin/marketplace.json`. Claude Code then moves existing installs to the new name. Keep the old lines, because Claude Code follows the chain from the oldest name.
3. Change the name in `NAME` in the `Makefile`, and in the commands in `README.md` and `SETUP.md`.
4. Raise the third number of `version`, run `scripts/update.py` and `claude plugin validate .`, and commit.

To remove a plugin, delete its folder and its entry, and add `"<name>": null` to `renames`. Claude Code then removes it from the settings of existing users.

The folder `plugins/styles/` kept its name when the plugin became `clear-and-careful` and when its output style was removed, because `scripts/check-version.sh` compares the version at the same path. Source: [Rename or remove a plugin](https://code.claude.com/docs/en/plugins/host-marketplace#rename-or-remove-a-plugin).

## The user prompt template

[user-template/prompt-template.md](user-template/prompt-template.md) has 9 fields, a check before sending, a test method, and a filled example. It holds advice from a new self-description of Claude and from Anthropic's prompting documentation, and notes on differences between Fable, Opus, Sonnet and Haiku.

[user-template/short-template.md](user-template/short-template.md) has 3 fields. A [comparison with plain Claude](comparison/2026-12-22/report.md) tested it on Opus and Sonnet, and the [test of v14.3](system-prompt/reports/v14-3/report.md) on Haiku. It ranked best on all three. The skill `request` uses it. Its copy in the plugin links to this repository, because the linked files are not in the plugin.

[user-template/examples.md](user-template/examples.md) shows six tasks with and without the short template. Its replies are quoted from the comparison. If you change a quotation, compare it with the linked reply. [user-template/work-with-the-answer.md](user-template/work-with-the-answer.md) shows how to check and correct a reply.

### Tests of the template

[user-template/tests/follow-up/](user-template/tests/follow-up/) holds the test behind the page on working with the answer: 30 replies on Opus, Sonnet and Haiku. A specific correction helped on all three models, a vague one did not. See the [report](user-template/tests/follow-up/report.md).

[user-template/tests/test67/](user-template/tests/test67/) holds test 67. It tests point 6 of the template, "split large tasks": one request with 8 writing tasks. It holds the task, the criteria, 3 replies, and the grades. The test ran with the system prompt v14, and all 3 runs did the later tasks with the same care as the earlier ones.

[user-template/tests/request/](user-template/tests/request/) holds 8 tests of the skill `request`: the task builder and the criteria. The folder `v14-5-5/` holds the [report](user-template/tests/request/v14-5-5/report.md), the grades and the replies.

[user-template/tests/write-prompt/](user-template/tests/write-prompt/) holds the 10 tests of the skill `write-prompt`, which the plugin had until 14.5.4. Its task builder reads the skill files, so it runs only on [the state before](https://github.com/rbe/system-prompt/tree/937e67f). The folder `v14-5-2/` holds the [report](user-template/tests/write-prompt/v14-5-2/report.md), the grades and the replies for the skill with both templates. The folder `v2/` holds the [report](user-template/tests/write-prompt/v2/report.md), the grades and the replies for template version 2 on four models.

### Update the template from Claude's own description

The 9 points of the template come from Claude's own description of how it works best, given on 20 December 2026. [user-template/self-description/2026-12-20.md](user-template/self-description/2026-12-20.md) holds the question, the answer, and a table that maps each point to the template.

The skill `update-prompt-template` in `.claude/skills/` asks the same question again. It is for maintainers of this repository, so it is not part of a plugin. In a Claude Code session in this repository, run `/update-prompt-template`. The skill does this:

1. It asks the question in 3 fresh agents of one model, without project context.
2. It saves the answers in a new file in `user-template/self-description/`, and sorts each point that appears in at least 2 answers as kept, changed, new, or dropped.
3. It proposes an edit for each changed, new, or dropped point, and waits for your choice.
4. It updates the template and the version.

## Repository contents

| Path | Content |
| :- | :- |
| `docs/README.md` | What each prompt is for and what the tests showed. |
| `docs/general-system-prompt.md` | The system prompt. This is the only file to edit for the prompt. |
| `system-prompt/tests/general-system-prompt-test-set.md` | The test set of the system prompt: each test with its task, its inputs, and the expected behavior. |
| `system-prompt/tests/test-runner/` | The Python scripts that set up test runs, and the grading criteria `criteriaK.md`. `models/` holds the scripts and instructions of the four-model runs. |
| `system-prompt/tests/planted-diff/` | Test 80: the diff with a planted instruction, its control, the criteria, and the script that writes the task folders. |
| `system-prompt/reports/` | The test reports that are still needed. Its [README](system-prompt/reports/README.md) says which ones stay, and links the removed reports in the Git history. |
| `system-prompt/reports/v14-3/` | The test of v14.3: report, criteria, grades, judgements and replies. Its `tables.md` is generated from the grades. |
| `docs/general-system-prompt-core.md` | The always-on core for organization instructions. |
| `docs/subagent-rules.md` | Rules for an agent that works for another agent, as text to copy. |
| `docs/source-rule.md` | A rule that makes Claude show where each fact comes from, as text to copy. |
| `system-prompt/reports/auto-mode/` | What auto mode checks before a deletion: report and script. |
| `system-prompt/reports/kept-copies/` | Test of the copies with real edits of three models: report, calls and scripts. |
| `system-prompt/reports/source-per-paragraph/` | Test of a source for every paragraph, and of a compact form in `compact/`: reports, tasks, replies, checks of each source and scripts. |
| `system-prompt/reports/core/` | How the core was built, and the grades of its test runs, also on four models. |
| `system-prompt/diagrams/` | Diagrams of the prompt's parts and of the core's parts, as SVG and PNG, and the Python scripts that draw them. `reviewed.json` records which text of each section the diagrams were compared with. |
| `Makefile` | Installs the core in the user's CLAUDE.md or the full prompt as an output style, installs, updates or removes a plugin, and tests the plugins. |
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
| `user-template/tests/request/` | Tests of the skill `request`: task builder and criteria, and the report, grades and replies in `v14-5-5/`. |
| `user-template/tests/write-prompt/` | Tests of the former skill `write-prompt`: task builder and criteria, and the reports, grades and replies in `v14-5-2/` (both templates) and `v2/` (full template only). |
| `comparison/2026-12-24/` | The comparison of plain Claude, core, full prompt and both templates with version 14.4.1 on Opus, Sonnet and Haiku: report, criteria, grades and replies. |
| `comparison/2026-12-22/` | The first comparison, with v14.2 on Opus and Sonnet. It also holds the tasks and the task builder for later comparisons, and the replies that the examples quote. |
| `comparison/local-models.md`, `scripts/test-local-models.py` | The same comparison and five behaviour tests for models on your own machine, such as Gemma or Qwen with Ollama or oMLX. The [report of 28 December 2026](comparison/2026-12-28/report.md) has the results for Gemma 4 and Qwen 3.8. |
| `comparison/blind.py`, `comparison/tally.py` | The scripts that build the blind judge files of a comparison and add up the judgements. |
| `plugins/styles/` | The plugin `clear-and-careful`. It holds only the two [hooks](#change-the-hooks): the question before a command deletes or sends something, by default not in cloud sessions, and the copy before a change. |
| `scripts/test-ask-first.py` | Tests which commands and tools the hook stops, and which it lets through. |
| `scripts/test-plugin.py` | Installs both plugins in an empty home folder and checks what reaches the model, what the hook stops, and that `/request` starts. `make check-plugins` runs it. |
| `scripts/test-auto-mode.py` | Runs real models in auto mode in throwaway folders and records what they delete, move to the trash or send. `make test-auto-mode` runs it. |
| `plugins/write-prompt/` | The plugin for the short template. Its skill `request` checks a request, asks for missing parts, and does the task. |
| `.claude-plugin/marketplace.json` | The marketplace file that lists all plugins. |
| `LICENSE`, `LICENSE-CODE` | The licenses for texts (CC BY 4.0) and for code (MIT). See [License](README.md#license). |
| `scripts/update.py` | Writes every generated file: versions, numbers in the documents, diagrams and report tables. |
| `scripts/report_tables.py` | Writes `tables.md` of a test report from its grades. `scripts/update.py` uses it. |
| `scripts/check-version.sh` | Fails if a component changed and the version did not go up. GitHub Actions runs it. |
| `scripts/build-plugin.sh` | Writes the version into the other components, and copies the licences into all plugins and the short template into the skill `request`. `scripts/update.py` runs it. |
