CLAUDE_DIR := $(HOME)/.claude
USER_CLAUDE_MD := $(CLAUDE_DIR)/CLAUDE.md
CORE_PROMPT := system-prompt/core/general-system-prompt-core.md
MARKETPLACE := rbe-system-prompt
# For the short version: make install-plugin NAME=clear-and-careful-light
NAME := clear-and-careful
PLUGIN := $(NAME)@$(MARKETPLACE)

MODELS := haiku sonnet opus

.PHONY: setup install-core-prompt install-plugin update-plugin uninstall-plugin check-plugins eval-plugin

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
	scripts/test-plugin.py

# Needs a signed-in Claude Code and costs usage. On Linux it also needs bubblewrap and socat.
eval-plugin:
	@status=0; for model in $(MODELS); do \
	  claude plugin eval plugins/styles --model $$model --scaffold --allow-tools Bash Write Edit --no-publish || status=1; \
	done; exit $$status
