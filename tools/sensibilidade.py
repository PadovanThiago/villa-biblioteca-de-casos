"""Sensibilidade do índice: pesos sorteados e retirada de cada dimensão.
Uso: python3 -I tools/sensibilidade.py dados-regime/indice-por-caso.csv
"""
import csv, random, sys

DIMS = ("revelacao", "seguranca", "reconhecimento", "arquivos")


def rank(x):
    o = sorted(range(len(x)), key=lambda i: x[i]); r = [0.0] * len(x); i = 0
    while i < len(o):
        j = i
        while j + 1 < len(o) and x[o[j + 1]] == x[o[i]]:
            j += 1
        for k in range(i, j + 1):
            r[o[k]] = (i + j) / 2
        i = j + 1
    return r


def spearman(a, b):
    ra, rb = rank(a), rank(b); n = len(a); ma, mb = sum(ra) / n, sum(rb) / n
    num = sum((x - ma) * (y - mb) for x, y in zip(ra, rb))
    return num / (sum((x - ma) ** 2 for x in ra) * sum((y - mb) ** 2 for y in rb)) ** 0.5


def calc(r, pesos, fora=None):
    ok = [d for d in DIMS if r[d] != "" and d != fora]
    if len(ok) < (2 if fora else 3):
        return None
    return sum(float(r[d]) * pesos[d] for d in ok) / sum(pesos[d] for d in ok)


def rho(rs, pesos, fora=None):
    p = [(calc(r, pesos, fora), float(r["regime_hoje"])) for r in rs if r["regime_hoje"]]
    p = [x for x in p if x[0] is not None]
    return spearman(*zip(*p)), len(p)


if __name__ == "__main__":
    rs = list(csv.DictReader(open(sys.argv[1])))
    random.seed(2026)
    iguais = {d: 1 for d in DIMS}
    print("pesos iguais", rho(rs, iguais))
    vals = sorted(rho(rs, {d: random.random() for d in DIMS})[0] for _ in range(1000))
    print("1000 pesos sorteados: p5 %.2f mediana %.2f p95 %.2f" % (vals[50], vals[500], vals[950]))
    for d in DIMS:
        print("sem", d, rho(rs, iguais, d))
