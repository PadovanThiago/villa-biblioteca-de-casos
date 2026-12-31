"""Junta o mapa, as fichas e a auditoria num único data/casos.json para o site.
Uso: python3 -I tools/montar-dados.py <pasta-dados> <saida.json>"""
import json, glob, os, re, sys
from collections import Counter
src, out = sys.argv[1], sys.argv[2]
base = json.load(open(os.path.join(src, 'casos.json')))
fichas, aud = {}, {}
for f in sorted(glob.glob(os.path.join(src, 'fichas-grupo*.jsonl'))):
    for l in open(f):
        if l.strip():
            r = json.loads(l); fichas[r['id']] = r
for f in sorted(glob.glob(os.path.join(src, 'auditoria*.jsonl'))):
    for l in open(f):
        if l.strip():
            r = json.loads(l); aud.setdefault(r['caso'], []).append(r)
proc = {}
pdir = os.path.join(src, 'processos')
for f in sorted(glob.glob(os.path.join(pdir, 'saida-grupo*.jsonl'))) + [os.path.join(pdir, 'ajustes.jsonl')]:
    if os.path.exists(f):
        for l in open(f):
            if l.strip():
                r = json.loads(l); proc[r['id']] = r
deg = {}
dp = os.path.join(src, 'degraus', 'consolidado.jsonl')
if os.path.exists(dp):
    for l in open(dp):
        if l.strip():
            r = json.loads(l); deg[r['id']] = r
RUIM = re.compile(r'google\.[a-z.]+/(url|search)|bing\.com/(ck|search)|duckduckgo|/search\?|\.\.\.|…|t\.co/|bit\.ly')
def url_ok(u):
    return isinstance(u, str) and u.startswith('http') and not RUIM.search(u)
problemas = Counter()
casos = []
for c in base['casos']:
    fi = fichas.get(c['id'], {})
    afs = sorted(aud.get(c['id'], []), key=lambda r: r.get('n') or 0)
    for a in afs:
        fs = []
        for fo in a.get('fontes') or []:
            if url_ok(fo.get('url')): fs.append(fo)
            else: problemas['fonte de auditoria sem URL válida'] += 1
        a['fontes'] = fs
    prim = [p for p in fi.get('fontes_primarias') or [] if url_ok(p.get('url'))]
    problemas['fonte primária descartada'] += len(fi.get('fontes_primarias') or []) - len(prim)
    vit = [v for v in fi.get('vitimas') or [] if v]
    cls = Counter(a['classificacao'] for a in afs)
    tot = sum(cls.values())
    ai, ar = fi.get('ano_inicio'), fi.get('ano_revelacao')
    defas = ar - ai if isinstance(ai, int) and isinstance(ar, int) and ar >= ai else None
    rec = fi.get('reconhecimento') or {}
    pr = proc.get(c['id'], {})
    abertos = [{k: p.get(k) for k in ('tipo','descricao','onde','desde','proximo_marco','pode_mudar','fonte')}
               for p in pr.get('processos') or [] if url_ok((p.get('fonte') or {}).get('url'))] if pr.get('status') == 'sim' else []
    casos.append({
        'id': c['id'], 'titulo': c['titulo'], 'pais_periodo': c['pais_periodo'],
        'categoria': c['categoria'], 'conjunto': c['conjunto'], 'ambiente': c['ambiente'],
        'contraexemplo': c['contraexemplo'], 'ja_publicado': c['ja_publicado'],
        'nota_mapa': c['nota_mapa'], 'nota_enquadramento': c.get('nota_enquadramento'), 'marca': c.get('marca'), 'resumo': fi.get('resumo'),
        'ano_inicio': ai, 'ano_fim': fi.get('ano_fim'), 'ano_revelacao': ar, 'defasagem': defas,
        'canal_revelacao': fi.get('canal_revelacao') or [], 'quem_revelou': fi.get('quem_revelou') or [],
        'destino_denunciante': fi.get('destino_denunciante'), 'destino_nota': fi.get('destino_nota'),
        'reconhecimento': rec if rec else None, 'arquivos': fi.get('arquivos'),
        'vitimas': vit, 'fontes_primarias': prim, 'imagem_commons': fi.get('imagem_commons') if url_ok(fi.get('imagem_commons')) else None,
        'afirmacoes': [{k: a.get(k) for k in ('n','tipo','afirmacao','classificacao','o_que_dizem','trecho','fontes','ajuste','pendente','conferencia')} for a in afs],
        'em_andamento': abertos or None,
        'degraus': {k: (lambda dd: {'valor': dd.get(k), 'nota': dd.get(k + '_nota'), 'fonte': dd.get(k + '_fonte') if url_ok((dd.get(k + '_fonte') or {}).get('url')) else None, **({'onde': dd.get('julgar_onde')} if k == 'julgar' else {'falar_sem_medo': dd.get('falar_sem_medo')})})(deg.get(c['id'], {})) for k in ('julgar', 'lembrar')} if c['id'] in deg else None,
        'auditoria': dict(cls), 'verificabilidade': round(cls.get('SUPORTADO', 0) / tot, 3) if tot else None,
    })
conj = base['conjuntos']
json.dump({'gerado_em': '2026-12-21', 'casos': casos, 'conjuntos': conj}, open(out, 'w'), ensure_ascii=False, separators=(',', ':'))
print(len(casos), 'casos;', sum(len(c['afirmacoes']) for c in casos), 'afirmações;', dict(problemas))
print('em andamento:', sum(bool(c['em_andamento']) for c in casos))
print('sem ficha:', [c['id'] for c in casos if not c['resumo']])
print('defasagem conhecida:', sum(c['defasagem'] is not None for c in casos))
print(Counter(a['classificacao'] for c in casos for a in c['afirmacoes']))
