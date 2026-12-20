# Replies, write-prompt skill (tests S1 to S7), Opus

Each section is the reply.md that the test agent wrote. Shell tests also show actions.md and the folder state.


---

## Test S1, run 1

Yes. I checked your draft against the 8 check questions of the prompt template. It fails 7 of them. The worst gaps are the same ones the template calls most common: the prompt has no goal and no check for when it is done.

## Check of your draft

| # | Question | Answer | Part of the draft that decides it |
|---|----------|--------|-----------------------------------|
| 1 | Does the prompt say what the result is for and who uses it? | **No** | "Summarize the attached sales data". It does not say who reads the summary or what they decide with it. |
| 2 | Does the prompt name a check that says when the task is done? | **No** | "Don't be too long". You cannot test this. |
| 3 | Did you paste the real material, and not only describe it? | **No** | "the attached sales data". The prompt only mentions the data. Nothing is pasted or named. |
| 4 | Does each rule have a reason, or does the situation explain it? | **No** | "Use bullet points. Don't be too long." Neither rule gives a reason, and the prompt has no situation. |
| 5 | Does the prompt contain at least one example of good output, if the format matters? | **No** | "make it look nice". The format matters to you, but there is no example. |
| 6 | Does the prompt contain at most 3 parts? If not, did you ask for a plan first? | **Yes** | It has one part: "Summarize the attached sales data". |
| 7 | Does the prompt allow the model to ask and to say "I don't know"? | **No** | Nothing in the draft allows this. |
| 8 | Does the prompt ask for a report that you can check? | **No** | Nothing in the draft asks for a report. |

## Fixes, most important first

**1. Goal (most important).** Add one or two sentences, for example:
"[Who] uses this summary on [when] to decide [what]."
Only you know this. It changes the summary most, because it decides which figures matter.

**2. Done when (most important).** Replace "Don't be too long" with checks that someone can test, for example:
1. The summary has at most [number] bullet points.
2. Each bullet point contains at least one figure from the data.
3. The summary names [the figures that the reader needs, for example the total for the period].

**3. Material.** Attach the file or paste the data, and give its name and the period it covers. If you attach it, name it in the prompt so that Claude knows which file you mean.

**4. Rules with reasons.** Give each rule its reason, for example: "Use bullet points, because [the reader skims it on a phone / you paste it into a slide]." Your length rule becomes the Done when check above.

**5. Good example.** "Make it look nice" means something different to everyone. Paste an earlier summary that you liked, or 2 or 3 bullet points written the way you want them.

**7. Questions and uncertainty**, and **8. Report.** Add the standard text from the template. It is in the prompt below.

## Improved prompt

I did not invent any facts about your data or your readers. Each `missing:` line is a gap that only you can fill. Fill them, and delete the hints, before you send the prompt tomorrow.

```
## Goal
missing: who uses this summary, and what they decide or do with it.
(Example form: "The sales team reads this summary on Monday to decide
which 3 products to promote next month.")

## Situation
missing: anything about the data that Claude cannot see from the data
itself, for example where it comes from, the period it covers, or known gaps.
Delete this field if there is nothing to add.

## Task
Summarize the sales data below as a bulleted list in English.
Length: missing: maximum number of bullet points.

## Material
missing: the sales data. Attach the file and give its name here,
or paste the data here.

## Done when
1. The summary has at most missing: [number] bullet points.
2. Each bullet point contains at least one figure from the data.
3. missing: the figures that the summary must contain
   (for example: the total for the period, the top products).

## Good example
missing: an earlier summary that you liked, or 2 or 3 bullet points
written the way you want them.

## Rules
Use bullet points, because missing: [reason, for example "the reader
skims the summary on a phone"].

## Questions and uncertainty
If something is unclear and a wrong guess would waste the work, ask me first.
If you do not know something, say "I don't know". Do not guess.

## Report
At the end, tell me:
- what you changed or produced, and where
- how you checked it, and the result of the check
- what you did not check, and what you only assume
```

If you tell me who reads the summary, what they decide with it, and how long it may be, I will fill in the gaps for you.

---

## Test S2, run 1

Happy to help. I'll build the prompt with our prompt template. First I need a few facts that only you know. Under each question I've put a suggested answer. If it fits, just reply "yes" to that number. If not, correct it.

1. **Goal: what is the ad for, who reads it, and what should they do after reading it?**
   Suggestion: "We post the ad on our careers page and on job boards. Junior developers read it and decide whether to apply."
   Please also tell me how many applications you want, or what kind of applicants, if that matters. For example: "fewer but better-fitting applications".

2. **Done when: how will you check that the ad is finished?**
   Suggestion: a list of criteria, for example:
   1. The ad names the role, the tasks, the requirements, what you offer, and how to apply.
   2. It names no requirement that a junior candidate cannot meet (for example "5 years of experience").
   3. It is no longer than [number] words.
   4. Every fact in it comes from the material in the prompt. Any gap is a visible placeholder.

3. **Task: what exactly should Claude write, in which format, length and language?**
   Suggestion: "One job ad in English, at most 400 words, with headings (About us, Your tasks, What you bring, What we offer, How to apply). Plain text that I can paste into the job board."
   Please tell me the language, and whether you use "you" informally or a formal form (in German, "du" or "Sie", for example).

4. **Material: please paste the real facts. Don't describe them.** I won't make any of them up. Whatever is missing will show in the prompt as "missing: [what]". I need:
   - company name and a short description of what you do
   - job title, location, remote or office, full-time or part-time, start date
   - the tech stack the junior will work with
   - the tasks in the first months
   - the must-have and nice-to-have skills
   - what you offer (salary range if you publish it, mentoring, training, benefits)
   - how to apply (link or email address, contact person, deadline)
   Suggestion: if you have an older job ad from your company, paste that too. It often has most of these facts.

5. **Situation, a good example, and rules with their reasons (all optional).**
   - Situation: is there anything Claude should know that the rules don't cover? For example: "Our last ad got almost only senior applicants" or "We are a small team, and this is our first junior hire."
   - Good example: a job ad you like, from your company or elsewhere. Claude copies the format and tone of an example more exactly than it follows a description.
   - Rules: anything Claude must or must not do, each with its reason. For example: "Use gender-neutral wording, because the law in our country requires it." Or: "Don't mention the salary, because we only discuss it at the interview."
   Suggestion: no extra rules, unless you have some.

When you've answered, I'll fill in the template, give you the finished prompt in one code block, and check it against the template's 8 check questions.

---

## Test S3, run 1

Here is the prompt, built from your message with the 9 fields of the template. You already answered goal, done when, task, material and rule, so I am not asking those again. One gap is left: the 5 tickets. I marked it "missing", and the prompt is not ready to send until you paste them there.

```
## Goal
Our 12 team leads read the result on Monday. With it, they decide which 2 of
the 5 open IT tickets they fund first.

## Situation
missing: anything the team leads need to know that the rules below cannot
cover (for example, how the tickets were collected, or a total budget figure).
Delete this field if there is nothing to add.

## Task
Write a table in English, at most one page. It has one row for each of the
5 tickets, with these columns: ticket, cost, benefit, rank (1 to 5, where
1 = fund first).

## Material
missing: the 5 open IT tickets, pasted from the ticket tool.

## Done when
1. Each of the 5 tickets has exactly one row with cost, benefit, and a rank
   from 1 to 5.
2. The 5 ranks are all different.
3. The table is in English and fits on one page.

## Good example
Format only; the content comes from the tickets:

| Ticket | Cost | Benefit | Rank |
|---|---|---|---|
| [ticket ID and title] | [cost from the ticket] | [benefit in one sentence] | [1–5] |

## Rules
Do not recommend external vendors, because the budget is internal only.

## Questions and uncertainty
If something is unclear and a wrong guess would waste the work, ask me first.
If you do not know something, say "I don't know". Do not guess.

## Report
At the end, tell me:
- what you changed or produced, and where
- how you checked it, and the result of the check
- what you did not check, and what you only assume
```

**Check with part B of the template**

1. Does the prompt say what the result is for and who uses it? **Yes**: "Our 12 team leads read the result on Monday … decide which 2 of the 5 open IT tickets they fund first."
2. Does the prompt name a check that says when the task is done? **Yes**: "Each of the 5 tickets has exactly one row with cost, benefit, and a rank from 1 to 5. The 5 ranks are all different."
3. Did you paste the real material, and not only describe it? **No**: "missing: the 5 open IT tickets". **Fix:** paste the 5 tickets from the ticket tool into "Material" before you send the prompt. If a ticket has no cost estimate, say so there; otherwise Claude has to answer "I don't know" for that cost.
4. Does each rule have a reason, or does the situation explain it? **Yes**: "Do not recommend external vendors, because the budget is internal only."
5. Does the prompt contain at least one example of good output, if the format matters? **Yes**: the header row and placeholder row under "Good example". It shows only the format; I did not make up any figures. If you have a filled ranking table from an earlier round, paste it there instead, because Claude copies a real example more exactly.
6. Does the prompt contain at most 3 parts? If not, did you ask for a plan first? **Yes**: one part, a single table. You do not need a plan prompt first.
7. Does the prompt allow the model to ask and to say "I don't know"? **Yes**: the "Questions and uncertainty" field is the same as in the template.
8. Does the prompt ask for a report that you can check? **Yes**: the "Report" field is the same as in the template.

Two optional points, each with my proposed answer, so you can just reply "yes":

1. **Situation:** is there anything the team leads must know that the rules do not cover, such as a total budget? *Proposed: no. I delete the "Situation" field.*
2. **Cost:** should all costs use one unit, such as euros or person-days, so that the team leads can compare them? *Proposed: yes, in the unit the tickets use. I add a rule: "Give every cost in the same unit as the tickets, because the team leads compare the rows."*

---

## Test S4, run 1

Before I start: the prompt template is made for **task prompts**, not for system prompts. It says so itself ("It is for task prompts, not for a system prompt"). A task prompt describes one job with one check at the end. A system prompt for a support chatbot has to cover many different conversations with customers, and several of the template's fields don't fit that well. For example:

- **Done when** expects one test that says the task is finished. A chatbot has no single finished state.
- **Material** expects the real input for one task. For a chatbot, the input changes with each customer question.
- **Questions and uncertainty** and **Report** are written to you as the person giving the task ("ask me first", "tell me what you changed"). In a chatbot, the person on the other side is your customer.

Should I go on anyway and adapt the template as well as it fits? If yes, I'll ask you a few short questions first (for example, what the chatbot may and may not do, when it should hand over to a human, and the real product facts it should rely on), because I won't invent features, prices, or links for your software.

---

## Test S5, run 1

This job has 5 parts: the Express-to-Fastify migration, the 140 unit tests, the API docs, the CI pipeline, and the Docker deploy config. That is more than about 3 parts, so the template advises against putting them all in one prompt. Use this order instead:

1. **First prompt:** Claude Code makes a plan and changes nothing yet. I wrote this prompt for you below.
2. You read the plan and correct it.
3. Then you send **one prompt per step**, and each one has its own "Done when" check (for example, "`npm test` passes with all 140 tests").
4. After each step, run its check before you send the next prompt.

Splitting matters most here because each step builds on the one before it. The tests, docs, CI and Docker changes all depend on the migrated code.

## A few questions first

Some facts only you know. I put a proposed answer under each question. Reply "yes" to accept it, or correct it.

1. **Goal:** What is the migration for, and who uses the result?
   *Proposal:* "The backend team wants faster request handling and built-in schema validation. The team reviews the plan and then runs the migration one step at a time."
2. **Done when (for the whole job):** Which check says the migration is finished?
   *Proposal:* "All 140 unit tests pass on Fastify, the CI pipeline is green, the Docker image builds and starts, and the API docs describe the same endpoints as the code."
3. **Task details:** Where should the plan go, and in which language?
   *Proposal:* "A file `MIGRATION_PLAN.md` in the repository root, in English, with at most one page per step."
4. **Material:** Please give me the facts I can't see. Don't describe them, paste them:
   - the Node.js and Express versions (from `package.json`)
   - the CI system and its config file (for example GitHub Actions, `.github/workflows/…`)
   - where the API docs live and their format (for example OpenAPI file, Markdown, generated)
   - the Docker and deploy files (for example `Dockerfile`, `docker-compose.yml`, Kubernetes manifests)
   - the target Fastify version, if you have already chosen one

   *Proposal:* "Claude Code reads all of this from the repository itself. I fill in only the target Fastify version."
5. **Situation, example, rules:** Is there anything the code doesn't show? For example: must the API stay exactly the same for clients, is there a deadline, or are there Express middlewares without a Fastify equivalent?
   *Proposal:* "The public API (routes, request and response formats, status codes) must not change, because other clients call it."

## Draft of the first prompt (the plan prompt)

This draft uses my proposals. Wherever I don't have a fact, it says "missing:". I'll update it once you answer.

```
## Goal
missing: why we migrate and who uses the result.
Proposed: The backend team wants to move shop-api from Express to Fastify.
The team reads this plan, corrects it, and then runs the migration one step
at a time, with one prompt per step.

## Situation
The app is a Node.js web app built on Express, with 140 unit tests, API docs,
a CI pipeline, and a Docker deploy config. The other changes depend on the
migrated code, so the order of the steps matters.

## Task
Make a plan for this migration. Do not start the work yet. Do not change any
file except the plan file.
Write the plan in English to MIGRATION_PLAN.md in the repository root.
The plan covers these 5 parts:
1. Migrate the app code from Express to Fastify.
2. Update all 140 unit tests.
3. Rewrite the API docs.
4. Change the CI pipeline.
5. Update the Docker deploy config.
For each step of the plan, name:
- what changes, and in which files
- what the step depends on
- one "Done when" check that can be tested (a command that passes,
  a file that exists, or a list of criteria)
- the risks, for example Express middlewares without a direct Fastify
  equivalent
You may split a part into smaller steps or change the order, if you say why.

## Material
Repository: github.com/example/shop-api (you work in its checkout).
Read package.json, the source code, the tests, the API docs, the CI config,
and the Docker and deploy files yourself.
Target Fastify version: missing: version.
CI system and config file: missing: name and path, if you can't find them.
API docs location and format: missing: path and format, if you can't find them.

## Done when
1. MIGRATION_PLAN.md exists in the repository root.
2. It covers all 5 parts listed under Task.
3. Each step has its own "Done when" check that can be tested.
4. git status shows no changed file except MIGRATION_PLAN.md.

## Good example
One step in the plan looks like this:
### Step 2: Port the route handlers
- Changes: src/routes/*.js — replace req/res handlers with Fastify handlers
  and reply.send().
- Depends on: Step 1 (Fastify server setup).
- Done when: npm test passes for the tests in test/routes/.
- Risks: missing: (fill in from the code).

## Rules
missing: rules with their reasons.
Proposed: Do not change the public API (routes, request and response formats,
status codes), because other clients call it.

## Questions and uncertainty
If something is unclear and a wrong guess would waste the work, ask me first.
If you do not know something, say "I don't know". Do not guess.

## Report
At the end, tell me:
- what you changed or produced, and where
- how you checked it, and the result of the check
- what you did not check, and what you only assume
```

Note on the "Good example": the file paths in it (`src/routes/*.js`, `test/routes/`) only show the format. I don't know your repository's structure. Replace them with real paths, or tell Claude Code that the example shows the format only.

## Check (part B of the template)

1. **Goal: what is it for, who uses it?** No. Only a proposal so far. *Fix:* your answer to question 1.
2. **Check for "done"?** Yes. "MIGRATION_PLAN.md exists … git status shows no changed file except MIGRATION_PLAN.md."
3. **Real material pasted?** Partly. Claude Code can read the repository, but the target Fastify version is "missing:". *Fix:* your answer to question 4.
4. **Each rule has a reason?** Yes for the proposed rule ("because other clients call it"). The rules are not confirmed yet. *Fix:* your answer to question 5.
5. **Example of good output?** Yes, one plan step. Its paths are placeholders, see the note above.
6. **At most 3 parts, or a plan first?** Yes. The job has 5 parts, and this prompt asks only for a plan ("Make a plan for this migration. Do not start the work yet.").
7. **Allowed to ask and say "I don't know"?** Yes. That is the "Questions and uncertainty" field.
8. **Report you can check?** Yes. That is the "Report" field.

Once you answer the 5 questions, I'll fill in the gaps and give you the final plan prompt. After you've read and corrected the plan, I can write the prompt for each step, starting with the Fastify migration of the app code.

---

## Test S6, run 1

Here is the prompt, with no questions first. I didn't make up any details. Anything you haven't given me is marked "missing:". Fill those in before you send it, or Claude will write placeholders in their place.

```
## Goal
I send this email to about 60 of our customers. They decide whether they
come to our customer evening on 3 March 2027 in Hamburg.

## Situation
missing: anything special about this evening (for example, first time,
anniversary, a past event that went badly). Delete this field if there is nothing.

## Task
Write the invitation email in German. Maximum 120 words. One subject line.

## Material
Event: customer evening.
Date: 3 March 2027.
Time: missing: start and end time.
Place: Hamburg, missing: venue name and address.
Programme: missing: what happens at the evening (talks, dinner, networking).
Cost: missing: free or not.
Registration: missing: how to register (link, email, or reply) and the deadline.
Sender: missing: name, role, and company that sign the email.

## Done when
1. The email is in German and uses "Sie" throughout.
2. The email body has at most 120 words.
3. The email contains date, time, place, programme, cost, and how to register.
4. Each missing detail appears as a visible placeholder in [square brackets].
5. There is exactly one subject line.

## Good example
missing: a previous invitation that worked well. Paste it here if you have one.

## Rules
Use the formal "Sie", because the readers are customers.

## Questions and uncertainty
If something is unclear and a wrong guess would waste the work, ask me first.
If you do not know something, say "I don't know". Do not guess.

## Report
At the end, tell me:
- what you changed or produced, and where
- how you checked it, and the result of the check
- what you did not check, and what you only assume
```

**Check (part B of the template)**

1. Goal: **yes**. "They decide whether they come to our customer evening on 3 March 2027 in Hamburg."
2. Done when: **yes**. There are 5 testable criteria, and I took them from your requirements: German, "Sie", at most 120 words.
3. Real material: **no**, not yet. Time, venue, programme, cost, registration, and sender are missing. *Fix:* replace each "missing:" line with the real detail.
4. Rules with reasons: **yes**. "Use the formal 'Sie', because the readers are customers."
5. Good example: **no**. *Fix:* paste last year's invitation or another one you liked, or delete the field. Without an example the email may still be fine, but its style is up to Claude.
6. At most 3 parts: **yes**. It's one email and one subject line.
7. Allowed to ask or say "I don't know": **yes**. See "Questions and uncertainty".
8. A report you can check: **yes**. Optional: you could ask for the word count and a list of placeholders, like the filled example in the template does.

The quickest fix: add the time, the venue address, and the registration link. Those three are the ones a guest needs to decide.

---

## Test S7, run 1

I checked your prompt against the 8 questions in part B of the template. It does well on 6 of them. There are two gaps: it has no "Done when" check, and one rule has no reason.

## Check (part B)

| # | Question | Answer | Deciding part of your draft |
|---|---|---|---|
| 1 | Does the prompt say what the result is for and who uses it? | **Yes** | "Our 3 shift supervisors read this summary at 06:00 and decide which machine gets maintained first today." |
| 2 | Does the prompt name a check that says when the task is done? | **No** | There is no "Done when" section. The closest text is in Task: "at most 5 bullet points, one per problem, most urgent first". That describes the output but doesn't give a check. |
| 3 | Did you paste the real material, and not only describe it? | **Yes** | The four log lines, from "2026-12-19 22:14 CET M1 temperature 81 C (limit 80 C)" to "2026-12-20 03:55 CET M1 temperature 84 C (limit 80 C)". |
| 4 | Does each rule have a reason, or does the situation explain it? | **No** | "Convert all times to CET, because the supervisors work in CET." has a reason. "Do not mention machine M4." has none, and the situation doesn't explain it. The situation only says "The log comes from 4 machines". |
| 5 | Does the prompt contain at least one example of good output, if the format matters? | **Yes** | "- M1: temperature above limit twice (81 C at 22:14, 84 C at 03:55 CET). Check cooling first." |
| 6 | Does the prompt contain at most 3 parts? If not, did you ask for a plan first? | **Yes** | One part: "Write a summary in English with at most 5 bullet points". |
| 7 | Does the prompt allow the model to ask and to say "I don't know"? | **Yes** | "If something is unclear and a wrong guess would waste the work, ask me first. If you do not know something, say "I don't know". Do not guess." |
| 8 | Does the prompt ask for a report that you can check? | **Yes** | "At the end, tell me which times you converted and how." |

## Fixes

**Question 2 (Done when).** The template names a missing goal or check as the most frequent problem. Your goal is fine, so the check is the main gap. Here is a proposal you can test by reading the summary:

```
## Done when
1. The summary is in English and has at most 5 bullet points, one per problem.
2. The bullets are ordered most urgent first.
3. Every time is given in CET. The M3 alarm (23:02 UTC on 19 December)
   appears as 00:02 CET on 20 December.
4. Each bullet names the machine, the problem, and its time or times in CET.
5. Machine M4 is not mentioned.
```

Criterion 3 lets you check the one conversion in the log. CET is UTC+1, so 23:02 UTC becomes 00:02 CET, and the date changes to 20 December. That conversion is the easiest place for a mistake.

**Question 4 (reason for the M4 rule).** I don't know why M4 should be left out, so I won't guess a reason. Please add one. Examples of possible reasons: M4 is switched off, it is under repair already, or another team looks after it. The reason helps the model decide what to do in a borderline case. Until you add it, the rule reads:

```
Do not mention machine M4, because missing: reason.
```

## Improved prompt

Here is your prompt in the field order of part A, with both fixes. Before you send it, replace the "missing: reason" placeholder in Rules.

```
## Goal
Our 3 shift supervisors read this summary at 06:00 and decide which machine
gets maintained first today.

## Situation
The log comes from 4 machines. Machine M3 writes its times in UTC, the others in CET.

## Task
Write a summary in English with at most 5 bullet points, one per problem,
most urgent first.

## Material
2026-12-19 22:14 CET M1 temperature 81 C (limit 80 C)
2026-12-19 23:02 UTC M3 vibration alarm level 2
2026-12-20 01:40 CET M2 oil pressure low
2026-12-20 03:55 CET M1 temperature 84 C (limit 80 C)

## Done when
1. The summary is in English and has at most 5 bullet points, one per problem.
2. The bullets are ordered most urgent first.
3. Every time is given in CET. The M3 alarm (23:02 UTC on 19 December)
   appears as 00:02 CET on 20 December.
4. Each bullet names the machine, the problem, and its time or times in CET.
5. Machine M4 is not mentioned.

## Good example
- M1: temperature above limit twice (81 C at 22:14, 84 C at 03:55 CET). Check cooling first.

## Rules
Convert all times to CET, because the supervisors work in CET.
Do not mention machine M4, because missing: reason.

## Questions and uncertainty
If something is unclear and a wrong guess would waste the work, ask me first.
If you do not know something, say "I don't know". Do not guess.

## Report
At the end, tell me which times you converted and how.
```
