#!/bin/sh
# Run artifact_check.py with the first Python that works. Argument: pre, post or stop.
# If no Python works, a publish goes through with a warning, and the stop check does nothing.
mode="$1"
input=$(cat)
for py in python3 python py; do
  if command -v "$py" >/dev/null 2>&1 && "$py" -c "import sys; sys.exit(0 if sys.version_info >= (3, 8) else 1)" >/dev/null 2>&1; then
    printf '%s' "$input" | "$py" "$CLAUDE_PLUGIN_ROOT/hooks/artifact_check.py" "$mode"
    exit 0
  fi
done
case "$mode" in
  pre) event=PreToolUse ;;
  post) event=PostToolUse ;;
  *) exit 0 ;;
esac
printf '{"hookSpecificOutput":{"hookEventName":"%s","additionalContext":"House style check could not run: no Python 3.8 or later. Examine the page against artifacts.md yourself."}}\n' "$event"
