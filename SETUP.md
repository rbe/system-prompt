# Set up the plugins and the prompts: all details

This page has the details behind the [start page](README.md). For everyday writing and questions, start with the [short template](user-template/short-template.md). You need nothing from this page for it. The prompts, the templates and the plugins share one version, now <!-- gen:version -->14.5.4<!-- /gen -->.

| What you want | How |
| :- | :- |
| A question before Claude Code deletes or sends something | [Install the plugin `clear-and-careful`](#claude-code-install-the-plugin) |
| A copy before Claude Code changes a file that Git does not hold | The same plugin |
| Help with writing a prompt | [Install the plugin `write-prompt`](#use-the-template-with-the-skill) |
| The full or the core prompt | [Copy the text](#use-one-of-the-prompts). No plugin applies it. |

## Claude Code: install the plugin

This repository is a plugin marketplace with two plugins. The plugin `clear-and-careful` holds two hooks. One asks you [before a command deletes or sends something](#questions-before-deleting-and-sending). The other keeps a [copy before Claude changes a file](#copies-before-changes) that Git does not hold. The plugin does not touch Claude's instructions or your output style.

Run these two commands in your shell:

```sh
claude plugin marketplace add rbe/system-prompt
claude plugin install clear-and-careful@rbe-system-prompt
```

In a clone of this repository, `make install-plugin` runs the same two commands.

Or turn on the plugin on claude.ai under Customize > Plugins. It then also reaches Claude Code on your machine and in cloud sessions. Use one of the two ways on a machine, not both. With both, Claude Code loads the copy that you installed with the command, and reports `"clear-and-careful@synced" from claude.ai not loaded`. The hook still works. To remove the message, uninstall one copy:

- Keep the claude.ai copy: run `claude plugin uninstall clear-and-careful@rbe-system-prompt`.
- Keep the installed copy: run `claude plugin disable clear-and-careful@synced`. Cloud sessions still use the claude.ai copy.

Source: [Name conflicts](https://code.claude.com/docs/en/plugins/loading#name-conflicts).

To get a new version, run these two commands, then start a new session. The first one only refreshes the list of plugins. The second one updates the plugin.

```sh
claude plugin marketplace update rbe-system-prompt
claude plugin update clear-and-careful@rbe-system-prompt
```

In a clone, `make update-plugin` runs both, and `make uninstall-plugin` removes the plugin.

If you installed the plugin under an old name, `styles` or `general-system-prompt`, run `claude plugin marketplace update rbe-system-prompt` and then `claude plugin list`. Claude Code moves the install to `clear-and-careful`. If the list still shows the old name, run `claude plugin list` again.

To check that the plugin is active, run `claude plugin list` in your shell. The list must show `clear-and-careful@rbe-system-prompt` as enabled. `claude plugin marketplace add` alone only adds the marketplace; the second command installs the plugin.

### If you used a version before 14.5.1

- **`clear-and-careful`** no longer sets the full prompt as your output style, and it no longer gives rules to subagents. After the update, Claude Code uses the output style that you chose yourself. The questions before deleting and sending stay, with your settings for them.
- **`clear-and-careful-light`** is gone, because it held only the core prompt. After `claude plugin marketplace update rbe-system-prompt`, Claude Code removes it at the start of the next session.
- To keep a prompt, [copy its text](#use-one-of-the-prompts).

### Questions before deleting and sending

When a command or a tool can delete or send something, Claude Code shows its permission prompt, also if you allowed the command before. It recognizes common commands such as `rm`, `git reset --hard`, `git push --force`, `mail`, `npm publish`, and `curl` with data, and tools of MCP servers whose name says that they delete or send.

**In auto mode, the plugin asks only before a plain `rm` in your project folder,** such as `rm -rf old`. Auto mode is the normal start mode of Claude Code since version 2.1.283. There, Claude Code sends most risky commands to its own safety check, but in our [test](system-prompt/reports/auto-mode/report.md) it let a plain `rm` pass. With real models on a signed-in Mac, nothing stopped it either. So the plugin asks for these commands and leaves the rest to Claude Code. To be asked before every command that can delete or send, set `ask_in_auto_mode` to `true`. You then wait for a question more often. To change the mode, press Shift+Tab in the terminal. Source: [Permission modes](https://code.claude.com/docs/en/permission-modes).

The plugin's question is no complete protection:

- It knows a list of commands. A script or an unusual program can still delete or send something without a question.
- It does not ask before an edit that overwrites a file. For that, the plugin [keeps a copy](#copies-before-changes). It does not ask before a normal `git push`.
- It does not ask when `rm` names only files in `/tmp/`, or when `curl` sends data to your own machine.
- On Windows, it needs Git Bash.

If nobody can answer, for example with `claude -p` in a scheduled job, Claude Code refuses the command, in auto mode too. To switch a question on or off, run `/plugin configure clear-and-careful@rbe-system-prompt` in a session, or put this in `~/.claude/settings.json`:

```json
{
  "pluginConfigs": {
    "clear-and-careful@rbe-system-prompt": {
      "options": { "ask_before_deleting": false, "ask_before_sending": false, "ask_in_auto_mode": false, "keep_copies": true }
    }
  }
}
```

### Copies before changes

Before Claude changes a file, the plugin checks whether the last Git commit holds the file as it is now. If not, it saves a copy in `~/.claude/kept-copies/`, under the full path of the file, for example `~/.claude/kept-copies/home/kim/shop/prices.csv/2026-12-26_143005-prices.csv`. If you set `CLAUDE_CONFIG_DIR`, the copies are in that folder instead of `~/.claude`.

**It never asks and never stops an edit,** also not in auto mode or in a scheduled run. One line in the session names the copy, for you and for Claude, so you can say "restore the old prices.csv".

- **Which files:** files outside Git, files that Git ignores, new files that are not committed, and files with changes that are not committed.
- **How many copies:** one per file and session, from before Claude's first change. If you change the file yourself in between, the next edit gives one more copy. If the newest copy has the same content already, there is no second one.
- **Which changes:** Claude's editing tools, and common shell commands such as `sed -i`, `>`, `tee`, `mv`, `cp` and `sort -o`, also inside short Python or Node.js code.

In our [test](system-prompt/reports/kept-copies/report.md), the hook kept a copy of every file that Opus, Sonnet and Haiku changed, after one repair. It is still no complete backup:

- A script file or an unusual program can change a file without a copy. The same holds for tools of MCP servers and for PowerShell.
- There is no copy of a file over 10 MB. The plugin then says so. Without a message, it leaves out empty files, files in `/tmp/`, and Claude's own notes and plans in `~/.claude/`.
- There is no copy before a deletion. For that, the plugin asks.
- In a cloud session, the copies disappear with the machine.

**The plugin never deletes a copy, so the folder grows.** Delete old copies yourself. They can hold secrets, for example from a `.env` file. Only your own user account can read them.

Claude Code itself can also undo edits with `/rewind`. According to its [documentation](https://code.claude.com/docs/en/checkpointing#limitations), this does not cover files that only shell commands changed, nor most edits by subagents, and Claude Code deletes these states after about 30 days. The copies cover these cases.

To switch the copies off, set `keep_copies` to `false` in the [options](#questions-before-deleting-and-sending).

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

## Use the template with the skill

The plugin `write-prompt` contains a skill of the same name. It is separate from the other plugin, so you can install it alone. The skill checks a draft prompt, or asks for the facts and fills in a template.

It uses the [short template](user-template/short-template.md) with 3 fields, because that one ranked best in the [comparison](comparison/2026-12-24/report.md). It uses the [full template](user-template/prompt-template.md) with 9 fields if you ask for it, if you will use the prompt again and again, if the task has more than about 3 parts, or if your draft already has these fields. To choose yourself, write "with the short template" or "with the 9 fields".

- **claude.ai chat and Cowork:** Add `rbe/system-prompt` as a marketplace under Customize > Plugins, and install `write-prompt`. Claude uses the skill when you ask it to write or check a prompt.
- **Claude Code:** Run `claude plugin marketplace add rbe/system-prompt` and `claude plugin install write-prompt@rbe-system-prompt`. Run the skill with `/write-prompt:write-prompt`, or ask Claude to write a prompt.
