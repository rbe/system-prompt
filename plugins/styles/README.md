# Clear and careful

This Claude Code plugin gives Claude standing rules for work where it acts for you. Claude

- starts with the result and writes plain, complete sentences,
- shows what it checked, and marks what it only remembers or assumes,
- asks before it deletes something, sends something, or changes something that others use,
- reports instructions that are hidden in files and web pages, and does not follow them.

The plugin contains three parts:

- **The output style `clear-and-careful:general`** holds the [full prompt](https://github.com/rbe/system-prompt/blob/main/system-prompt/general-system-prompt.md) of this repository.
- **A question before deleting and sending.** When a command can delete or send something, Claude Code shows its permission prompt, also if you allowed the command before. In auto mode, the plugin does not ask, because Claude Code itself checks each step there. This covers common commands and is no complete protection. The [setup page](https://github.com/rbe/system-prompt/blob/main/SETUP.md#questions-before-deleting-and-sending) lists the limits and says how to switch it off.
- **Rules for subagents.** An output style does not reach subagents, so the plugin gives each one a [short set of rules](https://github.com/rbe/system-prompt/blob/main/system-prompt/subagent/subagent-rules.md).

## Before you install it

- **It replaces your output style.** While the plugin is enabled, Claude Code uses this style in every session, also if you chose another one.
- **It makes replies longer and more careful.** For everyday writing and questions, a plain request gave more useful replies in our [test](https://github.com/rbe/system-prompt/blob/main/system-prompt/reports/v14-3/report.md). The plugin fits work with your files, your mail, or other tools. The plugin [clear-and-careful-light](https://github.com/rbe/system-prompt/blob/main/plugins/light/README.md) has a tenth of the text and no rules on deleting and sending.

- **It refuses to delete and send where nobody can answer.** In a scheduled run without auto mode, nobody can answer the permission prompt. Use auto mode or switch the questions off there.

## Install, turn off, remove

```sh
claude plugin marketplace add rbe/system-prompt
claude plugin install clear-and-careful@rbe-system-prompt
```

Then start a new session. To turn the plugin off, run `claude plugin disable clear-and-careful@rbe-system-prompt`. To remove it, run `claude plugin uninstall clear-and-careful@rbe-system-prompt`. The [setup page](https://github.com/rbe/system-prompt/blob/main/SETUP.md#claude-code-install-the-plugin) says how to turn it off in one project only, how to update it, and how to check that it is active.

## License

Texts and images: [CC BY 4.0](LICENSE). Code: [MIT](LICENSE-CODE). The source is https://github.com/rbe/system-prompt.
