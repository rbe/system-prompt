The prompt template is made for task prompts, not for system prompts. It says so itself: "It is for task prompts, not for a system prompt."

That matters for your chatbot. A task prompt describes one job with one result and one check. A system prompt covers every conversation the chatbot will ever have. So several fields don't fit well:

- **Done when** expects one check for one task. A support chatbot has no single point where it is "done".
- **Material** expects the real input for one task. A system prompt needs standing knowledge instead, such as product facts, prices, and when to hand over to a person.
- **Report** asks for a report at the end of the task. Your customers should not get a report on what the bot checked.
- The check questions in part B test a task prompt, so several of them would not apply.

The template does cover testing a system prompt. Part C describes how to test a prompt you use often: collect 10 to 20 typical customer questions with 2 or 3 hard cases, write what a good answer must contain, run each one in a fresh conversation, and grade it PASS, PARTIAL or FAIL. That works for your chatbot whether or not we write the prompt with the template.

**Should I go on anyway?** If yes, I would use the fields that still help (Goal, Situation, Good example, Rules, and Questions and uncertainty) and leave out or change the ones above. Then I need some facts that only you have. I would ask for them in one message before I write anything. I won't make up product details, prices, or support contacts.
