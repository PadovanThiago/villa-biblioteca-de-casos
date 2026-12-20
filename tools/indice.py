"""Calcula o Índice de Memória Aberta por caso (regras em docs/livro-de-codigos.md).

Uso: python3 -I tools/indice.py data/casos.json codificacao dados-regime saida.csv
"""
import csv, json, sys, os

ORIGEM = {"interna": 1, "mista": 0.5, "externa": 0}
DESTINO = {"reconhecido": 1, "sem_consequencia": 1, "misto": 0.5, "processado": 0.5,
           "preso": 0, "exilado": 0, "morto": 0}
RECON = {"desculpas": 1, "lei": 1, "indenizacao": 1, "sentenca": 1,
         "comissao": 0.5, "memorial": 0.5, "parcial": 0.5, "nenhum": 0, "negacao": 0}
ARQ = {"abertos": 1, "parciais": 0.5, "lacrados": 0, "destruidos": 0}
DIMS = ("revelacao", "seguranca", "reconhecimento", "arquivos")


def notas(caso, origem, extra):
    destino = extra.get("destino") or caso.get("destino_denunciante")
    arquivos = extra.get("arquivos") or caso.get("arquivos")
    if origem.get(caso["id"]) == "externa":
        destino = None  # revelação só de fora: dimensão vazia
    return {
        "revelacao": ORIGEM.get(origem.get(caso["id"])),
        "seguranca": DESTINO.get(destino),
        "reconhecimento": RECON.get((caso.get("reconhecimento") or {}).get("tipo")),
        "arquivos": ARQ.get(arquivos),
    }


def indice(n, pesos=None):
    pesos = pesos or {d: 1 for d in DIMS}
    ok = [d for d in DIMS if n[d] is not None]
    if len(ok) < 3:
        return None
    return 100 * sum(n[d] * pesos[d] for d in ok) / sum(pesos[d] for d in ok)


def carregar(casos_json, pasta_cod):
    d = json.load(open(casos_json))
    casos = d["casos"] if isinstance(d, dict) else d
    origem = {r["id"]: r["origem_revelacao"] for r in csv.DictReader(open(os.path.join(pasta_cod, "origem-revelacao-v1.csv")))}
    extra = {}
    for l in open(os.path.join(pasta_cod, "preenchimento-v1.jsonl")):
        if l.strip():
            x = json.loads(l); extra.setdefault(x["id"], {}).update(x)
    return casos, origem, extra


def main(casos_json, pasta_cod, pasta_reg, saida):
    casos, origem, extra = carregar(casos_json, pasta_cod)
    reg = {}
    for r in csv.DictReader(open(os.path.join(pasta_reg, "regime-por-caso.csv"))):
        reg.setdefault(r["id"], {})[(r["estado"], r["momento"])] = r
    with open(saida, "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["id", "ambiente", "contraexemplo", *DIMS, "n_dims", "indice", "estado",
                    "regime_crime", "regime_revelacao", "regime_hoje", "divergente_hoje"])
        for c in casos:
            n = notas(c, origem, extra.get(c["id"], {}))
            ind = indice(n)
            for (estado, momento), r in sorted(reg.get(c["id"], {}).items()):
                if momento != "hoje":
                    continue
                g = lambda m: reg[c["id"]].get((estado, m), {}).get("composto", "")
                w.writerow([c["id"], c["ambiente"], int(bool(c.get("contraexemplo"))),
                            *["" if n[d] is None else n[d] for d in DIMS],
                            sum(n[d] is not None for d in DIMS), "" if ind is None else round(ind, 1),
                            estado, g("crime"), g("revelacao"), g("hoje"), r["divergente"]])


if __name__ == "__main__":
    main(*sys.argv[1:5])
