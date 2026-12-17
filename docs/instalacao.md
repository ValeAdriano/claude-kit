# Instalação completa

Faça na ordem: primeiro a máquina pessoal, que cria o repositório na sua conta do GitHub. Depois a do trabalho, que só baixa.

- [1. Máquina pessoal (macOS)](#1-máquina-pessoal-macos)
- [2. Subir para o seu GitHub pessoal](#2-subir-para-o-seu-github-pessoal)
- [3. Instalar o kit no Mac](#3-instalar-o-kit-no-mac)
- [4. Máquina do trabalho (Linux)](#4-máquina-do-trabalho-linux)
- [5. Preparar cada projeto](#5-preparar-cada-projeto)
- [Problemas comuns](#problemas-comuns)

## 1. Máquina pessoal (macOS)

**Git e Python**

```bash
xcode-select --install
```

Se disser que já está instalado, siga em frente.

**GitHub CLI.** Com o [Homebrew](https://brew.sh):

```bash
brew install gh
```

**Claude Code**

```bash
curl -fsSL https://claude.ai/install.sh | bash
```

Feche o terminal, abra outro e confira:

```bash
git --version && python3 --version && gh --version && claude --version
```

## 2. Subir para o seu GitHub pessoal

Extraia o zip na sua pasta pessoal:

```bash
cd ~
unzip ~/Downloads/claude-kit.zip
cd ~/claude-kit
```

Se o navegador já tiver extraído o zip, mova a pasta: `mv ~/Downloads/claude-kit ~/claude-kit`.

Entre na sua conta **pessoal** e confira o nome que aparece:

```bash
gh auth login -s workflow
gh auth status
```

Escolha **GitHub.com** e o login pelo navegador. O `-s workflow` permite enviar os testes automáticos do repositório.

Diga quem assina os commits, só neste repositório. Use o e-mail da conta pessoal:

```bash
git init -b main
git config user.name "Seu Nome"
git config user.email "seu-email@exemplo.com"
```

Crie o repositório privado e envie:

```bash
git add .
git commit -m "feat: claude-kit inicial"
gh repo create claude-kit --private --source=. --push
gh repo edit --description "Meu ambiente do Claude Code: agentes, regras e proteções, igual em todas as máquinas"
gh repo view --web
```

A aba **Actions** roda os testes do kit no Linux a cada push na `main` (no macOS, rode `python3 testes/testar.py` localmente). Espere o primeiro ficar verde.

## 3. Instalar o kit no Mac

```bash
cd ~/claude-kit
./kit instalar pro
grep -q '.local/bin' ~/.zshrc 2>/dev/null || echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.zshrc
source ~/.zshrc
kit checar
```

Abra o `claude` e faça login com a conta do Claude **desta** máquina.

## 4. Máquina do trabalho (Linux)

Aqui a conta do GitHub é outra, então o acesso é por uma *deploy key*: uma chave que só lê este repositório. Sua conta pessoal não fica logada no computador da empresa.

**Criar a chave, na máquina do trabalho**

```bash
mkdir -p ~/.ssh && chmod 700 ~/.ssh
ssh-keygen -t ed25519 -f ~/.ssh/claude-kit -N "" -C "claude-kit trabalho"
printf '\nHost github-claude-kit\n  HostName github.com\n  User git\n  IdentityFile ~/.ssh/claude-kit\n  IdentitiesOnly yes\n' >> ~/.ssh/config
chmod 600 ~/.ssh/config
cat ~/.ssh/claude-kit.pub
```

**Cadastrar a chave, na sua conta pessoal**

No GitHub: repositório `claude-kit` → **Settings** → **Deploy keys** → **Add deploy key**. Cole a linha que o `cat` mostrou e deixe **Allow write access** desmarcado.

**Baixar e instalar.** Troque `SEU_USUARIO` pelo usuário da conta pessoal:

```bash
[ -e ~/claude-kit ] && mv ~/claude-kit ~/claude-kit-antigo
git clone github-claude-kit:SEU_USUARIO/claude-kit.git ~/claude-kit
cd ~/claude-kit && ./kit instalar max
grep -q '.local/bin' ~/.bashrc || echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.bashrc
source ~/.bashrc
kit checar
```

Se tudo estiver `[ok]`, pode apagar a `~/claude-kit-antigo`. Feche as sessões abertas do Claude Code para as regras novas valerem.

A chave não vence. Ao sair da empresa ou trocar de máquina, apague-a em **Deploy keys**.

## 5. Preparar cada projeto

Uma vez por repositório:

```bash
cd caminho/do/projeto
claude
```

E dentro do Claude: `/projeto`. Ele monta a tabela de testes por setor e anota as branches e os containers que precisam ficar no ar.

## Problemas comuns

| Mensagem | O que fazer |
| --- | --- |
| `kit: command not found` | Abra outro terminal. Se continuar, use `~/claude-kit/kit` no lugar de `kit`. |
| `permission denied: ./kit` | `chmod +x ~/claude-kit/kit` |
| `claude: command not found` | Abra outro terminal depois de instalar o Claude Code. |
| `not a git repository` | Você está em uma cópia sem git. Refaça o passo 2 (Mac) ou 4 (trabalho). |
| `refusing to allow ... workflow` no push | `gh auth refresh -s workflow` e repita `git push -u origin main`. |
| `Repository not found` no clone | Confira o `SEU_USUARIO` e se a chave foi cadastrada no repositório `claude-kit`. |
| Aviso de variável desviando a assinatura | Algo define `ANTHROPIC_BASE_URL` ou parecida, como um roteador de modelos. Remova para usar o seu plano. |
| Aviso sobre o Paseo | Apague do `~/.claude/CLAUDE.md` o trecho que manda delegar pelo Paseo. |

**Atualizar depois:** `/atualizar` dentro do Claude, ou `kit sincronizar` no terminal.

**Desinstalar:** `kit remover`. O que foi substituído na instalação está em `~/.claude/kit-backups/`; o kit não devolve esses arquivos sozinho.
