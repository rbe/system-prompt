# Clear and careful

This Claude Code plugin does two things:

- **It asks you before a command on your computer deletes or sends something.** Claude Code then shows its permission prompt, also if you allowed the command before.
- **It keeps a copy before Claude changes a file that Git does not hold.** This happens without a question. One line in the session says where the copy is, for you and for Claude.

It leaves Claude's instructions and your output style alone.

## Where the copies are

The copies are in `~/.claude/kept-copies/`, under the full path of the file. A file gets a copy if it is in no Git repository, if Git ignores it, or if it has changes that you did not commit. You get one copy per file and session, and one more if you change the file yourself in between. To get a file back, tell Claude to restore it, or copy it back.

**The plugin never deletes a copy.** Delete old ones yourself from time to time. They can hold secrets, for example from a `.env` file. Only your own user account can read them.

## What it does not cover

- **Cloud sessions.** There, the plugin asks nothing, neither before deleting nor before sending. It still keeps copies, but they disappear with the machine. To be asked there too, [set a variable in the cloud environment](https://github.com/rbe/system-prompt/blob/main/SETUP.md#questions-in-cloud-sessions).
- **Most commands in auto mode.** There, the plugin asks only before a plain `rm` in your project folder, such as `rm -rf old`. Claude Code did not send it to its safety check in our [test](https://github.com/rbe/system-prompt/blob/main/system-prompt/reports/auto-mode/report.md). The plugin leaves the other deletions and all sending to that check. To be asked before those too, set the option `ask_in_auto_mode`.
- **Unusual commands.** The plugin knows a list of common commands, so a script can still delete, send or change something without a question or a copy.
- **Some files get no copy:** files over 10 MB, files in `/tmp/`, and files that a deletion removes. For a file over 10 MB, the plugin tells you.
- **Runs where nobody can answer.** In a scheduled run, Claude Code refuses each command that the plugin asks about, in auto mode too. Switch the questions off there. In cloud sessions they are off already.

The [setup page](https://github.com/rbe/system-prompt/blob/main/SETUP.md#questions-before-deleting-and-sending) and the part on [copies](https://github.com/rbe/system-prompt/blob/main/SETUP.md#copies-before-changes) list all limits and options.

## If you used a version before 14.5.1

Until version 14.5.0, this plugin also set the full prompt as your output style and gave rules to subagents. Both are now [text to copy](https://github.com/rbe/system-prompt/blob/main/docs/README.md). After the update, Claude Code uses the output style that you chose yourself.

## Install, turn off, remove

```sh
claude plugin marketplace add rbe/system-prompt
claude plugin install clear-and-careful@rbe-system-prompt
```

Then start a new session. To set the options, run this in a session:

```text
/plugin configure clear-and-careful@rbe-system-prompt
```

Or set them in your shell, also if the plugin is already installed. These are all options with their defaults:

```sh
claude plugin install clear-and-careful@rbe-system-prompt \
  --config ask_before_deleting=true \
  --config ask_before_sending=true \
  --config ask_in_auto_mode=false \
  --config ask_in_cloud_sessions=false \
  --config keep_copies=true
```

The [setup page](https://github.com/rbe/system-prompt/blob/main/SETUP.md#options) explains each option. To turn the plugin off, run `claude plugin disable clear-and-careful@rbe-system-prompt`. To remove it, run `claude plugin uninstall clear-and-careful@rbe-system-prompt`. The [setup page](https://github.com/rbe/system-prompt/blob/main/SETUP.md#claude-code-install-the-plugin) says how to turn it off in one project only and how to update it.

## License

Texts and images: [CC BY 4.0](LICENSE). Code: [MIT](LICENSE-CODE). The source is https://github.com/rbe/system-prompt.
