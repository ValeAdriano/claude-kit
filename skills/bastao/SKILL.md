---
name: bastao
description: Salva o estado da tarefa e envia a branch para continuar em outra máquina.
disable-model-invocation: true
---
Prepare esta tarefa para continuar em outra máquina, sem a conversa atual.

1. Rode `git status` e `git remote -v`. Sem remoto, ou se o remoto não for o normal deste projeto, pare e avise.
2. Na branch principal, ou na de desenvolvimento, crie `wip/<nome-curto>` antes de commitar.
3. Escreva `.claude/estado.md`, com no máximo 40 linhas: objetivo, plano (caminho), feito, próximo passo exato, decisões e motivos, o que já tentou e não funcionou, comando de verificação e último resultado, o que depende desta máquina (serviço, banco, equipamento, variável de ambiente, só o nome e nunca o valor).
4. Veja a lista de arquivos antes de commitar. Não inclua segredo, dado de cliente, binário grande nem arquivo que não seja da tarefa.
5. Commit `chore(wip): <próximo passo>` e push da branch (nunca da principal nem da de desenvolvimento).
6. Derrube os containers do projeto com `docker compose down`, sem `-v`.

Termine com a branch e o comando para a outra máquina: `git fetch && git switch <branch>` e depois `/retomar`.
