---
name: retomar
description: Retoma uma tarefa deixada por /bastao em outra máquina.
disable-model-invocation: true
---
1. Rode `git fetch` e confira a branch. Se houver mudança local, avise antes de atualizar. Atualize só com `git pull --ff-only`.
2. Leia `.claude/estado.md`, o plano citado nele e `git log --oneline -10`. Se o arquivo não existir, liste as branches `wip/` recentes e pergunte qual é.
3. Confira se o que dependia da outra máquina existe aqui.
4. Rode o comando de verificação para saber o estado real; não confie só no texto.
5. Resuma em até 6 linhas: onde parou, se a verificação bate, próximo passo. Depois continue.
