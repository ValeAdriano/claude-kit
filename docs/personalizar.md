# Personalizar

Edite sempre neste repositório, na máquina pessoal, e nunca em `~/.claude`.

```bash
cd ~/claude-kit
python3 testes/testar.py
git add . && git commit -m "feat: o que mudou" && git push
kit sincronizar
```

Nas outras máquinas, só `kit sincronizar`. Ao abrir, o Claude Code avisa quando há atualização.

| Quero mudar | Arquivo |
| --- | --- |
| Uma regra geral | `CLAUDE.md` (entra em toda conversa: mantenha curto) |
| Um agente | `agents/<nome>.md` |
| Um comando com barra | `skills/<nome>/SKILL.md` |
| Permissões iguais em todo lugar | `settings/base.json` |
| Modelo ou esforço de um plano | `settings/max.json` ou `settings/pro.json` |
| O que é bloqueado ou pede confirmação | `hooks/guarda.py` (e um caso em `testes/testar.py`) |
| Regra de um projeto só | O `CLAUDE.md` daquele projeto |

**Mudança só em uma máquina:** use `/model`, `/effort` ou `/config` dentro do Claude. O `kit sincronizar` percebe, avisa e mantém.

**Antes de somar um agente ou plugin:** use uma semana sem ele, uma semana com ele, e compare no `/usage`. Se gasta e não evita retrabalho, sai.

## Limites das proteções

- A `guarda.py` lê o texto do comando. O que estiver escondido dentro de um script passa.
- O bloqueio de `.env` vale para a leitura direta feita pelo Claude; um programa que ele rodar ainda pode abrir o arquivo. Não deixe segredo de produção na máquina de desenvolvimento.
- Testes e Docker dependem de o Claude seguir a regra; não há bloqueio para eles.
- Para exigir o fluxo também fora do Claude, ative a proteção de branch no GitHub de cada projeto.
