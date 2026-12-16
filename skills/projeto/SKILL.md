---
name: projeto
description: Prepara um repositório para o kit, com um CLAUDE.md curto e verificado.
disable-model-invocation: true
---
1. Se já houver CLAUDE.md ou AGENTS.md, melhore o que existe; não crie um segundo.
2. Descubra os comandos reais (instalar, rodar, testar, lint, build) nos scripts e no CI. Execute os de teste e lint para confirmar; marque como `não verificado` o que não rodou.
3. Monte a tabela "Testes por setor": separe por módulo ou pasta, com um comando que rode só aquele setor, e execute cada comando. Se o projeto não tem testes, ou não dá para separar, proponha a menor estrutura que resolva e espere aprovação.
4. Descubra a branch de desenvolvimento (`developer`, `develop` ou `dev`) e a principal. Se não houver a de desenvolvimento, proponha criar.
5. Use `~/.claude/kit/modelos/CLAUDE.md` como base, com no máximo 80 linhas. Escreva só o que o código não mostra: armadilhas, motivos, limites. Não descreva pastas nem dependências.
6. Pergunte ao usuário o que é produção neste projeto, quais containers precisam ficar no ar e o que nunca pode ser tocado sem confirmação.
7. Se o projeto tiver comandos seguros e repetitivos, proponha `permissions.allow` em `.claude/settings.json`.
8. Mostre o resultado antes de commitar.
