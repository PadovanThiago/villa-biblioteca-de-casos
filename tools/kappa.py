"""Concordância entre a codificação principal e a dupla codificação (kappa de Cohen
sobre as notas 0, 0,5 e 1 de cada dimensão, só onde os dois codificaram).
Uso: python3 -I tools/kappa.py data/casos.json codificacao
"""
import json, sys, os
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from indice import carregar, notas, ORIGEM, DESTINO, RECON, ARQ, DIMS


def kappa(pares):
    n = len(pares)
    po = sum(a == b for a, b in pares) / n
    ca, cb = Counter(a for a, _ in pares), Counter(b for _, b in pares)
    pe = sum(ca[k] * cb[k] for k in ca) / n / n
    return (po - pe) / (1 - pe) if pe < 1 else 1.0, po, n


casos, origem, extra, _ = carregar(sys.argv[1], sys.argv[2])
por_id = {c["id"]: c for c in casos}
seg = [json.loads(l) for l in open(os.path.join(sys.argv[2], "dupla-codificacao-v1.jsonl")) if l.strip()]
pares = {d: [] for d in DIMS}
discord = []
for s in seg:
    if s["id"] not in por_id:
        continue
    a = notas(por_id[s["id"]], origem, extra.get(s["id"], {}))
    b = {"revelacao": ORIGEM.get(s["origem_revelacao"]),
         "seguranca": None if s["origem_revelacao"] == "externa" else DESTINO.get(s["destino"]),
         "reconhecimento": RECON.get(s["reconhecimento"]), "arquivos": ARQ.get(s["arquivos"])}
    for d in DIMS:
        if a[d] is not None and b[d] is not None:
            pares[d].append((a[d], b[d]))
            if abs(a[d] - b[d]) == 1:
                discord.append((s["id"], d, a[d], b[d]))
for d in DIMS:
    k, po, n = kappa(pares[d])
    print(f"{d}: kappa {k:.2f}, concordância {po:.0%}, n {n}")
print("discordâncias extremas (0 contra 1):")
for x in discord:
    print(" ", *x)
