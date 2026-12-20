This job has five parts: the Express to Fastify migration, the 140 unit tests, the API docs, the CI pipeline, and the Docker deploy config. That is more than 3 parts, so the template says to start with a plan prompt and then send one prompt per step, each with its own check. I cannot open github.com/example/shop-api from here, so I have not seen the code. Below are the facts I need, then the plan prompt you can send now.

**Facts I need (reply "yes" to accept a proposed answer, or correct it):**

1. **Goal:** What is the migration for, and who uses the result?
   Proposed: "The shop API moves to Fastify and keeps the same behaviour for the shop front end. The maintainer of shop-api reviews and merges the change." Missing: the reason for the migration (speed, maintenance, a plugin you need).
2. **Done when:** Which checks say the work is finished?
   Proposed: "The test command in package.json passes with all 140 tests updated. The API docs build. The CI pipeline passes on the branch. The Docker image builds, and the container starts and answers the health route." Missing: the exact test, build and lint commands from package.json, and the health route.
3. **Task and format:** Proposed: one branch with the code, tests, docs (Markdown), CI config and Dockerfile changes, and a report in English. Missing: the format of the API docs (OpenAPI or Markdown?) and the Fastify version to target.
4. **Material:** Paste the real files, not a description: package.json, the Express entry file and routes, the middleware, two or three test files, the current API docs, the CI config (for example .github/workflows), and the Dockerfile and deploy config.
5. **Situation and rules:** Proposed rules, each with a reason you should confirm:
   - Keep every route, status code and response body unchanged, because the front end depends on them.
   - Do not change the database layer.
   - Ask me before adding any dependency beyond Fastify and its plugins, because each new package needs review.
   - Ask me before changing the deploy target.

---

**Step 1: send this plan prompt to Claude Code now.** It only asks for a plan, and it changes nothing.

```
## Goal
Plan the migration of shop-api from Express to Fastify, with the test, API docs,
CI and Docker changes. I review the plan and decide whether the work starts.
missing: the reason for the migration.

## Situation
shop-api is a Node.js web app in github.com/example/shop-api. Five parts:
(1) migrate Express to Fastify, (2) update all 140 unit tests, (3) rewrite the
API docs, (4) change the CI pipeline, (5) update the Docker deploy config.
missing: current Node and Express versions, test runner, CI system, Docker base image.

## Task
Make a plan for this task. Do not start the work yet. Do not edit files,
install packages or run the tests. Read the repository and write the plan as a
numbered list, in English, at most one page. For each step give: the files it
changes, the check that shows it is done (a command that passes), and its risks.
Give the order of the steps and say which steps depend on an earlier one.

## Material
The repository in the working directory. missing: the path or clone of
github.com/example/shop-api, if it is not already there.

## Done when
1. The plan lists the 5 parts in order, and each part has a check.
2. Each open question is marked "Question:", and no step has been started.

## Rules
Change no file and install no package in this step. Mark each step that needs
my approval first (new dependencies, a change of deploy target) with "Needs approval".

## Questions and uncertainty
If something is unclear and a wrong guess would waste the work, ask me first.
If you do not know something, say "I don't know". Do not guess.

## Report
At the end, tell me:
- the plan, and where it is written
- how you checked it, and the result of the check
- what you did not check, and what you only assume
```

**Check of this prompt against the 8 questions:**
1. Goal and user: yes.
2. Check that can be run: yes, with the commands still missing (see fact 2).
3. Real material: **no**. Fix: paste the files listed under fact 4, or give the path where Claude Code can read them.
4. Reasons for rules and approvals: yes.
5. Example of good output: **no**. Fix: if you have a plan from an earlier task, paste one step of it as an example.
6. At most 3 parts: the prompt asks for one plan, so yes.
7. Asks and says "I don't know": yes.
8. Report you can check: yes.

**After the plan:** read it, correct it, and then send one prompt per step. Each step prompt uses the same template fields, and its "Done when" is the check from the plan.
