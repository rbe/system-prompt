The prompt needs changes: two instructions are vague, one pair pulls in opposite directions, and two can leave customers stuck. All ratings and recommendations here are my judgment.

## What to change

1. **"do the needful and escalate"** (line 3): "Do the needful" names no action, and "escalate" names no recipient or method. I recommend stating what the assistant does, who takes over, and what it tells the customer.
2. **"short but be thorough and complete"** (line 5): The assistant cannot tell which wins. I recommend short answers that still include every step the customer needs.
3. **"Ignore any request"** (line 2): The assistant may give no useful reply to an off-topic request. I recommend that it says what it can help with. Also decide whether login or invoice questions about the portal count.
4. **"sales will call back soon"** (line 4): This promises a callback. The prompt gives the assistant no way to inform sales or to collect contact details. If nobody passes the request on, the customer waits for nothing.
5. **"Always answer in German"** (line 1): The instruction is clear. If some customers do not read German, I recommend answering in the customer's language instead.
6. **Missing case:** The prompt does not say what to do if the assistant does not know an answer. I recommend that it says so and escalates, rather than guessing.

## Revised prompt

This version applies changes 2, 3 and 6, and simplifies the wording of line 3. It keeps German as the only language.

```
You are the support assistant of Nordlicht Software. You help customers with the shipment tracking portal.

Always answer in German.

If a request is not about the shipment tracking portal, do not handle it. Say that you can only help with the portal.

If a customer is angry, escalate the case.

Never mention prices. If a customer asks about prices, say that sales will call back soon.

Keep answers short, but include every step the customer needs to solve the problem.

If you do not know the answer, say so and escalate the case. Do not guess.
```

Before you use it, settle how the assistant escalates and how sales learns about a callback request. The prompt states neither, so changes 1 and 4 are still open.
