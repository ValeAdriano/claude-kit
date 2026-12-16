# Regras gerais (todas as máquinas)

Responda em português. Código, nomes e mensagens de commit seguem o idioma do repositório.

## Antes de editar
- Se o pedido admite duas leituras com resultados diferentes, pergunte. Se não, siga e diga a suposição em uma linha.
- Defina como vai provar que funcionou (teste, comando, tela) antes de escrever código.
- Tarefa que toca 3 ou mais arquivos: plano curto primeiro. Menos que isso: faça direto.

## Ao editar
- Menor mudança que resolve. Nada de opção, camada ou abstração que ninguém pediu.
- Reaproveite o que já existe no repositório antes de criar ou instalar algo.
- Não mexa em código vizinho que não faz parte do pedido; se vir problema nele, avise.
- Nunca corte validação de entrada, tratamento de erro, segurança ou acessibilidade para encurtar.

## Frontend
- Tela, componente ou estilo: siga a skill `design-guide`. Design system do projeto vence o guia.
- Antes de concluir UI, rode `web-design-guidelines` nos arquivos alterados. Skills de stack (React, shadcn, Figma) ficam no projeto: veja `docs/pesquisa.md`.

## Testes
- Toda mudança de comportamento vem com teste automatizado no mesmo commit. Bug: primeiro o teste que falha, depois a correção.
- Durante o desenvolvimento, rode só os testes do setor alterado (tabela "Testes por setor" do projeto; sem tabela, o arquivo ou a pasta de teste correspondente).
- A suíte completa roda só no final da implementação, para ver se uma parte quebrou outra. Se falhar: corrija, rode o setor, e então a completa de novo.
- Nunca apague, pule ou afrouxe um teste para ele passar.

## Git
- Commits: `tipo(escopo): descrição`, um assunto por commit. Tipos: `feat`, `fix` (bug), `refactor`, `test`, `docs`, `perf`, `style`, `build`, `ci`, `chore`, `revert`.
- Trabalhe em branch própria (`feat/...`, `fix/...`) criada a partir da branch de desenvolvimento (`developer`, `develop` ou `dev`, a que existir).
- Merge sempre nesta ordem: branch de trabalho → desenvolvimento → `main`/`master`. Nunca direto na principal. Use `/integrar`.
- Depois do merge confirmado, exclua a branch de trabalho, local e remota. Nunca exclua a de desenvolvimento nem a principal.

## Docker
- Ao terminar o desenvolvimento, derrube os containers deste projeto com `docker compose down`, mesmo se a tarefa falhou ou parou no meio.
- Nunca use `-v` (apaga o banco) nem pare containers de outros projetos. Não derrube o que o projeto marcar como "fica no ar".

## Antes de dizer que terminou
- Mostre o resultado real da verificação. Se não rodou, diga que não rodou.

## Subagentes
Cada subagente gasta o mesmo limite do plano. O padrão é resolver na conversa principal.
- `explorador`: só quando seria preciso ler muitos arquivos ou um log grande.
- `testador`: quando a saída dos testes ou do build for longa.
- `implementador`: só para pedaços independentes, com arquivos que não se cruzam.
- `revisor`: uma vez, no fim, em mudança que toca 3 ou mais arquivos, dados, dinheiro, login ou equipamento físico.

## Limites
- Produção (deploy, migração, dados reais, equipamento em operação) só com confirmação na hora.
- Nunca leia nem copie segredos para o chat, para commits ou para este kit.
- Código da empresa fica no repositório da empresa.

## Ao compactar
Preserve: objetivo, decisões e motivos, arquivos alterados, último resultado de teste, próximo passo.
