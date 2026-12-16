<p align="center"><img src="assets/banner.svg" alt="claude-kit: o mesmo Claude Code em todas as suas máquinas" width="100%"></p>

Agentes, comandos, regras e proteções do Claude Code em um repositório só. Você instala em cada máquina com um comando e escolhe o perfil do plano que ela usa.

**[Instalar](docs/instalacao.md)** · [Usar no dia a dia](docs/uso.md) · [Personalizar](docs/personalizar.md) · [Por que é assim](docs/pesquisa.md)

## Começar

Com o repositório já no seu GitHub:

```bash
gh repo clone claude-kit ~/claude-kit
cd ~/claude-kit
./kit instalar pro      # ou: ./kit instalar max
```

Quer usar o kit também? Faça um fork para ter a sua cópia, onde você vai personalizar e dar push: `gh repo fork ValeAdriano/claude-kit --clone`, depois `cd claude-kit && ./kit instalar pro`.

Máquina zerada, ou primeira vez subindo o kit? Siga o [passo a passo completo](docs/instalacao.md).

## Do pedido à main

```mermaid
flowchart LR
    A["/plano"] -->|você aprova| B["/entrega"]
    B --> C["código + teste<br>do setor"]
    C --> D["revisor"]
    D --> E["suíte<br>completa"]
    E --> F["/integrar"]
    F --> G["dev<br>exclui a branch"]
    G -->|você confirma| H["main"]
```

| Comando | O que faz |
| --- | --- |
| `/projeto` | Prepara um repositório: comandos, testes por setor, branches |
| `/plano` | Transforma um pedido em um plano de uma página |
| `/entrega` | Executa o plano em uma branch, com testes e revisão |
| `/integrar` | Leva para a dev, exclui a branch e, com sua confirmação, leva para a main |
| `/bastao` e `/retomar` | Param a tarefa em uma máquina e continuam em outra |

## Agentes por plano

| | `max` | `pro` |
| --- | --- | --- |
| Conversa principal | Opus, esforço alto | Opus ao planejar, Sonnet ao executar |
| `implementador` | Opus | Sonnet |
| `revisor` | Opus, esforço alto | Opus, esforço alto |
| `explorador`, `testador` | Haiku, esforço baixo | Haiku, esforço baixo |

## Regras que o kit cobra

| Regra | Como é cobrada |
| --- | --- |
| Commit no formato `tipo(escopo): descrição` | Bloqueio |
| Nada entra na `main` sem passar pela dev | Bloqueio no `git merge`, confirmação no push |
| Branch de trabalho excluída após o merge | `/integrar`; excluir dev ou main é bloqueado |
| Teste automatizado em toda mudança | Regra e `/entrega` |
| Testes por setor no caminho, suíte completa no final | Regra e `/entrega` |
| Containers derrubados ao terminar, sem apagar dados | Regra, `/entrega`, `/integrar` e `/bastao` |
| Deploy, banco, SSH e comandos destrutivos | Confirmação ou bloqueio |

## Estrutura

```text
claude-kit/
├── kit               instala, sincroniza, confere e remove
├── CLAUDE.md         regras gerais, lidas em toda conversa
├── agents/           explorador, testador, implementador, revisor
├── skills/           os comandos com barra
├── hooks/            bloqueios, avisos e barra de limites
├── settings/         base comum + perfis max e pro
├── modelos/          CLAUDE.md inicial para novos projetos
├── testes/           testes do próprio kit
└── docs/             instalação, uso, personalização, pesquisa
```

Este repositório não guarda login, senha, chave nem código de projeto. Mantenha assim.

Licença [MIT](LICENSE).
