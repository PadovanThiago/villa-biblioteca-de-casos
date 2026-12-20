# Roteiro: processos em andamento (dezembro de 2026)

Você recebe uma lista de casos de crimes de Estado (arquivo grupoN.txt, um caso por linha, com o que a ficha já registra sobre reconhecimento). Para cada caso, descubra se há, em dezembro de 2026, algum processo formal ainda em curso cujo desfecho pode mudar o que se sabe ou o que o Estado reconhece sobre o caso.

## O que conta como processo em andamento
Algo formal, com instituição e etapa identificáveis, ativo nos últimos 3 anos (2024 a 2026) e sem desfecho final:
- `julgamento`: processo penal ou julgamento em curso (inclusive tribunal internacional, jurisdição universal).
- `acao_civil`: ação de indenização ou reparação em tribunal.
- `comissao`: comissão da verdade, inquérito público ou investigação oficial ainda aberta ou com relatório pendente.
- `reparacao`: programa de indenização em execução ou acordo de reparação em negociação ou ratificação.
- `tratado`: tratado ou acordo entre Estados assinado e ainda não ratificado ou não implementado.
- `arquivos`: processo formal de abertura ou desclassificação de arquivos em curso (lei aprovada com prazo, ordem judicial pendente).
- `legislacao`: projeto de lei de reconhecimento ou reparação em tramitação.
- `exumacao`: busca de restos mortais ou identificação de vítimas em curso por órgão oficial.
- `outro`: explique na nota.

Não conta: debate público, pedidos de ONGs sem resposta formal, aniversários, filmes, memoriais já concluídos, processos encerrados há anos. Na dúvida sobre se ainda está ativo, procure a notícia mais recente; se não achar nada desde 2024, marque `nao`.

## Regras de fonte (skill auditoria-de-fontes)
- Cada processo marcado precisa de uma fonte com URL canônica que você abriu e de um trecho literal de até 25 palavras, no idioma original, copiado da página, que mostre que o processo existe e está em curso (ou a data mais recente dele).
- Prefira fonte primária (tribunal, governo, parlamento, comissão), depois imprensa de referência. Wikipedia só para achar a fonte.
- Nada de links de busca, encurtados ou cortados.
- O WebFetch tem teto de cerca de 100 páginas por hora compartilhado com outros agentes. Use WebSearch para a triagem de todos os casos e WebFetch só para confirmar os que parecem ter processo aberto (no máximo uns 15 fetches no total). Se bater no teto, grave o que tiver com `"status": "nao_pesquisado"`.
- Não encontrar nada é `nao`, com nota curta do que buscou. Nunca invente um processo.

## Saída
Uma linha JSON por caso, todos os casos da lista, no arquivo indicado:

{"id": "...", "status": "sim" | "nao" | "incerto" | "nao_pesquisado", "processos": [{"tipo": "...", "descricao": "frase curta em português do que está em curso", "onde": "instituição e país", "desde": 2024, "proximo_marco": "o que se espera e quando, se houver data", "pode_mudar": "reconhecimento" | "arquivos" | "seguranca" | "revelacao", "fonte": {"url": "...", "trecho": "...", "acesso": "20/12/2026"}}], "nota": "..."}

`processos` vazio quando `status` for `nao`. `pode_mudar` diz qual dimensão do índice o desfecho pode alterar (reconhecimento é a mais comum). Use `incerto` quando houver indício sem confirmação; explique na nota.

Escreva as descrições e notas em português corrido, sem travessões e sem dois-pontos como recurso de estilo.
