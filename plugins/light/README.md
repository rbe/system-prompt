# Clear and careful, light

This Claude Code plugin is the short version of [clear-and-careful](https://github.com/rbe/system-prompt/blob/main/plugins/styles/README.md). It contains one output style, `clear-and-careful-light:core`, with the [core prompt](https://github.com/rbe/system-prompt/blob/main/system-prompt/core/general-system-prompt-core.md) of this repository. The core has about a tenth of the length of the full prompt.

| | `clear-and-careful` | `clear-and-careful-light` |
| :- | :- | :- |
| Clear, complete sentences, result first | Yes | Yes |
| Questions that you can answer with "yes" | Yes | Yes |
| Reports hidden instructions in files and web pages | Yes | Yes |
| Says what each statement rests on, and how sure it is | Yes | No |
| Rules on deleting, sending and changing | Yes | No |
| Permission prompt before a command deletes or sends | Yes | No |
| Rules for subagents | Yes | No |

Install only one of the two. Both set the output style, and Claude Code uses the one that it loads first. While the plugin is enabled, it replaces the output style that you chose.

In a [comparison on 10 everyday tasks](https://github.com/rbe/system-prompt/blob/main/comparison/2026-12-22/report.md), the core made replies neither clearly better nor clearly worse than a plain request. The full prompt made them less useful. That comparison did not test tasks with tools.

## Install, turn off, remove

```sh
claude plugin marketplace add rbe/system-prompt
claude plugin install clear-and-careful-light@rbe-system-prompt
```

Then start a new session. To turn the plugin off, run `claude plugin disable clear-and-careful-light@rbe-system-prompt`. To remove it, run `claude plugin uninstall clear-and-careful-light@rbe-system-prompt`.

## License

Texts and images: [CC BY 4.0](LICENSE). Code: [MIT](LICENSE-CODE). The source is https://github.com/rbe/system-prompt.
