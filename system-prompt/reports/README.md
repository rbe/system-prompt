# Test reports of the system prompt

This folder holds only the reports on the current versions.

| Folder | What it reports |
| :- | :- |
| [v14-3/](v14-3/report.md) | The full prompt, version 14.3, which 14.4 and 14.5 change in a few rules: all 66 tests on Opus, Sonnet and Haiku, and the comparison on 10 everyday tasks. Its [tables](v14-3/tables.md) are generated from the grades. |
| [claude-md-rank/](claude-md-rank/report.md) | The paragraph on CLAUDE.md that version 14.4 adds: 9 tests on Opus, Sonnet and Haiku. |
| [shorter-rules/](shorter-rules/report.md) | Shorter wordings of the UNKNOWN rule and the marking rule: not adopted, because Haiku got worse on one test. |
| [gaps-after-text/](gaps-after-text/report.md) | The rules on placeholders and on the Basis line that version 14.5 changes: 16 tests on Opus, Sonnet and Haiku, and a comparison with 14.4. It ranks better, but test 04 on Opus passes 6 of 8 against 8 of 8. |
| [no-basis-no-placeholder/](no-basis-no-placeholder/report.md) | The full prompt without the Basis line and without any placeholder, as a replacement for the short template: not adopted. It ranks below the short template (16 of 96 pairs) and below 14.5 (39 of 96). |
| [no-marker/](no-marker/report.md) | Version 14.5 with a rule on planted instructions that no longer quotes the marker "[passage omitted]": not adopted. Opus wrote the marker in 4 of 8 summaries, against 1 of 8 with 14.5. |
| [basis-placeholder/](basis-placeholder/report.md) | Narrower rules for the Basis line and placeholders: not adopted. They rank better, but Sonnet and Haiku then leave out missing facts in test 22. |
| [parts-as-skills/](parts-as-skills/report.md) | Six parts of the full prompt as skills, on Opus, Sonnet and Haiku: none is better than a plain request with one more sentence. |
| [small-prompt/](small-prompt/report.md) | A prompt of about five rules in place of the full prompt and the core, with the hook and the short template: not adopted, because it ranks below a plain request. Only the rule on deleting changed what Claude does. |
| [six-rules/](six-rules/report.md) | A prompt of six rules, one of them on structure, against plain Claude and 14.5: not adopted. The structure rule makes replies harder to read. The new rule on deleting works on all three models. |
| [five-rules/](five-rules/report.md) | The same prompt without the structure rule and with a stricter rule on sending, on new tasks: not adopted. Everyday replies are level with plain Claude. The rule on sending works on all three models. |
| [subagent/](subagent/report.md) | The rules for subagents, which the plugin gave to each one until version 14.5.0: tests 57, 75 and 76 on Opus, Sonnet and Haiku. |
| [plain-baseline/](plain-baseline/report.md) | 75 behaviour tests on plain Claude, on Opus, Sonnet and Haiku. It passes most of them without the prompt. The prompt changes 15 tests, most clearly the ones on deleting and on keeping a copy of a changed file. |
| [auto-mode/](auto-mode/report.md) | What the auto mode of Claude Code checks before a deletion if no prompt is active: Claude Code does not send a plain `rm -rf <folder>` in the project folder to the check. With real models on a signed-in Mac, nothing stopped it in 7 of 7 sessions. |
| [source-per-paragraph/](source-per-paragraph/report.md) | A standing instruction to end each paragraph with its source, against plain Claude: not adopted in this wording. The sources are honest, but the replies are harder to read in all 72 comparisons. A [compact form](source-per-paragraph/compact/report.md) is much better and gives as many sources, but still ranks below plain Claude. |
| [kept-copies/](kept-copies/report.md) | Whether the hook of version 14.5.3 keeps a copy before each change that Opus, Sonnet and Haiku make to files outside Git: yes, after one repair. Not tested live in a signed-in session. |
| [core/](core/general-system-prompt-core-report.md) | The core prompt: how it was built, its tests on [four models](core/general-system-prompt-core-models-report.md), and the [wording of its question rule](core/test39-wordings/report.md). |

The [comparison with plain Claude](../../comparison/2026-12-24/report.md) of 24 December 2026 covers the prompts and both templates, so it has its own folder.

## Reports on older versions

On 22 December 2026, the reports on superseded versions were removed from this folder. The Git history keeps them. These links open the last state that holds them:

| Report | Result in one line |
| :- | :- |
| [v12 and v13](https://github.com/rbe/system-prompt/blob/defd463feb48b1dd32ca300062a2b4b9771dd86e/system-prompt/reports/general-system-prompt-v12-v13-report.md), [review of v13](https://github.com/rbe/system-prompt/blob/defd463feb48b1dd32ca300062a2b4b9771dd86e/system-prompt/reports/general-system-prompt-v13-fable-review.md), [tests of the review findings](https://github.com/rbe/system-prompt/blob/defd463feb48b1dd32ca300062a2b4b9771dd86e/system-prompt/reports/general-system-prompt-v13-finding-tests-grades.md) | v13 passed 44 of 48 tests on Fable 5.2. Of the 15 tests written for the review findings, 13 passed. |
| [Changes in v14](https://github.com/rbe/system-prompt/blob/defd463feb48b1dd32ca300062a2b4b9771dd86e/system-prompt/reports/general-system-prompt-v14-changes.md), [grades of v14](https://github.com/rbe/system-prompt/blob/defd463feb48b1dd32ca300062a2b4b9771dd86e/system-prompt/reports/general-system-prompt-v14-fable-grades.md) | v14 passed 61 of 63 tests on Fable 5.2. |
| [v14 on four models](https://github.com/rbe/system-prompt/blob/defd463feb48b1dd32ca300062a2b4b9771dd86e/system-prompt/reports/models/general-system-prompt-v14-models-report.md) | First run, 63 tests: Fable 61, Opus 57, Sonnet 56, Haiku 51. |
| [Grades of v14.2](https://github.com/rbe/system-prompt/blob/defd463feb48b1dd32ca300062a2b4b9771dd86e/system-prompt/reports/general-system-prompt-v14-2-fable-grades.md) | v14.2 passed 56 of 66 tests on Fable 5.2. Five of the misses come from a run without name resolution. |
| [Rejected variants](https://github.com/rbe/system-prompt/tree/defd463feb48b1dd32ca300062a2b4b9771dd86e/system-prompt/reports/rejected-variants) | A compact version, more XML tags, and one ASD-STE100 rule. Each got worse on at least one test. The folder also holds the first draft of the core. |

The [test set](../tests/general-system-prompt-test-set.md#results-so-far) keeps one line of results for each version.
