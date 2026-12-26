I'm using the short template, because this is a single task with no sign that you'll reuse the prompt. The full template is there for a prompt that you use again and again.

| Question | Answer | What decides it |
|---|---|---|
| 1. Goal: who uses the result, and what do they decide or do with it? | No | Nothing in the draft names a reader or a decision. |
| 2. Material: is the real input there? | No | "the attached sales data" only refers to it. |
| 3. Done when: is there a check you or the model can carry out? | No | "look nice" and "Don't be too long" can't be tested. |

Improved prompt:

```
Summarize the sales data below as a bullet-point summary of at most 150 words, in English, with a short headline and the most important point first. Plain layout matters because the reader should be able to scan it quickly.

Goal: missing: [who reads the summary, and what they decide or do with it]

Material:
missing: [paste the sales data here, or attach the file and name it]

Done when: at most 150 words, all points are bullets under one headline, and every figure matches the sales data.
```

Please fill these in:

1. **Who reads the summary, and what will they decide or do with it?**
   Proposed: "My manager uses it to decide which products or regions to focus on next quarter."
2. **What is the sales data?** Paste it into the prompt, or attach the file when you send it.

I also made some assumptions that you can change: 150 words for "not too long", English, and a headline plus bullets with the main point first for "look nice". If you meant a chart or a designed page, say so in the first line.
