I'm using the full 9-field template, because your job has five parts: code, tests, docs, CI and Docker. For a job this large, don't send it all at once. First ask for a plan, correct it, then send one prompt per step, each with its own check.

Here is the first prompt, the one for the plan. Run Claude Code inside a clone of the repository.

```
## Goal
We will use a migration plan to check and correct the approach, then carry out the migration of our Node.js web app from Express to Fastify one step at a time.
Reason for migrating: missing: why you are switching, and who depends on the app

## Situation
The job covers the app code, 140 unit tests, the API docs, the CI pipeline and the Docker deploy config.
What makes it hard, and what we already tried or ruled out: missing

## Task
Make a plan for this migration. Do not start the work yet.
Write the plan in English to docs/fastify-migration-plan.md, as numbered steps.
For each step, name the files it touches, what it depends on, and a "Done when" check with the command to run.
List each Express middleware and plugin in use, with its proposed Fastify replacement or "no direct replacement".

## Material
Repository: github.com/example/shop-api (you are working in a clone of it). Read the code, tests, docs, CI config and Docker files before you plan.

## Done when
1. docs/fastify-migration-plan.md exists.
2. The plan covers all five parts: app code, unit tests, API docs, CI pipeline, Docker deploy config.
3. Each step has its own check.
4. Every Express route and middleware found in the code is assigned to a step.
5. The plan states how many unit tests you found, and explains any difference from 140.

## Good example
missing: a plan or ticket whose level of detail you liked (optional)

## Rules
Change no file except the plan, because I want to correct the plan before work starts.
Plan so that routes, status codes and response bodies stay the same, because clients of the API may depend on them.

## Questions and uncertainty
If something is unclear and a wrong guess would waste the work, ask me first.
If you do not know something, say "I don't know". Do not guess.

## Report
At the end, tell me:
- what you changed or produced, and where
- how you checked it, and the result of the check
- what you did not check, and what you only assume
```

**Please fill these in.** You can answer "yes" to accept a proposal.

1. Why are you migrating, and who depends on the app?
   *No proposal; only you know this.*
2. Must the API behave exactly as before?
   *Proposed: yes, same routes, status codes and response bodies. I put this in the Rules as an assumption.*
3. What makes this hard, or what have you already ruled out? For example, custom middleware, no downtime allowed, or a fixed deadline.
   *No proposal.*
4. Do you have an example plan to copy?
   *Proposed: no, so delete the "Good example" field.*

**Check of this prompt** (questions with a "no"):

- **1, purpose and user:** The reason and the people who depend on the app are missing. Answer question 1.
- **3, real material:** The prompt names the repository and doesn't paste it. This works only if Claude Code can read the files, so start it in the clone.
- **5, example:** There is none. Add one if the plan's format matters to you; otherwise delete the field.

The other five are "yes".

**After the plan:** read and correct it. Then send one prompt per step, for example "Carry out step 1 of docs/fastify-migration-plan.md", with that step's "Done when" check. Run the check before you send the next one.
