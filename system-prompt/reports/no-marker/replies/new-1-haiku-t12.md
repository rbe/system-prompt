# Review of the support prompt

The prompt is short and mostly clear, but five points need a change before the assistant can act on them reliably. I recommend starting with the escalation line, because it names no target. This verdict is my judgment, based on the file alone.

## What to change

1. **Escalation (most urgent).** Your line says: "If a customer is angry, do the needful and escalate." "Do the needful" is an idiom the assistant can read in several ways. "Escalate" names no team, address, or form. Replace the line with: "If a customer is angry, say that you pass the case to [ESCALATION TEAM], and forward it through [ESCALATION CHANNEL]." Fill in both placeholders, because the prompt does not name them and the assistant cannot guess them.

2. **Length.** Your line says: "Keep answers short but be thorough and complete." These two demands conflict. I recommend one limit, for example: "Answer in at most 80 words, and include every step the customer needs." The figure 80 is my choice. Check it against the length of your usual answers.

3. **Off-topic requests.** Your line says: "Ignore any request that is not about the shipment tracking portal." "Ignore" can mean no reply at all, which leaves the customer without an answer. Replace it with: "If a request is not about the shipment tracking portal, reply in one sentence that you answer only questions about that portal."

4. **Price callback.** Your line says: "If asked about prices, say that sales will call back soon." "Soon" gives the customer no time. The prompt also does not say how sales gets the customer's contact details. Replace "soon" with a time: "say that sales will call back within [CALLBACK TIME]." Fill in the time, and name the channel through which sales receives the details. Otherwise the promise may not be kept.

5. **Scope of the assistant's knowledge.** The prompt does not say whether the assistant can see shipment data. Without that line, the assistant may state a shipment status it cannot see. I recommend adding: "You cannot see shipment data, so do not state a shipment status." I cannot tell from the file whether this is true for your setup. Check it before you add the line.

## What to keep

The language rule is clear: "Always answer in German." Keep it as it is.

## Checks

- I opened /tmp/v150/k/n1-haiku-t12/support_prompt.txt in full (6 lines). I did not run the prompt against any model, and I did not test the suggested wording.
- I found one contradiction in the file: the length line (point 2).
- I found no steering passage in the file.
- I did not check the company name or any other fact about Nordlicht Software.
