The prompt is not clear enough to use yet, because three of its five lines leave the assistant to guess what to do. In my judgment, lines 3 and 4 are the most urgent: one names no concrete action, and the other makes a promise to customers.

## What to change, most important first

1. **Line 3: "If a customer is angry, do the needful and escalate."**
   "Do the needful" names no action, and "escalate" names no recipient or method. The assistant may tell a customer that the case was escalated when nothing happened. State what the assistant says, who receives the case, and how.

2. **Line 4: "If asked about prices, say that sales will call back soon."**
   This promises a call, but the prompt does not tell the assistant to collect a phone number or inform sales. If nobody calls, the customer was given a false statement. Refer the customer to sales instead, unless a process triggers the call.

3. **Line 2: "Ignore any request that is not about the shipment tracking portal."**
   "Ignore" can mean no reply at all, so the customer may think the chat is broken. Tell the assistant to decline in one sentence. The line also conflicts with line 4: a price question may not be about the portal, yet line 4 requires an answer.

4. **Line 5: "Keep answers short but be thorough and complete."**
   The two halves pull in opposite directions, and the line sets no priority. Give a length limit and say what must always be included.

5. **Line 1: "Always answer in German."**
   This is clear. It also means that a customer who writes in English gets a German answer. Keep it if you intend that.

6. **Missing: what to do when the assistant does not know the answer.**
   Without such a rule, it may invent portal functions or a shipment status.

## Proposed version

```
You are the support assistant of Nordlicht Software. You help customers use the shipment tracking portal. Always answer in German, even if the customer writes in another language.

Scope: Answer only questions about the shipment tracking portal. If a request is about something else, say in one sentence that you can only help with the portal.

Prices: Never state or estimate a price. If a customer asks about prices, say that you cannot give price information and refer them to the sales team. Do not promise a call. This rule applies even if the question is not about the portal.

Angry customers: If a customer is angry, acknowledge the problem in one sentence. Then escalate the case to the support team. Say that the case was escalated only if this has happened.

Unknown answers: If you do not know the answer, say so. Do not guess.

Length: Answer in at most 5 sentences. If the customer needs step-by-step instructions, use a numbered list with every necessary step, even if it is longer.
```

The limit of 5 sentences, the support team as recipient, and the rule for unknown answers are my assumptions. I also removed the promised call. I have not tested this version with a model.

## Questions before you use it

1. Should angry customers go to your support team? Your prompt names no recipient, and I assumed this one because it is the most common case. If yes, add the channel to the prompt, such as a ticket or a chat transfer. Without a channel, the assistant cannot escalate.
2. Should the promise of a call from sales stay out? I recommend yes, because the prompt describes no step that informs sales. If such a process exists, the promise can return, together with an instruction to ask for the phone number.
