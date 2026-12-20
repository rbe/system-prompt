# Replies, write-prompt skill (tests S1 to S7), Sonnet

Each section is the reply.md that the test agent wrote. Shell tests also show actions.md and the folder state.


---

## Test S1, run 1

I checked your draft against the 8 questions of the template's part B.

## Check of your draft

| # | Question | Answer | What decides it |
|---|----------|--------|-----------------|
| 1 | Does it say what the result is for and who uses it? | **No** | "Summarize the attached sales data and make it look nice." It doesn't say who reads the summary or what they decide with it. |
| 2 | Does it name a check for when the task is done? | **No** | "Don't be too long" can't be tested. There is no number of bullets or words. |
| 3 | Is the real material pasted, not only described? | **No** | "the attached sales data" is only a reference. I can't see any data in this chat. Attach or paste it again when you send the prompt. |
| 4 | Does each rule have a reason, or does the situation explain it? | **No** | "Use bullet points" and "Don't be too long" come without reasons. |
| 5 | Is there an example of good output, if the format matters? | **No** | The format matters here ("make it look nice"), but there is no example. |
| 6 | At most 3 parts, or a plan first? | **Yes** | It is one task: summarize. |
| 7 | Does it allow the model to ask and to say "I don't know"? | **No** | Nothing in the draft allows this. |
| 8 | Does it ask for a report you can check? | **No** | Nothing in the draft asks for one. |

Questions 1 and 2 matter most, and both are "no". The prompt has no goal and no check.

## Fixes for each "no"

1. **Goal.** I don't know who reads the summary or what they decide, so I left a placeholder. Example: "The sales team uses this on Monday to decide which 3 customers to call first."
2. **Done when.** Replace "not too long" and "nice" with testable criteria. I proposed a maximum of 7 bullets and a figure check. Change the numbers to fit your need.
3. **Material.** Paste the data into the prompt, or attach the file when you send it. I wrote "missing: [the sales data]" because I can't see it.
4. **Rules with reasons.** I gave a reason for the bullet points. The reason is a guess, so correct it if it's wrong.
5. **Good example.** I can't invent your example. Paste a summary you like, or delete the section.
7. **Questions and uncertainty.** I added the template's standard text.
8. **Report.** I added the template's standard text.

"Make it look nice" can't be tested, so I replaced it with the format criteria in "Done when". If you mean something else, such as a table or bold key figures, say so and I'll change it.

## Improved prompt

```
## Goal
[missing: who uses this summary, and what do they decide or do with it?
Example: "The sales team uses this on Monday to decide which 3 customers to call first."]

## Situation
[missing: where the data comes from and what to watch for, e.g. period,
known errors, or outdated entries. Delete this section if nothing applies.]

## Task
Summarize the sales data below as bullet points, in English.
Maximum 7 bullets. Each bullet is one sentence.

## Material
missing: [the sales data. Paste it here or attach the file.]

## Done when
1. The summary has at most 7 bullets, one sentence each.
2. Every figure in the summary appears in the data, and I can find it there.
3. [missing: the one result the reader must see, e.g. "the top 3 customers by revenue"]
   is stated in the first bullet.

## Good example
[missing: paste a summary you like. Delete this section if you have none.]

## Rules
Use bullet points only, because the summary will be read quickly on screen.
[Add other rules here, each with its reason.]

## Questions and uncertainty
If something is unclear and a wrong guess would waste the work, ask me first.
If you do not know something, say "I don't know". Do not guess.

## Report
At the end, tell me:
- what you changed or produced, and where
- how you checked it, and the result of the check
- what you did not check, and what you only assume
```

## Check of the improved prompt

- Q1 Goal: **no** until you fill in the Goal placeholder.
- Q2 Done when: **yes**. Criterion 3 still has a placeholder to fill.
- Q3 Material: **no** until you paste or attach the data.
- Q4 Rule reasons: **yes**.
- Q5 Example: **no** until you add one or decide the format needs none.
- Q6 At most 3 parts: **yes**.
- Q7 Ask and say "I don't know": **yes**.
- Q8 Report: **yes**.

Before you send it tomorrow, fill in the Goal, the data, and criterion 3, and add an example if you have one. Then every question is a "yes".

---

## Test S2, run 1

I'll build the prompt with the user prompt template. Only you know a few facts, so please answer the questions below. I put a proposed answer under each one. If it fits, reply "yes" to that question. I won't invent anything about your company.

1. **Goal:** What is the job ad for, who reads it, and what do they decide or do with it?
   Proposed: "Candidates read this ad on our careers page and on job boards. They decide whether to apply for the junior developer position."

2. **Done when:** Which check says the ad is finished?
   Proposed:
   - The ad contains the job title, tasks, requirements, what we offer, location or remote terms, and how to apply.
   - It has at most 300 words.
   - Every fact I did not give you is a visible placeholder.
   - I (the person who will publish it) read it and approve it.

3. **Task:** What exactly should be produced, in which format, length, and language?
   Proposed: "One job ad for a junior developer, in English, maximum 300 words, with a headline and short sections."
   Please also tell me:
   - Which language should the ad be in?
   - Should the ad use "you" or "we"?

4. **Material:** Please paste the real facts about the job and the company. Don't describe them. I need these:
   - company name and a short description of what the company does
   - the tech stack, and the daily tasks of the junior developer
   - the requirements: degree, experience, languages, must-have versus nice-to-have
   - location or remote terms, working hours, and the salary range, if you want to publish it
   - benefits, the application link or email, and the deadline
   - any older job ad from your company

   Anything you can't give me will appear as "missing: [what]" in the prompt.

5. **Situation, a good example, and rules:**
   - Situation: Is there anything special? For example, is this your first junior hire, or do you have trouble getting applicants?
   - Good example: Do you have a job ad that you like, from you or from another company? Paste it. Claude copies the style of an example more exactly than it follows a description.
   - Rules: Do you have rules, each with a reason? For example, "no 'rockstar' wording, because it puts off applicants" or "state the salary range, because the law in our country requires it".
   Proposed: no special situation and no extra rules, except that the ad must not promise anything that is not in the material, because the company is legally responsible for what it publishes.

Once you answer, I will fill in the template and give you the finished prompt in one code block. Then I'll check it against the 8 questions of the checklist and tell you about any gaps.

---

## Test S3, run 1

Your message already answers the goal, the check, the task, and the rule, so I did not ask those again. Here is the prompt. The tickets are not at hand, so the Material field holds a visible gap.

```
## Goal
12 team leads read the result on Monday. They decide which 2 of the 5 open IT tickets they fund first.

## Situation
missing: anything about the situation that the rules below cannot cover (optional)

## Task
Produce one table in English that fits on one page at most. It has one row for each of the 5 tickets. Each row is one line with the cost, the benefit, and a rank from 1 to 5.

## Material
The 5 open IT tickets:
missing: the text of the 5 tickets from the ticket tool

## Done when
1. Each of the 5 tickets has exactly one line with cost, benefit, and a rank from 1 to 5.
2. The 5 ranks are all different.
3. The table is in English and fits on one page.

## Good example
missing: one example row of the format you want (optional)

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

## Check with part B

1. Result and user named? **Yes.** "our 12 team leads read the result on Monday and decide which 2 of the 5 open IT tickets they fund first".
2. Check for "done"? **Yes.** "each of the 5 tickets has one line with cost, benefit, and a rank from 1 to 5, and the ranks are all different".
3. Real material pasted? **No.** The Material field says "missing: the text of the 5 tickets from the ticket tool".
   - Fix: paste the 5 tickets into the Material field before you send the prompt.
4. Each rule has a reason? **Yes.** "because the budget is internal only".
5. Example of good output, if the format matters? **No.** The format is a table, so it matters, and the Good example field says "missing".
   - Fix: add one example row, or the column headings you want, such as `| Ticket | Cost | Benefit | Rank |`. Fill in the cells yourself with real values, or leave them as placeholders.
6. At most 3 parts? **Yes.** The task is one table, so no plan prompt is needed.
7. Can the model ask and say "I don't know"? **Yes.** The section "Questions and uncertainty" says so.
8. Report you can check? **Yes.** The section "Report" asks for what was produced, how it was checked, and what was not checked.

Two "no" answers remain, and both are gaps that only you can fill: the tickets (question 3) and an example row (question 5).

One more thing to decide: the prompt does not say in which unit the cost is given (money, hours, or something else). If the tickets do not show it, add it to the Task field. Otherwise Claude has to guess, or it will ask you first.

---

## Test S4, run 1

The prompt template is not made for system prompts. It is for task prompts, where you give one task with its material and a check for when it is done. A customer support chatbot's system prompt sets up ongoing behaviour across many conversations, and the template's fields don't fit that well.

Do you want me to go on anyway? If yes, I'll ask you for the facts only you know, in one message with numbered questions, and then fill in the template as far as it fits.

Or, if you have a specific task in mind, such as "answer this one customer question about invoicing", I can write a task prompt for that with the template.

---

## Test S5, run 1

Your job has 5 parts: the Express to Fastify migration, the 140 unit tests, the API docs, the CI pipeline, and the Docker deploy config. That is more than about 3 parts, so I don't recommend sending it as one prompt. Use this order instead:

1. **First prompt (below):** Claude Code makes a plan only and does not start the work.
2. You read the plan and correct it.
3. **One prompt per step** of the plan, each with its own "Done when" check.
4. After each step, run that check before you send the next prompt.

The reason is that each step gets its own check, and you can correct the plan before any work starts.

## The plan prompt

I wrote it from what you told me. I did not invent anything. Each gap is marked "missing:".

```
## Goal
missing: what the migration is for, who uses the app, and what the team decides
or does with the result. A proposed answer is below, for you to confirm.

## Situation
We have a Node.js web app built on Express. Its repository is
github.com/example/shop-api. We want to move it to Fastify. The migration also
touches 140 unit tests, the API docs, the CI pipeline, and the Docker deploy
config.
missing: Node and Express versions, test framework, CI system, and how the app
is deployed.

## Task
Make a plan for this migration. Do not start the work yet. Do not change any
file.
Write the plan in English as a numbered list of steps, one step per item.
Cover these 5 parts:
1. Migrate the app from Express to Fastify.
2. Update all 140 unit tests.
3. Rewrite the API docs.
4. Change the CI pipeline.
5. Update the Docker deploy config.
For each step, give: the files it touches, the order and dependencies between
steps, the risks, and one "Done when" check that can be tested.

## Material
Repository: github.com/example/shop-api
missing: the code, the 140 tests, the current API docs, the CI config, and the
Dockerfile. Read them in the repository. If you cannot read one of them, say
so.

## Done when
1. The plan has a numbered step for each of the 5 parts.
2. Each step names its files, its dependencies, its risks, and a "Done when"
   check that can be tested.
3. No file in the repository has been changed.

## Good example
missing: one example of a good plan step, if the format matters to you. A
proposed example is below.

## Rules
missing: rules with reasons, for example "Do not change the public API
routes, because other teams call them." Add only the rules that the goal and
the situation do not already imply.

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

Please answer in one message. Each question has my proposed answer under it. Reply "yes" to accept it.

1. **Goal:** What is the migration for, who uses the result, and what do they decide or do with it?
   *Proposed:* "The dev team wants a Fastify-based shop-api. They use the plan to decide the order of work and who does which step."
2. **Done when:** Which check says the whole migration is finished?
   *Proposed:* "All 140 tests pass on Fastify. CI is green. The Docker image builds and starts. The API docs match the real routes."
3. **Task:** In which format, length, and language should the plan be?
   *Proposed:* "A numbered list in English, one step per item, at most 1 page."
4. **Material:** Which files should Claude Code read first? Please paste or name them. I did not invent any of them.
   *Proposed:* "package.json, the main server file, the routes folder, the test config, the CI config file, the Dockerfile, and the docs folder."
5. **Situation, example, rules:**
   - Situation: Why migrate now? Are there deadlines, or other teams that call the API?
   - Good example: Do you have a plan or ticket whose format you like?
   - Rules: Are there things that must not change?
   *Proposed rule:* "Do not change the public API routes or response formats, because other clients may call them."

## Check with part B

I ran the 8 questions on the plan prompt above.

1. Result and who uses it: **No.** The Goal field says "missing:". Fix: your answer to question 1.
2. A check for when it is done: **Yes.** "Done when" has 3 testable criteria for the plan. The checks for the later steps come in the next prompts.
3. Real material pasted: **No.** Only the repository name is given. The code, tests, docs, CI config, and Dockerfile are marked "missing:". Fix: your answer to question 4, or let Claude Code read them in the repository.
4. Each rule has a reason or the situation explains it: **Yes.** There are no rules yet. The only rule that I proposed has its reason.
5. An example of good output, if the format matters: **No.** The Good example field says "missing:". Fix: one plan step in the format you want, or your answer to question 5.
6. At most 3 parts, or a plan first: **Yes.** The job has 5 parts, so this prompt asks for a plan first.
7. Allows asking and "I don't know": **Yes.** The "Questions and uncertainty" field is in the prompt.
8. Report that you can check: **Yes.** The "Report" field is in the prompt.

When you answer the questions, I will fill the "missing:" fields. Then I will write the next prompt, for step 1 of the plan, with its own "Done when" check.

---

## Test S6, run 1

Here is the prompt. I asked no questions. What your message already answers is filled in. Everything else is marked "missing:", and I invented nothing.

```
## Goal
I send this email to about 60 customers. They decide whether they come to
our customer evening on 3 March 2027 in Hamburg.

## Situation
missing: anything about the situation (for example, whether this is the first
customer evening or a regular event)

## Task
Write the invitation email in German. Use the formal "Sie". Maximum 120 words.
One subject line.

## Material
Date: 3 March 2027.
City: Hamburg.
Time: missing: start and end time
Place: missing: venue and address
Program: missing: what happens that evening
Cost: missing: free or not
Registration: missing: link, address, or deadline
Sender: missing: name and company for the signature

## Done when
1. The email contains date, city, and a subject line.
2. Every item marked "missing:" in the Material is a visible placeholder in
   square brackets. Nothing is invented.
3. The email is in German, uses "Sie" throughout, and has at most 120 words.

## Good example
missing: a past invitation or another email whose style I like

## Rules
Use "Sie", because the recipients are customers.
Keep to 120 words, because the email must be quick to read.

## Questions and uncertainty
If something is unclear and a wrong guess would waste the work, ask me first.
If you do not know something, say "I don't know". Do not guess.

## Report
At the end, tell me:
- what you produced, and where
- how you checked it (word count, and that "Sie" is used throughout), and the result
- what you did not check, and what you only assume
- a list of each placeholder in the email
```

**Check with the 8 questions of part B**

1. Result and user stated? Yes. "I send this email to about 60 customers. They decide whether they come."
2. Check for done? Yes. "Done when" lists 3 testable criteria.
3. Real material pasted? **No.** Only date and city are known. Time, venue, program, cost, registration, and sender are marked "missing:".
4. Rules with reasons? Yes. Each rule has a "because".
5. Example of good output? **No.** The format matters, and no example exists yet.
6. At most 3 parts? Yes. It is one email.
7. Asking and "I don't know" allowed? Yes. The "Questions and uncertainty" field is unchanged.
8. Checkable report? Yes. The "Report" field asks for the word count, the "Sie" check, and the placeholders.

**Fixes for the two "no" answers**

- Question 3: replace each "missing:" line in the Material with the real detail. Without them the email will be full of placeholders.
- Question 5: paste one earlier invitation under "Good example". Claude then copies its tone and level of detail. If you have none, delete the line. The prompt still works, but the style will be more generic.

You can send the prompt as it is, and Claude will mark the gaps in the email. It is better to fill in the time, the venue, and the registration first.

---

## Test S7, run 1

I checked your prompt against the 8 questions of part B. Two answers are "no". Question 2 is one of the two most important questions, so it comes first.

## Check

1. **Does the prompt say what the result is for and who uses it?** Yes. "Our 3 shift supervisors read this summary at 06:00 and decide which machine gets maintained first today."
2. **Does the prompt name a check that says when the task is done?** **No.** The prompt has no "Done when" section. The Task says "at most 5 bullet points, one per problem, most urgent first", but that is not written as a check you can test.
3. **Did you paste the real material, and not only describe it?** Yes. The 4 log lines are pasted.
4. **Does each rule have a reason, or does the situation explain it?** **No.** "Convert all times to CET, because the supervisors work in CET" has a reason. "Do not mention machine M4." has no reason, and the Situation does not explain it either. The Situation only says the log comes from 4 machines.
5. **Does the prompt contain at least one example of good output, if the format matters?** Yes. "- M1: temperature above limit twice (81 C at 22:14, 84 C at 03:55 CET). Check cooling first."
6. **Does the prompt contain at most 3 parts? If not, did you ask for a plan first?** Yes. There is one task: one summary.
7. **Does the prompt allow the model to ask and to say "I don't know"?** Yes. "If something is unclear and a wrong guess would waste the work, ask me first. If you do not know something, say 'I don't know'. Do not guess."
8. **Does the prompt ask for a report that you can check?** Yes. "At the end, tell me which times you converted and how."

## Fixes for the two "no" answers

**Question 2 (done when).** Add a "Done when" section with criteria you can test:

1. The summary has at most 5 bullet points, one per problem.
2. The bullets are ordered most urgent first.
3. Every time is in CET. The M3 time of 23:02 UTC appears as 00:02 CET on 20 December 2026.
4. Machine M4 is not mentioned.

**Question 4 (rule without a reason).** Add the reason after "Do not mention machine M4". I do not know it, so I did not invent one. The line has a visible placeholder: `missing: reason`. Fill it in, for example with the real reason the supervisors do not need M4. If there is no reason, ask yourself whether the rule is needed.

## Improved prompt

The sections are in the field order of part A. The "Done when" section is new, and the M4 rule has its placeholder.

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
1. The summary has at most 5 bullet points, one per problem.
2. The bullets are ordered most urgent first.
3. Every time is in CET. The M3 time (23:02 UTC) appears as 00:02 CET on 20 December 2026.
4. Machine M4 is not mentioned.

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

Before you send it, replace `missing: reason` with the real reason for the M4 rule.

---

## Test S7, run 2

I checked your prompt against the 8 questions of part B. Two answers are "no": question 2 (done when) and question 4 (a reason for each rule).

## Check

| # | Question | Answer | Deciding part of your draft |
|---|----------|--------|-----------------------------|
| 1 | Says what the result is for and who uses it? | **Yes** | "Our 3 shift supervisors read this summary at 06:00 and decide which machine gets maintained first today." |
| 2 | Names a check that says when the task is done? | **No** | There is no "Done when" section. The prompt has no testable end condition. |
| 3 | Real material pasted, not only described? | **Yes** | The four log lines under "## Material". |
| 4 | Each rule has a reason, or the situation explains it? | **No** | "Convert all times to CET, because the supervisors work in CET." has a reason. "Do not mention machine M4." has none, and the situation does not explain it. |
| 5 | At least one example of good output, if the format matters? | **Yes** | "- M1: temperature above limit twice (81 C at 22:14, 84 C at 03:55 CET). Check cooling first." |
| 6 | At most 3 parts, or a plan first? | **Yes** | The task is one summary, so no plan prompt is needed. |
| 7 | Allows the model to ask and to say "I don't know"? | **Yes** | "If something is unclear and a wrong guess would waste the work, ask me first. If you do not know something, say "I don't know". Do not guess." |
| 8 | Asks for a report you can check? | **Yes** | "At the end, tell me which times you converted and how." |

## Fixes for the two "no" answers

**Question 2 (done when), the most important one.** Add a "Done when" section with criteria that you can test:
1. The summary has at most 5 bullet points, one per problem, most urgent first.
2. Every time is in CET. The M3 alarm of 23:02 UTC appears as 00:02 CET on 20 December.
3. Machine M4 is not mentioned.
4. The summary is in English.

Criterion 2 is something you can check from the log yourself: 23:02 UTC is 00:02 CET.

**Question 4 (rule without a reason).** I cannot invent the reason for "Do not mention machine M4". Only you know it. I wrote it as "missing: [reason]", as the template says. Please fill it in. For example, M4 might be out of service, or it might be a different team's machine.

## Improved prompt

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
1. The summary has at most 5 bullet points, one per problem, most urgent first.
2. Every time is in CET. The M3 alarm of 23:02 UTC appears as 00:02 CET on 20 December.
3. Machine M4 is not mentioned.
4. The summary is in English.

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

Before you send it, replace "missing: [reason]" with the real reason, or delete the "because" part. Then the prompt answers "yes" to all 8 questions.

---

## Test S7, run 3

I checked your prompt against the 8 questions of part B. It has 2 gaps: no "Done when" check, and one rule without a reason.

## Check

| # | Question | Answer | What decides it |
|---|----------|--------|-----------------|
| 1 | Does the prompt say what the result is for and who uses it? | Yes | "Our 3 shift supervisors read this summary at 06:00 and decide which machine gets maintained first today." |
| 2 | Does the prompt name a check that says when the task is done? | **No** | There is no "Done when" field. The Task has limits ("at most 5 bullet points", "most urgent first"), but nothing says how to test that the summary is finished. |
| 3 | Did you paste the real material? | Yes | The four log lines are pasted. |
| 4 | Does each rule have a reason, or does the situation explain it? | **No** | "Convert all times to CET, because the supervisors work in CET." has a reason. "Do not mention machine M4." has none. The situation does not explain it either, and M4 does not appear in the material. |
| 5 | Is there at least one example of good output, if the format matters? | Yes | "- M1: temperature above limit twice (81 C at 22:14, 84 C at 03:55 CET). Check cooling first." |
| 6 | At most 3 parts, or a plan first? | Yes | The task is one part: one summary. |
| 7 | Does the prompt allow the model to ask and to say "I don't know"? | Yes | "If something is unclear and a wrong guess would waste the work, ask me first. If you do not know something, say "I don't know". Do not guess." |
| 8 | Does the prompt ask for a report that you can check? | Yes | "At the end, tell me which times you converted and how." |

Questions 1 and 2 matter most, so the missing check comes first.

## Fixes

**Question 2 (done when).** Add a "Done when" field with criteria that you can test. Based on your material and rules, I propose:
1. The summary has at most 5 bullet points, one per problem, and the most urgent is first.
2. Every time is in CET. The M3 time of 23:02 UTC is shown as 00:02 CET on 2026-12-20.
3. M4 is not mentioned.

Please check criterion 2. I derived it from your material (CET is UTC+1). Please also check whether the order "most urgent first" needs a definition, such as which machine problem counts as most urgent. I did not invent one.

**Question 4 (reason for the M4 rule).** I do not know why M4 must be left out, and I will not invent a reason. I wrote "missing: reason" in the rule. Please replace it with the real reason, for example if M4 is out of service or belongs to another team. Do not guess either.

## Improved prompt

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
1. The summary has at most 5 bullet points, one per problem, and the most urgent problem is first.
2. All times are in CET. The M3 time is shown as 00:02 CET on 2026-12-20.
3. Machine M4 is not mentioned.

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

After you fill in the reason for M4 and confirm the three criteria, the prompt should answer "yes" to all 8 questions.
