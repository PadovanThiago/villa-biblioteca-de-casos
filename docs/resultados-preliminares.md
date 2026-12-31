# Índice de Memória Aberta: resultados preliminares

> Estes números são da primeira versão do índice, com quatro dimensões. Desde 21/12/2026 o site usa a versão em quatro degraus, descrita na seção 8 do livro de códigos.

20/12/2026. Livro de códigos versão 0.4. Regime medido por V-Dem 16 e Freedom House; o EIU ainda não entrou.

## Cobertura

146 dos 151 casos têm nota (três ou quatro dimensões preenchidas). Ficam de fora quatro casos com só duas dimensões e o Pegasus, que não tem um Estado responsável único.

## Índice por ambiente

| Ambiente | Casos | Mediana | Primeiro e terceiro quartis |
|---|---|---|---|
| Democracia expôs | 61 | 75 | 65 a 88 |
| Abriu-se | 37 | 67 | 50 a 88 |
| Fechou-se de novo | 25 | 25 | 6 a 56 |
| Seguiu fechado | 33 | 17 | 0 a 29 |

## Índice contra o regime medido de fora

A correlação de Spearman entre o índice do caso e o regime do Estado responsável é de 0,56 no ano do crime, 0,70 no ano da revelação e 0,70 em 2025. Sem Brasil e África do Sul, os valores ficam em 0,56, 0,72 e 0,71, ou seja, o resultado não depende desses dois países.

O regime em 2025 explica mais do que o regime na época do crime. Democracias também cometeram crimes graves. O que separa os regimes é o que acontece depois.

## Tempo até o reconhecimento pleno

Curvas de Kaplan-Meier do tempo entre o início do crime e um reconhecimento pleno (desculpas, lei, indenização ou sentença), com os casos ainda sem reconhecimento tratados como censurados.

| Regime do Estado responsável em 2025 | Casos | Com reconhecimento pleno | Probabilidade em 25 anos | Em 50 anos |
|---|---|---|---|---|
| Terço inferior (fechado) | 65 | 6 | 5% | 8% |
| Terço intermediário | 13 | 6 | 23% | 46% |
| Terço superior (democracia) | 73 | 41 | 15% | 36% |

Pelo regime da época do crime, as curvas quase não se separam (26% e 28% em 50 anos para os terços inferior e superior). O grupo intermediário é pequeno e instável.

## Robustez

- Com 1.000 sorteios de pesos, a correlação com o regime de 2025 fica entre 0,64 e 0,72 (percentis 5 e 95).
- Sem a dimensão de revelação interna, que é a mais próxima da definição dos ambientes, a correlação continua em 0,71. O índice não é circular.
- Sem cada uma das outras dimensões, fica entre 0,65 e 0,68.

## Dupla codificação

Um segundo codificador independente refez 40 casos sorteados. O kappa de Cohen foi 0,77 em revelação, 0,65 em reconhecimento e 0,82 em arquivos. Na segurança de quem revelou ficou em 0,40, abaixo do limite de 0,6. A regra foi reescrita (versão 0.4) e a dimensão recodificada às cegas deu 0,47, com 84% de concordância bruta. O kappa baixo vem em parte de a maioria dos casos ter nota 1, o que derruba o kappa mesmo com concordância alta. As cinco discordâncias restantes foram arbitradas e registradas em `codificacao/preenchimento-v1.jsonl`. Esta é a dimensão mais frágil do índice, e o site deve dizer isso.

## Pendências

- Incluir o EIU quando houver o relatório.
- Conferir os trechos que os agentes marcaram como recorte curto ou resumo (lista nas notas de `codificacao/preenchimento-v1.jsonl`).
- Decidir os casos em que quem revelou não é do país responsável (Herero e Nama, Maralinga), que hoje têm nota de segurança.
