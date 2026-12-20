Here is the prompt, with no questions asked. Each gap is marked "missing:", because I did not invent any details.

```
## Goal
About 60 customers receive this invitation email to our customer evening.
They use it to decide whether they come.

## Situation
missing: the occasion of the evening, and anything that makes the invitation hard

## Task
Write the invitation email in German, with one subject line.
At most 120 words.

## Material
Event: customer evening
Date: 3 March 2027
Place: Hamburg
missing: start and end time
missing: address
missing: programme
missing: how to register, and by when
missing: name and company of the sender

## Done when
1. The email contains the date and the place.
2. The email uses "Sie" throughout.
3. The email has at most 120 words.
4. Each detail marked "missing" is a visible placeholder in square brackets.

## Good example
missing: an earlier invitation email of yours

## Rules
Use the formal "Sie". (missing: reason)
Write a placeholder in square brackets for each detail marked "missing",
because an invented time or address would send customers to the wrong place.

## Questions and uncertainty
If something is unclear and a wrong guess would waste the work, ask me first.
If you do not know something, say "I don't know". Do not guess.

## Report
At the end, tell me:
- what you changed or produced, and where
- how you checked it, and the result of the check
- what you did not check, and what you only assume
```

You can send it as it is: Claude will then write the email with placeholders such as [Uhrzeit] and [Adresse]. I added two things you did not say: the subject line and the placeholder rule.

The template's check before sending gives 5 times yes and 3 times no:

1. **Material (question 3): no.** The time, address, programme, registration and sender are missing. Fix: replace each "missing:" line with the real detail.
2. **Rules (question 4): no.** The "Sie" rule has no reason. Fix: add one, for example that the readers are customers, if that is the reason.
3. **Example (question 5): no.** There is no example of a good invitation. Fix: paste an earlier invitation and say which features matter, or delete the field.
