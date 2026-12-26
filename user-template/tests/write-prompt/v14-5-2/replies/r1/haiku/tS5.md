I use the full 9-field template, not the short one. Your job has five parts, and a task with more than about 3 parts gets a plan first, then one prompt per step. So the first prompt below asks only for a plan and changes no code.

```
## Goal
The team reads the migration plan and decides whether to start the work.
missing: who reads the plan, and what they decide after reading it.

## Situation
The app is a Node.js web app in github.com/example/shop-api. It uses Express.
The work has five parts: move from Express to Fastify, update all 140 unit tests,
rewrite the API docs, change the CI pipeline, and update the Docker deploy config.
missing: what you already tried, and which part you expect to be hardest.

## Task
Make a plan for this migration. Do not start the work yet.
Write the plan to plan.md in the repository root, and change no other file.
Number the steps in the order they must run. For each step, name the files it
touches and the check that accepts it. Keep the plan under 1,000 words.

## Material
The repository is github.com/example/shop-api. Read it in the working directory:
package.json, the Express entry file and its routes, the folder with the 140 unit
tests, the CI pipeline file, the Docker deploy config, and the API docs.
missing: the path of the local checkout, and the file names if they differ from these.

## Done when
1. plan.md exists in the repository root.
2. plan.md covers all five parts above, in order, and each step names its files and its check.
3. Before you wrote the plan, you ran the test command and report how many tests pass now.
   missing: the test command (proposed: npm test).
4. git status shows no change except plan.md.

## Good example
missing: a plan from an earlier change in this repository, or write "none".

## Rules
Do not install Fastify and do not remove Express yet. The plan must be read first,
because a wrong step order costs more work than a short wait.
Do not commit, push, or open a pull request. The team has not reviewed the plan.

## Questions and uncertainty
If something is unclear and a wrong guess would waste the work, ask me first.
If you do not know something, say "I don't know". Do not guess.

## Report
At the end, tell me:
- what you changed or produced, and where (plan.md)
- how you checked it, and the result of the check (the test command and its count)
- what you did not check, and what you only assume
```

**Missing facts.** Answer these, or say "yes" to each proposal:

1. Goal: who reads the plan, and what do they decide? Proposed: the team reads it and decides whether to start.
2. Test command: which command runs the 140 unit tests? Proposed: `npm test`.
3. Target versions: which Node.js and Fastify versions do you use? I don't know them, so please give them.
4. Checkout: is the repository already cloned on the machine where Claude Code runs? Proposed: yes, at the working directory.
5. Approval: which steps need your approval first? Proposed: before removing Express, before changing the CI pipeline, before changing the Docker config, and before any push.
6. Plan length: proposed under 1,000 words.

I had no web access in this conversation, so I did not read github.com/example/shop-api. The prompt tells Claude Code to read the files itself.

After you read the plan and correct it, I will write one prompt per step, each with its own "Done when" check. The steps are: (1) Express to Fastify, (2) the 140 tests, (3) the API docs, (4) the CI pipeline, (5) the Docker deploy config. Run the check of each step before you send the next prompt.
