#!/usr/bin/env bash
# Avisa na área de trabalho quando o Claude precisa de você (Linux e macOS).
msg="Claude precisa de você em $(basename "$PWD")"
if command -v osascript >/dev/null 2>&1; then
  osascript -e 'on run a' -e 'display notification (item 1 of a) with title "Claude Code"' -e 'end run' "$msg" >/dev/null 2>&1
elif command -v notify-send >/dev/null 2>&1; then
  notify-send "Claude Code" "$msg" >/dev/null 2>&1
fi
exit 0
