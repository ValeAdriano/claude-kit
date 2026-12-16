# Por que o kit é pequeno

Pesquisa de 16 de dezembro de 2026. Estrelas medem interesse, não resultado, então cada item popular foi comparado com testes independentes quando existiam.

| Projeto | Estrelas | O que foi encontrado | Decisão |
| --- | --- | --- | --- |
| [mattpocock/skills](https://github.com/mattpocock/skills) | 349 mil | Opiniões não pesquisadas | Fora |
| [superpowers](https://github.com/obra/superpowers) | 339 mil | Opinião dividida: [um teste](https://www.mejba.me/blog/superpowers-plugin-claude-code-review) mediu pequena economia, e [usuários](https://news.ycombinator.com/item?id=48739459) reclamam do consumo | Só a ideia de planejar antes |
| [ponytail](https://github.com/DietrichGebert/ponytail) | 214 mil | Cerca de 10% de economia em [teste independente](https://capitalandcompute.net/blog/does-ponytail-cut-claude-code-costs/), com piora em alguns modelos | Opcional |
| [spec-kit](https://github.com/github/spec-kit) | 156 mil | [Ajuda pouco](https://www.stephanmiller.com/bmad-spec-kit-superpowers-openspec-which-agent-skill-framework-fits-your-project-size/) em tarefa de um ou dois arquivos | Fora |
| [caveman](https://github.com/JuliusBrussee/caveman) | 127 mil | Economia [bem menor](https://blog.jetbrains.com/ai/2026/07/ponytail-skill-claude-tested/) que a anunciada | Fora |
| [rtk](https://github.com/rtk-ai/rtk) | 90 mil | O gasto [subiu](https://tokensavings.dev/caveman-vs-rtk) em teste independente | Fora |
| [get-shit-done](https://github.com/gsd-build/get-shit-done) | 64 mil | [Relato](https://news.ycombinator.com/item?id=47417804) de consumo alto; repositório arquivado | Fora |

## O que veio da documentação oficial

- [Custos](https://code.claude.com/docs/en/costs): modelo menor para agente simples, contexto curto, saída longa isolada em agente.
- [Agentes](https://code.claude.com/docs/en/sub-agents): modelo, esforço e worktree por agente.
- [Memória](https://code.claude.com/docs/en/memory): `CLAUDE.md` curto, e bloqueio por hook para o que não pode falhar.
- [Configurações](https://code.claude.com/docs/en/settings): o Claude Code grava no próprio `settings.json`, por isso o kit mescla em vez de substituir.

As discussões do Reddit não puderam ser lidas diretamente; os relatos vêm do Hacker News e de blogs.
