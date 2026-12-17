#!/usr/bin/env python3
"""Testa o kit em pastas pessoais temporárias. Rode: python3 testes/testar.py"""
import json, os, shutil, subprocess, sys, tempfile, unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(RAIZ / "hooks"))
import guarda


class Guarda(unittest.TestCase):
    def confere(self, acao, cmds):
        for c in cmds:
            with self.subTest(c):
                self.assertEqual(guarda.decide(c)[0], acao)

    def test_nega(self):
        self.confere("deny", ["git push --force origin main", "git push origin main -f", "git push origin +main",
                              "cd x && git push -f origin master", "rm -rf /", "rm -rf ~", "sudo rm -rf ~/", "rm -fr $HOME",
                              'rm -rf "$HOME"', "rm -r -f /", "rm --recursive --force ~", "rm -rf /*", "rm -rf /home/ana", "rm -rf ~/*", "git -C /tmp/x push --force origin main"])

    def test_pergunta(self):
        self.confere("ask", ["git push origin main", "git push origin HEAD:main", "git push --force-with-lease origin x",
                             "git push --force origin feature", "git reset --hard HEAD~1", "git clean -fdx", "npx vercel deploy --prod",
                             "vercel --prod", "supabase db push", "npx supabase db reset", 'psql -c "DROP TABLE x"',
                             "docker system prune -af", "ssh ana@exemplo.com reboot", "FOO=1 git reset --hard"])

    def test_libera(self):
        self.confere(None, ["git push origin feature/main-menu-x", "git push -u origin wip/x", "git status", "rm -rf node_modules", "rm -rf ./dist",
                            "rm -rf ~/projeto/dist", "rm -rf /tmp/abc", "rm -rf /home/ana/projeto/dist", "rm arquivo-r /tmp/x", "npm test", "git log --format=%h", "vercel dev",
                            "supabase db diff", "echo fim", "git commit -m 'docs: force main'", "git reset HEAD a.py", "ls ~/.ssh"])


    def test_padrao_de_commit(self):
        doc = 'git commit -m "$(cat <<\'EOF\'\n%s\n\ncorpo\nEOF\n)"'
        self.confere(None, ['git commit -m "feat(login): cria tela"', "git commit -am 'fix: corrige leitura'", "git add . && git commit -m 'feat!: muda api'",
                            'git commit -m "bug: x"', 'git commit -m "chore(wip): próximo passo"', "git commit --amend --no-edit", "git commit", 'git commit -m "$MSG"',
                            doc % "test(api): cobre erro", 'git commit --message="docs: guia"', "git commit -F msg.txt", 'git log --grep "commit -m x"'])
        self.confere("deny", ['git commit -m "ajustes"', "git commit -am 'Corrige bug'", 'git commit -m "feat:sem espaço"', doc % "arruma tudo",
                              'git add . && git commit -m "update"', 'git commit --message="wip"', 'git commit -m "feat: a" && git commit -m "b"'])

    def test_branches_fixas_nao_sao_excluidas(self):
        self.confere("deny", ["git branch -d dev", "git branch -D main", "git branch --delete developer", "git push origin --delete develop", "git push origin :master", "git push -d origin dev"])
        self.confere(None, ["git branch -d feat/login", "git push origin --delete feat/dev", "git branch -d fix/main-menu", "git branch dev", "git push origin dev", "git branch -d dev-login"])

    def test_docker(self):
        self.confere(None, ["docker compose down", "docker compose -f a.yml down --remove-orphans", "docker compose -v"])
        self.confere("ask", ["docker compose down -v", "docker-compose down --volumes", "gh pr merge 3 --merge"])

    def test_ordem_do_merge(self):
        self.confere(None, ["git checkout main && git merge --no-ff dev", "git switch main && git merge origin/developer", "git switch dev && git merge --no-ff feat/x",
                            "git checkout master && git merge origin/master", 'git switch main && git merge --no-ff dev -m "chore: leva feat/x"', "git switch main && git merge --abort",
                            "git switch main && git merge dev && git switch dev && git merge feat/x"])
        self.confere("deny", ["git checkout main && git merge feat/x", "git switch master; git merge --no-ff fix/y"])
        d = tempfile.mkdtemp()
        try:
            subprocess.run("git init -q -b main && git -c user.name=t -c user.email=t@t commit -q --allow-empty -m x", shell=True, cwd=d, check=True)
            self.assertEqual(guarda.decide("git merge feat/x", d)[0], "deny")
            self.assertEqual(guarda.decide("git merge dev", d)[0], None)
            subprocess.run(["git", "switch", "-q", "-c", "dev"], cwd=d, check=True)
            self.assertEqual(guarda.decide("git merge feat/x", d)[0], None)
        finally:
            shutil.rmtree(d)


class Instalacao(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.repo = self.tmp / "casa" / "claude-kit"
        shutil.copytree(str(RAIZ), str(self.repo), ignore=shutil.ignore_patterns(".git", "__pycache__"))
        self.casa = self.tmp / "casa"
        self.cfg = self.casa / ".claude" / "settings.json"
        # `claude` falso: o checar não pode depender do que está instalado na máquina do teste (ex.: CI).
        self.bin = self.tmp / "bin"
        self.bin.mkdir()
        (self.bin / "claude").write_text("#!/bin/sh\necho '9.9.9 (Claude Code)'\n")
        (self.bin / "claude").chmod(0o755)

    def tearDown(self):
        shutil.rmtree(str(self.tmp))

    def kit(self, *a, erro=False):
        r = subprocess.run([sys.executable, str(self.repo / "kit")] + list(a), env=dict(os.environ, HOME=str(self.casa), PATH=str(self.bin) + os.pathsep + os.environ.get("PATH", "")),
                           stdout=subprocess.PIPE, stderr=subprocess.STDOUT, universal_newlines=True)
        if not erro:
            self.assertEqual(r.returncode, 0, r.stdout)
        return r.stdout

    def json(self):
        return json.loads(self.cfg.read_text())

    def test_perfis_e_repeticao(self):
        self.kit("instalar", "max")
        self.assertEqual(self.json()["model"], "opus")
        antes = self.cfg.read_text()
        self.kit("sincronizar")
        self.assertEqual(antes, self.cfg.read_text())
        self.kit("instalar", "pro")
        c = self.json()
        self.assertEqual((c["model"], c["env"]["CLAUDE_CODE_SUBAGENT_MODEL"]), ("opusplan", "sonnet"))
        self.assertEqual(len(c["hooks"]["PreToolUse"]), 1)

    def test_preserva_o_que_existia(self):
        cl = self.casa / ".claude"
        (cl / "agents").mkdir(parents=True)
        (cl / "agents" / "revisor.md").write_text("antigo")
        (cl / "agents" / "outro.md").write_text("fica")
        (cl / "CLAUDE.md").write_text("minha regra\n")
        meu = {"matcher": "Bash", "hooks": [{"type": "command", "command": "meu.sh"}]}
        self.cfg.write_text(json.dumps({"theme": "dark", "permissions": {"allow": ["Bash(make *)"]}, "hooks": {"PreToolUse": [meu]}}))
        self.kit("instalar", "max")
        c = self.json()
        self.assertEqual(c["theme"], "dark")
        self.assertIn("Bash(make *)", c["permissions"]["allow"])
        self.assertEqual(c["hooks"]["PreToolUse"][0], meu)
        self.assertEqual(len(c["hooks"]["PreToolUse"]), 2)
        self.assertEqual((cl / "agents" / "outro.md").read_text(), "fica")
        self.assertTrue([p for p in (cl / "kit-backups").rglob("revisor.md") if p.read_text() == "antigo"])
        self.assertIn("minha regra", (cl / "CLAUDE.md").read_text())
        self.kit("remover")
        c = self.json()
        self.assertEqual(c, {"theme": "dark", "permissions": {"allow": ["Bash(make *)"]}, "hooks": {"PreToolUse": [meu]}})
        self.assertEqual((cl / "CLAUDE.md").read_text(), "minha regra\n")
        self.assertFalse((cl / "agents" / "revisor.md").exists())

    def test_mudanca_local_fica_e_kit_atualiza_o_resto(self):
        self.kit("instalar", "max")
        c = self.json(); c["model"] = "sonnet"; self.cfg.write_text(json.dumps(c))
        b = self.repo / "settings" / "base.json"
        d = json.loads(b.read_text())
        d["permissions"]["allow"].remove("Bash(ruff check *)"); d["permissions"]["allow"].append("Bash(cargo test *)")
        b.write_text(json.dumps(d))
        (self.repo / "agents" / "testador.md").unlink()
        self.assertIn("model: mantido", self.kit("sincronizar"))
        c = self.json()
        self.assertEqual(c["model"], "sonnet")
        self.assertNotIn("Bash(ruff check *)", c["permissions"]["allow"])
        self.assertIn("Bash(cargo test *)", c["permissions"]["allow"])
        self.assertFalse(os.path.lexists(str(self.casa / ".claude" / "agents" / "testador.md")))

    def test_json_quebrado_nao_e_tocado(self):
        self.cfg.parent.mkdir(parents=True)
        self.cfg.write_text("{ quebrado")
        self.assertIn("Nada foi alterado", self.kit("instalar", "max", erro=True))
        self.assertEqual(self.cfg.read_text(), "{ quebrado")
        self.assertFalse(os.path.lexists(str(self.casa / ".claude" / "kit")))

    def test_duas_maquinas_pelo_git(self):
        def g(d, *a):
            subprocess.run(["git", "-C", str(d), "-c", "user.name=t", "-c", "user.email=t@t"] + list(a), check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        central = self.tmp / "central.git"
        subprocess.run(["git", "init", "-q", "--bare", "-b", "main", str(central)], check=True)
        g(self.repo, "init", "-b", "main"); g(self.repo, "add", "."); g(self.repo, "commit", "-m", "x")
        g(self.repo, "remote", "add", "origin", str(central)); g(self.repo, "push", "-u", "origin", "main")
        self.kit("instalar", "max")
        outra = self.tmp / "mac" / "claude-kit"
        outra.parent.mkdir()
        subprocess.run(["git", "clone", "-q", str(central), str(outra)], check=True)
        (outra / "agents" / "novo.md").write_text("---\nname: novo\ndescription: x\n---\nx\n")
        g(outra, "add", "."); g(outra, "commit", "-m", "novo"); g(outra, "push")
        self.kit("sincronizar")
        self.assertTrue((self.casa / ".claude" / "agents" / "novo.md").is_file())
        self.kit("sincronizar")

    def test_skill_instalada_a_mao_vira_link(self):
        antiga = self.casa / ".claude" / "skills" / "design-guide"
        antiga.mkdir(parents=True)
        (antiga / "SKILL.md").write_text("antiga")
        self.kit("instalar", "max")
        self.assertTrue(antiga.is_symlink())
        self.assertTrue([p for p in (self.casa / ".claude" / "kit-backups").rglob("SKILL.md") if p.read_text() == "antiga"])


class Skills(unittest.TestCase):
    LINK = __import__("re").compile(r"\]\(([^)#\s]+)")

    def test_cabecalho_e_links(self):
        for pasta in sorted(p for p in (RAIZ / "skills").iterdir() if p.is_dir()):
            with self.subTest(pasta.name):
                topo = (pasta / "SKILL.md").read_text().split("---")[1]
                self.assertIn("name: %s\n" % pasta.name, topo)
                self.assertIn("description: ", topo)
                for md in pasta.rglob("*.md"):
                    for alvo in self.LINK.findall(md.read_text()):
                        if "://" not in alvo:
                            self.assertTrue((md.parent / alvo).exists(), "%s -> %s" % (md, alvo))

    def test_comandos_no_readme(self):
        readme = (RAIZ / "README.md").read_text()
        for p in (RAIZ / "skills").glob("*/SKILL.md"):
            if "disable-model-invocation: true" in p.read_text():
                self.assertIn("`/%s`" % p.parent.name, readme)


class Barra(unittest.TestCase):
    def test_dados_parciais(self):
        for d in ({}, {"context_window": {"used_percentage": None}}, {"model": {"display_name": "Opus"}, "effort": {"level": "high"},
                  "rate_limits": {"five_hour": {"used_percentage": 81.2, "resets_at": 1800000000}}}):
            r = subprocess.run([sys.executable, str(RAIZ / "hooks" / "barra.py")], input=json.dumps(d), stdout=subprocess.PIPE, stderr=subprocess.PIPE, universal_newlines=True)
            self.assertEqual((r.returncode, r.stderr), (0, ""))
            self.assertIn("ctx", r.stdout)


if __name__ == "__main__":
    unittest.main()
