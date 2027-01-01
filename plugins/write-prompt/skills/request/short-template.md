# Short template

Version 14.5.6.

In a [comparison on 10 everyday tasks](https://github.com/rbe/system-prompt/blob/main/comparison/2026-12-22/report.md) with Opus and Sonnet, it ranked better than a plain request and better than the 9-field template. On Haiku, it also [ranked better than a plain request](https://github.com/rbe/system-prompt/blob/main/system-prompt/reports/v14-3/report.md#haiku). The gain was largest where the plain request had left the goal out.

Use it when the result matters or when a first try missed. For a small task with all its material, a plain request is enough. For a large task, or a prompt that you use again and again, use the [full template](https://github.com/rbe/system-prompt/blob/main/user-template/prompt-template.md).

Copy the form, fill it in, and delete the hints in brackets.
The [examples](https://github.com/rbe/system-prompt/blob/main/user-template/examples.md) show it filled in, with real replies.

```
[Say in one sentence what you want. Name the format, the length, and the language.]

Goal: [Who uses the result, and what do they decide or do with it?]

Material:
[Paste the real text, data, or error message. Do not describe it.
For each gap, write "missing: [what]".]

Done when: [A check that you or Claude can carry out, such as
"at most 150 words, and every price comes from the list".]
```

The [start page](https://github.com/rbe/system-prompt/blob/main/README.md) shows a filled example. The three fields come from the full template: its text says that the most frequent problem is a prompt without a goal, without context, and without a check.
