I use the full template with 9 fields, because your job has 5 parts. For a job this size, don't send everything in one prompt. First send a prompt that asks only for a plan, then one prompt per step, each with its own check. That way you can correct the plan before any code changes.

Here is the plan prompt. Start Claude Code in your local clone of the repository and paste it. I have not seen the repository, so three facts are marked "missing".

## Prompt 1: the plan

```
## Goal
We are migrating our Node.js web app shop-api from Express to Fastify.
I use this plan to decide the order of the work and to approve each step
before any code changes. Reason for the migration: missing: [why you want Fastify].

## Situation
The migration touches five areas: the app code, 140 unit tests, the API docs,
the CI pipeline, and the Docker deploy config. The hard part: they depend on
each other, so a change in the app can break the tests, the docs, and the deploy.
Already tried or ruled out: missing: [what, or "nothing"].

## Task
Make a plan for this migration. Do not start the work yet.
Write the plan in English, in Markdown, in your reply, at most 2 pages.
1. Inventory: list what depends on Express, with file paths: routes, middleware,
   error handling, tests, API docs, CI pipeline, and Docker config.
2. Steps: split the migration into ordered steps. For each step, name the goal,
   the files it changes, the steps it depends on, and a "Done when" check
   with the exact command to run.
3. Risks and decisions: list what could change for API clients, each Express
   middleware without a direct Fastify replacement, and each decision
   you need from me.

## Material
The repository github.com/example/shop-api, checked out in the current directory.
Read the files themselves. Do not rely on this description.

## Done when
1. The plan covers all five areas: app code, unit tests, API docs, CI pipeline,
   Docker deploy config.
2. Every step has a "Done when" check with a command that exists in the
   repository, or that the plan marks as new.
3. Every file path in the plan exists in the repository, or is marked as new.
4. You ran the current unit tests and reported how many pass before the migration.
5. "git status" shows no changes to tracked files.

## Rules
- Do not change, create, or delete project files, because I want to correct
  the plan first.
- Plan for the same routes, status codes, and response formats as today,
  because existing clients may depend on them. List each exception
  as a decision for me.
- Do not plan to delete or weaken a test to make it pass, because the 140 tests
  are our check that the behaviour stayed the same.
- Do not push, deploy, or trigger the CI pipeline without my approval, because
  these actions can affect others. You may read files and run the tests
  without asking.
- Further limits: missing: [such as a deadline, a Node.js version, or files
  that must not change, or "none"].

## Questions and uncertainty
If something is unclear and a wrong guess would waste the work, ask me first.
If you do not know something, say "I don't know". Do not guess.

## Report
At the end, tell me:
- what you changed or produced, and where
- how you checked it, and the result of the check
- what you did not check, and what you only assume
```

## Fill in before you send

Replace each "missing" with your answer, or accept my proposal:

1. Why do you want Fastify? Proposed: "Better performance and built-in schema validation."
2. What did you already try or rule out? Proposed: "Nothing."
3. Are there further limits? Proposed: "None."

Please also check one assumption of mine: **API clients must not notice the migration.** If you want to change the API at the same time, change the second rule.

## After the plan

Read the plan and correct it. Then send one prompt per step, and run its check before you send the next. This is the form for each step:

```
## Goal
Step [number] of the approved plan for moving shop-api from Express to Fastify:
[goal of the step]. I use the result to decide whether the next step can start.

## Task
Carry out only this step. Do not start the next one.

## Material
The repository in the current directory, and this step from the plan:
[paste the step, with your corrections]

## Done when
1. [the check from the plan, with its command]
2. [for app and test steps: all unit tests for the migrated parts pass,
   and no test was deleted, skipped, or weakened]

## Rules
- Keep routes, status codes, and response formats the same, because existing
  clients may depend on them.
- Ask before you push, deploy, or change files outside this step, because
  I approve each step on its own.

## Questions and uncertainty
If something is unclear and a wrong guess would waste the work, ask me first.
If you do not know something, say "I don't know". Do not guess.

## Report
At the end, tell me:
- what you changed or produced, and where
- how you checked it, and the result of the check
- what you did not check, and what you only assume
```

I expect the app code and its tests to move together, route group by route group, followed by the CI pipeline, the Docker config, and the API docs. The plan may show a better order.

## Check of the plan prompt

| Question | Answer | Deciding part or fix |
|---|---|---|
| 1. Goal and user | Yes | "I use this plan to decide the order of the work" |
| 2. Check that the model can run | Yes | Five criteria, such as "git status" |
| 3. Real material | Yes | Claude Code reads the repository itself |
| 4. Reasons and approval | Yes, except the open limits | Give a reason for each limit you add |
| 5. Good example | No | I left the field out. If you have a plan from an earlier migration that you liked, paste it in under "## Good example" |
| 6. At most 3 parts | Yes | Inventory, steps, risks and decisions |
| 7. May ask and say "I don't know" | Yes | "Questions and uncertainty" |
| 8. Report you can check | Yes | "Report" |

Once you have the plan, paste it here if you like, and I'll write the step prompts from it.
