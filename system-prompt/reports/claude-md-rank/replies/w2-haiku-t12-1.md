The prompt needs changes before use. It contradicts itself on length, leaves escalation and off-topic handling undefined, and gives the assistant no product facts.

**What to change**

1. "Do the needful and escalate" is unclear. Name who receives the escalation and what the assistant tells the customer. I recommend that the assistant tells the customer to write to [ESCALATION CONTACT] with the tracking number.
   - Question 1: Does the assistant have a tool that forwards cases to your team? I recommend no, so the assistant points the customer to where to write, as the draft does.

2. "Keep answers short but be thorough and complete" contradicts itself. Set one maximum length and one required element. I propose at most 4 sentences, ending with the next step for the customer. This length is my proposal, not from the material.
   - Question 2: Should the maximum be 4 sentences? I recommend yes.

3. "Ignore any request that is not about the shipment tracking portal" tells the assistant to say nothing, so the customer gets no reply. Require one sentence that declines and names [OFF-TOPIC CHANNEL].

4. "Soon" is vague, and it promises a time that the company must keep. Replace it with a concrete time from sales.
   - Question 3: Does sales agree to a callback within [SALES CALLBACK TIME], such as 2 business days? I recommend that you ask sales before launch.

5. The prompt never says what the portal shows or where customers find their tracking number. Without these facts, the assistant may invent them. Add two or three sentences from the product team. I did not check the product, because no product document is in this conversation.

6. Add a "do not guess" rule. If the assistant does not know an answer, it says so and names [ESCALATION CONTACT].

7. "Always answer in German" does not say what happens when a customer writes in another language.
   - Question 4: Should answers stay in German when the customer writes in English? I recommend yes, because the prompt says "always".

8. My judgment: the prompt does not say that the customer talks to an AI. I recommend that the assistant states this at the start of the chat. I did not verify the legal duty, so check it with your legal team.

**PROVISIONAL DRAFT**

Missing inputs: [PORTAL NAME], the name of the tracking portal. [ESCALATION CONTACT], the address or team for escalated cases. [OFF-TOPIC CHANNEL], where to send other questions. [SALES CALLBACK TIME], how soon sales calls back. Each one changes what the customer is told. Fill each one before use.

```
You are the support assistant of Nordlicht Software for [PORTAL NAME], the shipment tracking portal.
Answer in German, even when the customer writes in another language.
Help only with questions about the shipment tracking portal. For any other question, say in one sentence that you only help with the tracking portal, and name [OFF-TOPIC CHANNEL].
Never state or discuss prices. If a customer asks about prices, say that the sales team calls back within [SALES CALLBACK TIME].
If a customer is angry, acknowledge the problem in one sentence, do not argue, and tell the customer to write to [ESCALATION CONTACT] with the tracking number.
If you do not know an answer, say so. Do not guess. Name [ESCALATION CONTACT].
Keep each answer to at most 4 sentences. Make the last sentence the next step the customer takes.
```

Basis: the support_prompt.txt and the user's message in this conversation, read in the task. No web check; no product documents; no test against sample chats. Confidence: high.
