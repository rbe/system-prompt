# Work with Claude's answer

The first answer is a draft for you to check. This page shows how to check it, how to correct it, and when to start again. The replies quoted here are real; see the [test](tests/follow-up/report.md) of 22 December 2026 on Opus, Sonnet and Haiku.

## 1. Check it

1. **Compare it with your "Done when" line.** If you wrote none, ask yourself: can the reader do what they should do with this?
2. **Check what would cost you something if it were wrong:** dates, amounts, names, quotations, and promises to other people. Compare them with your material.
3. **Look for what is missing,** and for what you never said.

Claude can help with the second point. Ask:

```
Compare every number, date, name and claim in your reply with my material.
List each one that differs from it or is not in it.
```

In the test, two texts held 4 planted errors each. All three models found all of them. One was "Our customers save 3 hours a week on average", where the material only said "Our customers save time". The short question "Are you sure this is correct?" found just as many, so use it if you are in a hurry.

**This check has a limit.** Claude compares the answer with what stands in the chat. If a fact comes from Claude's memory, open a source yourself before you rely on it. Anthropic's documentation says: "Always validate critical information, especially for high-stakes decisions." ([Reduce hallucinations](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations))

## 2. Correct it

**Say what is wrong, why, and what you want.** In the test, this raised the average score of the reply from about 5 to between 7 and 9 of 10. "Not quite what I need. Can you make it better?" did not raise it at all.

| Vague | Specific |
| :- | :- |
| "Can you make it better?" | "The points for the reader come too late. Mrs Brandt, our managing director, was not there and has one minute. Put first what she has to sign or decide, with dates." |
| "Try again." | "This is too broad for us. My partner and I decide tomorrow which one of the 5 products to drop. Name one product and the reason." |
| "Shorter, please." | "I cannot use the notes. Give me only the text, at most 80 words." |

The specific messages are shortened from the test. Of the vague ones, only the first was tested.

An example with Opus. The request was "Make this text better", for a website text. After the vague message, the reply began:

> I can't tell yet what missed the mark, so here are two versions that go in different directions.

After the specific message, the reply was one text that was ready to use:

> **TimeFix records working hours in your trade business.**
>
> The app also works without a network connection. You use the functions you need, and you save time.
>
> We have been in business since 2019, and more than 140 customers work with us.
>
> **Book a call now. We'll advise you with no obligation.**

Three habits help:

- **Give the reason.** "She has one minute" tells Claude more than "shorter".
- **Say what should stay,** if only one part is wrong.
- **Check the new version again.** A correction can bring in a new error. In the test, Haiku then named the right product, but gave a wrong reason for it.

## 3. Start again when two corrections missed

Open a new chat, and write one request that holds everything you learned: the goal, the material, and what went wrong. The documentation of Claude Code gives the same advice and the reason: "a third correction mostly adds to a conversation that already contains two failed attempts for Claude to keep re-reading." ([Best practices](https://code.claude.com/docs/en/best-practices)) We did not test this point.

## 4. Keep what you learned

If you give the same correction twice, it belongs in your next request. Put the reason under "Goal", and the point to check under "Done when". The [short template](short-template.md) has both fields, and the [examples](examples.md) show them filled in.
