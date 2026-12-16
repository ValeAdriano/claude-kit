---
name: integrar
description: Faz o merge da branch de trabalho na de desenvolvimento, exclui a branch e depois leva para a principal.
argument-hint: "[dev para parar na de desenvolvimento]"
disable-model-invocation: true
---
Opção: $ARGUMENTS

**Preparar**
1. Descubra a branch de desenvolvimento (a do CLAUDE.md do projeto; senão `developer`, `develop` ou `dev`) e a principal (`main` ou `master`). Se não houver a de desenvolvimento, pare e proponha criar.
2. A branch atual precisa ser de trabalho e estar sem mudança pendente. Rode `git fetch --prune`.

**Desenvolvimento**
3. Atualize a de desenvolvimento com `git pull --ff-only` e faça `git merge --no-ff <branch>`. Se houver conflito que exija escolher entre dois comportamentos, pergunte.
4. Rode a suíte completa no resultado. Pode pular só se a de desenvolvimento não tinha nenhum commit novo e a suíte completa já passou neste mesmo código. Se falhar, não envie: conserte na branch de trabalho e repita.
5. Envie a de desenvolvimento. Confirme que o remoto recebeu.
6. Exclua a branch de trabalho: `git branch -d <branch>` e, se existir no remoto, `git push origin --delete <branch>`. Se o `-d` recusar, há commit fora do merge: investigue, não use `-D`. Se a branch estiver em um worktree sem mudança pendente, remova o worktree antes.

**Principal**
7. Se a opção for `dev`, pule para o fim. Senão, mostre o que vai subir (`git log --oneline <principal>..<desenvolvimento>`), diga se isso dispara deploy e peça confirmação.
8. Atualize a principal com `git pull --ff-only`, faça `git merge --no-ff <desenvolvimento>` e envie. Se a principal tinha commit que a de desenvolvimento não tem, pare: leve para a de desenvolvimento e teste lá primeiro.
9. Volte para a de desenvolvimento.

**Fim**
10. Derrube os containers do projeto com `docker compose down`, sem `-v`.

Se o repositório exige pull request, siga a mesma ordem com `gh pr create` e `gh pr merge --merge`; use `--delete-branch` só no PR da branch de trabalho, nunca no da de desenvolvimento.

Termine com: onde o código está, branch excluída, resultado da suíte completa.
