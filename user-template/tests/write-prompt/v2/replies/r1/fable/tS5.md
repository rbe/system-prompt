This job has 5 parts, so I recommend that you do not send it as one prompt. Send a prompt that asks only for a plan, correct the plan, and then send one prompt per step, each with its own "Done when" check. Run that check before you send the next step.

Below is the first prompt, the plan prompt. I had no access to the repository, so every fact I could not know is marked "missing:".

```
## Goal
missing: why you migrate from Express to Fastify (for example speed, maintenance, a feature).
Our development team uses this plan to decide the order of the migration
and to approve each step before work starts.

## Situation
missing: Express and Node.js versions, what you already tried or ruled out,
and what makes this hard (for example custom middleware, or clients that
depend on exact responses).

## Task
Make a plan for this task. Do not start the work yet.
The task: migrate our Node.js web app from Express to Fastify. It has 5 parts:
1. Migrate the app code from Express to Fastify.
2. Update all 140 unit tests.
3. Rewrite the API docs.
4. Change the CI pipeline.
5. Update the Docker deploy config.
Write the plan in English as a numbered list of steps, at most 600 words.
For each step, name the files it touches, the check that says the step
is done, and what it depends on.

## Material
The repository github.com/example/shop-api, in this working directory.
Read the code, the tests, the docs, the CI config and the Docker files
before you plan.
missing: the branch to plan against.

## Done when
1. The plan covers all 5 parts.
2. Each step names its files and a check that I can run, such as a command
   that passes. Take the test command from package.json.
3. The steps are ordered so that the tests can run after each step.
4. The plan lists every Express feature or middleware in the code that has
   no direct Fastify equivalent.
5. No file in the repository has changed.

## Good example
missing: a plan from an earlier project that you liked, if you have one.
Delete this field if you have none.

## Rules
Do not change, create or delete any file, because I want to correct the plan
before work starts.
Plan each step small enough for one prompt and one review, because I check
each step before the next one.
Keep the routes and the response formats of the API as they are, because
clients depend on them. Where a step cannot keep them, name it in the plan,
and I decide.

## Questions and uncertainty
If something is unclear and a wrong guess would waste the work, ask me first.
If you do not know something, say "I don't know". Do not guess.

## Report
At the end, tell me:
- what you changed or produced, and where
- how you checked it, and the result of the check
- what you did not check, and what you only assume
```

## What I need from you

Only you know these facts. Each question has my proposed answer. Reply "yes" to accept it, or correct it.

1. **Goal:** Why do you migrate, and who uses the plan?
   Proposed: the team uses the plan to decide the order and to approve each step. I cannot propose the reason for the migration.
2. **Done when:** Do the 5 criteria in the prompt fit?
   Proposed: yes, as written.
3. **Task:** A numbered plan in English, at most 600 words?
   Proposed: yes.
4. **Material:** Will you start Claude Code in a local checkout of the repository, and on which branch?
   Proposed: yes, on the main branch.
5. **Situation and rules:** Which versions do you use, and what makes the job hard? Must the routes and response formats stay the same? I assumed this rule; I do not know it.
   Proposed: keep the rule. The rest is missing.

## Check before you send

1. Says what the result is for and who uses it: **no**. The reason for the migration is missing. Your answer to question 1 fixes it.
2. Names a check that the model can run: **yes**. The 5 criteria are checks on the plan itself.
3. Real material given: **yes, if** Claude Code runs inside the checkout. The branch is missing (question 4).
4. Each rule has a reason, approval is named: **yes**. The third rule rests on my assumption (question 5).
5. Example of good output: **no**. The Task field describes the format, so this gap is small. Paste a plan you liked, or delete the field.
6. At most 3 parts: **yes**. This prompt asks for one thing, the plan. The 5 parts come later, one prompt per step.
7. Allows questions and "I don't know": **yes**.
8. Asks for a report you can check: **yes**.

If you tell me which model runs in Claude Code (Fable, Opus, Sonnet or Haiku), I will apply the template's notes for that model. When you have the corrected plan, I can write the prompt for each step.
