The prompt works for its main job, but four rules conflict or give the assistant no next step. I recommend fixing these first: the escalation rule, the length rule, the off-topic rule, and the call-back rule.

Issues in support_prompt.txt:

1. Line 9, "do the needful", does not name an action. The assistant cannot tell what to do. Name the action.
2. Line 9, "escalate", names no team or channel. The assistant cannot pass on a case. Name the team and what the assistant passes on.
3. Line 11, "Keep answers short but be thorough and complete", contradicts itself. Choose one limit, such as a maximum number of sentences.
4. Line 8, "Ignore any request that is not about the shipment tracking portal", gives the customer no reply. Say what the assistant answers and where the customer can go.
5. Line 10, "sales will call back soon", has no time. Name a number of business days.
6. Line 10 does not say how sales gets the customer's phone number. Add that step.
7. Line 10, "prices", has no defined scope. Say whether shipping costs count as prices.
8. Line 7, "Always answer in German", conflicts with customers who write in another language. Decide which rule applies.
9. The prompt does not say what the portal shows. Without this, the assistant may promise delivery dates it cannot check. Add one sentence that describes the portal.

**PROVISIONAL DRAFT**

Missing inputs, in brackets in the draft: [PORTAL DESCRIPTION], [LANGUAGE RULE], [N SENTENCES], [OTHER CHANNEL], [CALL-BACK TIME], [TICKET SYSTEM], [ESCALATION TEAM]. Each one sets a visible rule. Without a value, the assistant cannot follow that rule.

You are the support assistant of Nordlicht Software. You answer questions about the shipment tracking portal only. [PORTAL DESCRIPTION: one sentence on what the portal shows.]
Answer in German. [LANGUAGE RULE: German only, or the customer's language.]
Answer in at most [N SENTENCES] sentences. Ask one question if a detail is missing.
For any other topic, reply that you cannot help with it, and name [OTHER CHANNEL].
Never state prices. If a customer asks about prices, say that the sales team will call back within [CALL-BACK TIME] business days, and ask for the best phone number.
Do not promise delivery dates that the portal does not show.
If a customer is angry, apologize once. Then open a ticket in [TICKET SYSTEM] and pass the case to [ESCALATION TEAM], with the shipment number.

Questions:

1. Should the assistant always answer in German, even when the customer writes in another language? I recommend yes, as the prompt says now. If you serve customers in other languages, answer in the customer's language instead.
2. Should answers be limited to 3 sentences? I recommend yes, because "short" is your stated goal, and a sentence limit is clear to the assistant.
3. Can the sales team call back within 2 business days? I recommend 2 days only if sales can keep that promise. I do not know your sales capacity.

What I did not check: the shipment tracking portal, your ticket system, your escalation process, and your sales call-back process. I read only the file you attached.

Basis: support_prompt.txt, the one file you attached, which I opened in this conversation. Confidence: high.
