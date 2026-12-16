---
name: design-guide
description: Guia de design de produto web (dashboards, SaaS, ferramentas internas) no padrão de mercado e sem cara de AI slop. Use ao criar ou alterar qualquer tela, componente, layout, tema ou estilo.
---

# design-guide

Objetivo: interfaces com cara de produto feito por um time de design, não de template
gerado. Se o projeto já tem design system ou tokens, ELES vencem este guia.

## Antes de desenhar
1. Procure tokens existentes (tailwind config, CSS vars, theme). Reaproveite.
2. Defina o tipo de tela: densa (tabela, dashboard), formulário ou conteúdo. A densidade
   muda o espaçamento e a tipografia.
3. Identifique a ação principal da tela. Só ela recebe a cor primária cheia.

## Tokens (resumo, detalhes em references/tokens.md)
- Espaçamento em grid de 4/8 px: 4, 8, 12, 16, 24, 32, 48, 64.
- Escala tipográfica modular (1.2 a 1.25): 12, 14, 16, 18/20, 24, 30.
- Cores: neutros (9 a 11 tons) + 1 primária + semânticas (success, warning, danger, info).
- Raios: 1 a 2 valores no produto todo (ex.: 6 e 10). Não misture.
- Sombras: no máximo 2 níveis. Bordas finas fazem a maior parte da separação.

## Tipografia
- No máximo 2 famílias. Inter, Roboto e Arial não são escolhas padrão: só com motivo
  (já é o padrão do projeto, ou a legibilidade exige).
- Números em tabelas: `font-variant-numeric: tabular-nums`, alinhados à direita.
- Comprimento de linha de texto corrido: 60 a 80 caracteres.

## Componentes
- Todo componente interativo tem: default, hover, focus visível, active, disabled,
  loading. Listas e tabelas têm: empty, loading (skeleton) e error.
- Detalhes em references/estados.md.

## Acessibilidade (mínimo, references/acessibilidade.md)
- Contraste AA: 4.5:1 para texto, 3:1 para texto grande e ícones.
- Tudo navegável por teclado, com foco visível.
- Inputs com label. Ícone sozinho tem `aria-label`.

## Dashboards e tabelas
Veja references/dashboards.md: densidade, hierarquia de KPIs, filtros e gráficos.

## Nunca faça
Lista completa em references/nunca-faca.md. Os principais:
- Gradiente roxo/azul ou "mesh" de fundo sem motivo de marca.
- Glassmorphism decorativo, blobs, brilhos e sombras coloridas.
- Emoji como ícone de interface.
- Card dentro de card dentro de card.
- Hero genérico com headline vaga ("Transforme seu workflow").
- Tudo centralizado. Texto longo centralizado.
- Sombra em todo elemento. Bordas grossas e coloridas em cards.
- Botões primários concorrendo na mesma tela.

## Checklist final (rode antes de entregar)
- [ ] Usa os tokens do projeto ou os deste guia, sem valores mágicos soltos
- [ ] Uma ação principal clara por tela
- [ ] Todos os estados implementados (incluindo empty e error)
- [ ] Contraste AA e foco visível conferidos
- [ ] Funciona em 1440, 1024 e 390 px de largura
- [ ] Nenhum item do "nunca faça"
- [ ] Textos reais (nada de lorem ipsum ou copy genérica)
- [ ] `web-design-guidelines` rodado nos arquivos alterados
