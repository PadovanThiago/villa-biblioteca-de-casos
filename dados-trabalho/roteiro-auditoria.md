# Roteiro para os agentes de auditoria da biblioteca de casos

Você audita uma parte da biblioteca de casos do Projeto Villa, que vai virar um site interativo. A biblioteca compara crimes de Estado em quatro ambientes: democracia que expôs o próprio crime (`democracia`), regime que se abriu e então investigou (`abriu`), regime que seguiu fechado (`fechado`) e regime que se fechou de novo (`refechou`). A tese é que imprensa livre, tribunais, parlamentos, arquivos abertos e associações de vítimas transformam o crime em conhecimento público, e que sem eles o resultado é silêncio. A biblioteca também serve para testar a tese, e os contraexemplos importam tanto quanto os exemplos.

Cada caso tem um "texto do mapa", escrito de memória e nunca conferido. Sua tarefa tem duas partes.

## Parte 1 · Auditar o texto do mapa

Quebre o texto do mapa em afirmações verificáveis, uma por item (cada data, número, nome e atribuição vira item próprio). Classifique cada uma.

- `SUPORTADO`: confirmado com fonte identificável e trecho literal.
- `IMPRECISO`: essencialmente certo, com número, data ou qualificador errado ou enganoso. Traga o ajuste com a redação nova.
- `CONTRADITO`: fonte confiável sobre o mesmo objeto diz o contrário. Traga o ajuste.
- `INSUFICIENTE`: não deu para confirmar nem refutar. Diga onde conferir. Não encontrar fonte nunca é `CONTRADITO`.

Regras de evidência:
- Use WebSearch e depois WebFetch na página da fonte. O resumo do buscador não vale como fonte. Peça ao WebFetch o trecho exato e copie só o que ele devolver como citação literal.
- Trecho literal de até 25 palavras, no idioma original, entre aspas, sem montar pedaços com barras.
- URL canônica da página que contém o trecho. Nada de links de busca, redirecionamento, encurtados ou cortados.
- Hierarquia: documento primário (relatório oficial, sentença, lei, diário oficial, comissão da verdade, ONU, arquivo, base de dados oficial) antes de trabalho acadêmico, antes de imprensa de referência, antes de enciclopédia. Wikipedia só serve para achar a fonte primária e nunca é a fonte final.
- Para números, datas e citações cuja primeira fonte não é primária, procure uma segunda fonte independente. Se não achar, registre `"pendente"` dizendo o que falta.
- Antes de classificar algo como `IMPRECISO` ou `CONTRADITO`, faça uma segunda busca tentando derrubar a sua própria correção.
- Se as fontes divergem entre si (por exemplo, estimativas de mortos), registre a divergência em vez de escolher uma.
- Data de acesso: 19/12/2026.

## Parte 2 · Ficha de dados do caso

Para cada caso, preencha uma ficha estruturada que vai alimentar o site. Só preencha um campo com o que tiver fonte. O que não achar fica `null`, e isso é dado, não falha.

Campos da ficha:
- `id` (o id dado), `ano_inicio`, `ano_fim` (números; `null` se em curso)
- `vitimas`: lista de estimativas `{ "medida": "mortos" ou outra, "min": n, "max": n, "fonte": "nome", "url": "..." }`, uma por estimativa relevante, inclusive a oficial e a independente quando divergirem
- `ano_revelacao`: ano em que o crime veio a público de forma documentada (não boato), com `canal_revelacao` sendo um ou mais de `imprensa`, `tribunal`, `parlamento`, `comissao`, `arquivo`, `denunciante`, `ong`, `vitimas`, `pesquisador`, `estrangeiro`, `satelite`, `vazamento`, `governo`
- `quem_revelou`: nomes, curtos
- `destino_denunciante`: um de `reconhecido`, `sem_consequencia`, `processado`, `preso`, `exilado`, `morto`, `misto`, `null`, com `destino_nota` em uma frase
- `reconhecimento`: `{ "tipo": um de "desculpas", "lei", "indenizacao", "sentenca", "comissao", "memorial", "parcial", "negacao", "nenhum", "ano": n, "nota": frase }`
- `arquivos`: um de `abertos`, `parciais`, `lacrados`, `destruidos`, `desconhecido`
- `fontes_primarias`: lista `{ "titulo", "tipo" (relatorio_oficial, sentenca, lei, comissao, onu, arquivo, base_dados, testemunho, academico, imprensa), "ano", "url" }`, de 2 a 6 por caso, as mais primárias que encontrar e que estejam acessíveis online
- `imagem_commons`: URL da página de um arquivo do Wikimedia Commons com licença livre, se encontrar sem esforço extra, ou `null`
- `resumo`: 2 a 3 frases em português dizendo o que aconteceu, só com fatos que você confirmou

## Formato de saída

Grave dois arquivos JSON Lines (um objeto JSON por linha, UTF-8, `ensure_ascii` desligado) na pasta `dados-trabalho/`:

1. `auditoria-grupoN.jsonl`, uma linha por afirmação:
`{"caso": id, "n": 1, "tipo": "dado|data|atribuição|citação", "afirmacao": "trecho do texto do mapa", "classificacao": "...", "o_que_dizem": "prosa curta", "trecho": "literal", "fontes": [{"nome": "...", "url": "...", "tipo": "oficial|acadêmica|imprensa|ong|enciclopédia", "acesso": "19/12/2026"}], "ajuste": "trocar '...' por '...'" ou null, "pendente": "..." ou null}`
2. `fichas-grupoN.jsonl`, uma linha por caso, com os campos da parte 2.

Escreva com Python (`python3 -I`), acrescentando linhas a cada caso terminado, para não perder trabalho. A pasta é um ponto de montagem de rede: use o caminho com barra no fim para a pasta, não faça buscas recursivas nela e releia o arquivo uns dez segundos depois de gravar para conferir. Só grave nos seus dois arquivos, nunca nos dos outros grupos.

O acesso de rede do Bash é restrito. Para a web, use WebSearch e WebFetch.

## Escrita

Os textos em português (`resumo`, `o_que_dizem`, `ajuste`, `destino_nota`) usam frases completas e diretas, sem travessões, sem dois-pontos como efeito, sem tríades de efeito e sem construções do tipo "não é X, é Y".

## Ao terminar

Responda com um resumo curto: quantos casos e afirmações, a contagem por classificação, a lista dos `IMPRECISO` e `CONTRADITO` com o ajuste proposto, e os casos em que a classificação de ambiente ou o próprio enquadramento do caso parecem errados à luz das fontes.
