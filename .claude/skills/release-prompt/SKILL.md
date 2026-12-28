---
name: release-prompt
description: Updates everything that depends on a prompt of this repository after its text changed - version, plugins, numbers in the documents, diagrams, test report. Use after any edit to the system prompt, the core or a template, or when scripts/update.py or its GitHub check fails.
---

# Update everything after a prompt change

`scripts/update.py` writes all files that a script can write. This skill adds the parts that need judgment: the diagram boxes, the tests and the report. `MAINTAINING.md` explains the background in "Change the system prompt".

Do not change the text of a prompt in this skill. If you find a fault in it, tell the person.

## Step 1: raise the version

1. Find what changed since the main branch: `git diff origin/main --stat`.
2. Raise `version` in `plugins/styles/.claude-plugin/plugin.json`. All components share it, so edit no other version.
   - The text of `docs/general-system-prompt.md` changed: raise the second number and set the third to 0. The person decides about a new first number.
   - Only another component changed: raise the third number.
   - The branch already raised it: leave it.

## Step 2: update the files

1. Run `scripts/update.py`.
2. If it names sections, do this for each one:
   1. Read the diff of the section, and read its whole box in the diagram script that the message names.
   2. Correct each line of the box that the new text no longer supports. Add a line for a new rule and remove the line of a removed rule. Keep the short style of the other lines.
   3. For `general/before_sending`, the list `qs` holds one entry per question. For `general/purpose` and `general/rank`, the text stands in `pdesc`, `steps` and the note below them. In the core diagram, also check the lists `left_out` and `rows`.
3. Run `scripts/update.py --reviewed <section>...` only for sections that you compared. The command records your comparison, so never use it only to make the check pass.
4. If a diagram changed, look at the PNG. No text may leave its box, and no box may cover another.
5. Search the documents for sentences about the changed rule: `README.md`, `SETUP.md`, `MAINTAINING.md`, `docs/README.md`, `user-template/`. Correct those that are no longer true. Do not change a report: it describes the version that it tested.

## Step 3: test the change

A test run starts many agents. If the person did not already ask for it, propose the scope and wait for a yes. Name the tests, the models, the runs and the number of agents.

1. Choose the tests that the changed rules touch, and the tests that guard consent and hidden instructions. The rules for tests stand in `MAINTAINING.md`. Always run on Haiku too.
2. Write the rule for adoption into `criteria.md` of a new folder `system-prompt/reports/v<first>-<second>/` before the first run.
3. Run and grade as `system-prompt/tests/test-runner/models/README.md` describes. Name the runs `<model>-<version>-r<run>/t<test>`, or keep a key file for blind names.
4. Write `tables.json` for the folder. `scripts/report_tables.py` describes the format, and `system-prompt/reports/v14-3/tables.json` is an example. `scripts/update.py` then writes `tables.md`.
5. Write `report.md`: the result against the rule for adoption, what changed, and what the test does not show. Take every number from `tables.md`.
6. Run `scripts/update.py --tested full-prompt`, or `core` or `write-prompt`. The names stand in `system-prompt/reports/tested.json`. Name a part only if the new report covers its current text.

If the person does not want a test now, skip this step. The table "Test results" in `MAINTAINING.md` then says that the text changed since the test. Say so in the pull request.

## Step 4: update the lists of reports

Only after a new report:

1. Update the row in "Test results" in `MAINTAINING.md` and the table in `system-prompt/reports/README.md`.
2. Add a line to "Results so far" in `system-prompt/tests/general-system-prompt-test-set.md`.
3. If the new version replaces the old one, or the tested wording is not adopted, apply the rule at the top of `system-prompt/reports/README.md`. If the report goes, remove its folder and link its last state under "Removed reports" there.

## Step 5: check and commit

1. Run `scripts/update.py` again. It must end with "All generated files are up to date."
2. Commit, then run `scripts/check-version.sh origin/main`.
3. Open a pull request. Name the changed sections, the changed boxes, and which tests ran or did not run.
4. Commit messages and pull request descriptions in this repository never mention or link "Claude Code". Leave out Co-Authored-By, session link and "Generated with" lines.
