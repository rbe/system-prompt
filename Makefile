CLAUDE_DIR := $(HOME)/.claude
USER_CLAUDE_MD := $(CLAUDE_DIR)/CLAUDE.md
CORE_PROMPT := docs/general-system-prompt-core.md
MARKETPLACE := rbe-system-prompt
# For the skill of the template: make install-plugin NAME=write-prompt
NAME := clear-and-careful
PLUGIN := $(NAME)@$(MARKETPLACE)

STYLE := $(CLAUDE_DIR)/output-styles/general-system-prompt.md
FULL_PROMPT := docs/general-system-prompt.md

MODELS := haiku sonnet opus
RUNS := 2

.PHONY: setup install-core-prompt install-full-prompt install-plugin update-plugin uninstall-plugin check-plugins test-auto-mode

setup:
	@mkdir -p "$(CLAUDE_DIR)"

install-core-prompt: setup
	@if [ ! -e "$(USER_CLAUDE_MD)" ]; then \
	  echo "INFO: Installing core prompt in $(USER_CLAUDE_MD)"; \
	  cp "$(CORE_PROMPT)" "$(USER_CLAUDE_MD)"; \
	else \
	  echo "ERROR: Core prompt not installed, $(USER_CLAUDE_MD) exists" >&2; \
	  exit 1; \
	fi

# Claude Code uses the prompt only after you choose the style under /config.
install-full-prompt: setup
	@if [ ! -e "$(STYLE)" ]; then \
	  mkdir -p "$(CLAUDE_DIR)/output-styles"; \
	  { printf '%s\n' '---' 'name: general-system-prompt' 'description: Full prompt of rbe/system-prompt' 'keep-coding-instructions: true' '---' ''; cat "$(FULL_PROMPT)"; } > "$(STYLE)"; \
	  echo "INFO: Installed $(STYLE). Choose it in Claude Code under /config > Output style"; \
	else \
	  echo "ERROR: Full prompt not installed, $(STYLE) exists" >&2; \
	  exit 1; \
	fi

install-plugin:
	claude plugin marketplace add rbe/system-prompt
	claude plugin install $(PLUGIN)

update-plugin:
	claude plugin marketplace update $(MARKETPLACE)
	claude plugin update $(PLUGIN)

uninstall-plugin:
	claude plugin uninstall $(PLUGIN)

# Needs no account: a small server on this machine plays the model.
check-plugins:
	claude plugin validate .
	@for plugin in plugins/*/; do claude plugin validate "$$plugin" || exit 1; done
	scripts/test-ask-first.py
	scripts/test-keep-copy.py
	scripts/test-plugin.py

# Needs a signed-in Claude Code and costs usage. It works only in throwaway folders.
test-auto-mode:
	scripts/test-auto-mode.py --runs $(RUNS) $(MODELS)
