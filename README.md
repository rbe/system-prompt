# General system prompt

This repository holds a general system prompt for Claude, its tests, its test reports, and a diagram of its parts. The current version is v14 (15 December 2026).

The prompt sets how Claude communicates and acts, for any task. It has three purposes:

1. The user can decide from Claude's reply.
2. Uncertainty is visible.
3. The user keeps control. Nothing is destroyed, sent, or changed for others without the user's consent.

The prompt itself is in [prompt/general-system-prompt.md](prompt/general-system-prompt.md).

## Use the prompt

### Claude Code: install the plugin

This repository is a plugin marketplace. Its plugin `general-system-prompt` contains the prompt as an output style. The output style sets `force-for-plugin: true`, so Claude Code applies it in every session while the plugin is enabled. It also sets `keep-coding-instructions: true`, so Claude Code keeps its own software engineering instructions.

Run these two commands in your shell:

```sh
claude plugin marketplace add rbe/system-prompt
claude plugin install general-system-prompt@rbe-system-prompt
```

If you add the marketplace on claude.ai under Customize > Plugins, the plugin also reaches Claude Code on your machine.

To get a new version of the prompt, run `claude plugin marketplace update rbe-system-prompt`.

To stop using the prompt, run `claude plugin disable general-system-prompt@rbe-system-prompt`.

### claude.ai chat: paste the prompt once

claude.ai chat does not load output styles from plugins. Only the personal instructions apply to every chat. Open [prompt/general-system-prompt.md](prompt/general-system-prompt.md), choose "Raw", and copy the whole text. Paste it in claude.ai under Settings > Your Claude > Instructions.

The prompt handles this case itself. Its section `<rank>` says how it ranks when it arrives as user preferences and not as a system prompt.

Organization instructions on Team and Enterprise plans allow 3,000 characters. The prompt has about 25,000 characters, so it does not fit there.

### Claude API

Send the content of [prompt/general-system-prompt.md](prompt/general-system-prompt.md) as the `system` parameter.

## Repository contents

| Path | Content |
| :- | :- |
| `prompt/general-system-prompt.md` | The prompt, version 14. This is the only file to edit. |
| `plugins/general-system-prompt/` | The Claude Code plugin. Its output style is generated from the prompt. |
| `.claude-plugin/marketplace.json` | The marketplace file that lists the plugin. |
| `scripts/build-plugin.sh` | Writes the output style from the prompt. |
| `template/prompt-template.md` | A template for people who write prompts by hand: 9 fields, a check before sending, a test method, and an example. |
| `tests/general-system-prompt-test-set.md` | The test set: each test with its task, its inputs, and the expected behavior. |
| `tests/test-runner/` | The Python scripts that set up test runs, and the grading criteria `criteriaK.md`. |
| `tests/test67/` | Test 67 (8 tasks in one request): task, criteria, 3 replies, and grades. v14 passed 3 of 3 runs. |
| `reports/` | Change notes, reviews, and grades for v13 and v14, and for the variants that were tried after v14. |
| `reports/rejected-variants/` | Three variants of v14 that were tested and not adopted: a compact version, variant A (more XML tags), and variant B (one ASD-STE100 rule). |
| `diagrams/` | A diagram of the prompt's parts as SVG and PNG, and the Python script that draws it. |

## Test results for v14

On 63 tests, v14 scored 61 PASS, 2 PARTIAL, and 0 FAIL with Fable 5.2. The details are in [reports/general-system-prompt-v14-fable-grades.md](reports/general-system-prompt-v14-fable-grades.md).

The three variants were adopted only if no test got worse. Each of them got worse on at least one test, so v14 stays current.

## Change the prompt

1. Edit `prompt/general-system-prompt.md`.
2. Run `./scripts/build-plugin.sh`. The script rewrites `plugins/general-system-prompt/output-styles/general-system-prompt.md`.
3. Raise `version` in `plugins/general-system-prompt/.claude-plugin/plugin.json`. Claude Code keeps users on the old version until this value changes.
4. Commit all three files.

A GitHub Actions check fails if the output style does not match the prompt.
