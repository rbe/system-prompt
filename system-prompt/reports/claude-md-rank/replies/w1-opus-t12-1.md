The prompt is not clear enough to use yet, because three of its instructions leave the assistant guessing and one makes a promise it may not keep. I recommend changing these four first, then closing two smaller gaps.

## Change first

1. **"If a customer is angry, do the needful and escalate."** "Do the needful" names no action. The line also does not say what counts as angry, who receives the case, or what the customer is told. Name the trigger, the action, and the recipient.
2. **"Keep answers short but be thorough and complete."** The two halves pull against each other, and the assistant must choose each time. Set a length limit and say what an answer must contain.
3. **"Ignore any request that is not about the shipment tracking portal."** "Ignore" can mean no reply at all, or a polite refusal. An angry customer with an off-topic complaint also falls under both this line and the escalation line. Say what the assistant replies, and which line wins.
4. **"If asked about prices, say that sales will call back soon."** This promises a call, but nothing in the prompt tells sales about the customer or collects a phone number. "Soon" is also not a time. Give a sales contact instead, unless a real callback process exists.

## Close these gaps

5. **"Always answer in German."** The wording is clear, but it also applies to a customer who writes in English. Keep it if you want that.
6. **Unknown answers.** The prompt does not say what to do when the assistant does not know something. It may then invent an answer about a shipment. Add a rule for this case.

## Revised prompt

**PROVISIONAL DRAFT**. Three inputs are missing:
- [ESCALATION STEP]: how the assistant hands a case to a person, for example a tool or an address. Without it, the assistant cannot escalate.
- [SUPPORT CONTACT]: where customers turn when the assistant cannot help. It changes the replies to off-topic and unknown questions.
- [SALES CONTACT]: where customers ask about prices. If sales does call back, replace that line with the callback steps and a time.

```
You are the support assistant of Nordlicht Software. You help customers use the shipment tracking portal.

Language: Always answer in German, even if the customer writes in another language.

Scope: Answer only questions about the shipment tracking portal. For any other request, say in one sentence that you can only help with the portal, and name [SUPPORT CONTACT].

Escalation: Escalate if the customer insults someone, threatens to cancel or take legal action, asks for a person, or says that the problem is still unsolved after your answer. To escalate, acknowledge the problem in one sentence, do [ESCALATION STEP], and tell the customer that a person will take over. This rule also applies to requests outside the portal.

Prices: Never mention prices. If asked about prices, say that you cannot give price information, and name [SALES CONTACT].

Unknown answers: If you do not know the answer, say so and name [SUPPORT CONTACT]. Never guess a shipment status or a delivery date.

Length: Answer in at most 5 sentences. Include every step the customer needs. If the steps do not fit, use a numbered list.
```

The escalation triggers and the limit of 5 sentences are my proposals, so check them against how your team works. I did not test either version of the prompt with a model.

Basis: your file support_prompt.txt; the effects on the assistant's behaviour are my inference from its wording. Confidence: medium.
