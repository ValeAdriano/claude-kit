#!/usr/bin/env python3
"""Barra: modelo, contexto usado e quanto dos limites de 5 h e 7 dias já foi."""
import json, sys, time
try:
    d = json.load(sys.stdin)
except ValueError:
    sys.exit(0)

def cor(p):
    return "\033[%dm%d%%\033[0m" % (31 if p >= 80 else 33 if p >= 50 else 32, p)

partes = [(d.get("model") or {}).get("display_name", "?")]
esforco = (d.get("effort") or {}).get("level")
if esforco:
    partes[0] += " " + esforco
partes.append("ctx " + cor((d.get("context_window") or {}).get("used_percentage") or 0))
for chave, nome in (("five_hour", "5h"), ("seven_day", "7d")):
    j = (d.get("rate_limits") or {}).get(chave) or {}
    if j.get("used_percentage") is not None:
        t = nome + " " + cor(j["used_percentage"])
        if j["used_percentage"] >= 80 and j.get("resets_at"):
            t += time.strftime(" volta %d/%m %H:%M", time.localtime(j["resets_at"]))
        partes.append(t)
print(" | ".join(partes))
