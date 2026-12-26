I used the short template (goal, material, done when), because this is one small task. There is also a full template with 9 fields, for a prompt that you use again and again.

**Check of your draft**

1. Goal: **no**. "Summarize the attached sales data" does not say who reads the summary or what they decide with it.
2. Material: **no**. "the attached sales data" points to a file, but I see no file or data here. This is solved once you attach the file tomorrow.
3. Done when: **no**. "make it look nice" and "Don't be too long" cannot be checked.

**Improved prompt**

```
Summarize the sales data below in English, as a bullet list of at most 150 words. Start each bullet with the key figure in bold, so that the list is easy to scan.

Goal: missing: [who reads the summary, and what they decide or do with it]. Choose the points that matter most for this.

Material:
missing: [attach the sales file or paste the data; say which period and currency it covers]

Done when:
- The summary has at most 150 words, all in bullets.
- Every figure comes from the sales data or is calculated from it.
- Gaps or odd values in the data are named, not filled with guesses.
```

**Please fill in or confirm**

1. Who reads the summary, and what do they decide or do with it?
   Proposed answer: "My manager reads it to decide which products need attention next month."
2. Can you attach the file or paste the data tomorrow, and add the period and currency?
3. Are 150 words, English, and bold key figures right? I chose these to replace "not too long" and "look nice".
   Proposed answer: yes.

The goal matters most, because it tells Claude which figures to pick. If you send me the answers, I will put them into the prompt.
