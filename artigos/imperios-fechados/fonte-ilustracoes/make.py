import sys, os
D = sys.argv[1]
DATA = "16.XII.2026"
def page(title, sub, body, fonte, extra_css=""):
    return f"""<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="base.css"><style>{extra_css}</style></head><body><div class="pg">
<div class="top"><span class="rot"><img src="naipe-arvore.svg">Árvores · Conhecimento</span><span class="data">{DATA}</span></div>
<h1>{title}</h1><div class="sub">{sub}</div>
{body}
<div class="foot"><span class="fonte">Fonte · {fonte}</span><img src="villa-wordmark.svg"></div></div></body></html>"""

# 1. Água salgada
def lista(rows):
    return "".join(f'<div class="row"><span class="pais">{a}</span><span class="dest">{b}</span></div>' for a,b in rows)
css1 = """
.col{position:absolute;top:330px;width:830px}
.c1{left:107px}.c2{left:1063px}
.col .lab{padding-bottom:18px;border-bottom:2px solid var(--linha)}
.diag{height:170px;position:relative;margin:30px 0 6px}
.sq{position:absolute;top:10px;width:120px;height:120px}
.cap{position:absolute;top:142px;font:400 18px/22px 'Courier Prime',monospace;letter-spacing:1.5px;text-transform:uppercase;color:var(--suave);text-align:center}
.row{display:flex;justify-content:space-between;align-items:baseline;padding:10px 0;border-bottom:1px solid var(--linha)}
.pais{font:700 25px/30px Archivo,sans-serif}
.dest{font:400 27px/32px Newsreader,serif}
.quote{position:absolute;left:107px;right:107px;top:902px;font:italic 400 27px/36px Newsreader,serif;color:var(--suave)}
.quote b{font:700 18px/22px Archivo,sans-serif;letter-spacing:2.6px;text-transform:uppercase;font-style:normal;color:var(--tinta);margin-right:14px}
"""
waves = "".join(f'<path d="M0 {y} q 25 -12 50 0 t 50 0 t 50 0 t 50 0 t 50 0 t 50 0" fill="none" stroke="#c19440" stroke-width="3"/>' for y in (40,75,110))
body1 = f"""
<div class="col c1"><div class="lab" style="color:var(--verde)">Impérios marítimos · entravam no mapa colonial</div>
<div class="diag">
 <div class="sq" style="left:0;background:var(--tinta)"></div><div class="cap" style="left:0;width:120px">metrópole</div>
 <svg style="position:absolute;left:150px;top:10px" width="300" height="120"><rect width="300" height="120" fill="#e8dcc6"/>{waves}</svg>
 <div class="cap" style="left:150px;width:300px">oceano</div>
 <div class="sq" style="left:480px;background:var(--verde)"></div><div class="cap" style="left:470px;width:140px">colônia</div>
</div>
{lista([("Reino Unido","Índia · Quênia"),("França","Argélia"),("Bélgica","Congo"),("Holanda","Indonésia"),("Portugal","Angola · Moçambique · Guiné-Bissau")])}
</div>
<div class="col c2"><div class="lab">Impérios terrestres · sumiam do mapa colonial</div>
<div class="diag">
 <div class="sq" style="left:0;background:var(--tinta)"></div><div class="cap" style="left:0;width:120px">capital</div>
 <div class="sq" style="left:120px;width:330px;background:repeating-linear-gradient(135deg,#1e1a16 0 3px,transparent 3px 16px);border:3px solid var(--tinta)"></div>
 <div class="cap" style="left:120px;width:330px">"província interna"</div>
</div>
{lista([("Rússia","Cáucaso · Crimeia"),("China","Xinjiang · Tibete"),("Império Otomano","Armênios"),("",""),("","")]).replace('<div class="row"><span class="pais"></span><span class="dest"></span></div>','<div class="row" style="border-color:transparent"><span class="dest">&nbsp;</span></div>')}
</div>
<div class="quote"><b>Critério da ONU, 1960</b>“território geograficamente separado e étnica ou culturalmente distinto do país que o administra”</div>
"""
open(f"{D}/1-agua-salgada.html","w").write(page("O mapa colonial só via o império que cruzava o mar","O critério adotado pela ONU em 1960 e os impérios discutidos neste ensaio",body1,"ONU, Resolução 1541 (XV) da Assembleia Geral, 1960, Princípio IV",css1))

# 2. Meio século de porões abertos
dec = [("Anos 1970",[("1971","EUA","Suprema Corte libera os Pentagon Papers"),("1975","EUA","Comissão Church expõe a CIA")]),
       ("Anos 1980",[("1988","EUA","Desculpas e indenização a nipo-americanos")]),
       ("Anos 1990",[("1995","França","Responsabilidade do Estado sob Vichy")]),
       ("Anos 2000",[("2008","Canadá","Comissão da Verdade das escolas residenciais")]),
       ("Anos 2010",[("2011","Reino Unido","Abertos os arquivos de Hanslope Park"),("2013","Reino Unido","Pesar e indenização a 5.228 quenianos"),("2018","França","Tortura sistemática na Argélia")]),
       ("Anos 2020",[("2020","Bélgica","Carta do rei Philippe ao Congo"),("2021","Alemanha","Reconhece o genocídio herero e nama"),("2022","Holanda","Desculpas pela guerra na Indonésia")])]
css2 = """
.grid{position:absolute;left:107px;right:107px;top:300px;height:580px;display:grid;grid-template-columns:repeat(6,1fr);gap:34px}
.dc{display:flex;flex-direction:column;justify-content:flex-end;border-bottom:3px solid var(--tinta);padding-bottom:18px;position:relative}
.ev{border-top:6px solid var(--verde);padding:12px 0 22px}
.ev .y{font:700 19px/22px 'Courier Prime',monospace;letter-spacing:1.5px;color:var(--verde)}
.ev .p{font:700 22px/28px Archivo,sans-serif;margin-top:6px}
.ev .t{font:400 23px/29px Newsreader,serif;color:var(--suave);margin-top:2px}
.dn{position:absolute;bottom:-46px;left:0;font:700 19px/22px Archivo,sans-serif;letter-spacing:2.6px;text-transform:uppercase}
"""
cols = "".join('<div class="dc">'+"".join(f'<div class="ev"><div class="y">{y}</div><div class="p">{p}</div><div class="t">{t}</div></div>' for y,p,t in evs)+f'<div class="dn">{d}</div></div>' for d,evs in dec)
body2 = f'<div class="grid">{cols}</div>'
open(f"{D}/2-poroes-abertos.html","w").write(page("Meio século de crimes de Estado expostos","Reconhecimentos oficiais arrancados por imprensa, tribunais, parlamentos e historiadores",body2,"Arquivos Nacionais dos EUA e do Reino Unido, Élysée, NCTR, Auswärtiges Amt, KITLV e BBC",css2))

# 3. Três povos
css3 = """
.cols{position:absolute;left:107px;right:107px;top:320px;display:grid;grid-template-columns:repeat(3,1fr)}
.c{padding:0 56px;border-left:2px solid var(--linha)}
.c:first-child{padding-left:0;border-left:none}.c:last-child{padding-right:0}
.bar{width:72px;height:6px;background:var(--tinta);margin-bottom:28px}
.nm{font:500 46px/52px Newsreader,serif;font-variation-settings:"opsz" 48}
.k{margin-top:10px}
.n{margin-top:50px}
.d{font:italic 400 27px/36px Newsreader,serif;color:var(--suave);margin-top:16px;min-height:72px}
.h{margin-top:40px;padding-top:26px;border-top:2px solid var(--linha)}
.h .lab{font-size:18px;color:var(--suave)}
.h p{font:400 27px/37px Newsreader,serif;margin-top:10px}
"""
povos=[("Tártaros da Crimeia","Rússia · 1944","190 mil","deportados em três dias em vagões de gado para a Ásia Central","Mejlis proibido como extremista em 2016 e Memorial fechado em 2021"),
       ("Uigures","China · desde 2017","+1 milhão","de uigures e outros muçulmanos passaram pelos campos de Xinjiang","Ilham Tohti em prisão perpétua desde 2014 e Rahile Dawut condenada em 2018"),
       ("Armênios","Império Otomano · 1915–1916","1 a 1,5 mi","mortos em marchas forçadas pelo deserto e massacres sistemáticos","Artigo 301 contra quem fala de 1915 e Hrant Dink assassinado em 2007")]
body3 = '<div class="cols">'+"".join(f'<div class="c"><div class="bar"></div><div class="nm">{a}</div><div class="mono k">{b}</div><div class="big n">{c}</div><div class="d">{d}</div><div class="h"><div class="lab">Quem lembra hoje</div><p>{e}</p></div></div>' for a,b,c,d,e in povos)+'</div>'
open(f"{D}/3-tres-povos.html","w").write(page("Três povos, três memórias proibidas","A escala do crime e o que acontece hoje com quem tenta lembrá-lo",body3,"Wilson Center, ICIJ, ONU (2022), USHMM, Dui Hua e Corte Europeia de Direitos Humanos",css3))

# 4. Destinos opostos
css4 = """
.half{position:absolute;top:322px;width:850px}
.h1{left:107px}.h2{left:1043px}
.hd{padding:16px 22px;font:700 20px/24px Archivo,sans-serif;letter-spacing:3px;text-transform:uppercase;color:var(--papel)}
.r{display:flex;justify-content:space-between;align-items:center;gap:20px;padding:28px 0;border-bottom:1px solid var(--linha)}
.r .w{font:500 30px/36px Newsreader,serif}
.r .x{font:italic 400 23px/30px Newsreader,serif;color:var(--suave);margin-top:2px}
.r .o{font:700 34px/1 Archivo,sans-serif;text-align:right;white-space:nowrap}
.r .o small{display:block;font:700 17px/20px 'Courier Prime',monospace;letter-spacing:1.5px;margin-top:8px;color:var(--suave)}
"""
ab=[("Idosos quenianos do Mau Mau","processaram o governo britânico em Londres","Indenizados","2013"),
    ("Jornais americanos","publicaram os Pentagon Papers contra a Casa Branca","Publicaram","1971"),
    ("Yoshimi Yoshiaki","achou nos arquivos oficiais as provas da escravidão sexual","Provou","1992"),
    ("Saburō Ienaga","processou o governo japonês por 32 anos","Em liberdade","1965–1997")]
fe=[("Ilham Tohti","defendia a autonomia uigur prevista na lei chinesa","Perpétua","2014"),
    ("Rahile Dawut","estudava as tradições e o folclore uigur","Perpétua","2018"),
    ("Hrant Dink","escrevia sobre 1915 e a reconciliação","Assassinado","2007"),
    ("Osman Kavala","apoiava projetos sobre a memória armênia","Perpétua","2022")]
def rows(L,c): return "".join(f'<div class="r"><div><div class="w">{a}</div><div class="x">{b}</div></div><div class="o" style="color:{c}">{o}<small>{y}</small></div></div>' for a,b,o,y in L)
body4 = f'<div class="half h1"><div class="hd" style="background:var(--verde)">Sociedades abertas</div>{rows(ab,"var(--verde)")}</div><div class="half h2"><div class="hd" style="background:var(--tinta)">Impérios fechados</div>{rows(fe,"var(--tinta)")}</div>'
open(f"{D}/4-destinos-opostos.html","w").write(page("O mesmo gesto, destinos opostos","O que aconteceu com quem expôs os crimes do próprio Estado",body4,"Governo britânico, Arquivos Nacionais dos EUA, Stanford SPICE, Dui Hua, Parlamento Europeu e CEDH",css4))

# 0. Capa
capa = f"""<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="base.css"><style>
html,body{{width:2000px;height:1000px}}
.l{{position:absolute;left:120px;top:0;width:990px;height:1000px}}
.l .rot{{position:absolute;top:106px}}
.l h2{{position:absolute;top:255px;font:500 76px/84px Newsreader,serif;font-variation-settings:"opsz" 72;letter-spacing:-.8px;width:990px}}
.l .wm{{position:absolute;top:862px;height:45px}}
.l .ed{{position:absolute;top:882px;right:0;font:700 19px/22px 'Courier Prime',monospace;letter-spacing:2.4px;color:var(--violeta)}}
</style></head><body>
<svg style="position:absolute;inset:0" width="2000" height="1000">
<rect x="1200" y="0" width="533" height="1000" fill="#c19440"/>
<g fill="#415e3a"><rect x="1273" y="147" width="87" height="280"/><rect x="1423" y="147" width="87" height="280"/><rect x="1573" y="147" width="87" height="280"/></g>
<g fill="#1e1a16"><rect x="1273" y="573" width="87" height="280"/><rect x="1423" y="573" width="87" height="280"/><rect x="1573" y="573" width="87" height="280"/></g>
<rect x="1733" y="0" width="267" height="600" fill="#1e1a16"/><rect x="1733" y="600" width="267" height="400" fill="#e8dcc6"/>
<line x1="1733" y1="800" x2="2000" y2="800" stroke="#cdbfa6" stroke-width="2"/></svg>
<div class="l"><span class="rot"><img src="naipe-arvore.svg">Árvores · Conhecimento</span>
<h2>Por que ouvimos tanto sobre o colonialismo ocidental e tão pouco sobre os impérios fechados</h2>
<img class="wm" src="villa-wordmark.svg"><span class="ed">ÁRVORES · 2 &nbsp;· &nbsp;{DATA}</span></div></body></html>"""
open(f"{D}/0-capa.html","w").write(capa)

# 5. Ienaga
css5 = """
.big5{position:absolute;left:107px;top:318px;display:flex;align-items:baseline;gap:28px}
.big5 .big{color:var(--verde)}
.big5 span.it{font:italic 400 30px/38px Newsreader,serif}
.axis{position:absolute;left:107px;right:107px;top:600px;height:70px;background:var(--verde);display:flex;align-items:center;justify-content:center}.axis span{font:700 22px/24px Archivo,sans-serif;letter-spacing:3.2px;text-transform:uppercase;color:var(--papel)}
.tick{position:absolute;width:2px;background:var(--tinta)}
.mk{position:absolute;width:300px}
.mk .y{font:700 20px/24px 'Courier Prime',monospace;letter-spacing:1.5px}
.mk .t{font:400 25px/32px Newsreader,serif;margin-top:6px}
.mk .lab{font-size:17px;margin-top:4px}
.dot{position:absolute;width:22px;height:22px;border-radius:50%;top:640px;margin-left:-11px}
"""
x0,x1,y0,y1=107,1893,1965,1997
X=lambda y: x0+(y-y0)/(y1-y0)*(x1-x0)
# (ano, texto, lado, cor, left do rótulo, alinhamento)
ev5=[(1965,"Primeira ação de Ienaga contra a censura do Ministério da Educação","up","var(--verde)",107,"left"),
     (1967,"Segunda ação, sobre os mitos de fundação e a guerra","down","var(--verde)",199,"left"),
     (1992,"Yoshimi Yoshiaki acha nos arquivos oficiais as provas da escravidão sexual","up","var(--ocretx)",1250,"right"),
     (1993,"Governo japonês reconhece o envolvimento militar (Declaração Kono)","down","var(--ocretx)",1330,"right"),
     (1997,"Suprema Corte encerra o último processo e pede que o governo evite intervir no conteúdo","up","var(--tinta)",1633,"right")]
mk=""
for y,t,pos,c,left,al in ev5:
    x=X(y); w=(1600-1250) if y==1992 else (1690-1330 if y==1993 else (1893-1633 if y==1997 else 330))
    if y==1965: w=380
    if pos=="up":
        mk+=f'<div class="tick" style="left:{x-1}px;top:560px;height:40px;background:{c}"></div><div class="mk" style="left:{left}px;width:{w}px;top:548px;transform:translateY(-100%);text-align:{al}"><div class="y" style="color:{c}">{y}</div><div class="t">{t}</div></div>'
    else:
        mk+=f'<div class="tick" style="left:{x-1}px;top:670px;height:44px;background:{c}"></div><div class="mk" style="left:{left}px;width:{w}px;top:726px;text-align:{al}"><div class="y" style="color:{c}">{y}</div><div class="t">{t}</div></div>'
body5=f'<div class="axis"><span>32 anos de processo, em liberdade</span></div>{mk}'
open(f"{D}/5-ienaga.html","w").write(page("Processar o governo por três décadas, em liberdade","Os processos de Saburō Ienaga contra os cortes em livros escolares no Japão",body5,"Stanford SPICE e Ministério das Relações Exteriores do Japão (Declaração Kono, 1993)",css5))

# 6. Dois erros
css6 = """
.cols6{position:absolute;left:107px;right:107px;top:318px;display:grid;grid-template-columns:1fr 1.15fr 1fr;gap:0}
.k6{padding:34px 40px 44px;border-left:2px solid var(--linha);align-self:start}
.k6:first-child{border-left:none;padding-left:0}.k6:last-child{padding-right:0;border-left:none}
.k6.mid{background:var(--verde);color:var(--papel);border-left:none;padding:34px 44px}
.k6 .bar{width:72px;height:6px;margin-bottom:26px}
.k6 .lab{font-size:18px}
.k6 h3{font:500 44px/50px Newsreader,serif;font-variation-settings:"opsz" 48;margin-top:16px}
.k6 p{font:400 27px/37px Newsreader,serif;margin-top:20px}
.k6 ul{list-style:none;margin-top:18px}
.k6 li{font:400 26px/34px Newsreader,serif;padding:11px 0;border-top:1px solid var(--linha)}
.mid .lab{color:#e8dcc6}.mid p{color:var(--papel)}
"""
body6='''<div class="cols6">
<div class="k6"><div class="bar" style="background:var(--tinta)"></div><div class="lab" style="color:var(--suave)">Primeiro erro</div><h3>Absolver as autocracias</h3><p>Usa as provas abertas pela imprensa, pela Justiça e pelas universidades das democracias para tratar o Ocidente como fonte única da opressão, e poupa quem proíbe qualquer auditoria.</p></div>
<div class="k6 mid"><div class="bar" style="background:var(--ocre)"></div><div class="lab">Postura liberal</div><h3>Indignar-se com o crime e proteger a investigação</h3><p>Mais investigação livre, mais arquivos abertos e mais historiadores seguros, tanto sobre as democracias quanto sobre os impérios fechados.</p></div>
<div class="k6"><div class="bar" style="background:var(--ocre)"></div><div class="lab" style="color:var(--ocretx)">Segundo erro</div><h3>Imitar os autocratas</h3><ul><li>Proibir pesquisas incômodas</li><li>Limpar livros didáticos por decreto</li><li>Cortar verbas de universidades críticas</li><li>Tratar jornalistas e historiadores como inimigos</li></ul></div>
</div>'''
open(f"{D}/6-dois-erros.html","w").write(page("Dois erros opostos e uma saída","Três reações diante das provas de crimes de Estado",body6,"Projeto Villa, a partir do argumento deste ensaio",css6))
