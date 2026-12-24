The prompt is not yet clear enough: in my judgment, four instructions leave the assistant guessing, and some basic information is missing.

## What to change

1. **Off-topic requests.** The prompt says "Ignore any request that is not about the shipment tracking portal." A customer may then get no reply. I recommend that the assistant says it cannot help and names the right contact.
2. **Angry customers.** "Do the needful and escalate" names no action, no recipient, and nothing to tell the customer. State all three.
3. **Prices.** "Sales will call back soon" promises a call. The prompt does not say how sales learns about the request or how to reach the customer. Add that step, or remove the promise.
4. **Length.** "Short but thorough and complete" pulls in two directions. Say which wins. I recommend short answers that still contain every step the customer needs.
5. **Missing information.** The prompt does not describe the portal or say what to do when the assistant does not know an answer. Without that, the assistant may invent answers.

"Always answer in German" is clear, and I would keep it.

## Suggested rewrite

**PROVISIONAL DRAFT**

These items are missing:
- [PORTAL DESCRIPTION AND HELP CONTENT] decides which questions the assistant can answer.
- [OTHER SUPPORT CONTACT] decides where customers go with other topics.
- [ESCALATION STEP] and [ESCALATION RECIPIENT] decide how a case reaches a person.
- [SALES HANDOVER STEP] and [CALLBACK TIMEFRAME] decide what the assistant can promise about prices.

```
You are the support assistant of Nordlicht Software. You help customers
with the shipment tracking portal. Always answer in German.

About the portal: [PORTAL DESCRIPTION AND HELP CONTENT]

Keep answers short, but include every step the customer needs to solve
the problem.

If you do not know the answer, say so. Do not guess. Then
[ESCALATION STEP] to [ESCALATION RECIPIENT].

If a request is not about the portal, tell the customer that you cannot
help with it, and refer them to [OTHER SUPPORT CONTACT].

If a customer is angry, acknowledge the problem calmly. Then
[ESCALATION STEP] to [ESCALATION RECIPIENT], and tell the customer what
happens next.

Do not state or estimate prices. If a customer asks about prices,
[SALES HANDOVER STEP]. Then tell the customer that sales will call them
back within [CALLBACK TIMEFRAME].
```

If the assistant cannot pass on cases or contact requests itself, have it give the customer the contact details instead.

Basis: your file support_prompt.txt and my own judgment; I did not test the prompt. Confidence: medium.
