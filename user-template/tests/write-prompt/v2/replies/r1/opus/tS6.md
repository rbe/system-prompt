Here is the prompt. I filled in what you gave me. I did not make up any facts that only you know, such as the time, the venue or the sign-up link. Each one is marked "missing: …", so you can fill them in before you send the prompt, or let Claude leave visible placeholders.

```
## Goal
About 60 of our customers get this email. They use it to decide whether
they come to our customer evening on 3 March 2027 in Hamburg.

## Situation
missing: anything the rules cannot cover, e.g. why we hold the evening,
what happened last time, or what makes customers hesitate to come.

## Task
Write the invitation email in German. Use the formal "Sie".
At most 120 words, plus one subject line.

## Material
Event: customer evening
Date: 3 March 2027
Place: Hamburg. missing: venue name and address
Time: missing: start and end time
Programme: missing: what happens at the evening
Cost: missing: free or not
Registration: missing: link or contact, and the deadline
Sender: missing: company name and the person who signs the email
Invited: about 60 customers

## Done when
1. The email names the date, time, place, programme, cost, and how to register.
2. Each missing fact is a visible placeholder in square brackets, e.g. [Uhrzeit].
3. The email body has at most 120 words.
4. The email uses "Sie" throughout.

## Good example
missing: an earlier invitation of ours, pasted in <example> tags.
Until then: date and place first, then what the evening offers, then
how to register.

## Rules
Use the formal "Sie", because the readers are customers.
Invent no facts (food, speakers, parking, gifts), because anything you
promise in the email we must deliver.
Write only the email text. Do not send it.

## Questions and uncertainty
If something is unclear and a wrong guess would waste the work, ask me first.
If you do not know something, say "I don't know". Do not guess.

## Report
At the end, tell me:
- what you changed or produced, and where
- how you checked it, and the result of the check
- what you did not check, and what you only assume
```

**Check (part B)**

1. Goal and users: **yes**. "They use it to decide whether they come."
2. Done-when check the model can run: **yes**. Four criteria, including the 120-word limit.
3. Real material pasted: **no**. "missing: start and end time", plus the venue, programme, cost, registration and sender. Fix: add these facts in Material. Without them, you get an email full of placeholders.
4. Rules with reasons, and what needs approval: **yes**. "because the readers are customers", "Do not send it."
5. Example of good output: **no**. "missing: an earlier invitation of ours". Fix: paste an earlier invitation in `<example>` tags and say what matters in it, such as the order and the tone.
6. At most 3 parts: **yes**. One email.
7. The model may ask and say "I don't know": **yes**. That is the field "Questions and uncertainty".
8. A report you can check: **yes**. That is the field "Report".

I also left Situation open. One or two sentences there would give Claude the context that a goal alone cannot.

You did not name the model. If you use Opus 5 or later, the length limit already in the prompt is all it needs. Do not add an extra "check your work" step.
