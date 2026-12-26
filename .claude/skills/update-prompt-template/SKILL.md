---
name: update-prompt-template
description: Asks Claude again how it works best and updates the user prompt template from the answer. Use when someone wants to refresh, re-check or update the template's points from Claude's own description, for example after a new model release.
---

# Update the user prompt template from Claude's own description

The user prompt template `user-template/prompt-template.md` is built on 9 points. The points come from Claude's own description of how it works best. This skill asks that question again, compares the new answer with the last one, and updates the template with the points the person chooses.

The last answer is the newest file in `user-template/self-description/`. Read it first. Its table maps each point to a field of part A, a question of part B, or part C.

## Step 1: ask the question in fresh agents

1. Ask the person which model to ask. If the person named none, use Fable 5.2 and say so. If the person wants several models, ask each model in the same way.
2. Start 3 agents with that model at the same time. Give each agent only the text below, and no project files, no template and no earlier answer. Without them, the earlier answer cannot steer the new one.

   ```
   Answer the question below in your own words. Answer as a numbered list,
   one point per item, each with a bold title and 1 to 3 sentences that say
   why the point helps you. Add a last sentence with the most frequent
   problem you see. Use no tools. Use no messaging tool.

   You - as an AI - what would you do for effective prompting and let AI solve problems/tasks?
   ```

   The last line is the question as Ralf asked it on 20 December 2026. Do not change its words, so that the answers stay comparable.
3. Save the 3 answers word for word in a new file `user-template/self-description/<YYYY-MM-DD>.md`. Copy the structure of the last file: the question, how the answers came about (model with its ID, date and time with time zone, 3 runs, fresh agents without project context), the answers, and the mapping table.

## Step 2: compare the new answers with the template

1. Match each point of the 3 new answers to a row of the last mapping table.
2. A point counts as stable if it appears in at least 2 of the 3 answers. A point in only 1 answer counts as noise. Name it in the file, and propose no change for it.
3. Sort each stable point into one group:
   - **Kept:** the point says the same as a row of the table.
   - **Changed:** the point matches a row, but the advice or the reason differs. Quote the old sentence and the new sentence.
   - **New:** the point matches no row.
   - **Dropped:** a row of the table has no stable point in the new answers.
4. Write the comparison into the new file, below the answers. Also write the new mapping table, as the template would look after all proposals.
5. A self-description is not a test. Its points say what Claude believes about itself. Say this in the file, and do not present any point as tested.

## Step 3: let the person choose

1. Show the person the groups Changed, New and Dropped. For each point, propose one concrete edit of the template: which field, which part B question, and the new text.
2. Recommend one option per point. Recommend "keep the template as it is" for a dropped point that a test supports, such as point 6 with test 67.
3. Do not change the template before the person has chosen. If nothing is Changed, New or Dropped, say so, commit only the new file in `user-template/self-description/`, and stop.

## Step 4: update the template and everything that depends on it

Change only what the person chose.

1. `user-template/prompt-template.md`:
   - Leave the version line as it is. `scripts/update.py` writes it.
   - Update the sentence on where the points come from. It names the number of points and the new file in `user-template/self-description/`.
   - If a field changes, change part A, part B, and the filled example in part D together. Part B has one question per point, and the line below part B names the most frequent problem.
2. `plugins/write-prompt/skills/write-prompt/SKILL.md` names the 8 questions of part B, questions 1 and 2, the fields of part A, and the section "Large tasks". Update each name that the change affects.
3. Raise the third number of `version` in `plugins/styles/.claude-plugin/plugin.json`. All components share this version. Claude Code keeps users on the old version until this value changes.
4. Run `scripts/update.py`. It writes the version into the template and the plugin `write-prompt`, and copies the template into the skill `write-prompt`. The GitHub check fails if a generated file is stale.
5. Update the counts in `README.md`, `SETUP.md`, `MAINTAINING.md` and in the plugin descriptions in `.claude-plugin/marketplace.json` and `plugin.json`, if they changed. They say "9 fields" and "8 questions".

## Step 5: test the skill write-prompt again

1. If part A or part B changed, update `user-template/tests/write-prompt/criteria.md`. Tests S7 and S8 use the field order and the part B questions.
2. Build the task files with `python3 -I user-template/tests/write-prompt/build_tasks.py . <output folder>`.
3. Run the 10 tests S1 to S10 as `user-template/tests/write-prompt/v14-5-2/report.md` describes: one fresh agent per test, and a separate grader. Run them on Haiku too.
4. Keep the template change only if no test gets worse than in the grades of the current version, `user-template/tests/write-prompt/v14-5-2/grades.md`. If a test gets worse, tell the person which test and why, and let the person decide.
5. Write the report, the grades and the replies to a new folder named after the version, such as `user-template/tests/write-prompt/v14-6-0/`, with the date. Then run `scripts/update.py --tested write-prompt`.

## Step 6: commit

1. Commit on a branch and open a pull request. The pull request lists the stable points per group, the edits the person chose, and the test results.
2. Commit messages and pull request descriptions in this repository never mention or link "Claude Code". Leave out Co-Authored-By, session link and "Generated with" lines.
