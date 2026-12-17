# Uso no dia a dia

| Situação | O que usar |
| --- | --- |
| Correção pequena | Peça direto, sem plano e sem agente |
| Mudança em 3 ou mais arquivos | `/plano ...`, aprovar, `/clear`, `/entrega <arquivo do plano>` |
| Branch pronta | `/integrar`, ou `/integrar dev` para parar na dev |
| Parar aqui e continuar em outra máquina | `/bastao` aqui, `/retomar` lá |
| Kit mudou no GitHub | `/atualizar` |
| Mudou de assunto | `/clear` |
| Limite subindo rápido | `/usage` e a barra de baixo |

## Um exemplo inteiro

```text
/plano exportar o relatório em CSV
   (você lê e aprova)
/clear
/entrega docs/planos/2026-12-16-exportar-csv.md
   (código, testes do setor, revisão, suíte completa, Docker derrubado)
/integrar
   (merge na dev, branch excluída, confirmação, merge na main)
```

## Economizar limite

1. **`/clear` entre assuntos.** A conversa inteira é reenviada a cada mensagem.
2. **Diga o arquivo e o resultado esperado.** Pedido vago faz o Claude ler o projeto todo.
3. **Não peça agentes à toa.** Cada um gasta o mesmo limite do plano.
4. **Olhe a barra.** `ctx` é o contexto; `5h` e `7d` são os limites do plano. A partir de 80%, aparece a hora em que volta.

## Entre máquinas

`/bastao` serve para projeto que existe nas duas máquinas pelo mesmo repositório. Código da empresa fica na máquina da empresa.

A memória automática do Claude Code fica em cada máquina. O que importa para o projeto deve ir para o `CLAUDE.md` dele.
