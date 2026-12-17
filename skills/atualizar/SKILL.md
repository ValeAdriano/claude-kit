---
name: atualizar
description: Baixa a versão nova do kit, reaplica na configuração global e confere se o projeto atual está em dia com o kit.
argument-hint: "[global para não olhar o projeto]"
disable-model-invocation: true
---
Opção: $ARGUMENTS

**Kit**
1. Descubra a pasta do kit: `readlink ~/.claude/kit`. Nela, rode `git status --short` e `git branch --show-current`.
2. Se houver mudança pendente ou a branch não for a principal (`main` ou `master`), pare e mostre o que encontrou. Não troque de branch, não faça stash nem commit por conta própria: pergunte.
   Anote o commit atual: `git -C <pasta do kit> rev-parse --short HEAD`.

**Global**
3. Rode `kit sincronizar` (ou `<pasta do kit>/kit sincronizar`, se `kit` não estiver no PATH). Ele faz o pull e religa agentes, skills, settings e regras, guardando em `~/.claude/kit-backups/` o que substituir.
4. Mostre o que mudou: `git -C <pasta do kit> log --oneline <commit anotado>..HEAD` e os avisos do sincronizar. Se o sincronizar criou um backup agora, diga o que foi guardado.
5. Rode `kit checar`. Se aparecer `[ERRO]`, pare e mostre a dica que ele deu.
6. Leia o `~/.claude/CLAUDE.md`. Se a parte pessoal repetir ou contradizer uma regra que agora está no kit, aponte o trecho. Não edite sem confirmação.

**Projeto** (pule se a opção for `global`, se a pasta atual não for um repositório git ou se for o próprio kit)
7. Compare o `CLAUDE.md` (ou `AGENTS.md`) do projeto com `~/.claude/kit/modelos/CLAUDE.md`. Liste as seções que faltam. Se não houver arquivo, ou faltar "Testes por setor", sugira `/projeto`.
8. Veja a stack pelos arquivos (`package.json`, `components.json`, configuração do Figma MCP) e compare com a tabela "Por stack" de `~/.claude/kit/docs/pesquisa.md`. Para cada skill que serve e não está em `.claude/skills/` do projeto, mostre o comando de instalação. Instalar baixa código de terceiros: só com confirmação, e leia o `SKILL.md` antes.
9. Não mude arquivo do projeto sem confirmação.

Termine com: versão do kit (commit), o que mudou no global, resultado do `kit checar`, o que falta no projeto. Lembre que sessões do Claude Code já abertas só pegam as regras novas depois de reabertas.
