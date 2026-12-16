# Estados de componentes

## Interativos (botão, link, input, select, checkbox, item de menu)
| Estado | Regra |
|---|---|
| default | contraste AA, área de clique ≥ 32 px (≥ 44 px em touch) |
| hover | mudança sutil de fundo ou cor (1 passo na escala) |
| focus-visible | anel de 2 px com offset, cor primária, nunca `outline: none` sem substituto |
| active | 1 passo mais escuro que hover |
| disabled | opacidade 50% ou neutros, `cursor: not-allowed`, sem hover |
| loading | spinner ou skeleton no lugar do conteúdo, largura estável, desabilita duplo clique |

## Inputs
- Label visível acima (placeholder não é label).
- Erro: borda danger + mensagem abaixo explicando como corrigir.
- Ajuda: texto secundário abaixo, antes do erro.

## Coleções (tabela, lista, grid)
| Estado | Regra |
|---|---|
| loading | skeleton com o formato real das linhas (3 a 5) |
| empty (sem dados) | explica o que aparece aqui + ação para criar o primeiro |
| empty (filtro) | "nenhum resultado para X" + ação para limpar filtros |
| error | o que falhou em linguagem humana + "tentar de novo" |
| parcial | carregando mais, sem pular o layout |

## Feedback
- Ação rápida concluída: toast discreto (3 a 5 s), não modal.
- Ação destrutiva: confirmação com o nome do item e o botão em danger.
- Operação longa: progresso visível e possibilidade de sair da tela.
