---
name: plano
description: Transforma um pedido em plano curto salvo no repositório, pronto para executar nesta ou em outra máquina.
argument-hint: "[o que você quer construir]"
disable-model-invocation: true
model: opus
---
Pedido: $ARGUMENTS

Não escreva código de produção nesta etapa.

1. Leia o CLAUDE.md do projeto e só o código que o pedido toca.
2. Se uma resposta do usuário mudaria o plano, pergunte agora, no máximo 3 perguntas de uma vez, com a sua recomendação em cada uma.
3. Salve em `docs/planos/<AAAA-MM-DD>-<nome-curto>.md`, com no máximo uma página:
   - **Objetivo**: o que muda para quem usa.
   - **Fora do escopo**.
   - **Decisões**: escolha e motivo.
   - **Etapas**: cada uma com arquivos, mudança, testes a criar e o setor de testes a rodar. Marque como `paralela` só a que não divide arquivo com outra.
   - **Riscos**: dados, produção, equipamento, e como voltar atrás.
4. Mostre o plano em até 10 linhas e pare para aprovação. Depois de aprovado, sugira `/clear` e `/entrega <arquivo>`, para executar com contexto limpo.
