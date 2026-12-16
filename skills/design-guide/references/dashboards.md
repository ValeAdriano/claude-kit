# Dashboards e telas densas

## Hierarquia
1. KPIs no topo: 3 a 5, com valor, variação e período. Nunca 12 cards iguais.
2. Gráfico principal (a pergunta mais importante da tela).
3. Detalhe: tabela com filtros.

## Tabelas
- Texto à esquerda, números à direita com `tabular-nums`, datas em formato consistente.
- Linha 40 a 48 px (densa) ou 56 px (confortável). Zebra OU divisória, não os dois.
- Cabeçalho fixo em tabelas longas, ordenação visível, coluna de ações à direita.
- Truncar com tooltip; nunca quebrar a linha de identificadores.
- Status como badge (cor semântica + texto).

## Filtros
- Os 2 a 4 mais usados visíveis; o resto em "mais filtros".
- Filtros ativos visíveis como chips removíveis + "limpar tudo".
- Estado dos filtros na URL.

## Gráficos
- Tipo pela pergunta: tendência = linha; comparação = barra; parte do todo = barra empilhada (pizza só com ≤ 4 fatias).
- Eixo Y começa em zero em barras. Sem 3D, sem efeitos.
- Paleta categórica limitada (≤ 6), cores semânticas só para significado semântico.
- Tooltip com valor exato e unidade. Legenda direta quando possível.

## Tempo real
- Mostre "atualizado há X s". Destaque mudanças com transição sutil, não piscando.
