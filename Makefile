CLAUDE_DIR := $(HOME)/.claude
USER_CLAUDE_MD := $(CLAUDE_DIR)/CLAUDE.md
CORE_PROMPT := system-prompt/core/general-system-prompt-core.md
MARKETPLACE := rbe-system-prompt
PLUGIN := clear-and-careful@$(MARKETPLACE)

.PHONY: setup install-core-prompt install-plugin update-plugin uninstall-plugin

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
