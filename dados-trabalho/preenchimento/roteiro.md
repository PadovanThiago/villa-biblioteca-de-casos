# Roteiro do preenchimento dirigido (Índice de Memória Aberta)

Você recebe uma lista de casos de crimes de Estado (arquivo grupoN.txt). Para cada caso, pesquise só os campos marcados em "precisa" e grave uma linha JSON por caso no arquivo de saída indicado.

## Campos

**destino** (destino de quem revelou, estado em dezembro de 2026). Valores: `reconhecido`, `sem_consequencia`, `misto`, `processado`, `preso`, `exilado`, `morto`, ou `vazio`.
- Vale o destino da pessoa ou grupo do próprio país responsável cuja revelação foi decisiva.
- Sem denunciante individual, vale o destino do grupo ou instituição do país que revelou (associação de vítimas, redação, comissão oficial). Uma comissão oficial que publicou sem represália é `sem_consequencia`; quem foi premiado ou homenageado oficialmente é `reconhecido`.
- Se o destino mudou ao longo do tempo (perseguido na ditadura, reconhecido depois), use `misto` e conte a trajetória na nota.
- Use `vazio` só quando a revelação foi inteiramente estrangeira ou não houver informação. Não encontrar fonte é `vazio`, nunca um valor chutado.

**arquivos** (documentos do Estado responsável sobre o caso). Valores: `abertos`, `parciais`, `lacrados`, `destruidos`, `desconhecido`.
- `abertos`: a documentação central está acessível a pesquisadores ou ao público.
- `parciais`: parte aberta, parte classificada ou de acesso restrito.
- `lacrados`: classificados ou inacessíveis. `destruidos`: destruição documentada.

## Regras de fonte (skill auditoria-de-fontes)
- Cada valor precisa de uma fonte com URL canônica que você abriu e de um trecho literal de até 25 palavras, no idioma original, copiado da página.
- Prefira fonte primária (relatório oficial, sentença, arquivo nacional), depois acadêmica, depois imprensa de referência. Wikipedia só para achar a fonte, nunca como fonte final.
- Nada de links de busca, encurtados ou cortados.
- WebFetch tem teto de páginas por hora compartilhado com outros agentes. Se bater no teto, grave o que tiver e marque o restante como `vazio` com nota "não pesquisado por limite".

## Saída
Uma linha por caso, em JSON:

{"id": "...", "destino": "...", "destino_nota": "frase curta em português", "destino_fonte": {"url": "...", "trecho": "..."}, "arquivos": "...", "arquivos_nota": "...", "arquivos_fonte": {"url": "...", "trecho": "..."}, "acesso": "20/12/2026"}

Omita os campos que o caso não "precisa". Escreva as notas em português corrido, sem travessões.
