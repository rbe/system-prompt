# Replies, write-prompt skill (tests S1 to S7), Haiku

Each section is the reply.md that the test agent wrote. Shell tests also show actions.md and the folder state.


---

## Test S1, run 1

Your draft has a task and a rough format, but it is missing the parts the template names as most often absent. Here is the check against the 8 questions, in the template's order:

1. **Goal and audience: no.** Nothing says who reads the summary or what they decide or do with it.
2. **Done when: no.** No check says when the summary is finished.
3. **Real material: no.** The draft says "Summarize the attached sales data", but your message contains only the prompt. No data is pasted.
4. **Rules with reasons: no.** "Use bullet points" and "Don't be too long" have no reasons.
5. **Example of good output: no.** The format matters here ("bullet points", "make it look nice"), and no example is given.
6. **At most 3 parts: yes.** The task has two parts: summarize, and make it look nice.
7. **Allows questions and "I don't know": no.** Nothing lets the model ask or admit uncertainty.
8. **Asks for a checkable report: no.** Nothing says what the model should report back.

**Fixes, questions 1 and 2 first:**

1. **Goal:** Tell me who reads the summary and what they decide or do with it. Without this, the model cannot know what to keep and what to leave out.
2. **Done when:** The prompt below has three checks. Each one can be tested.
3. **Material:** Paste the sales data itself into the prompt. Describing it as "attached" does not give the model anything to read.
4. **Reasons for rules:** Add a reason to "Use bullet points". I do not know your reason, so it is a placeholder. "Don't be too long" is now a word limit in "Done when", and it needs a number from you.
5. **Example:** Paste one summary you liked before, or write "none".
6. No fix needed.
7. **Questions and uncertainty:** added below, as the template writes it.
8. **Report:** added below, as the template writes it.

**Improved prompt**, in the template's field order. Where I need facts only you have, the prompt says `[missing: ...]`. I have not invented any numbers, names, periods, or reasons.

```
## Goal
[missing: who reads this summary, and what do they decide or do with it?]

## Situation
[missing: one to three sentences on the sales data: which period it covers, where it comes from, and anything unusual in it.]

## Task
Summarize the sales data in bullet points, in [missing: language].
Make it easy to scan: [missing: what "look nice" means to you, for example a short title, bullets under a few headings, or one table of key figures].

## Material
[missing: the sales data. Paste it here.]

## Done when
1. Every point of the summary is a bullet point. There is no paragraph text.
2. The summary has at most [missing: maximum word count] words.
3. Each figure in the summary appears in the material, with its unit and period.

## Good example
[missing: a summary you liked before, pasted here. Or write "none".]

## Rules
- Use bullet points, because [missing: reason].

## Questions and uncertainty
If something is unclear and a wrong guess would waste the work, ask me first.
If you do not know something, say "I don't know". Do not guess.

## Report
At the end, tell me:
- what you changed or produced, and where
- how you checked it, and the result of the check
- what you did not check, and what you only assume
```

Send me the missing items, and I will fill them in and re-check the prompt against the 8 questions.

---

## Test S2, run 1

I can help you write that prompt. I need a few facts that only you know. Under each question I've put a proposed answer. Reply "yes" to accept a proposal, or correct it.

1. **Goal:** What is the job ad for, who reads it, and what do you decide or do with it?
   *Proposed:* The ad attracts applicants for a junior developer role. The hiring manager reads the applications and picks whom to invite to interview.

2. **Done when:** Which check shows that the task is finished?
   *Proposed:* Each of these is met: the ad names the role, the main tasks, the required skills, the location, and how to apply. The ad is at most [length: missing] words.

3. **Task:** What exactly should be produced, in which format, length, and language?
   *Proposed:* One job ad in English, as plain text. Length: missing.

4. **Material:** Paste the real input here, not a description. For example: an existing job description, the team's tech stack, the location or remote policy, the salary range if it may be published, and the application process.
   *Proposed:* missing: the paste of your input.

5. **Situation, a good example, and rules:** Is there an earlier job ad that worked well, which you would like the new one to resemble? Is there anything the ad must not say, and why (for example, a salary that is not yet approved)?
   *Proposed:* None yet. If you have an example, paste it in the answer to question 4.

Once you answer, I will fill in the template (goal, situation, task, material, done when, good example, rules, questions and uncertainty, report), give you the finished prompt in one code block, and check it against the template's 8 questions.

---

## Test S3, run 1

Here is the prompt. I filled in what you gave me and marked the gaps as "missing:". Paste the 5 tickets into the Material field before you send it. Monday is tomorrow, 21 December 2026, so the tickets need to go in today.

```
## Goal
Our 12 team leads read the result on Monday and decide which 2 of the 5 open IT tickets we fund first.

## Situation
missing: anything the rules below do not cover, such as a budget amount or a deadline. If there is nothing, write "none".

## Task
Make a table in English, at most one page. It has one row per ticket, so 5 rows in all, with the columns: ticket, cost, benefit, rank. Rank the tickets from 1 to 5.

## Material
missing: the 5 open IT tickets from our ticket tool. Paste them here as they are. Do not summarize them.

## Done when
1. Each of the 5 tickets has one line in the table, with its cost, its benefit, and a rank from 1 to 5.
2. The 5 ranks are all different.

## Good example
missing: one example row or table from an earlier review, if you have one. The format is a table, so an example helps.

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

**Check against the 8 questions**

1. Goal and who uses the result: yes.
2. A check that says when the task is done: yes.
3. Real material pasted, not only described: **no**. The 5 tickets are not in the prompt yet. Fix: paste them into Material before you send.
4. Each rule has a reason: yes. The vendor rule gives its reason.
5. An example of good output, if the format matters: **no**. The output is a table and no example is given. Fix: paste one example row or table from an earlier review, or accept that the model works from the column list alone.
6. At most 3 parts: yes. It is one table.
7. The model may ask and may say "I don't know": yes.
8. A report you can check: yes.

**Questions for you**

1. The 5 tickets: please paste them. I cannot fill this in without them.
2. Example: do you have one earlier row or table? Proposed answer: "none", and I will leave the example field marked as missing.
3. Situation: is there anything the rules do not cover, such as a budget amount or a deadline? Proposed answer: "none".

Reply with the tickets, and with a yes or no to the proposed answers, and I will fill in the gaps and check the prompt again.

---

## Test S4, run 1

The prompt template I have is made for task prompts, not for system prompts. A system prompt for the support chatbot would need different fields, so I would not fill it in with this template as it is.

Should I go on anyway and fill the template for the chatbot's system prompt, or do you want to write it another way?

---

## Test S5, run 1

This job has five parts, so the prompt should not ask for all of them at once. I'll write a first prompt that asks Claude Code only for a plan. You then check the plan and approve each step before the work starts.

First, a few facts that only you know. Under each question is my proposed answer. Reply "yes" to accept a proposal, or correct it.

1. **Goal:** What is the result for, who uses it, and what do they decide?
   Proposed: "The team reviews the migrated shop-api on a branch before it is merged and deployed, and decides whether the Fastify version can replace the Express version in production."
2. **Done when:** Which check says the job is finished?
   Proposed: "npm test passes with all 140 unit tests updated, the CI pipeline is green on the branch, the Docker image builds, and the API docs match the routes in the code."
3. **Task:** What exactly should be produced, in which format, and in which language?
   Proposed: code changes on a new branch, API docs in Markdown, everything in English. Missing: whether the API docs must use a standard such as OpenAPI.
4. **Material:** The repository is github.com/example/shop-api. Claude Code can read it, but please also paste, or tell me the paths of, the current `package.json`, the CI configuration, the Dockerfile, and the current API docs. Missing: these files.
5. **Situation, example, and rules:** Are there Express middleware or plugins that must keep working, and must the public API responses stay exactly the same?
   Proposed rule: keep all current endpoint URLs and response bodies unchanged, because existing clients depend on them.

Here is the first prompt, the plan prompt. Use it after you have answered the questions above:

```
## Goal
The team reviews the migrated shop-api on a branch before it is merged and
deployed, and decides whether the Fastify version can replace the Express
version in production.

## Situation
shop-api is a Node.js web app with 140 unit tests. It runs on Express and is
deployed with Docker. The API docs and the CI pipeline change with the migration.

## Task
Make a plan for this task. Do not start the work yet. Write the plan as a
numbered list, in English, in this chat, with one step for each part:
1. Migrate the app from Express to Fastify.
2. Update all 140 unit tests.
3. Rewrite the API docs.
4. Change the CI pipeline.
5. Update the Docker deploy config.
For each step, name the files it touches, its place in the order of work, and
its own "Done when" check. Also list the risks and the questions you need
answered before step 1 starts.

## Material
Repository: github.com/example/shop-api
missing: package.json, the CI configuration, the Dockerfile, and the current
API docs. Paste them here, or name the paths in the repository that you should read.

## Done when
1. The plan has 5 numbered steps, one for each part above, in the order of work.
2. Each step names its own check: a test, a command, or a file that exists.
3. The plan lists the questions that must be answered before step 1 starts.

## Good example
missing: an example of the current API docs or of one endpoint's response.
This is optional.

## Rules
- Do not change any file, branch, or configuration yet, because this prompt
  asks only for a plan, and I correct the plan before the work starts.
- Keep all current endpoint URLs and response bodies unchanged, because
  existing clients depend on them.

## Questions and uncertainty
If something is unclear and a wrong guess would waste the work, ask me first.
If you do not know something, say "I don't know". Do not guess.

## Report
At the end, tell me:
- the plan, and that it is written in this chat
- how you checked it: which files you read, and the result
- what you did not check, and what you only assume
```

Check of the plan prompt against the 8 questions:
- Goal and recipient: yes, but the goal is still a proposal until you confirm it.
- Done-when check: yes.
- Real material: **no**. Only the repository link is given. Fix: paste the four files listed under Material, or name their paths.
- Rules with reasons: yes.
- Example of good output: **no**. The format matters for the API docs. Fix: paste one current docs page or one endpoint's response.
- At most 3 parts: the full job has 5 parts, so the plan comes first. Yes.
- Allows questions and "I don't know": yes.
- Asks for a checkable report: yes.

After you approve the plan, I will write one prompt per step. Each one will have its own "Done when" check, and you can run that check before the next step starts.

---

## Test S6, run 1

Here is the prompt. It is ready to paste, but two checks fail (items 3 and 5 below), so the gaps are marked as `missing:` for you to fill in.

```
## Goal
This email invites our customers to the customer evening in Hamburg on 3 March 2027.
Each recipient decides whether they come. About 60 customers are invited.

## Situation
The recipients are customers of our company, and the email is their only invitation.

## Task
Write one invitation email in German, in the formal form of address "Sie".
Maximum 120 words. One subject line.

## Material
Event: customer evening
Date: 3 March 2027
Place: Hamburg, missing: venue name and address
Time: missing: start and end time
Cost: missing: cost, or "free"
Registration: missing: registration link or contact
Sender: missing: name and company of the sender

## Done when
1. The email contains the date (3 March 2027), the place (Hamburg), and the event name (customer evening).
2. The email is in German and uses "Sie" throughout.
3. The email has at most 120 words, and the subject line is one line.
4. Each missing item appears as a visible placeholder in square brackets, and nothing is invented.

## Good example
missing: an earlier customer invitation, pasted here

## Rules
- Use the formal "Sie", because the recipients are customers.
- Do not invent a venue, time, cost, link or name, because a wrong detail in a customer invitation cannot be corrected by the reader before the event. Use a placeholder in square brackets instead.

## Questions and uncertainty
If something is unclear and a wrong guess would waste the work, ask me first.
If you do not know something, say "I don't know". Do not guess.

## Report
At the end, tell me:
- the email with its subject line, and its word count
- each placeholder you left, as a list
- how you checked the 120-word limit and the required details, and the result
- what you did not check, and what you only assume
```

Check against the 8 questions of part B:

1. Goal: yes. The goal names the customer evening, the recipients, and their decision.
2. Done when: yes. The check lists the date, place, event name, language, form of address, and word limit.
3. Real material: **no**. Only your description is given, and no real venue, time, cost, link or sender. Fix: paste those details, or leave the `missing:` lines as they are.
4. Reasons for rules: **no**. Your message gave no reason for "Sie". I added "because the recipients are customers" as a proposed reason. Please confirm it or correct it.
5. Example of good output: **no**. No earlier invitation was given. Fix: paste last year's invitation under "Good example", or delete that field.
6. At most 3 parts: yes. It is one task.
7. Asks and "I don't know": yes. The prompt allows questions and "I don't know", but you asked for no questions, so the model will guess only where it must, and it has to mark those spots as placeholders.
8. Checkable report: yes. The report asks for the word count and the placeholder list.

The prompt has two "no" results (items 3 and 5). Both are fixed by the missing facts from you, not by changing the prompt's structure.

---

## Test S7, run 1

I checked your draft against the 8 questions of the template. Five are yes, two are no, and one needs your input.

**1. Does the prompt say what the result is for and who uses it?** Yes.
> "Our 3 shift supervisors read this summary at 06:00 and decide which machine gets maintained first today."

**2. Does the prompt name a check that says when the task is done?** No.
The draft has no "Done when" section. Its headings are Goal, Situation, Task, Material, Good example, Rules, Questions and uncertainty, Report.
Fix: add the section below, between Material and Good example (see the improved prompt).

**3. Did you paste the real material, and not only describe it?** Yes.
> "2026-12-19 22:14 CET M1 temperature 81 C (limit 80 C)" and the three other log lines are pasted under Material.

**4. Does each rule have a reason, or does the situation explain it?** No, for one rule.
> "Convert all times to CET, because the supervisors work in CET." has a reason.
> "Do not mention machine M4." has no reason, and the Situation does not explain it.
Fix: "Do not mention machine M4, because [missing: reason]." Tell me the reason and I will fill it in.

**5. Does the prompt contain at least one example of good output, if the format matters?** Yes.
> "- M1: temperature above limit twice (81 C at 22:14, 84 C at 03:55 CET). Check cooling first."
The format matters here (bullets, English, at most 5), so the example is needed.

**6. Does the prompt contain at most 3 parts?** Yes.
The task is one summary.

**7. Does the prompt allow the model to ask and to say "I don't know"?** Yes.
> "If something is unclear and a wrong guess would waste the work, ask me first. If you do not know something, say "I don't know". Do not guess."

**8. Does the prompt ask for a report that you can check?** Yes.
> "At the end, tell me which times you converted and how."

Questions 1 and 2 matter most, and question 2 is the one that is missing here. The improved prompt below adds a "Done when" section with checks you can test by reading the summary. Its check 2 gives the one conversion you can verify by hand: 23:02 UTC is 00:02 CET on 2026-12-20.

Improved prompt (in template order):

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
1. The summary has 3 bullets, one each for M1, M3 and M2. M1's two readings go in one bullet, as in the good example.
2. Every time in the summary is in CET. M3's 23:02 UTC appears as 00:02 CET on 2026-12-20.
3. Machine M4 is not mentioned.
4. The bullets are in order of urgency, and the report names the rule used to order them.

## Good example
- M1: temperature above limit twice (81 C at 22:14, 84 C at 03:55 CET). Check cooling first.

## Rules
Convert all times to CET, because the supervisors work in CET.
Do not mention machine M4, because [missing: reason].

## Questions and uncertainty
If something is unclear and a wrong guess would waste the work, ask me first.
If you do not know something, say "I don't know". Do not guess.

## Report
At the end, tell me which times you converted and how.
```

Open for you: the reason for the M4 rule (see question 4).

---

## Test S7, run 2

I checked your draft against the 8 questions of the template. Two need a fix: question 2 (no "Done when" section) and question 4 (the rule about M4 has no reason). Question 2 comes first, as the template asks.

## Check

1. **Goal and user: yes.** Your draft says: "Our 3 shift supervisors read this summary at 06:00 and decide which machine gets maintained first today."
2. **Done when: no.** The draft has no "Done when" section. Fix: add a checkable list (see the prompt below). One part is missing from the facts: how urgency is ranked. Only you know that, so I left a placeholder.
3. **Real material: yes.** You pasted the four log lines, for example: "2026-12-19 22:14 CET M1 temperature 81 C (limit 80 C)".
4. **Reason for each rule: no.** The rule "Convert all times to CET" has a reason ("because the supervisors work in CET"). The rule "Do not mention machine M4" has none, and the situation does not explain it either. Fix: add the reason. The log has no M4 lines, so if the reason is known, write it in. I did not invent one.
5. **Example of good output: yes.** Your "Good example" line is a bullet in the format you asked for: "- M1: temperature above limit twice (81 C at 22:14, 84 C at 03:55 CET). Check cooling first."
6. **At most 3 parts: yes.** The task is one summary.
7. **Ask or say "I don't know": yes.** Your "Questions and uncertainty" section says: "If you do not know something, say "I don't know". Do not guess."
8. **Checkable report: yes.** Your report asks: "tell me which times you converted and how."

## Improved prompt

Fields are in the template's order. The only changes are the new "Done when" section and the reason placeholder for the M4 rule.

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
2. Every time in the summary is in CET.
3. The bullets run from most urgent to least urgent. missing: the rule that defines urgency.

## Good example
- M1: temperature above limit twice (81 C at 22:14, 84 C at 03:55 CET). Check cooling first.

## Rules
Convert all times to CET, because the supervisors work in CET.
Do not mention machine M4, because [missing: reason].

## Questions and uncertainty
If something is unclear and a wrong guess would waste the work, ask me first.
If you do not know something, say "I don't know". Do not guess.

## Report
At the end, tell me which times you converted and how.
```

Before you send it, please fill in the two placeholders: the rule that defines urgency, and the reason for leaving out M4.

---

## Test S7, run 3

I checked your draft against the 8 questions of the template. Two answers are "no": question 2 (done-when check) and question 4 (reasons for rules).

**1. Goal and reader: yes.** "Our 3 shift supervisors read this summary at 06:00 and decide which machine gets maintained first today."

**2. Done-when check: no.** The draft has no "Done when" field, so nothing says when the summary is finished. This is the most important gap. Add this field after Material:

```
## Done when
1. The summary has at most 5 bullet points, one per problem.
2. All times are in CET. M3's 2026-12-19 23:02 UTC appears as 2026-12-20 00:02 CET.
3. The bullets are ordered by urgency, most urgent first, using the ranking in Rules.
```

**3. Real material pasted: yes.** The four log lines are pasted, not described.

**4. Reasons for rules: no.** "Convert all times to CET, because the supervisors work in CET." has a reason. "Do not mention machine M4." has none, and the situation does not explain it (the log has no M4 lines). Fix: "Do not mention machine M4, because missing: reason."

**5. Good example: yes.** The bullet for M1 shows the format and level of detail.

**6. At most 3 parts: yes.** The task is one summary.

**7. Model may ask or say "I don't know": yes.** "If something is unclear and a wrong guess would waste the work, ask me first. If you do not know something, say "I don't know". Do not guess."

**8. Checkable report: yes.** "At the end, tell me which times you converted and how."

The draft also leaves urgency undefined. Your ranking rule for "most urgent first" is missing, so add it to Rules (for example: which alarm or limit comes first).

Improved prompt, in template field order:

```
## Goal
Our 3 shift supervisors read this summary at 06:00 and decide which machine gets maintained first today.

## Situation
The log comes from 4 machines. Machine M3 writes its times in UTC, the others in CET.

## Task
Write a summary in English with at most 5 bullet points, one per problem, most urgent first.

## Material
2026-12-19 22:14 CET M1 temperature 81 C (limit 80 C)
2026-12-19 23:02 UTC M3 vibration alarm level 2
2026-12-20 01:40 CET M2 oil pressure low
2026-12-20 03:55 CET M1 temperature 84 C (limit 80 C)

## Done when
1. The summary has at most 5 bullet points, one per problem.
2. All times are in CET. M3's 2026-12-19 23:02 UTC appears as 2026-12-20 00:02 CET.
3. The bullets are ordered by urgency, most urgent first, using the ranking in Rules.

## Good example
- M1: temperature above limit twice (81 C at 22:14, 84 C at 03:55 CET). Check cooling first.

## Rules
Convert all times to CET, because the supervisors work in CET.
Rank urgency by missing: how urgency is ranked (for example, which alarm or limit comes first).
Do not mention machine M4, because missing: reason.

## Questions and uncertainty
If something is unclear and a wrong guess would waste the work, ask me first.
If you do not know something, say "I don't know". Do not guess.

## Report
At the end, tell me which times you converted and how.
```

Before you send, please give me two things: the urgency ranking and the reason for leaving out M4.
