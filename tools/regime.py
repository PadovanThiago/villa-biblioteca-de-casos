"""Índice de regime composto (V-Dem, Freedom House, EIU) por país e ano.

Regras em docs/livro-de-codigos.md, seção 5. Cada fonte vira posição
relativa (0 a 1) entre os países do mesmo ano; a nota composta é a média
das fontes disponíveis. Uso:
    python3 -I tools/regime.py dados-regime/fontes dados-regime/regime.csv
    python3 -I tools/regime.py dados-regime/fontes dados-regime/regime-instituicoes.csv instituicoes

Com "instituicoes", a régua mede instituições independentes em vez de democracia
em geral. No V-Dem, média de v2x_rule (Estado de direito, tribunais imparciais)
e v2x_freexp_altinf (imprensa e expressão livres). No Freedom House, só as
liberdades civis, que cobrem expressão, associação e Estado de direito.
"""
import csv, sys, os
from collections import defaultdict

FH_PARA_VDEM = {
    "Cabo Verde": "CPV", "Congo (Brazzaville)": "COG", "Congo (Kinshasa)": "COD",
    "Cote d'Ivoire": "CIV", "Czech Republic": "CZE", "Czechoslovakia": "CZE",
    "Germany, E.": "DDR", "Germany, W.": "DEU", "Myanmar": "MMR",
    "Serbia and Montenegro": "SRB", "Yugoslavia": "SRB", "Turkey": "TUR",
    "United States": "USA", "USSR": "RUS", "Vietnam, N.": "VNM",
    "Vietnam, S.": "VDR", "Yemen, N.": "YEM", "Yemen, S.": "YMD",
}
# OWID usa ISO3; os poucos códigos próprios dele ficam de fora.
LIMITE_DIVERGENCIA = 0.20
SEMPRE_MOSTRAR = {"BRA", "ZAF"}  # cautela pedida por Thiago com o V-Dem


def posicoes(valores):
    """valores: {pais: nota} de um ano -> {pais: posição 0..1}, empates pela média."""
    itens = sorted(valores.items(), key=lambda kv: kv[1])
    n = len(itens)
    out, i = {}, 0
    while i < n:
        j = i
        while j + 1 < n and itens[j + 1][1] == itens[i][1]:
            j += 1
        pos = ((i + j) / 2) / (n - 1) if n > 1 else 0.5
        for k in range(i, j + 1):
            out[itens[k][0]] = pos
        i = j + 1
    return out


REGUA = "democracia"


def ler_vdem(pasta):
    nomes, dados = {}, defaultdict(dict)
    for r in csv.DictReader(open(os.path.join(pasta, "vdem-v16-recorte.csv"))):
        a, p = int(float(r["year"])), r["country_text_id"]
        if REGUA == "instituicoes":
            vs = [r[k] for k in ("v2x_rule", "v2x_freexp_altinf")]
            if any(v in ("", "NA") for v in vs):
                continue
            v = sum(map(float, vs)) / 2
        else:
            if r["v2x_libdem"] in ("", "NA"):
                continue
            v = float(r["v2x_libdem"])
        nomes[p] = r["country_name"]
        dados[a][p] = v
    return nomes, dados


def ler_fh(pasta, nomes_vdem):
    import openpyxl
    por_nome = {v: k for k, v in nomes_vdem.items()}
    wb = openpyxl.load_workbook(os.path.join(pasta, "fh-ratings-1972-2024.xlsx"), read_only=True)
    ws = wb["Country Ratings, Statuses "]
    linhas = list(ws.iter_rows(values_only=True))
    anos = linhas[1]
    dados = defaultdict(dict)
    for lin in linhas[3:]:
        if not lin[0]:
            continue
        nome = str(lin[0]).strip()
        p = FH_PARA_VDEM.get(nome) or por_nome.get(nome)
        if not p:
            continue
        for c in range(1, len(lin), 3):
            ano = anos[c]
            if isinstance(ano, str):  # edição 1982 cobre 1981-82 etc.
                ano = int(ano.split("-")[-1][-4:]) if ano[-4:].isdigit() else None
            pr, cl = lin[c], lin[c + 1] if c + 1 < len(lin) else None
            if ano and isinstance(pr, (int, float)) and isinstance(cl, (int, float)):
                dados[int(ano)][p] = (8 - cl) if REGUA == "instituicoes" else 14 - (pr + cl)  # maior = mais livre
    # 2025: pontuação agregada publicada pela OWID (direitos políticos + liberdades civis)
    soma = defaultdict(float); n = defaultdict(int)
    arqs = (("political-rights-score-fh.csv", "polrights_score"), ("civil-liberties-score-fh.csv", "civlibs_score"))
    if REGUA == "instituicoes":
        arqs = arqs[1:]
    for arq, col in arqs:
        for r in csv.DictReader(open(os.path.join(pasta, arq))):
            if r["year"] == "2025" and r["code"] and not r["code"].startswith("OWID") and r[col]:
                soma[r["code"]] += float(r[col]); n[r["code"]] += 1
    dados[2025] = {p: v for p, v in soma.items() if n[p] == len(arqs)}
    return dados


def ler_eiu(pasta):
    caminho = os.path.join(pasta, "eiu.csv")  # pais_iso3,ano,nota; ainda não obtido
    dados = defaultdict(dict)
    if os.path.exists(caminho):
        for r in csv.DictReader(open(caminho)):
            dados[int(r["ano"])][r["pais_iso3"]] = float(r["nota"])
    return dados


def main(pasta, saida):
    nomes, vdem = ler_vdem(pasta)
    fontes = {"vdem": vdem, "fh": ler_fh(pasta, nomes), "eiu": ler_eiu(pasta)}
    pos = {f: {a: posicoes(v) for a, v in d.items()} for f, d in fontes.items()}
    anos = sorted(set().union(*[d.keys() for d in fontes.values()]))
    with open(saida, "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["pais", "nome", "ano", "pos_vdem", "pos_fh", "pos_eiu", "composto", "n_fontes", "amplitude", "divergente", "so_vdem"])
        for a in anos:
            paises = set().union(*[pos[f].get(a, {}).keys() for f in pos])
            for p in sorted(paises):
                vals = {f: pos[f].get(a, {}).get(p) for f in pos}
                ok = [v for v in vals.values() if v is not None]
                amp = max(ok) - min(ok) if len(ok) > 1 else ""
                div = len(ok) > 1 and (amp > LIMITE_DIVERGENCIA or p in SEMPRE_MOSTRAR)
                so_vdem = len(ok) == 1 and vals["vdem"] is not None
                comp = sum(ok) / len(ok)
                if so_vdem and p in SEMPRE_MOSTRAR:
                    comp = ""  # V-Dem nunca sozinho para Brasil e África do Sul
                f3 = lambda v: "" if v is None or v == "" else f"{v:.3f}"
                w.writerow([p, nomes.get(p, ""), a, f3(vals["vdem"]), f3(vals["fh"]), f3(vals["eiu"]),
                            f3(comp), len(ok), f3(amp), int(bool(div)), int(so_vdem)])


if __name__ == "__main__":
    if len(sys.argv) > 3:
        REGUA = sys.argv[3]
    main(sys.argv[1], sys.argv[2])
