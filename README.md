# O que cada regime deixa saber

Biblioteca interativa de casos do Projeto Villa. Compara 151 crimes de Estado pelo que aconteceu depois deles: quem conseguiu revelar, o que aconteceu com quem denunciou, se houve reconhecimento oficial e em que estado estão os arquivos. Cada afirmação foi auditada contra fontes, com trecho literal e link.

## Como o site é feito
- `index.html` traz HTML, CSS e JavaScript puros, sem build. Os dados vêm de `data/casos.json`.
- `data/casos.json` é gerado a partir de `dados-trabalho/` com `python3 -I tools/montar-dados.py dados-trabalho data/casos.json`. Para corrigir um caso, mude o arquivo em `dados-trabalho/` e gere de novo.
- O visual segue o sistema do Villa (tokens em `assets/tokens.css`, fontes em `fonts/`).
- Para testar, sirva a pasta (`python3 -m http.server`) e abra no navegador, porque o `fetch` dos dados não funciona em `file://`.

## Índice de Memória Aberta
- Dá a cada caso uma nota em quatro degraus (Saber, Julgar, Reparar, Lembrar) e compara essa nota com o regime do Estado responsável. As regras estão em `docs/livro-de-codigos.md`, e os quatro degraus na seção 8.
- `codificacao/` guarda a codificação dos casos, com fonte e trecho, a dupla codificação e os processos ainda em andamento.
- `dados-regime/` guarda as séries do V-Dem 16 e do Freedom House (em `fontes/`) e as tabelas geradas por `tools/regime.py`, `tools/regime-por-caso.py` e `tools/indice.py`. O EIU ainda não entrou.
- `data/indice.json`, usado pelo site, é gerado por `tools/indice-json.py`.

## Pastas de trabalho
- `dados-trabalho/` traz o mapa (`casos.json`), as fichas e a auditoria por grupo, os processos em andamento, os degraus e os roteiros de cada etapa. `auditoria-correcoes-e-pendencias.csv` lista as correções sugeridas e o que falta conferir em cada caso.
- `artigos/` traz as imagens dos ensaios da série Árvores que deram origem à biblioteca, com um guia por ensaio (posição, legenda, licença e link do original).

## Regras editoriais
- Só entra na ficha o que tem fonte. Campo sem fonte fica vazio.
- Fontes primárias vêm antes de trabalhos acadêmicos, que vêm antes da imprensa. Enciclopédias não contam como confirmação.
- O ambiente de cada caso, os conjuntos comparáveis e os contraexemplos são enquadramento editorial e dependem da aprovação do editor.
