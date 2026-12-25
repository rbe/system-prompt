# Clear and careful

This Claude Code plugin asks you before a command deletes or sends something. Claude Code then shows its permission prompt, also if you allowed the command before.

It adds no text to Claude's instructions and leaves your output style alone.

## What it does not cover

- **Most commands in auto mode.** There, the plugin asks only before a plain `rm` in your project folder, such as `rm -rf old`. Claude Code did not send it to its safety check in our [test](https://github.com/rbe/system-prompt/blob/main/system-prompt/reports/auto-mode/report.md). The plugin leaves the other deletions and all sending to that check. To be asked before those too, set the option `ask_in_auto_mode`.
- **Unusual commands.** The plugin knows a list of common commands, so a script can still delete or send something without a question.
- **Runs where nobody can answer.** In a scheduled run, Claude Code refuses each command that the plugin asks about, in auto mode too. Switch the questions off there.

The [setup page](https://github.com/rbe/system-prompt/blob/main/SETUP.md#questions-before-deleting-and-sending) lists all limits and options.

## If you used a version before 14.5.1

Until version 14.5.0, this plugin also set the full prompt as your output style and gave rules to subagents. Both are now [text to copy](https://github.com/rbe/system-prompt/blob/main/docs/README.md). After the update, Claude Code uses the output style that you chose yourself.

## Install, turn off, remove

```sh
claude plugin marketplace add rbe/system-prompt
claude plugin install clear-and-careful@rbe-system-prompt
```

Then start a new session. To turn the plugin off, run `claude plugin disable clear-and-careful@rbe-system-prompt`. To remove it, run `claude plugin uninstall clear-and-careful@rbe-system-prompt`. The [setup page](https://github.com/rbe/system-prompt/blob/main/SETUP.md#claude-code-install-the-plugin) says how to turn it off in one project only and how to update it.

## License

Texts and images: [CC BY 4.0](LICENSE). Code: [MIT](LICENSE-CODE). The source is https://github.com/rbe/system-prompt.
