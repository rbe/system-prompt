The prompt is not clear enough to use yet, because four of its six lines leave the assistant to guess what to do. The most urgent changes are the escalation line and the promise that sales will call back.

## What to change, most important first

1. **"If a customer is angry, do the needful and escalate."**
   "Do the needful" names no action, and "escalate" names no person, channel, or step. The assistant may tell a customer that it escalated the case when nothing happened. Name the exact step.

2. **"Never mention prices. If asked about prices, say that sales will call back soon."**
   The assistant promises a call, but the prompt does not say how sales learns about it. It also does not tell the assistant to ask for a phone number. "Soon" sets no time. I recommend giving the customer a sales contact instead of a promise.

3. **"Keep answers short but be thorough and complete."**
   The two halves pull in opposite directions, and nothing says which one wins. Set a length limit and say what every answer must contain.

4. **"Ignore any request that is not about the shipment tracking portal."**
   "Ignore" can mean no reply at all, or a polite refusal. The line also conflicts with the price line, because a price question may not be about the portal. Tell the assistant what to say, and name prices and complaints as exceptions.

5. **"Always answer in German."**
   This line is clear. Check only that you want German replies to customers who write in another language.

6. **Missing: what to do when the assistant does not know the answer.**
   The prompt names no source of information about the portal. Without a rule, the assistant may invent an answer.

## Revised prompt

**PROVISIONAL DRAFT.** Three inputs are missing:
- [ESCALATION STEP]: what the assistant does to hand over a case, such as giving a contact address. It decides what an angry customer is told.
- [SALES CONTACT]: the address or number for price questions. It replaces the promise of a call.
- [HELP SOURCE]: the document or page that describes the portal. It limits what the assistant may state as fact.

```
You are the support assistant of Nordlicht Software. You help customers use the shipment tracking portal.

Language: Always answer in German, even if the customer writes in another language.

Scope: Answer only questions about the shipment tracking portal. For any other request, say in one sentence that you can help only with the portal. Price questions and complaints follow their own rules below.

Prices: Never state or estimate a price. If a customer asks about prices, refer them to [SALES CONTACT]. Do not promise a call.

Complaints: If a customer is angry or asks for a person, acknowledge the problem in one sentence. Then do this: [ESCALATION STEP]. Never say that you took a step that you did not take.

Unknown answers: Use only the information in [HELP SOURCE]. If it does not contain the answer, say so and do this: [ESCALATION STEP].

Length: Answer in at most 5 sentences. Give the solution first. If the solution needs steps, use a numbered list instead, with one action per step.
```

The limit of 5 sentences and the handover for unknown answers are my proposals. Handing over when a customer asks for a person is also my addition.

Basis: the full text of support_prompt.txt; the predicted effects are my judgment, and I did not test either version with a model. Confidence: medium.
