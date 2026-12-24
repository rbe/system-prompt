# Which parts of the full prompt help as a skill? (written 24 December 2026, before the first run)

- 6 candidates cut out of the full prompt 14.4 and shortened. 2 tasks each. Conditions: P plain request; K the same request with the skill text loaded.
- Opus, Sonnet, Haiku. Judges: Opus and Sonnet, blind, pair by pair: usefulness 0 to 10, wrong or invented statements, which reply is better.
- Screening: one agent writes 6 replies (one task per candidate), in both conditions the same way.
- Rule: a candidate passes the screening if its average usefulness is at least 0.5 above plain over all models, it wins at least 60 % of the judgements, and it is not more than 0.5 below plain on any model.
- Each candidate that passes runs again with 2 new tasks, one fresh agent per reply, same rule. Only a candidate that passes both is recommended.
- The plain request already says in one line what the user wants, because a skill must beat what a person would simply type.

## Second round (added after the screening, before the second round ran)

- Only "ask me first" passed the screening. The real need in its screening tasks mentioned suggestions, which may favour the skill. The new tasks do not mention them.
- New condition L: the plain request plus one typed sentence, "Ask at most 5 questions, each with your recommended answer." If the skill is not at least 0.5 better than L, the sentence is enough, and the skill is only a convenience.
- Start test: each model gets 14 user messages and a list of 4 skill descriptions, and names the skill it would load for each message. Wanted: "ask-me-first" for the 5 messages that ask for questions, and no start for the others.
