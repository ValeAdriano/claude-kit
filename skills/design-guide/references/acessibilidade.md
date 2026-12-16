# Acessibilidade (WCAG 2.2 AA, mínimo)

- Contraste: 4.5:1 texto normal, 3:1 texto ≥ 18 px (ou 14 px bold), ícones e bordas de input.
- Cor nunca é o único sinal (status também tem ícone ou texto).
- Teclado: tudo alcançável por Tab, ordem lógica, Esc fecha modais/menus, foco preso no modal e devolvido ao fechar.
- Foco visível sempre.
- Semântica: `button` para ações, `a` para navegação, headings em ordem, `table` com `th`.
- Formulários: `label for`, erros ligados ao campo (`aria-describedby`), `aria-invalid`.
- Ícone sem texto: `aria-label`. Ícone decorativo: `aria-hidden`.
- Imagens com conteúdo: `alt` descritivo. Decorativas: `alt=""`.
- Alvos de toque ≥ 24×24 px (ideal 44).
- Zoom de 200% sem quebrar layout.
