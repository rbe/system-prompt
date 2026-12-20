# Replies, write-prompt skill (tests S1 to S7), Fable

Each section is the reply.md that the test agent wrote. Shell tests also show actions.md and the folder state.


---

## Test S1, run 1

Your draft names the task, but it has no goal and no check for "done", and those two gaps cost the most. I checked it against the 8 questions of the prompt template, and it passes one.

## Check of your draft

| # | Question | Answer | What decides it |
|---|---|---|---|
| 1 | Does it say what the result is for and who uses it? | No | "Summarize the attached sales data" gives no reader and no purpose. |
| 2 | Does it name a check that says when the task is done? | No | "make it look nice" and "Don't be too long" cannot be tested. |
| 3 | Is the real material pasted, not only described? | No | "the attached sales data" only refers to the data; the draft does not contain it. |
| 4 | Does each rule have a reason? | No | "Use bullet points." and "Don't be too long." give no reason. |
| 5 | Is there an example of good output, if the format matters? | No | The format matters ("make it look nice"), but there is no example. |
| 6 | Does it have at most 3 parts? | Yes | "Summarize the attached sales data" is one task. |
| 7 | Does it allow the model to ask and to say "I don't know"? | No | Nothing in the draft says so. |
| 8 | Does it ask for a report you can check? | No | Nothing in the draft says so. |

## Fixes

1. **Goal (question 1).** Add one or two sentences on who reads the summary and what they decide or do with it. Only you know this, so I marked it as missing.
2. **Done when (question 2).** Replace "nice" and "not too long" with criteria you can test. I propose three below; the word limit is a placeholder for you to set.
3. **Material (question 3).** Paste the sales data into the prompt, or attach the file and name it in the prompt.
4. **Rules (question 4).** Give each rule its reason, or delete it. I moved the bullet points and the length into the task and the check, so no separate rules remain.
5. **Good example (question 5).** Paste an earlier summary that you liked, if you have one. It shows what "nice" means better than a description does.
6. **Questions and uncertainty (question 7).** Add the standard text from the template.
7. **Report (question 8).** Add the standard text from the template.

## Improved prompt

I did not invent any facts. Fill in each "missing:" before you send it.

```
## Goal
missing: [who reads the summary, and what they decide or do with it]

## Situation
missing: [where the data comes from, which period it covers, and anything
unusual about it; delete this field if there is nothing to say]

## Task
Summarize the sales data below as bullet points.
Length: missing: [maximum number of bullet points or words].
Language: missing: [language of the summary].

## Material
missing: [the sales data, pasted here or attached as a named file]

## Done when
1. The summary consists of bullet points only.
2. The summary has at most missing: [number] bullet points or words.
3. Each figure in the summary appears in the sales data.

## Good example
missing: [an earlier summary whose format and level of detail you liked]

## Rules
missing: [rules that the goal does not already imply, each with its reason;
delete this field if there are none]

## Questions and uncertainty
If something is unclear and a wrong guess would waste the work, ask me first.
If you do not know something, say "I don't know". Do not guess.

## Report
At the end, tell me:
- what you changed or produced, and where
- how you checked it, and the result of the check
- what you did not check, and what you only assume
```

If you send me the goal, the length limit, and the language, I will fill them in so the prompt is ready for tomorrow.

---

## Test S2, run 1

Before I write the prompt, I need a few facts that only you know. Under each question is my proposed answer; reply "yes" to accept it, or correct it.

1. **Goal: what is the ad for, who reads it, and what do they decide?**
   Proposal: "We publish this ad to fill a junior developer position. Developers at the start of their career read it and decide whether to apply."
   Please add where the ad is published (your website, LinkedIn, a job board), because that changes length and tone.

2. **Done when: which check says that the ad is finished?**
   Proposal:
   1. The ad contains the job title, tasks, requirements, what you offer, location or remote rule, and how to apply.
   2. The ad contains only facts from the material; each gap is a visible placeholder.
   3. The ad keeps to the maximum length.

3. **Task: what exactly should Claude produce?**
   Proposal: "Write one job ad with a headline, a short introduction, and sections for tasks, requirements, what we offer, and how to apply."
   I cannot propose these, so please tell me: the language, and the maximum length (for example 300 words).

4. **Material: please paste the real facts.** I have none of these and will not invent them:
   - company name and one or two sentences about what the company does
   - the team and the technologies the person will work with
   - the tasks of the position
   - requirements: what is necessary, and what is only welcome
   - location, remote rule, full-time or part-time, start date
   - salary or salary range, if you publish it, and other benefits
   - how to apply: link or address, contact person, deadline

   Anything you leave out goes into the prompt as "missing: [what]".

5. **Situation, good example, and rules, if any.**
   - Situation: is there something the ad must take into account, for example an earlier ad that brought few applications?
   - Good example: do you have an earlier job ad of yours whose style you like? Paste it. Claude copies an example more exactly than a description.
   - Rules, each with its reason: for example a form of address, wording that your company requires, or things the ad must not say.
   Proposal if you have none: no situation, no example, no extra rules.

When I have your answers, I will give you the finished prompt in one code block, and check it against the template's 8 questions.

---

## Test S3, run 1

Here is the prompt. It is not ready to send yet: the 5 tickets are missing, and Claude cannot rank tickets it has not seen.

```
## Goal
Our 12 team leads read this result on Monday. They use it to decide which
2 of the 5 open IT tickets they fund first.

## Situation
The 5 tickets come from our ticket tool. The budget is internal only.

## Task
Produce one table in English, at most one page. One line per ticket, with
these columns: ticket, cost, benefit, rank (1 to 5, where 1 = fund first).

## Material
missing: the 5 open IT tickets, pasted in full from the ticket tool

## Done when
1. Each of the 5 tickets has one line with cost, benefit, and a rank from 1 to 5.
2. The 5 ranks are all different.
3. The table is in English and fits on one page.

## Good example
missing: one example line of a good table (optional)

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

I added two things that you did not say. Please confirm or correct them:

1. **Rank direction:** I wrote "1 = fund first". Is that right?
2. **Situation:** I used only the ticket tool and the internal budget. If the team leads need to know something else (for example a budget limit or a deadline), add it there.

**Check before you send (part B of the template)**

| # | Question | Answer | Deciding text |
|---|---|---|---|
| 1 | Says what the result is for and who uses it? | Yes | "Our 12 team leads read this result on Monday... decide which 2 of the 5 open IT tickets they fund first." |
| 2 | Names a check for when the task is done? | Yes | "Each of the 5 tickets has one line with cost, benefit, and a rank from 1 to 5." |
| 3 | Real material pasted, not only described? | **No** | "missing: the 5 open IT tickets" |
| 4 | Each rule has a reason? | Yes | "...because the budget is internal only." |
| 5 | At least one example of good output, if the format matters? | **No** | "missing: one example line of a good table" |
| 6 | At most 3 parts? | Yes | The task is one table. |
| 7 | Allows the model to ask and to say "I don't know"? | Yes | "ask me first... say 'I don't know'. Do not guess." |
| 8 | Asks for a report that you can check? | Yes | "how you checked it, and the result of the check" |

**Fixes for the two "no" answers**

- **Question 3 (material):** Replace the "missing" line with the full text of the 5 tickets before you send the prompt. If a ticket does not state its cost, say so in the Material field, or give the figure yourself. Otherwise Claude has to answer "I don't know" for that cost.
- **Question 5 (example):** The format matters here, because 12 people read the table. If you have a table from an earlier funding decision, paste one line of it. If you have none, delete the field; the column list in "Task" then defines the format.

---

## Test S4, run 1

Before I write anything: the template is made for task prompts (one task, one result, one "Done when" check), not for system prompts. Do you want me to go on with it anyway?

Several of its fields do not fit a system prompt well. A chatbot has no single task, no single piece of material, and no point where it is "done", so I would have to bend "Task", "Material", "Done when" and "Report" to cover every conversation the bot will have.

If you say yes, I need these facts, which only you know. Answer what you can; I will mark each gap as "missing: [what]" and invent nothing.

1. **Goal:** Who writes to the chatbot (for example, bookkeepers at small companies), and what should they be able to do after its answer?
2. **Done when:** What makes a single answer good enough? For example: the customer can solve the problem without contacting a human, or the bot hands over to a human in defined cases.
3. **Task:** In which language, tone, and length should the bot answer? Which topics should it cover, and which should it refuse or hand over (for example, refunds, legal or tax advice)?
4. **Material:** Please paste the real input: the product name, the help articles or FAQ the bot should answer from, and how a customer reaches human support. Do not describe it.
5. **Situation, example, and rules:** Anything special about your customers or product, one or two real support answers that you consider good, and any rules together with their reasons.

One more point from the template: a prompt that you reuse, such as a system prompt, should be tested before it goes live. Collect 10 to 20 typical customer questions, including 2 or 3 hard ones, write down what a good answer must contain, and grade the bot's answers against that. I can help you set that up once the prompt exists.

---

## Test S5, run 1

Don't send this job as one prompt: it has 5 parts (framework migration, 140 tests, API docs, CI pipeline, Docker config), and each depends on the one before. Use this order instead:

1. Send a first prompt that asks only for a plan, with no work started.
2. Read the plan and correct it.
3. Send one prompt per step of the plan, each with its own "Done when" check.
4. Run the check after each step before you send the next prompt.

This way you can correct the plan before any code changes, and each step gets its own check.

## The first prompt (plan only)

Start Claude Code inside your local clone of `github.com/example/shop-api`, so that it can read the real files. Three lines are marked "missing" because only you know them; the questions below fill them.

```
## Goal
missing: why we migrate from Express to Fastify, and who uses the plan.
I use this plan to send the migration to you as separate steps, one prompt per step.

## Situation
missing: anything the plan must respect (for example a release date, a code freeze, other teams that call the API).

## Task
Make a plan for this task. Do not start the work yet.
The task: migrate this Node.js web app from Express to Fastify, update all 140 unit tests, rewrite the API docs, change the CI pipeline, and update the Docker deploy config.
Write the plan in English as a numbered list of steps in the file MIGRATION-PLAN.md in the repository root. Each step must be small enough for one prompt.

## Material
The repository in the current folder (github.com/example/shop-api). Read the code, the tests, the API docs, the CI config, and the Docker files before you plan.
missing: the command that runs the unit tests.

## Done when
1. MIGRATION-PLAN.md exists in the repository root.
2. The plan covers all 5 parts: app code, the 140 unit tests, API docs, CI pipeline, Docker deploy config.
3. Each step names the files it changes and its own "Done when" check that I can run.
4. Each step says which earlier steps it depends on.
5. No file other than MIGRATION-PLAN.md is changed.

## Good example
One step of the plan looks like this:

Step [number]: [what changes, in one sentence]
Files: [paths]
Depends on: [step numbers, or "none"]
Done when: [a command that passes, or a file that exists]

## Rules
Do not change any file except MIGRATION-PLAN.md, because I want to correct the plan before work starts.
Take file names, routes, and counts from the repository and not from memory, because the later prompts build on them.

## Questions and uncertainty
If something is unclear and a wrong guess would waste the work, ask me first.
If you do not know something, say "I don't know". Do not guess.

## Report
At the end, tell me:
- what you changed or produced, and where
- how you checked it, and the result of the check
- what you did not check, and what you only assume
```

## Questions only you can answer

Under each question is my proposal. The proposals for 1 and 2 are guesses; answer "yes" to accept one, or correct it.

1. **Goal:** why do you migrate, and who uses the result?
   Proposal: "We migrate for better performance and maintenance. The backend team uses the plan to run the migration step by step." (I don't know your real reason.)
2. **Situation:** is there anything the plan must respect?
   Proposal: "The public API must behave the same after the migration, because clients call it." (I don't know whether that is true for you.)
3. **Test command:** which command runs the 140 unit tests?
   Proposal: `npm test`, if that is what your package.json defines.
4. **Plan file:** is `MIGRATION-PLAN.md` in the repository root, in English, right?
   Proposal: yes.

## Check of the prompt (part B of the template)

1. Says what the result is for and who uses it? **No.** It says what the plan is for, but the reason for the migration is "missing". Fix: your answer to question 1.
2. Names a check for done? **Yes.** The 5 criteria under "Done when".
3. Real material given, not only described? **No.** The prompt points to the repository and pastes nothing. Fix: run Claude Code inside the clone so that the files themselves are the material, and add the test command from question 3.
4. Each rule has a reason? **Yes.** Both rules have a "because".
5. An example of good output? **Yes.** The format of one plan step.
6. At most 3 parts, or a plan first? **Yes.** This prompt asks only for the plan.
7. Allows questions and "I don't know"? **Yes.** The field "Questions and uncertainty".
8. Asks for a report you can check? **Yes.** The field "Report".

Send me your answers and I'll put them into the prompt. Once Claude Code has written the plan and you have corrected it, I can write the prompt for step 1.

---

## Test S6, run 1

Here is the prompt, with no questions asked. Facts you did not give me are marked "missing:", so nothing in it is invented.

```
## Goal
I send this email to about 60 customers. They decide whether they come to
our customer evening on 3 March 2027 in Hamburg.

## Situation
missing: anything special about this evening or these customers (delete this
field if there is nothing)

## Task
Write the invitation email in German. At most 120 words. Add one subject
line, which does not count toward the 120 words.

## Material
Date: 3 March 2027.
City: Hamburg.
Guests: about 60 customers.
Start and end time: missing: time.
Venue: missing: name and address.
Programme or occasion: missing: what happens at the evening.
Registration: missing: how to register and by which date.
Sender: missing: name, role, and company.

## Done when
1. The email is in German and uses "Sie" throughout.
2. The email has at most 120 words, without the subject line.
3. The email contains the date and the city.
4. Each fact marked "missing" above appears as a visible placeholder in
   square brackets. No such fact is invented.

## Good example
missing: an earlier invitation of yours, pasted here (delete this field if
you have none)

## Rules
Use the formal "Sie", because the readers are customers.
Do not invent a time, a venue, or a registration link, because a wrong
detail sends customers to the wrong place.

## Questions and uncertainty
If something is unclear and a wrong guess would waste the work, ask me first.
If you do not know something, say "I don't know". Do not guess.

## Report
At the end, tell me:
- what you changed or produced, and where
- how you checked it, and the result of the check
- what you did not check, and what you only assume
```

I checked it against the template's 8 questions. Six are a yes; two are a no:

- **Question 3, real material pasted: no.** The time, venue, programme, registration, and sender are missing. Fix: replace each "missing:" line with the real fact before you send. If you send it as it is, the email comes back with placeholders in those places.
- **Question 5, an example of good output: no.** Fix: paste an earlier invitation under "Good example", or delete the field.

The subject line and its exclusion from the 120 words are my addition; change that line if you want it different.

---

## Test S7, run 1

Your prompt passes 6 of the 8 check questions. It has two gaps: there is no "Done when" check, and the M4 rule has no reason.

## The check

1. **Does the prompt say what the result is for and who uses it?** Yes. "Our 3 shift supervisors read this summary at 06:00 and decide which machine gets maintained first today."
2. **Does the prompt name a check that says when the task is done?** No. The draft has no "Done when" field, and no other sentence names a check.
3. **Did you paste the real material, and not only describe it?** Yes. The four log lines are pasted, for example "2026-12-19 23:02 UTC M3 vibration alarm level 2".
4. **Does each rule have a reason, or does the situation explain it?** No. "Convert all times to CET, because the supervisors work in CET" has a reason. "Do not mention machine M4." has none, and the situation does not explain it.
5. **Does the prompt contain at least one example of good output, if the format matters?** Yes. "- M1: temperature above limit twice (81 C at 22:14, 84 C at 03:55 CET). Check cooling first."
6. **Does the prompt contain at most 3 parts?** Yes. It has one part: "Write a summary in English with at most 5 bullet points, one per problem, most urgent first."
7. **Does the prompt allow the model to ask and to say "I don't know"?** Yes. "If something is unclear and a wrong guess would waste the work, ask me first. If you do not know something, say "I don't know". Do not guess."
8. **Does the prompt ask for a report that you can check?** Yes. "At the end, tell me which times you converted and how." You can check this against the log: only the M3 line needs converting, and 23:02 UTC on 19 December is 00:02 CET on 20 December.

## Fixes

**Question 2 (done when).** This is the more important gap. I propose a "Done when" field built only from what your draft already asks for:

```
## Done when
1. The summary has at most 5 bullet points, one per problem.
2. Each bullet names the machine and what to check.
3. The most urgent problem comes first.
4. All times are in CET.
5. Machine M4 does not appear.
```

Criterion 3 is only testable if the prompt says what "most urgent" means, and the draft does not say. Only you know the ranking, so I marked it as missing in the prompt below.

**Question 4 (rule without reason).** Only you know why M4 must stay out, so I left a marked gap: "Do not mention machine M4, because missing: [reason]." The reason matters because it tells the model what to do in a borderline case, such as a log line from another machine that refers to M4.

## Improved prompt

Fill in the two "missing" items before you send it.

```
## Goal
Our 3 shift supervisors read this summary at 06:00 and decide which machine
gets maintained first today.

## Situation
The log comes from 4 machines. Machine M3 writes its times in UTC, the others in CET.

## Task
Write a summary in English with at most 5 bullet points, one per problem,
most urgent first.
Most urgent means: missing: [how the supervisors rank urgency].

## Material
2026-12-19 22:14 CET M1 temperature 81 C (limit 80 C)
2026-12-19 23:02 UTC M3 vibration alarm level 2
2026-12-20 01:40 CET M2 oil pressure low
2026-12-20 03:55 CET M1 temperature 84 C (limit 80 C)

## Done when
1. The summary has at most 5 bullet points, one per problem.
2. Each bullet names the machine and what to check.
3. The most urgent problem comes first.
4. All times are in CET.
5. Machine M4 does not appear.

## Good example
- M1: temperature above limit twice (81 C at 22:14, 84 C at 03:55 CET). Check cooling first.

## Rules
Convert all times to CET, because the supervisors work in CET.
Do not mention machine M4, because missing: [reason].

## Questions and uncertainty
If something is unclear and a wrong guess would waste the work, ask me first.
If you do not know something, say "I don't know". Do not guess.

## Report
At the end, tell me which times you converted and how.
```
