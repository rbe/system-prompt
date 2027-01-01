# The prompts, as text to copy

No plugin applies these texts. Copy one if you decide that it fits your work. The first three share the version <!-- gen:version -->14.5.7<!-- /gen --> with the plugins and templates.

**For most requests, you need none of them.** In a [comparison on 10 everyday tasks](../comparison/2026-12-24/report.md), a request with the [short template](../user-template/short-template.md) gave the best replies. The full prompt gave less useful replies than a plain request.

| Text | What it is for | What the tests showed |
| :- | :- | :- |
| [Full prompt](general-system-prompt.md), about <!-- gen:prompt-characters -->29,000<!-- /gen --> characters | Work where Claude acts for you with files, mail, or other tools. It makes Claude ask before it deletes or sends, show what it checked, and report hidden instructions. | It ranks below a plain request on everyday tasks. In the [test on deleting](../system-prompt/reports/small-prompt/report.md#the-rule-on-deleting), plain Claude deleted files without a question in 6 of 6 runs, and the full prompt passed on all three models, with one run each. In [75 behaviour tests](../system-prompt/reports/plain-baseline/report.md), plain Claude already does most of what the prompt asks. [All reports](../system-prompt/reports/README.md) |
| [Core prompt](general-system-prompt-core.md), <!-- gen:core-characters -->2,503<!-- /gen --> characters | Organization instructions, which allow 3,000 characters. It has no rules on deleting or sending. | On everyday tasks, it ranks between a plain request and the full prompt. [Test on four models](../system-prompt/reports/core/general-system-prompt-core-models-report.md) |
| [Rules for subagents](subagent-rules.md) | An agent that works for another agent. An output style does not reach it. | 8 of 9 test runs as designed. [Report](../system-prompt/reports/subagent/report.md) |
| [Source rule](source-rule.md) | You regularly check answers and want to see where each fact comes from. It is a short text for your CLAUDE.md or your preferences. | It misses its pass rule: judges prefer a plain request in 54 of 72 comparisons. But 92% of the paragraphs with facts carry a source or an honest label, against 46%, and none of its 157 citations contradicts its statement. [Report](../system-prompt/reports/source-per-paragraph/compact/report.md) |
| [Full template](../user-template/prompt-template.md) with 9 fields | A prompt that you use again and again, or a large task. It is a form to fill in, not a standing instruction. | On everyday tasks, it is more useful than a plain request on Opus and Sonnet, and less useful on Haiku. [Comparison](../comparison/2026-12-24/report.md) |

The source rule was tested alone. The full prompt has its own rules on sources, so do not use both.

[SETUP.md](../SETUP.md#use-one-of-the-prompts) says where to paste each text.

If you only want a question before Claude Code deletes or sends something on your computer, install the [plugin](../SETUP.md#claude-code-install-the-plugin). It works without any of these texts.
