"""Gera data/indice.json para o site a partir das tabelas do índice.
Uso: python3 -I tools/indice-json.py data/casos.json dados-regime/indice-por-caso.csv data/indice.json
"""
import csv, json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sensibilidade import spearman

PLENO = {"desculpas", "lei", "indenizacao", "sentenca"}
d = json.load(open(sys.argv[1])); casos = {c["id"]: c for c in (d["casos"] if isinstance(d, dict) else d)}
linhas = list(csv.DictReader(open(sys.argv[2])))
f = lambda v: None if v == "" else float(v)

por_caso = {}
for r in linhas:
    x = por_caso.setdefault(r["id"], {"id": r["id"], "dims": {k: f(r[k]) for k in ("revelacao", "seguranca", "reconhecimento", "arquivos")},
                                       "degraus": {k: f(r[k]) for k in ("saber", "julgar", "reparar", "lembrar")},
                                       "indice": f(r["indice"]), "estados": []})
    x["estados"].append({"estado": r["estado"], "crime": f(r["regime_crime"]), "revelacao": f(r["regime_revelacao"]),
                         "hoje": f(r["regime_hoje"]), "divergente": r["divergente_hoje"] == "1"})


def curva(col):
    grupos = {}
    for r in linhas:
        c = casos[r["id"]]
        if not r[col] or not c.get("ano_inicio"):
            continue
        rc = c.get("reconhecimento") or {}
        ev = rc.get("tipo") in PLENO and rc.get("ano")
        t = (rc["ano"] - c["ano_inicio"]) if ev else (2026 - c["ano_inicio"])
        if t < 0:
            continue
        v = float(r[col]); g = "fechado" if v < 1 / 3 else ("democracia" if v >= 2 / 3 else None)
        if g:
            grupos.setdefault(g, []).append((t, bool(ev)))
    out = {}
    for g, dados in grupos.items():
        s, pts = 1.0, [[0, 0.0]]
        for t in sorted({t for t, e in dados if e}):
            risco = sum(1 for x in dados if x[0] >= t); ev = sum(1 for x in dados if x[0] == t and x[1])
            s *= 1 - ev / risco; pts.append([t, round(1 - s, 4)])
        LIMITE = 60
        pts = [p for p in pts if p[0] <= LIMITE]
        pts.append([min(max(x[0] for x in dados), LIMITE), pts[-1][1]])
        out[g] = {"n": len(dados), "eventos": sum(e for _, e in dados), "pontos": pts}
    return out


par = [(float(r["indice"]), float(r["regime_hoje"])) for r in linhas if r["indice"] and r["regime_hoje"]]
json.dump({"casos": list(por_caso.values()),
           "curvas": {"crime": curva("regime_crime"), "hoje": curva("regime_hoje")},
           "rho_hoje": round(spearman(*zip(*par)), 2), "n_rho": len(par),
           "regua": "instituicoes",
           "kappa": {"revelacao": 0.77, "seguranca": 0.47, "reconhecimento": 0.65, "arquivos": 0.82, "julgar": None, "lembrar": None}},
          open(sys.argv[3], "w"), ensure_ascii=False)
print("ok", len(por_caso))
