#!/usr/bin/env bash
# Mostra (só para você, fora do contexto) se o kit tem atualização. Não atualiza sozinho.
cd "$HOME/.claude/kit" 2>/dev/null || exit 0
git rev-parse '@{u}' >/dev/null 2>&1 || exit 0
n=$(git rev-list --count 'HEAD..@{u}' 2>/dev/null || echo 0)
[ "$n" -gt 0 ] && printf '{"systemMessage":"claude-kit: %s atualização(ões) esperando. Rode: kit sincronizar"}\n' "$n"
(GIT_TERMINAL_PROMPT=0 GIT_SSH_COMMAND='ssh -oBatchMode=yes' git fetch -q >/dev/null 2>&1 &) >/dev/null 2>&1 </dev/null
exit 0
