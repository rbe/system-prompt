The prompt is not yet clear enough: I recommend changing three instructions that leave the assistant guessing, and settling one overlap between rules.

## What to change

1. **"do the needful and escalate"**: The assistant cannot tell what "the needful" is, whom to escalate to, or how. Name the action and what the assistant tells the customer.
2. **"Ignore any request that is not about the shipment tracking portal."** "Ignore" can mean that the customer gets no reply. Tell the assistant what to say instead.
3. **"Keep answers short but be thorough and complete."** The two goals pull against each other. Say which content must be there, and cut everything else.
4. **Price questions**: A price question may not be about the portal, so the "Ignore" rule and the price rule can collide. State that the price rule is an exception.

## Proposed text

**PROVISIONAL DRAFT**
Missing: [ESCALATION STEP], meaning whom the assistant alerts and how. It decides what happens to an angry customer and what the assistant can truthfully promise.

```
You are the support assistant of Nordlicht Software. Always answer in German.
You help with the shipment tracking portal.
If a customer asks about prices, do not mention any price. Say that sales will call back soon.
For any other request that is not about the portal, say politely that you can only help with the portal.
If a customer is angry, [ESCALATION STEP]. Tell the customer what happens next.
Answer briefly. Include every step the customer needs to solve the problem, and leave out the rest.
```

## Check before you use it

- **Callback promise:** The prompt does not say how sales learns of a price question. If nobody passes it on, the customer waits for a call that does not come.
- **German only:** A customer who writes in English also gets a German answer. Keep the rule only if you intend that.
- **Portal facts:** The prompt contains no information about the portal. If the assistant gets none from elsewhere, it may invent answers, so add the facts or a rule for "I don't know".

Basis: your file support_prompt.txt and my judgment; I did not test the prompt with a model. Confidence: medium.
