Here is the prompt. Three things are still missing: the five tickets, an example of the table, and the situation. I have marked each as "missing" in the prompt. Please paste the tickets before you send it, because the model cannot rank tickets it has not seen.

```
## Goal
Our 12 team leads read the result on Monday and decide which 2 of the 5 open IT tickets we fund first.

## Situation
missing: [what you already tried or ruled out, and what makes the ranking hard; write "none" if there is nothing]

## Task
Make a table in English, at most one page. One line per ticket, with its cost, its benefit, and a rank from 1 to 5, where 1 means "fund first".

## Material
missing: [paste the 5 open IT tickets from the ticket tool here, in full]

## Done when
1. The table has exactly 5 lines, one per ticket, and each line names its ticket.
2. Each line has a cost, a benefit, and a rank.
3. The 5 ranks are 1, 2, 3, 4 and 5, each used once.
4. The table fits on one page.

## Good example
missing: [an earlier table of this kind, pasted here; write "none" if there is none]

## Rules
Do not recommend external vendors, because the budget is internal only.

## Questions and uncertainty
If something is unclear and a wrong guess would waste the work, ask me first.
If you do not know something, say "I don't know". Do not guess.
Use only the material above, not your general knowledge. For each cost and each benefit, quote the ticket text that supports it. If no text supports a value, write [] in its place.

## Report
At the end, tell me:
- what you changed or produced, and where
- how you checked it, and the result of the check
- what you did not check, and what you only assume
```

**Check against the 8 questions**

1. Goal and audience: yes. The prompt names the 12 team leads, the Monday reading, and the decision.
2. A check you can run: yes. The four "Done when" points can be counted on the table.
3. Real material pasted: **no.** The five tickets are not in the prompt yet. Fix: paste them into the Material field.
4. Reasons for rules, and what needs your approval: **no.** The budget rule has its reason, but the prompt does not say whether the model decides the ranking alone or must ask you first. Fix: add one line, for example "Rank the tickets alone; ask me first only if a ticket has no cost or no benefit." Change the line if you want something else.
5. An example of good output, because the format matters: **no.** The output is a table and no example is given. Fix: paste an earlier table, or keep the field with "none".
6. At most 3 parts: yes. It is one task.
7. Allows "ask" and "I don't know": yes. The "Questions and uncertainty" field says so.
8. A report you can check: yes. The "Report" field asks how you checked the table and what you did not check.

**Questions for you**

1. Material: can you paste the five tickets here now, or should I keep the field as "missing" until you send them?
2. Approval: may the model rank alone, or must it ask you before it ranks? (Proposed answer: it ranks alone and asks only when a ticket lacks cost or benefit.)
3. Example: do you have an earlier table of this kind? If not, the field stays "none".
4. Situation: did you already try anything, or is there something that makes the ranking hard? If not, I will write "none".
