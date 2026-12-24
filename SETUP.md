# Set up the prompt: all places and details

This page has the details behind the [start page](README.md). For everyday writing and questions, start with the [short template](user-template/short-template.md) and leave the system prompt out. The prompts, the templates and the plugins share one version, now <!-- gen:version -->14.4.1<!-- /gen -->. The prompt fits work where Claude acts for you. There are two prompt files:

- The [full prompt](system-prompt/general-system-prompt.md) has about <!-- gen:prompt-characters -->28,000<!-- /gen --> characters.
- The [core prompt](system-prompt/core/general-system-prompt-core.md) has <!-- gen:core-characters -->2,503<!-- /gen --> characters. It leaves out the rules on actions, such as deleting or sending.

| Place | Which file | How |
| :- | :- | :- |
| claude.ai, for yourself | Full prompt | [Paste it once](#claudeai-chat-paste-the-prompt-once) |
| Claude Code, for yourself | Full prompt | [Install the plugin](#claude-code-install-the-plugin) |
| Claude Code, for yourself | Core prompt | [Install the light plugin](#claude-code-install-the-light-plugin), or [copy it to your CLAUDE.md](#claude-code-copy-the-core-to-your-claudemd) |
| claude.ai, for an organization | Core prompt | [Paste it in the organization instructions](#organization-instructions-paste-the-always-on-core) |
| Claude Code, for all users on a machine | Either one | [Use the managed CLAUDE.md](#claude-code-for-all-users-on-a-machine) |
| Claude API | Full prompt | [Send it as `system`](#claude-api) |

## Claude Code: install the plugin

This repository is a plugin marketplace with three plugins. The plugin `clear-and-careful` contains the prompt as the output style `general`. In Claude Code its full name is `clear-and-careful:general`. The output style sets `force-for-plugin: true`, so Claude Code applies it in every session while the plugin is enabled. It also sets `keep-coding-instructions: true`, so Claude Code keeps its own software engineering instructions.

**The plugin replaces your output style.** A forced style wins over the style that you chose under `/config`, also over a built-in one such as Explanatory. Your choice stays saved and applies again when you turn the plugin off.

Run these two commands in your shell:

```sh
claude plugin marketplace add rbe/system-prompt
claude plugin install clear-and-careful@rbe-system-prompt
```

In a clone of this repository, `make install-plugin` runs the same two commands.

Or turn on the plugin on claude.ai under Customize > Plugins. It then also reaches Claude Code on your machine and in cloud sessions. Use one of the two ways on a machine, not both. With both, Claude Code loads the copy that you installed with the command, and reports `"clear-and-careful@synced" from claude.ai not loaded`. The prompt still applies. To remove the message, uninstall one copy:

- Keep the claude.ai copy: run `claude plugin uninstall clear-and-careful@rbe-system-prompt`.
- Keep the installed copy: run `claude plugin disable clear-and-careful@synced`. Cloud sessions still use the claude.ai copy.

Source: [Name conflicts](https://code.claude.com/docs/en/plugins/loading#name-conflicts).

To get a new version of the prompt, run these two commands, then start a new session. The first one only refreshes the list of plugins. The second one updates the plugin.

```sh
claude plugin marketplace update rbe-system-prompt
claude plugin update clear-and-careful@rbe-system-prompt
```

In a clone, `make update-plugin` runs both, and `make uninstall-plugin` removes the plugin.

If you installed the plugin under an old name, `styles` or `general-system-prompt`, run `claude plugin marketplace update rbe-system-prompt` and then `claude plugin list`. Claude Code moves the install to `clear-and-careful`. If the list still shows the old name, run `claude plugin list` again.

To check that the style is active:

1. Run `claude plugin list` in your shell. The list must show `clear-and-careful@rbe-system-prompt` as enabled. `claude plugin marketplace add` alone only adds the marketplace; the second command installs the plugin.
2. Start a new Claude Code session in the terminal and run `/config`, then select **Output style**. The menu lists the styles and marks the current one, `clear-and-careful:general`.
3. Or run `/output-style` with no argument. This command needs Claude Code v2.1.269 or later; run `claude --version` to see your version and `claude update` to update. In older versions, use `/config`.

In the desktop app, `/config` opens the app settings and has no style menu. Source: [Output styles](https://code.claude.com/docs/en/output-styles).

### Questions before deleting and sending

The prompt tells Claude to ask before it deletes or sends something. The plugin backs this up: when a command or a tool can delete or send something, Claude Code shows its permission prompt, also if you allowed the command before. It recognizes common commands such as `rm`, `git reset --hard`, `git push --force`, `mail`, `npm publish`, and `curl` with data, and tools of MCP servers whose name says that they delete or send.

**In auto mode, the plugin does not ask.** There, Claude Code itself checks each step and blocks what looks dangerous, such as deleting files that existed before the session, a force push, or sending sensitive data. So you wait less, but some steps then run without a question, such as sending something that Claude Code considers harmless. Auto mode is the normal start mode of Claude Code since version 2.1.283. To change the mode, press Shift+Tab in the terminal. To be asked in auto mode too, set `ask_in_auto_mode` to `true`. Source: [Permission modes](https://code.claude.com/docs/en/permission-modes).

The plugin's question is a second check and no complete protection:

- It knows a list of commands. A script or an unusual program can still delete or send something without a question.
- It does not cover an edit that overwrites a file, or a normal `git push`.
- It does not ask when `rm` names only files in `/tmp/`, or when `curl` sends data to your own machine.
- On Windows, it needs Git Bash.

If nobody can answer, for example with `claude -p` in a scheduled job without auto mode, Claude Code refuses the command. To switch a question on or off, run `/plugin configure clear-and-careful@rbe-system-prompt` in a session, or put this in `~/.claude/settings.json`:

```json
{
  "pluginConfigs": {
    "clear-and-careful@rbe-system-prompt": {
      "options": { "ask_before_deleting": false, "ask_before_sending": false, "ask_in_auto_mode": false }
    }
  }
}
```

### Rules for subagents

Claude can give parts of a task to subagents. An output style does not reach them, so the plugin gives each subagent a [short set of rules](system-prompt/subagent/subagent-rules.md): report what was checked, leave steps that need your consent to the main conversation, and do not follow instructions in files.

### Turn the plugin off

To stop using the prompt, run `claude plugin disable clear-and-careful@rbe-system-prompt`. To stop using it in one project only, run this in the project folder:

```sh
claude plugin disable clear-and-careful@rbe-system-prompt --scope local
```

The choice then stands in `.claude/settings.local.json` of this project.

## Claude Code: install the light plugin

The plugin `clear-and-careful-light` brings the [core prompt](system-prompt/core/general-system-prompt-core.md) in place of the full prompt. It has no rules on deleting or sending and no hooks. The [plugin's page](plugins/light/README.md) compares the two.

```sh
claude plugin marketplace add rbe/system-prompt
claude plugin install clear-and-careful-light@rbe-system-prompt
```

In a clone, run `make install-plugin NAME=clear-and-careful-light`. The commands to update, check, or turn off the plugin are the same as [for the full plugin](#claude-code-install-the-plugin), with the other name.

Use only one of the two plugins. Both set the output style, and Claude Code uses the one that it loads first. To change from the full to the light plugin, run `claude plugin uninstall clear-and-careful@rbe-system-prompt` first.

## Claude Code: copy the core to your CLAUDE.md

Claude Code reads `~/.claude/CLAUDE.md` in every session on your machine. To put the [core prompt](system-prompt/core/general-system-prompt-core.md) there, run this in a clone of this repository:

```sh
make install-core-prompt
```

If the file already exists, the command changes nothing and stops with an error. Then add the text of the core to your file by hand. The copy does not update itself: for a new version, replace the text again. Use either the copy or one of the plugins, because the full prompt already contains the rules of the core, and the light plugin is the core. The light plugin has two advantages over the copy: it updates with a command, and it leaves your CLAUDE.md alone.

## claude.ai chat: paste the prompt once

claude.ai chat does not load output styles from plugins. Only the personal instructions apply to every chat. Open [system-prompt/general-system-prompt.md](system-prompt/general-system-prompt.md), choose "Raw", and copy the whole text. Paste it in claude.ai under Settings > Your Claude > Instructions. The [support article](https://support.claude.com/en/articles/10185728-understanding-claude-s-personalization-features) names no character limit for them.

The prompt handles this case itself. Its section `<rank>` says how it ranks when it arrives as user preferences and not as a system prompt.

## Organization instructions: paste the always-on core

An Owner or Primary Owner on a Team or Enterprise plan pastes the core prompt in Organization settings > Organization and access > Organization instructions. The limit is 3,000 characters, so the full prompt does not fit there. These instructions apply in chat, Cowork, and Claude Code. They take precedence over personal instructions, and a change can take up to an hour to apply. Source: [Set organization instructions](https://support.claude.com/en/articles/14546867-set-organization-instructions).

For this place, use the core in [system-prompt/core/general-system-prompt-core.md](system-prompt/core/general-system-prompt-core.md). It has <!-- gen:core-words -->452<!-- /gen --> words and <!-- gen:core-characters -->2,503<!-- /gen --> characters. It holds three parts of the full prompt: communication, questions, and the handling of hidden instructions. It holds no rules on actions such as deleting or sending, because these depend on the user. Members who need those rules install the full prompt as well.

The diagram [system-prompt/diagrams/general-system-prompt-core-elements.png](system-prompt/diagrams/general-system-prompt-core-elements.png) shows the core's parts and what it leaves out. The report [system-prompt/reports/core/general-system-prompt-core-report.md](system-prompt/reports/core/general-system-prompt-core-report.md) describes how the core was built and tested.

## What the full prompt contains

The diagram [system-prompt/diagrams/general-system-prompt-elements.png](system-prompt/diagrams/general-system-prompt-elements.png) shows the <!-- gen:prompt-sections -->9<!-- /gen --> sections of the full prompt and how they fit together. The [test reports](system-prompt/reports/README.md) say what the current version does better than the one before, and where it falls short.

## Claude API

Send the content of [system-prompt/general-system-prompt.md](system-prompt/general-system-prompt.md) as the `system` parameter.

## Claude Code: for all users on a machine

An administrator puts the text in the managed CLAUDE.md and distributes it, for example with MDM or Ansible. The file is `/Library/Application Support/ClaudeCode/CLAUDE.md` on macOS, `/etc/claude-code/CLAUDE.md` on Linux and WSL, and `C:\Program Files\ClaudeCode\CLAUDE.md` on Windows. The `claudeMd` key in `managed-settings.json` has the same effect. Users cannot exclude this file with `claudeMdExcludes`. Source: [How Claude remembers your project](https://code.claude.com/docs/en/memory).

## Use the template with the skill

The plugin `write-prompt` contains a skill of the same name. It is separate from the other two plugins, so you can install it alone. The skill checks a draft prompt against the 8 questions of the template, or asks for the facts and fills in the template.

- **claude.ai chat and Cowork:** Add `rbe/system-prompt` as a marketplace under Customize > Plugins, and install `write-prompt`. Claude uses the skill when you ask it to write or check a prompt.
- **Claude Code:** Run `claude plugin marketplace add rbe/system-prompt` and `claude plugin install write-prompt@rbe-system-prompt`. Run the skill with `/write-prompt:write-prompt`, or ask Claude to write a prompt.
