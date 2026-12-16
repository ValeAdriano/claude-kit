---
name: entrega
description: Executa um plano aprovado até ficar testado, revisado e commitado em uma branch.
argument-hint: "[arquivo do plano ou tarefa]"
disable-model-invocation: true
---
Plano ou tarefa: $ARGUMENTS

1. Leia o plano. Confira `git status`; se houver mudança de outra pessoa ou tarefa, avise e pare.
2. Se estiver na branch principal ou na de desenvolvimento, atualize a de desenvolvimento e crie a partir dela uma branch `feat/...` ou `fix/...`.
3. Faça uma etapa por vez na conversa principal: escreva o teste e o código, rode **só os testes do setor**, faça commit. Use `implementador` só nas etapas marcadas como `paralela`, no máximo 2 ao mesmo tempo; integre uma branch de cada vez, rode os setores envolvidos e exclua a branch e o worktree já integrados.
4. Se a realidade contrariar o plano, pare, explique e proponha o ajuste.
5. Se mudou tela: abra a página (plugin `playwright` ou navegador do app), confira a captura e o console sem erro, e rode `web-design-guidelines` nos arquivos alterados. Página pública ganha também `web-quality-audit`.
6. Se tocou 3 ou mais arquivos, dados, dinheiro, login ou equipamento, chame o `revisor` uma vez, passando o pedido e a base do diff. Corrija o que bloqueia e rode o setor da correção. Não faça uma terceira rodada: relate o que sobrou.
7. Agora, com o código final, rode a **suíte completa**, lint e tipos (com `testador`, se a saída for longa). Se algo quebrou, corrija, rode o setor e repita a completa.
8. Apague `.claude/estado.md`, se existir, e faça commit do que faltar.
9. Derrube os containers do projeto com `docker compose down`, sem `-v`. Faça isso também se parar antes do fim. Confira com `docker compose ps`.

Termine com: o que mudou, testes criados, resultado da suíte completa, o que não foi verificado, branch. Não faça merge nem deploy: sugira `/integrar`.
