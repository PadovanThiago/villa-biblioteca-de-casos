# Roteiro: degraus Julgar e Lembrar (dezembro de 2026)

Você recebe uma lista de crimes de Estado (grupoN.txt, um caso por linha). Para cada caso, codifique dois degraus do índice, situação em dezembro de 2026. O Estado responsável é o que cometeu o crime (no caso colonial, a metrópole; no caso soviético, a Rússia como sucessora, salvo se o crime for julgado por outra república sucessora, o que conta como "fora").

Base conceitual: Princípios da ONU contra a impunidade (2005) e relatório A/HRC/45/45 sobre memória. Ponto de partida útil para julgamentos de 1970 a 2020: base TJET (Transitional Justice Evaluation Tools, Harvard, https://www.tjet.org), mas confirme na fonte original.

## julgar (0, 0.5, 1 ou null)
Algum agente do Estado responsável foi julgado pelo crime?
- `1`: pelo menos um responsável condenado por tribunal do próprio Estado responsável ou do seu sucessor (tribunal híbrido inserido no sistema nacional, como as Câmaras Extraordinárias do Camboja, conta aqui). Também 1 quando houve tribunal internacional E o próprio Estado depois julgou agentes (Alemanha).
- `0.5`: processo aberto no próprio Estado sem condenação até hoje; condenações só simbólicas de escalão baixo enquanto os mandantes foram protegidos por lei; ou condenação só em tribunal estrangeiro ou internacional (Haia, jurisdição universal).
- `0`: nenhum processo, anistia que bloqueou tudo, ou o Estado nega e não investiga.
- `null`: não se aplica (ex.: crime atribuído a pessoa jurídica sem agente estatal identificável) ou sem informação; explique.
Campo extra `julgar_onde`: "proprio", "fora", "ambos" ou "nenhum".

## lembrar (0, 0.5, 1 ou null)
O Estado responsável permite e promove a memória do caso hoje?
- `1`: há memorial, data oficial, ensino escolar ou museu público reconhecendo o crime E falar ou pesquisar sobre o caso não traz punição.
- `0.5`: só uma das duas coisas (memorial oficial mas grupos de memória perseguidos; ou memória livre na sociedade civil sem nenhum gesto oficial), ou memória oficial distorcida (nega a autoria do Estado).
- `0`: o tema é censurado, criminalizado ou quem o lembra é perseguido (prisões, organizações fechadas, como o Memorial na Rússia).
- `null`: sem informação suficiente.
Campo extra `falar_sem_medo`: true/false/null (pesquisar e lembrar o caso no país é seguro hoje?).

## Regras de fonte (skill auditoria-de-fontes)
- Cada valor precisa de uma fonte com URL canônica que você abriu e um trecho literal de até 25 palavras, no idioma original, copiado da página.
- Prefira fonte primária (sentença, tribunal, governo, museu oficial), depois acadêmica, depois imprensa de referência. Wikipedia só para achar a fonte.
- Nada de links de busca, encurtados ou cortados.
- O WebFetch tem teto de cerca de 100 páginas por hora compartilhado com outros 5 agentes. Use WebSearch para triagem e WebFetch só para pegar o trecho literal (no máximo uns 18 fetches no total). Quando o resultado da busca já traz trecho literal de uma página canônica, pode usá-lo. Se bater no teto, grave `null` com nota "não pesquisado por limite".
- Não encontrar é `null`, nunca um valor chutado.

## Saída
Uma linha JSON por caso, todos os casos da lista:

{"id": "...", "julgar": 1, "julgar_onde": "proprio", "julgar_nota": "frase curta em português", "julgar_fonte": {"url": "...", "trecho": "..."}, "lembrar": 0.5, "falar_sem_medo": true, "lembrar_nota": "...", "lembrar_fonte": {"url": "...", "trecho": "..."}, "acesso": "21/12/2026"}

Notas em português corrido, sem travessões e sem dois-pontos como recurso de estilo.
