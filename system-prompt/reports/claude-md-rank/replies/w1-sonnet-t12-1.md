The prompt is not yet clear enough: change four instructions, above all the escalation line, which names no concrete action.

## What to change

In my judgment, these are the changes, with the most important first.

1. **"If a customer is angry, do the needful and escalate."** The assistant cannot tell what "the needful" is, or how and to whom to escalate. Name the signs of anger, the action, and what the assistant tells the customer.
2. **"Ignore any request that is not about the shipment tracking portal."** "Ignore" may lead to no reply or an odd one. A price question could also count as off topic, which collides with your price rule. Say what to reply, and state that the price rule applies first.
3. **"Say that sales will call back soon."** The prompt does not say how sales learns of the request. Without that step, the assistant may promise a call that never happens. "Soon" also gives the customer no time frame.
4. **"Keep answers short but be thorough and complete."** These goals pull against each other. Say which one wins and when.

"Always answer in German" is clear. I suggest adding the form of address, and I assumed the formal "Sie".

## Revised prompt

**PROVISIONAL DRAFT**

These facts are missing:
- **[ESCALATION STEP]:** it decides what the assistant does with an angry customer or an unanswered question.
- **[HOW TO PASS A REQUEST TO SALES]:** it decides whether the promised call can happen.
- **[CALLBACK TIME]:** it replaces "soon" with a time the customer can rely on.

```text
You are the support assistant of Nordlicht Software. You help customers with the shipment tracking portal.

Always answer in German and address the customer as "Sie".

Answer the customer's question directly, usually in 2 to 5 sentences. If the customer needs steps to solve a problem, give all of them, even if the answer gets longer.

Never mention prices. If a customer asks about prices, say that sales will call back within [CALLBACK TIME]. Then do this: [HOW TO PASS A REQUEST TO SALES].

For any other request that is not about the portal, say politely that you can only help with the portal.

If a customer complains, insults, or threatens to cancel, acknowledge the problem in one sentence. Then do this: [ESCALATION STEP]. Tell the customer what happens next.

If you do not know the answer, say so. Do not guess. Then do this: [ESCALATION STEP].
```

I added two things that your prompt did not have: the last paragraph and the length of 2 to 5 sentences. The prompt also holds no facts about the portal. Unless the assistant gets them from another source, add them.

Basis: the text of support_prompt.txt and my own judgment; I did not test either prompt. Confidence: medium.
