"""Curvas de Kaplan-Meier do tempo entre o início do crime e o reconhecimento oficial
pleno (desculpas, lei, indenização ou sentença), por terço do regime no ano do crime.
Casos sem reconhecimento pleno até 2026 entram como censurados.
Uso: python3 -I tools/sobrevivencia.py data/casos.json dados-regime/indice-por-caso.csv
"""
import csv, json, sys

COL = sys.argv[3] if len(sys.argv) > 3 else "regime_crime"
PLENO = {"desculpas", "lei", "indenizacao", "sentenca"}
d = json.load(open(sys.argv[1])); casos = {c["id"]: c for c in (d["casos"] if isinstance(d, dict) else d)}
linhas = [r for r in csv.DictReader(open(sys.argv[2])) if r[COL]]
grupo = {}
for r in linhas:
    c = casos[r["id"]]
    if not c.get("ano_inicio"):
        continue
    rc = c.get("reconhecimento") or {}
    evento = rc.get("tipo") in PLENO and rc.get("ano")
    t = (rc["ano"] - c["ano_inicio"]) if evento else (2026 - c["ano_inicio"])
    if t < 0:
        continue
    terco = min(2, int(float(r[COL]) * 3))
    grupo.setdefault(terco, []).append((t, bool(evento)))


def km(dados, marcos=(10, 25, 50)):
    dados = sorted(dados); n = len(dados); s = 1.0; out = {}; i = 0
    for m in marcos:
        while i < len(dados) and dados[i][0] <= m:
            t = dados[i][0]; mortos = sum(1 for x in dados if x[0] == t and x[1])
            em_risco = sum(1 for x in dados if x[0] >= t)
            if mortos:
                s *= 1 - mortos / em_risco
            i += sum(1 for x in dados if x[0] == t)
        out[m] = 1 - s
    return out


nomes = {0: "regime fechado (terço inferior)", 1: "intermediário", 2: "democracia (terço superior)"}
for g in sorted(grupo):
    r = km(grupo[g]); ev = sum(e for _, e in grupo[g])
    print(f"{nomes[g]}: n {len(grupo[g])}, reconhecidos {ev}; prob. de reconhecimento pleno em 10/25/50 anos: "
          + " / ".join(f"{100*r[m]:.0f}%" for m in r))
