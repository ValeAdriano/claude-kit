#!/usr/bin/env python3
"""Segura comandos de alto risco. É uma rede de proteção, não uma garantia:
um comando escondido em script ou variável passa. Edite as listas abaixo."""
import json, re, subprocess, sys

# Início do comando: começo do texto, depois de ; & | ( ou quebra de linha, com sudo/env/VAR= opcionais.
I = r"(?:^|[;&|(\n]\s*)(?:(?:sudo|env|npx|pnpm|bunx|yarn)\s+|\w+=\S*\s+)*"
GIT = I + r"git\s+(?:-\S+\s+(?:/\S+\s+)?)*"

PRINCIPAL = r"(?:main|master)"
DEV = r"(?:developer|develop|development|dev)"
FIXA = r"(?:main|master|developer|develop|development|dev)"
FIM = r"(?=[\"']?(?:\s|$|[;&|)]))"
TIPOS = "feat|fix|bug|hotfix|refactor|test|docs|perf|style|build|ci|chore|revert"

NEGA = [
    (GIT + r"branch\b(?=[^;&|\n]*\s(?:-\w*[dD]\w*|--delete)\b)[^;&|\n]*\s[\"']?" + FIXA + FIM,
     "exclusão da branch principal ou de desenvolvimento"),
    (GIT + r"push\b(?=[^;&|\n]*\s(?:-d|--delete)\b)[^;&|\n]*\s[\"']?" + FIXA + FIM,
     "exclusão da branch principal ou de desenvolvimento no remoto"),
    (GIT + r"push\b[^;&|\n]*\s:" + FIXA + FIM, "exclusão da branch principal ou de desenvolvimento no remoto"),
    (GIT + r"push\b(?=[^;&|\n]*(?:\s--force(?!-with-lease)\b|\s-\w*f\w*\b|\s\+\S))(?=[^;&|\n]*\b(?:main|master)\b)",
     "push forçado na branch principal"),
    (I + r"rm(?=[^;&|\n]*\s-\w*[rR]|[^;&|\n]*\s--recursive)[^;&|\n]*\s[\"']?(?:/|~/?|\$\{?HOME\}?/?|/(?:home|Users)(?:/[^/\s\"']+)?/?)\*?[\"']?(?=\s|$|[;&|)])",
     "apagar a raiz ou a pasta pessoal"),
]
PERGUNTA = [
    (GIT + r"push\b[^;&|\n]*(?:\s--force|\s-\w*f\w*\b|\s\+\S)", "push forçado"),
    (GIT + r"push\b[^;&|\n]*[\s:](?:main|master)\b", "push direto na branch principal"),
    (GIT + r"reset\s[^;&|\n]*--hard", "descarta mudanças locais"),
    (GIT + r"clean\s[^;&|\n]*-\w*f", "apaga arquivos fora do git"),
    (I + r"vercel\b[^;&|\n]*--prod\b", "deploy em produção na Vercel"),
    (I + r"supabase\s+(?:db\s+(?:push|reset)|migration\s+(?:up|down|repair))\b", "altera o banco no Supabase"),
    (r"(?i)\b(?:drop\s+(?:table|database|schema)|truncate\s+table)\b", "apaga dados do banco"),
    (I + r"docker(?:-compose|\s+compose)\b[^;&|\n]*\sdown\b[^;&|\n]*\s(?:-v|--volumes)\b", "apaga os dados (volumes) do projeto"),
    (I + r"gh\s+pr\s+merge\b", "merge de pull request: confira se o destino é a branch de desenvolvimento"),
    (I + r"docker\s+(?:system|volume)\s+prune\b", "apaga volumes ou dados do Docker"),
    (I + r"(?:ssh|scp|rsync)\s", "acessa outra máquina"),
]

def mensagem(cmd):
    """Primeira linha da mensagem de cada commit; ignora o que não dá para ler com segurança."""
    for c in re.finditer(GIT + r"commit\b", cmd):
        resto = cmd[c.end():]
        m = re.match(r"""[^;&|\n"']*?\s(?:-\w*m|--message)(?:\s+|=)?(?:"\$\(cat\s+<<-?\s*['"]?\w+['"]?\n(?P<doc>[^\n]*)|"(?P<asp>(?:[^"\\]|\\.)*)"|'(?P<sim>[^']*)'|(?P<pal>[^\s"';&|]+))""", resto)
        if m:
            t = next(g for g in m.groups() if g is not None).strip().split("\n")[0]
            if t and not t.startswith(("$", "`")):
                yield t


def git(pasta, *args):
    try:
        r = subprocess.run(["git"] + list(args), cwd=pasta, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, universal_newlines=True, timeout=5)
        return r.stdout.strip() if r.returncode == 0 else ""
    except (OSError, subprocess.SubprocessError):
        return ""


def fluxo(cmd, pasta):
    """Formato do commit e ordem do merge: trabalho, desenvolvimento, principal."""
    for t in mensagem(cmd):
        if not re.match(r"(?:%s)(?:\([^)]+\))?!?: \S" % TIPOS, t) and not re.match(r"(?:Merge|Revert|fixup!|squash!) ?", t):
            return "deny", "commit fora do padrão. Use tipo(escopo): descrição, com tipo feat, fix, refactor, test, docs, perf, style, build, ci ou chore"
    atual = None
    for m in re.finditer(GIT + r"(?P<a>checkout|switch|merge)\b(?P<r>[^;&|\n]*)", cmd):
        if m.group("a") != "merge":
            nomes = [p.strip("\"'") for p in m.group("r").split() if not p.startswith("-")]
            if nomes and "--" not in m.group("r").split():
                atual = nomes[0]
            continue
        if re.search(r"\s--(?:abort|continue|quit)\b", m.group("r")):
            continue
        atual = atual or git(pasta, "rev-parse", "--abbrev-ref", "HEAD")
        if not re.fullmatch(PRINCIPAL, atual):
            continue
        r = re.sub(r"""\s(?:-m|--message|-X|-s)(?:\s+|=)(?:"[^"]*"|'[^']*'|\S+)""", " ", m.group("r"))
        origem = [re.sub(r"^origin/", "", p.strip("\"'")) for p in r.split() if not p.startswith("-")]
        if origem and not all(re.fullmatch(DEV, o) or o == atual for o in origem):
            return "deny", "merge direto na principal. Faça primeiro na branch de desenvolvimento e depois leve ela para a " + atual
    return None, None


def decide(cmd, pasta=None):
    for regras, acao in ((NEGA, "deny"), (PERGUNTA, "ask")):
        for padrao, motivo in regras:
            if re.search(padrao, cmd):
                return acao, motivo
    return fluxo(cmd, pasta)


if __name__ == "__main__":
    try:
        dados = json.load(sys.stdin)
        cmd = dados.get("tool_input", {}).get("command", "") or ""
    except ValueError:
        sys.exit(0)
    acao, motivo = decide(cmd, dados.get("cwd"))
    if acao:
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse",
              "permissionDecision": acao, "permissionDecisionReason": "claude-kit: " + motivo}}))
