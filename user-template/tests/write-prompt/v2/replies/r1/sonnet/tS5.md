Your job has 5 parts (code migration, 140 tests, API docs, CI, Docker). That is more than about 3, so don't send it as one prompt. Send a prompt that asks only for a plan first. Then send one prompt per step, each with its own "Done when" check. Below is the plan prompt.

I can't know a few facts, so I put a proposed answer under each question. Reply "yes" to accept one, or correct it.

1. **Goal:** What is the migration for, and who uses the result?
   Proposed: "The team that runs shop-api wants to run on Fastify. The team reviews each step before it merges."
2. **Done when:** Which check says the whole migration is finished?
   Proposed: "All 140 tests pass on Fastify, CI is green, the Docker image builds and starts, and the API docs match the real routes."
3. **Task:** Should the plan be a numbered list of steps with a check per step, in English, at most 1 page?
   Proposed: yes.
4. **Material:** I don't have the repository. The prompt tells Claude Code to read it, but I don't know the following. Please fill in or paste them:
   - the current Express and Node versions
   - which Express middleware and plugins you use
   - the test framework
   - the CI system (GitHub Actions or another)
   - how the API docs are written (OpenAPI file, Markdown, or something else)
5. **Situation and rules:** Is there anything that must not change, such as the public API, the URLs, or the response formats? Which steps need your approval?
   Proposed: "The public API must not change, because other clients call it. Claude Code asks before it changes anything outside the repository."

## Plan prompt (draft)

```
## Goal
Our team migrates the Node.js web app shop-api from Express to Fastify.
Before any work starts, we use your plan to review the order of the steps,
the risks, and the checks. We then decide how to split the work into steps.

## Situation
The repository is at github.com/example/shop-api. The migration has 5 parts:
the application code, the 140 unit tests, the API docs, the CI pipeline,
and the Docker deploy config. missing: why we migrate, and the known
trouble spots (for example custom Express middleware).

## Task
Make a plan for this migration. Do not change any file yet.
Read the repository first. Then write the plan in English, at most 1 page,
as a numbered list of steps. For each step give:
1. what changes, and in which files or folders
2. the check that shows the step is finished
3. the risk, and how we can undo the step

Also list the Express features and middleware that have no direct Fastify
equivalent, and say which of the 140 tests will probably need more than
a mechanical change.

## Material
Repository: github.com/example/shop-api (read it yourself).
missing: Express version, Node version, test framework, CI system,
format of the API docs.

## Done when
1. The plan covers all 5 parts: code, tests, API docs, CI, Docker.
2. Each step has a check that can be run, such as "npm test passes".
3. The plan lists at least the risks that you found in the repository,
   with the file names.
4. No file in the repository has changed.

## Rules
Do not change any file, because we want to correct the plan first.
Do not change the public API (routes, status codes, response formats),
because other clients call it. If the plan would break this, say so.
Do not run commands that change state outside the repository, and ask
before you install global tools.

## Questions and uncertainty
If something is unclear and a wrong guess would waste the work, ask me first.
If you do not know something, say "I don't know". Do not guess.

## Report
At the end, tell me:
- what you produced, and where
- how you checked it, and the result of the check
- what you did not check, and what you only assume
```

## Check with the 8 questions

1. Result and user: **yes.** The prompt says "Our team ... use your plan to review".
2. Check that can be run: **yes.** "Done when" lists 4 criteria, and criterion 4 can be checked with `git status`.
3. Real material: **no.** Only the repository URL is given, and the versions are missing. Fill in the "missing:" items. If Claude Code cannot open the repository, paste the `package.json` and the CI file.
4. Rules with reasons and approval: **yes.**
5. Example of good output: **no.** It is not needed for a plan, but a plan from an earlier project would help if you have one. Paste it into a "Good example" field.
6. At most 3 parts: **yes.** The prompt asks for one thing, a plan.
7. Allowed to ask and to say "I don't know": **yes.**
8. Report you can check: **yes.**

## Next steps

1. Send the plan prompt and read the plan. Correct it, for example if a step is too big.
2. Write one prompt per step, each with its own "Done when". A likely order is code first, then the tests, then CI, Docker, and the API docs. Take the real order from the plan.
3. Run each step's check before you send the next prompt.

If you send me the plan, I can write the prompt for step 1 with you.
