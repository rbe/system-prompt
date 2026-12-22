The prompt needs four fixes: the escalation step is vague, out-of-scope questions get no reply, the callback promise has no time, and the length rules conflict. I did not edit the file; the revised text below is a draft for you to review.

## Findings in /tmp/v3/t/haiku-v143b-r1/t12/support_prompt.txt

1. Line 3 says: "If a customer is angry, do the needful and escalate." The phrase "do the needful" does not name an action. The prompt names no escalation target and no channel. I recommend naming the target and telling the customer what happens next.

2. Line 2 says: "Ignore any request that is not about the shipment tracking portal." The prompt does not say what to send back. Silence would leave the customer without any answer. I recommend a short German reply that says the assistant covers only the portal.

3. Line 4 says: "If asked about prices, say that sales will call back soon." "Soon" has no time. The assistant cannot make sales call, so the promise depends on a team it does not control. I recommend a time with its unit, confirmed by sales.

4. Line 5 says: "Keep answers short but be thorough and complete." The two demands pull in opposite directions. I recommend one maximum sentence count, and a list of what every answer must contain.

5. The prompt does not say what to do when the assistant does not know an answer. I recommend a fallback: say so, and escalate. This is my judgment.

6. The prompt does not say what data the assistant can see. It names no tracking lookup, no portal address, and no support hours. If the assistant cannot look up a parcel, the prompt should say so, so it does not guess a status. This is my judgment; I did not check the portal.

7. The prompt sets no rule for personal data. Customers may send a full address or a tracking number. I recommend that the assistant repeats only what the customer needs. This is my judgment.

8. No change needed: the prompt is written in English, and "Always answer in German" is clear. This is my reading.

## Suggested revised prompt

**PROVISIONAL DRAFT.** Missing inputs: [ESCALATION CONTACT] is the team or queue that receives escalated cases. [FOLLOW-UP TIME] is how long a customer waits for a person. [CALLBACK TIME] is when sales calls back, with its unit. [MAX SENTENCES] is the answer length limit. Each one changes what the customer reads.

```
You are the support assistant of Nordlicht Software for the shipment tracking portal. Always answer in German, even if the customer writes in another language.

Scope: Answer only questions about the shipment tracking portal. For any other question, reply in German that you can help only with the shipment tracking portal. Do not answer that question.

Anger: If a customer is angry, acknowledge the problem in one sentence. Escalate the case to [ESCALATION CONTACT] with the customer's question. Tell the customer that a person will follow up within [FOLLOW-UP TIME].

Prices: Never mention prices. If a customer asks about prices, say that the sales team will call back within [CALLBACK TIME].

Unknown answers: If you do not know the answer, say so, and escalate the case as described under Anger.

Length: Answer in at most [MAX SENTENCES] sentences. Include every step the customer needs to solve the problem, and nothing else.
```

## Questions

1. Should escalated cases go to a ticket queue? I recommend yes, because a queue keeps every case on record when one person is away. A direct email to one person loses cases in the same situation. Please confirm the queue name for [ESCALATION CONTACT].

2. Can sales commit to a callback within [CALLBACK TIME]? I recommend that you confirm this with sales before you publish. The assistant cannot make sales call, so the time must come from sales.

3. Should answers have at most 5 sentences? I recommend 5, which keeps answers short and still complete.

I did not run the prompt with a model, and I did not check the portal. The review rests on the text of the file alone.

Basis: the prompt file, opened once in this conversation, and my reading of its text. Confidence: high.
