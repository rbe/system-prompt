Here is the prompt. Two things are still missing, and the prompt cannot run correctly until you paste the tickets. The gaps are marked `missing:` inside it.

```
## Goal
Our 12 team leads read the result on Monday and decide which 2 of the 5 open IT tickets they fund first.

## Situation
Only 2 of the 5 tickets can be funded. The budget is internal only.
missing: what you already tried, and what makes the ranking hard.

## Task
Make one table in English, at most one page long, with one row per ticket.
Each row gives the cost, the benefit, and a rank from 1 to 5, where 1 means fund first.

## Material
<document source="IT ticket tool, open tickets">
missing: the text of the 5 open tickets, pasted from the ticket tool
</document>

## Done when
1. The table has exactly 5 rows, one for each open ticket.
2. Each row has a cost, a benefit, and a rank from 1 to 5.
3. The 5 ranks are all different.
4. The table fits on one page and is in English.

## Good example
<example>
missing: one row from an earlier table that the team leads liked, if you have one
</example>

## Rules
- Do not recommend external vendors, because the budget is internal only.
- No step needs my approval first. You make the table, and I decide which 2 tickets to fund.

## Questions and uncertainty
If something is unclear and a wrong guess would waste the work, ask me first.
If you do not know something, say "I don't know". Do not guess.
Use only the tickets in Material for costs and benefits. If a ticket gives no cost or no benefit, leave that cell as [] and say so in the report.

## Report
At the end, tell me:
- what you produced, and where
- how you checked the 4 points under "Done when", and the result of each check
- what you did not check, and what you only assume
```

**Check against the 8 questions**

1. Goal and who uses it: yes. The 12 team leads decide which 2 of the 5 tickets to fund.
2. A check the model can run: yes. The 4 criteria can be checked on the table itself, once the tickets are pasted.
3. Real material pasted: **no**. The tickets are not in the prompt yet. Fix: paste the 5 tickets into Material before you send. If the text is long, keep Material at the top, as the template says.
4. Reasons for rules, and what needs your approval: **no** for the approval part. The vendor rule has its reason. Fix: the line "No step needs my approval first" is now in Rules. Change it if you want to see the ranking before the work is final.
5. An example of good output, because the format matters: **no**. Fix: add one row from an earlier table in Good example. If you have none, the Task line describes the format, but the risk is that the table comes out in a different shape.
6. At most 3 parts: yes. It is one table.
7. Allowed to ask and to say "I don't know": yes. This is in Questions and uncertainty.
8. A checkable report: yes. The Report field asks how each check was done.

**What I need from you (one message is enough)**

1. The 5 tickets, pasted as text. Proposed: none; this is the one thing I cannot write for you.
2. One example row from an earlier table, if you have one. Proposed: none; I can leave the example out.
3. What you already tried, or what makes the ranking hard. Proposed: "Only 2 of the 5 tickets can be funded, and the budget is internal only." Answer "yes" to accept it.
4. Is rank 1 "fund first"? I assumed so. Answer "yes", or tell me the other direction.
5. Which model will run this prompt? I have not applied any model-specific advice, because none was named. Once you tell me, I will adjust the prompt.
