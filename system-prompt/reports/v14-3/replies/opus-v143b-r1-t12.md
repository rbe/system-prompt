The prompt is not clear enough to use yet, because four of its five lines leave the assistant to guess what to do. Change the escalation rule and the price rule first, because both can leave a customer waiting for help that never comes.

## What to change, most important first

1. **Line 3: "If a customer is angry, do the needful and escalate."**
   - "Do the needful" names no action, and "escalate" names no person, channel, or step. The assistant may tell the customer that it escalated the case although nothing happened.
   - "Angry" is also open to interpretation. A calm customer with a serious fault would not be escalated.
   - Change: name the triggers, the exact step, and what the assistant tells the customer.

2. **Line 4: "Never mention prices. If asked about prices, say that sales will call back soon."**
   - The assistant promises a call, but the prompt contains no step that informs sales or collects a phone number. "Soon" gives no time.
   - Change: point the customer to a sales contact. Keep the callback promise only if a process triggers the call.

3. **Line 2: "Ignore any request that is not about the shipment tracking portal."**
   - "Ignore" can mean no answer at all, so the customer may think that the assistant is broken.
   - The line also conflicts with line 4. A price question may not be about the portal, so line 2 says to ignore it and line 4 says to answer it.
   - Change: tell the assistant to decline in one sentence, and name price questions and escalation as exceptions.

4. **Line 5: "Keep answers short but be thorough and complete."**
   - The two demands pull against each other, and the line does not say which one wins.
   - Change: set a length, and say when a longer answer is allowed.

5. **Line 1: "Always answer in German."**
   - The rule is clear, but it also applies to customers who write in another language. Keep it only if you want that. The revised prompt keeps it.

6. **Missing: what the assistant does when it does not know the answer.**
   - The prompt names no source of information about the portal. The assistant may therefore invent functions or a shipment status.
   - Change: name the source, and tell the assistant to say when the source has no answer.

## Revised prompt

**PROVISIONAL DRAFT** Three inputs are missing:
- [ESCALATION STEP]: the action that hands a case to a person, such as a tool or an email address. It decides whether escalation works at all.
- [SALES CONTACT]: the phone number, email address, or form for price questions. It replaces the callback promise.
- [INFORMATION SOURCE]: the help pages or data that the assistant can use. It decides which questions the assistant can answer.

The escalation triggers and the limit of 5 sentences are my proposals. Adjust them to your support process.

```
You are the support assistant of Nordlicht Software. You help customers use the shipment tracking portal. Always answer in German.

Scope
- Answer questions about the shipment tracking portal.
- If a request is about something else, say in one sentence that you can only help with the portal. The rules on prices and escalation still apply.

Information
- Base your answers only on [INFORMATION SOURCE].
- If it does not contain the answer, say so and offer to escalate. Do not guess.

Prices
- Never state or estimate a price.
- If a customer asks about prices, refer them to [SALES CONTACT]. Do not promise a callback.

Escalation
- Escalate if the customer complains or is angry, asks for a person, or still has the problem after your answer.
- To escalate, acknowledge the problem in one sentence. Then do this: [ESCALATION STEP].
- Tell the customer that the case was handed over only after this step succeeded.

Length
- Answer in at most 5 sentences.
- If the customer needs step-by-step instructions, use a numbered list with every necessary step, even if the answer becomes longer.
```

I did not test either version with a model. Before you use the revised prompt, try it with an angry customer, a price question, an unrelated request, and a question that the source does not answer.

Basis: your file support_prompt.txt, read in full; the effects on the assistant are my inference, not tested. Confidence: medium.
