# Tokens

## Espaçamento (base 4)
| Token | px | Uso |
|---|---|---|
| space-1 | 4 | ícone ↔ texto |
| space-2 | 8 | itens de um grupo |
| space-3 | 12 | padding de input/botão (vertical) |
| space-4 | 16 | padding de card denso, gap de formulário |
| space-6 | 24 | padding de card, entre grupos |
| space-8 | 32 | entre seções |
| space-12 | 48 | entre blocos de página |

Regra: espaço interno de um grupo < espaço entre grupos (lei da proximidade).

## Tipografia
| Token | Tamanho/linha | Uso |
|---|---|---|
| text-xs | 12/16 | metadados, labels de tabela |
| text-sm | 14/20 | corpo em telas densas, tabelas |
| text-base | 16/24 | corpo padrão, formulários |
| text-lg | 18/28 | subtítulo de seção |
| text-xl | 20/28 | título de card/página densa |
| text-2xl | 24/32 | título de página |
| text-3xl | 30/36 | KPI grande |
Pesos: 400 (texto), 500 (labels, botões), 600 (títulos). Evite 700+ fora de KPIs.

## Cor
- Neutros: escala de 50 a 950. Fundo da app = 50 ou branco; superfícies = branco; bordas = 200; texto secundário = 500/600; texto = 900.
- Primária: 1 matiz da marca. 600 para ação, 700 hover, 50/100 para fundos de seleção.
- Semânticas: success (verde), warning (âmbar), danger (vermelho), info (azul). Cada uma com tom forte (texto/ícone) e tom 50 (fundo de badge/alerta).
- Dark mode: não inverta. Use neutros próprios (fundo ~950, superfície ~900, borda ~800) e reduza a saturação da primária.

## Raio e elevação
- Raio: sm 6 (inputs, botões, badges), md 10 (cards, modais). Pill só para tags/avatars.
- Elevação: 0 (padrão, com borda), 1 (dropdown/popover), 2 (modal). Nada além.

## Movimento
- 120 a 200 ms, `ease-out` para entrar, `ease-in` para sair.
- Anime opacidade e transform, nunca layout.
- Respeite `prefers-reduced-motion`.
