"""Junta o regime composto a cada caso: ano do crime, ano da revelação e 2025.

Convenções de país (seguem o V-Dem): União Soviética e Império Russo = RUS,
Império Otomano = TUR, Pacto de Varsóvia em 1968 = RUS, Alemanha Oriental = DDR.
Caso com vários Estados gera uma linha por Estado. Pegasus fica de fora.
Uso: python3 -I tools/regime-por-caso.py data/casos.json dados-regime saída.csv [regime-instituicoes.csv]
"""
import csv, json, sys, os


def main(casos_json, pasta, saida, arquivo="regime.csv"):
    d = json.load(open(casos_json))
    casos = d["casos"] if isinstance(d, dict) else d
    reg = {}
    for r in csv.DictReader(open(os.path.join(pasta, arquivo))):
        reg[(r["pais"], int(r["ano"]))] = r
    est = {r["id"]: r["estados"] for r in csv.DictReader(open(os.path.join(pasta, "estado-responsavel.csv")))}
    campos = ["id", "estado", "ambiente", "momento", "ano", "composto", "n_fontes", "divergente", "so_vdem"]
    with open(saida, "w", newline="") as fh:
        w = csv.writer(fh); w.writerow(campos)
        for c in casos:
            for e in est.get(c["id"], "-").split(";"):
                if e == "-":
                    continue
                for momento, ano in (("crime", c.get("ano_inicio")), ("revelacao", c.get("ano_revelacao")), ("hoje", 2025)):
                    r = reg.get((e, ano)) if ano else None
                    w.writerow([c["id"], e, c["ambiente"], momento, ano or "",
                                r["composto"] if r else "", r["n_fontes"] if r else "",
                                r["divergente"] if r else "", r["so_vdem"] if r else ""])


if __name__ == "__main__":
    main(*sys.argv[1:5])
