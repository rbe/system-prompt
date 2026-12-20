This job has 5 parts: the framework migration, 140 tests, API docs, CI pipeline, and Docker config. The template says not to send a task with more than about 3 parts in one prompt. I recommend this order:

1. **Plan prompt** (below): Claude Code reads the repository and writes a plan. It changes nothing yet.
2. You read the plan and correct it.
3. One prompt per step of the plan, each with its own "Done when" check. For example: "Express routes ported, `npm test` passes".
4. After each step, you run its check before you send the next prompt.

This way each step gets a check you can test. You can also correct the plan before any code changes, and that matters here because the tests, docs, CI, and Docker steps all depend on the migration.

## The first prompt: ask for a plan

I don't have some facts that only you know, so I wrote "missing: …" in those places. Please don't let me invent them. The questions under the prompt fill these gaps.

```
## Goal
Our team uses this plan to migrate the shop-api web app from Express to
Fastify step by step. We read it, correct it, and then give you one step
at a time.

## Situation
The app is a Node.js web app that runs on Express today. The migration
covers the app code, 140 unit tests, the API docs, the CI pipeline, and the
Docker deploy config.
What we already tried or ruled out: missing: [earlier attempts, if any]
What makes it hard: missing: [e.g. Express middleware without a Fastify
equivalent, custom error handling, tests that depend on Express internals]

## Task
Make a plan for this migration. Do not start the work yet, and do not change
any file.
1. Read the repository and list what depends on Express: middleware, routes,
   error handling, tests, docs, CI steps, Docker config.
2. Split the work into steps in the order they should run. For each step,
   give: what changes, which files, and a check that says the step is done
   (a command that passes or a file that exists).
3. List the risks and the open questions that I must decide.
Write the plan in English, in Markdown, at most about 2 pages.

## Material
Repository: github.com/example/shop-api (cloned in the current working directory)
Current Express version: missing: [version]
Target Fastify version: missing: [version]
Test framework and test command: missing: [e.g. Jest, "npm test"]
API docs: missing: [where and in which format, e.g. OpenAPI file, Markdown]
CI system: missing: [e.g. GitHub Actions, file path]
Docker deploy: missing: [Dockerfile, compose file, where it deploys]

## Done when
1. The plan covers all 5 parts: app code, 140 unit tests, API docs,
   CI pipeline, Docker deploy config.
2. Each step names its files and a check that I can run.
3. The plan lists each Express middleware in use and its Fastify replacement,
   or says that none exists.
4. No file in the repository has changed (git status is clean).

## Rules
Do not change any file, because I want to correct the plan before work starts.
The public API (routes, request and response formats) must stay the same,
because clients call it. If the plan needs to change the API, list this as an
open question for me.
missing: [other things that must not change, and steps that need my approval,
e.g. changes to the production deploy]

## Questions and uncertainty
If something is unclear and a wrong guess would waste the work, ask me first.
If you do not know something, say "I don't know". Do not guess.

## Report
At the end, tell me:
- what you changed or produced, and where
- how you checked it, and the result of the check
- what you did not check, and what you only assume
```

## Questions for you

Each question has my proposed answer under it. You can accept it with "yes".

1. **Goal:** who uses the migrated app and the plan, and why are you moving to Fastify (speed, maintenance, something else)?
   *Proposal:* "The team migrates for better performance and active maintenance; the plan is for the developers who do the migration."
2. **Situation:** have you already tried anything, and what makes this hard (special middleware, custom error handling, plugins)?
   *Proposal:* "Nothing tried yet; the hard part is unknown, Claude Code should find it."
3. **Material:** please give the versions, test framework, docs format, CI system, and Docker setup that are marked "missing" above.
   *Proposal:* none. I can't guess these, but Claude Code can read most of them from the repository. If you prefer, change these lines to "read this from the repository".
4. **Rules:** must the public API stay exactly the same? Which steps need your approval first, such as changes to the CI or deploy config?
   *Proposal:* "API stays the same; CI and Docker changes need my approval before merge."
5. **Model:** which Claude model runs this in Claude Code (Opus, Sonnet, Haiku, Fable)?
   *Proposal:* If it is Haiku 5.5, I add this line to the step prompts, because Haiku can stop early in long agent tasks: "Keep working until everything I asked for is done, and stop to ask only when you cannot go on without me or before a risky step." If it is Opus, I leave out any extra "verify your work" step, because "Done when" is enough.

## Check of this prompt (part B)

1. Goal and user: **yes**. "Our team uses this plan to migrate… step by step."
2. A check the model can run: **yes**. Point 4, "git status is clean", and the other points can be checked against the plan.
3. Real material: **no**. Only the repository URL is real, and the other facts are "missing". *Fix:* answer question 3, or let Claude Code read these facts from the repository.
4. Each rule has a reason, and approval is named: **partly no**. The two rules have reasons, but the approval steps are "missing". *Fix:* answer question 4.
5. Example of good output: **no**. No example plan. *Fix:* optional. If you have a plan from an earlier migration that you liked, paste it under "Good example" and name the features that matter. Otherwise the step format in the Task field is enough.
6. At most 3 parts, or a plan first: **yes**. This prompt asks only for the plan.
7. May ask and say "I don't know": **yes**. This is the field "Questions and uncertainty".
8. Report you can check: **yes**. This is the field "Report".

Once you answer the questions, I'll fill in the gaps. After you have the plan, I can write the step prompts, one per step, each with its own check.
