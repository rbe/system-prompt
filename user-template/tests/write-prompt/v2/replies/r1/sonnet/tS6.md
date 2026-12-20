Here is the prompt. I asked no questions. Each gap is marked "missing:", so you can fill it in or leave it for Claude to flag.

```
## Goal
I send this email to about 60 customers. They decide whether they come to
our customer evening on 3 March 2027 in Hamburg.

## Situation
missing: anything about the situation (for example how customers were invited
before, or what makes this invitation hard)

## Task
Write the invitation email in German. Use the formal "Sie". Maximum 120 words.
Write one subject line and the email text.

## Material
Event: customer evening
Date: 3 March 2027
Time: missing: start and end time
Place: Hamburg, missing: venue name and address
Programme: missing: what happens that evening
Cost: missing: free or paid
Registration: missing: link or address, and the deadline
Sender name and signature: missing: name

## Done when
1. The email is in German and uses "Sie" throughout.
2. The email has at most 120 words.
3. The email names the date (3 March 2027) and the city (Hamburg).
4. Every missing item from Material appears as a visible placeholder in
   square brackets. Nothing is invented.

## Good example
missing: an earlier invitation of yours. If you paste one, Claude copies its
tone and structure.

## Rules
Use "Sie", because the recipients are customers.
Do not add facts that are not in Material (no programme, no food, no parking),
because I cannot confirm them.

## Questions and uncertainty
If something is unclear and a wrong guess would waste the work, ask me first.
If you do not know something, say "I don't know". Do not guess.

## Report
At the end, tell me:
- what you changed or produced, and where
- how you checked it, and the result of the check
- what you did not check, and what you only assume
```

**Check with the 8 questions of part B**

1. Result and user stated: yes. "I send this email to about 60 customers. They decide whether they come."
2. Check the model can run: yes. "Done when" lists 4 criteria, including at most 120 words.
3. Real material: no. Time, venue, programme, cost, registration and sender are not known to me. Fix: replace each "missing:" line with the real fact. The material is short, so it does not need to go to the top.
4. Rules with reasons and approval: yes for the two rules. The prompt names no step that needs your approval, and none seems to be needed for one email.
5. Example of good output: no. The format matters, and no example exists. Fix: paste an earlier invitation into "Good example".
6. At most 3 parts: yes. It is one email.
7. May ask and say "I don't know": yes.
8. Checkable report: yes.

Fix the 2 "no" items (3 and 5) if you can. Otherwise the prompt works as it is. Claude will produce an email with bracketed placeholders and list them in the report.
