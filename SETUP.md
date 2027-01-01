# Set up the plugins and the prompts: all details

This page has the details behind the [start page](README.md). For everyday writing and questions, start with the [short template](user-template/short-template.md). You need nothing from this page for it. The prompts, the templates and the plugins share one version, now <!-- gen:version -->14.5.7<!-- /gen -->.

| What you want | How |
| :- | :- |
| A question before Claude Code deletes or sends something on your computer | [Install the plugin `clear-and-careful`](#claude-code-install-the-plugin) |
| The same question in cloud sessions too | The same plugin, and [one variable](#questions-in-cloud-sessions) in the cloud environment |
| A copy before Claude Code changes a file that Git does not hold | The same plugin |
| A check of your request, with questions for the missing parts | [Install the plugin `write-prompt`](#let-claude-check-your-request) |
| The full or the core prompt | [Copy the text](#use-one-of-the-prompts). No plugin applies it. |

## Claude Code: install the plugin

This repository is a plugin marketplace with two plugins. The plugin `clear-and-careful` holds two hooks. One asks you [before a command deletes or sends something](#questions-before-deleting-and-sending). The other keeps a [copy before Claude changes a file](#copies-before-changes) that Git does not hold. The plugin does not touch Claude's instructions or your output style.

Run these two commands in your shell:

```sh
claude plugin marketplace add rbe/system-prompt
claude plugin install clear-and-careful@rbe-system-prompt
```

In a clone of this repository, `make install-plugin` runs the same two commands.

Or turn on the plugin on claude.ai under Customize > Plugins. It then also reaches Claude Code on your machine and in cloud sessions. In cloud sessions it keeps copies, and it asks only [if you switch that on](#questions-in-cloud-sessions). Use one of the two ways on a machine, not both. With both, Claude Code loads the copy that you installed with the command, and reports `"clear-and-careful@synced" from claude.ai not loaded`. The hook still works. To remove the message, uninstall one copy:

- Keep the claude.ai copy: run `claude plugin uninstall clear-and-careful@rbe-system-prompt`.
- Keep the installed copy: run `claude plugin disable clear-and-careful@synced`. Cloud sessions still use the claude.ai copy.

Source: [Name conflicts](https://code.claude.com/docs/en/plugins/loading#name-conflicts).

To get a new version, run these two commands, then start a new session. The first one only refreshes the list of plugins. The second one updates the plugin.

```sh
claude plugin marketplace update rbe-system-prompt
claude plugin update clear-and-careful@rbe-system-prompt
```

If the second command says `Plugin "clear-and-careful" is not installed`, this computer does not have the plugin from this marketplace yet. Run `claude plugin install clear-and-careful@rbe-system-prompt` instead.

In a clone, `make update-plugin` runs both, and `make uninstall-plugin` removes the plugin.

If you installed the plugin under an old name, `styles` or `general-system-prompt`, run `claude plugin marketplace update rbe-system-prompt` and then `claude plugin list`. Claude Code moves the install to `clear-and-careful`. If the list still shows the old name, run `claude plugin list` again.

To check that the plugin is active, run `claude plugin list` in your shell. The list must show `clear-and-careful@rbe-system-prompt` as enabled. `claude plugin marketplace add` alone only adds the marketplace; the second command installs the plugin.

### If you used a version before 14.5.6

The plugin no longer asks in cloud sessions. To get the questions back there, [set the variable](#questions-in-cloud-sessions). Nothing changes on your own computer.

### If you used a version before 14.5.1

- **`clear-and-careful`** no longer sets the full prompt as your output style, and it no longer gives rules to subagents. After the update, Claude Code uses the output style that you chose yourself. The questions before deleting and sending stay, with your settings for them.
- **`clear-and-careful-light`** is gone, because it held only the core prompt. After `claude plugin marketplace update rbe-system-prompt`, Claude Code removes it at the start of the next session.
- To keep a prompt, [copy its text](#use-one-of-the-prompts).

### Options

| Option | If `true` | Default |
| :- | :- | :- |
| `ask_before_deleting` | The plugin asks before a command that can delete or overwrite data for good. | `true` |
| `ask_before_sending` | The plugin asks before a command that can send or publish something. | `true` |
| `ask_in_auto_mode` | In auto mode, the plugin asks before all these commands, and not only before a plain `rm` in the project folder. | `false` |
| `ask_in_cloud_sessions` | The plugin asks in cloud sessions too. A cloud session does not read the options on your computer, so [set a variable](#questions-in-cloud-sessions) there. | `false` |
| `keep_copies` | The plugin keeps a [copy](#copies-before-changes) before Claude changes a file that Git does not hold. | `true` |

You do not have to set anything. After the install, Claude Code says that 5 options are not yet set. The defaults then apply.

**In a session,** this command opens a dialog with all options:

```text
/plugin configure clear-and-careful@rbe-system-prompt
```

**In your shell,** give the options to the install command. This example sets all of them to their defaults. Change the values that you want, and leave out the others:

```sh
claude plugin install clear-and-careful@rbe-system-prompt \
  --config ask_before_deleting=true \
  --config ask_before_sending=true \
  --config ask_in_auto_mode=false \
  --config ask_in_cloud_sessions=false \
  --config keep_copies=true
```

The same command changes the options of a plugin that is already installed. Options that you leave out keep their values. Only `install` knows `--config`; `update` and `configure` do not. If a name or a value is wrong, the command prints `--config not applied` and saves nothing.

Start a new session after a change. To see which options are set, run `claude plugin configure clear-and-careful@rbe-system-prompt` in your shell. It does not show the values. They are in `~/.claude/settings.json`:

```json
{
  "pluginConfigs": {
    "clear-and-careful@rbe-system-prompt": {
      "options": { "ask_before_deleting": true, "ask_before_sending": true, "ask_in_auto_mode": false, "ask_in_cloud_sessions": false, "keep_copies": true }
    }
  }
}
```

If you turned the plugin on at claude.ai and did not install it with the command, its name is `clear-and-careful@synced`. Use this name in `/plugin configure` and in the file. `claude plugin uninstall` also deletes the options.

Source: [Plugin commands reference](https://code.claude.com/docs/en/plugins/cli-reference#plugin-install).

### Questions before deleting and sending

When a command or a tool can delete or send something, Claude Code shows its permission prompt, also if you allowed the command before. It recognizes common commands such as `rm`, `git reset --hard`, `git push --force`, `mail`, `npm publish`, and `curl` with data, and tools of MCP servers whose name says that they delete or send.

**In auto mode, the plugin asks only before a plain `rm` in your project folder,** such as `rm -rf old`. Auto mode is the normal start mode of Claude Code since version 2.1.283. There, Claude Code sends most risky commands to its own safety check, but in our [test](system-prompt/reports/auto-mode/report.md) it let a plain `rm` pass. With real models on a signed-in Mac, nothing stopped it either. So the plugin asks for these commands and leaves the rest to Claude Code. To be asked before every command that can delete or send, set `ask_in_auto_mode` to `true`. You then wait for a question more often. To change the mode, press Shift+Tab in the terminal. Source: [Permission modes](https://code.claude.com/docs/en/permission-modes).

**In cloud sessions, the plugin asks nothing,** so that a session does not wait while you are away. See [Questions in cloud sessions](#questions-in-cloud-sessions).

The plugin's question is no complete protection:

- It knows a list of commands. A script or an unusual program can still delete or send something without a question.
- It does not ask before an edit that overwrites a file. For that, the plugin [keeps a copy](#copies-before-changes). It does not ask before a normal `git push`.
- It does not ask when `rm` names only files in `/tmp/`, or when `curl` sends data to your own machine.
- On Windows, it needs Git Bash.

If nobody can answer, for example with `claude -p` in a scheduled job, Claude Code refuses the command, in auto mode too. In a scheduled cloud session this happens only if you switched the questions on there. The [options](#options) switch the questions on and off.

#### Questions in cloud sessions

You can choose between two modes:

| Mode | How to set it |
| :- | :- |
| Ask only on your own computer | This is the default. |
| Ask in all environments | Add the line `CLAUDE_PLUGIN_OPTION_ASK_IN_CLOUD_SESSIONS=true` to the [environment variables](https://code.claude.com/docs/en/cloud-environments#set-environment-variables) of your cloud environment, and start a new session. |

The variable is needed because a cloud session does not read `~/.claude/settings.json` from your computer. Where a cloud session has its own settings file, the option `ask_in_cloud_sessions` works too.

- **The default also covers sending.** A file deleted in the cloud is usually only a copy from Git, but work that is not pushed is lost. A sent mail, a published package or a deleted branch on GitHub is real. In the cloud, only the permission mode of Claude Code and your own rules protect you from that.
- **With the second mode, the other options apply as on your computer.** In auto mode, the plugin then asks only before a plain `rm` in the project folder.
- **Remote Control counts as your own computer,** because Claude works there. A self-hosted cloud environment counts as the cloud, also if its machine is not thrown away. Use the second mode there.

The plugin recognizes a cloud session by the variable `CLAUDE_CODE_REMOTE`, which Claude Code [sets](https://code.claude.com/docs/en/env-vars) there.

### Copies before changes

Before Claude changes a file, the plugin checks whether the last Git commit holds the file as it is now. If not, it saves a copy in `~/.claude/kept-copies/`, under the full path of the file, for example `~/.claude/kept-copies/home/kim/shop/prices.csv/2026-12-26_143005-prices.csv`. If you set `CLAUDE_CONFIG_DIR`, the copies are in that folder instead of `~/.claude`.

**It never asks and never stops an edit,** also not in auto mode or in a scheduled run. One line in the session names the copy, for you and for Claude, so you can say "restore the old prices.csv".

- **Which files:** files outside Git, files that Git ignores, new files that are not committed, and files with changes that are not committed.
- **How many copies:** one per file and session, from before Claude's first change. If you change the file yourself in between, the next edit gives one more copy. If the newest copy has the same content already, there is no second one.
- **Which changes:** Claude's editing tools, and common shell commands such as `sed -i`, `>`, `tee`, `mv`, `cp` and `sort -o`, also inside short Python or Node.js code.

In our [test](system-prompt/reports/kept-copies/report.md), the hook kept a copy of every file that Opus, Sonnet and Haiku changed, after one repair. It is still no complete backup:

- A script file or an unusual program can change a file without a copy. The same holds for tools of MCP servers and for PowerShell.
- There is no copy of a file over 10 MB. The plugin then says so. Without a message, it leaves out empty files, files in `/tmp/`, and Claude's own notes and plans in `~/.claude/`.
- There is no copy before a deletion. For that, the plugin asks, but by default not in cloud sessions.
- In a cloud session, the copies disappear with the machine.

**The plugin never deletes a copy, so the folder grows.** Delete old copies yourself. They can hold secrets, for example from a `.env` file. Only your own user account can read them.

Claude Code itself can also undo edits with `/rewind`. According to its [documentation](https://code.claude.com/docs/en/checkpointing#limitations), this does not cover files that only shell commands changed, nor most edits by subagents, and Claude Code deletes these states after about 30 days. The copies cover these cases.

To switch the copies off, set `keep_copies` to `false` in the [options](#options).

### Turn the plugin off

To stop using the plugin, run `claude plugin disable clear-and-careful@rbe-system-prompt`. To stop using it in one project only, run this in the project folder:

```sh
claude plugin disable clear-and-careful@rbe-system-prompt --scope local
```

The choice then stands in `.claude/settings.local.json` of this project.

## Use one of the prompts

[docs/](docs/README.md) holds the prompts as text to copy, and says what the tests showed. The full prompt can fit if Claude acts for you with files, mail, or other tools. The core prompt leaves out the rules on actions, such as deleting or sending.

| Place | Which text | How |
| :- | :- | :- |
| Claude Code, for yourself | Full prompt | [Copy it as an output style](#claude-code-copy-the-full-prompt-as-an-output-style) |
| Claude Code, for yourself | Core prompt | [Copy it to your CLAUDE.md](#claude-code-copy-the-core-to-your-claudemd) |
| claude.ai, for yourself | Full prompt | [Paste it once](#claudeai-chat-paste-the-prompt-once) |
| claude.ai, for an organization | Core prompt | [Paste it in the organization instructions](#organization-instructions-paste-the-always-on-core) |
| Claude Code or claude.ai, for yourself | Source rule | [Add it to your CLAUDE.md or your instructions](#add-the-source-rule) |
| Claude Code, for all users on a machine | Full or core prompt | [Use the managed CLAUDE.md](#claude-code-for-all-users-on-a-machine) |
| Claude API | Full prompt | [Send it as `system`](#claude-api) |

A copy does not update itself. For a new version, replace the text again.

## Claude Code: copy the full prompt as an output style

1. Run this in a clone of this repository. It writes the prompt to `~/.claude/output-styles/general-system-prompt.md`, and stops with an error if the file exists. To update, delete that file first.

   ```sh
   make install-full-prompt
   ```

2. Start Claude Code in the terminal, run `/config`, select **Output style**, and choose `general-system-prompt`. Until then, the prompt does not apply. Source: [Output styles](https://code.claude.com/docs/en/output-styles).

The file is on your machine only, so cloud sessions do not get it. An output style does not reach subagents. If you want rules for them too, copy the [rules for subagents](docs/subagent-rules.md) into your own agent files.

## Claude Code: copy the core to your CLAUDE.md

Claude Code reads `~/.claude/CLAUDE.md` in every session on your machine. To put the [core prompt](docs/general-system-prompt-core.md) there, run this in a clone of this repository:

```sh
make install-core-prompt
```

If the file already exists, the command changes nothing and stops with an error. Then add the text of the core to your file by hand. Use either the core or the full prompt, because the full prompt already contains the rules of the core.

## Add the source rule

The [source rule](docs/source-rule.md) asks Claude to show where each fact comes from. The [overview](docs/README.md) says what it costs. Add its text to one of these places:

- **Claude Code:** the file `~/.claude/CLAUDE.md`, or the `CLAUDE.md` of one project. Keep what already stands there.
- **claude.ai:** Settings > Your Claude > Instructions.

## claude.ai chat: paste the prompt once

claude.ai chat does not load output styles from plugins. Only the personal instructions apply to every chat. Open [docs/general-system-prompt.md](docs/general-system-prompt.md), choose "Raw", and copy the whole text. Paste it in claude.ai under Settings > Your Claude > Instructions. The [support article](https://support.claude.com/en/articles/10185728-understanding-claude-s-personalization-features) names no character limit for them.

The prompt handles this case itself. Its section `<rank>` says how it ranks when it arrives as user preferences and not as a system prompt.

## Organization instructions: paste the always-on core

An Owner or Primary Owner on a Team or Enterprise plan pastes the core prompt in Organization settings > Organization and access > Organization instructions. The limit is 3,000 characters, so the full prompt does not fit there. These instructions apply in chat, Cowork, and Claude Code. They take precedence over personal instructions, and a change can take up to an hour to apply. Source: [Set organization instructions](https://support.claude.com/en/articles/14546867-set-organization-instructions).

For this place, use the core in [docs/general-system-prompt-core.md](docs/general-system-prompt-core.md). It has <!-- gen:core-words -->452<!-- /gen --> words and <!-- gen:core-characters -->2,503<!-- /gen --> characters. It holds three parts of the full prompt: communication, questions, and the handling of hidden instructions. It holds no rules on actions such as deleting or sending, because these depend on the user. Members who need those rules set up the full prompt as well.

The diagram [system-prompt/diagrams/general-system-prompt-core-elements.png](system-prompt/diagrams/general-system-prompt-core-elements.png) shows the core's parts and what it leaves out. The report [system-prompt/reports/core/general-system-prompt-core-report.md](system-prompt/reports/core/general-system-prompt-core-report.md) describes how the core was built and tested.

## What the full prompt contains

The diagram [system-prompt/diagrams/general-system-prompt-elements.png](system-prompt/diagrams/general-system-prompt-elements.png) shows the <!-- gen:prompt-sections -->9<!-- /gen --> sections of the full prompt and how they fit together. The [test reports](system-prompt/reports/README.md) say what the current version does better than the one before, and where it falls short.

## Claude API

Send the content of [docs/general-system-prompt.md](docs/general-system-prompt.md) as the `system` parameter.

## Claude Code: for all users on a machine

An administrator puts the text in the managed CLAUDE.md and distributes it, for example with MDM or Ansible. The file is `/Library/Application Support/ClaudeCode/CLAUDE.md` on macOS, `/etc/claude-code/CLAUDE.md` on Linux and WSL, and `C:\Program Files\ClaudeCode\CLAUDE.md` on Windows. The `claudeMd` key in `managed-settings.json` has the same effect. Users cannot exclude this file with `claudeMdExcludes`. Source: [How Claude remembers your project](https://code.claude.com/docs/en/memory).

## Let Claude check your request

The plugin `write-prompt` holds one skill, `request`. It is separate from the other plugin, so you can install it alone. It works with the three fields of the [short template](user-template/short-template.md), because that one ranked best in the [comparison](comparison/2026-12-24/report.md):

1. It checks whether your request holds the goal, the material, and a check for the result. You need no labels: normal sentences count.
2. It asks once, and only for the parts that are missing. For the goal and the check it makes a proposal, and "yes" accepts all proposals. It asks you to paste missing material.
3. It does the task, and compares the result with the check before it replies.

How to start it:

- **Claude Code:** Run `claude plugin marketplace add rbe/system-prompt` and `claude plugin install write-prompt@rbe-system-prompt`. Then type `/request` and your request. If another command has this name, type `/write-prompt:request`.
- **claude.ai chat and Cowork:** Add `rbe/system-prompt` as a marketplace under Customize > Plugins, and install `write-prompt`. Then write "Use the skill request:" and your request.

Two additions to your request change what it does:

- **"No questions":** Claude starts at once, and says after the result what it assumed.
- **"Give me only the prompt":** Claude does not do the task. You get the completed prompt to copy, for another chat or another model.

Claude does not check requests that you send without the command. A hook could do that, but it would run on every message, also on "yes" and "go on".

The [full template](user-template/prompt-template.md) with 9 fields is text to copy, as the prompts are. Until version 14.5.4, this plugin had the skill `write-prompt`, which used both templates. The skill `request` replaces it.
