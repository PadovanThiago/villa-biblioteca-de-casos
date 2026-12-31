# Livro de códigos do Índice de Memória Aberta

Versão 0.4, 20/12/2026. Rascunho para revisão de Thiago.

Este documento diz como cada caso da biblioteca recebe a sua nota e como o regime político de cada país é medido. Quem tiver este texto e os dados deve chegar aos mesmos números sem precisar perguntar nada a quem os calculou. Quando uma regra mudar, a versão sobe e a mudança fica registrada no fim.

## 1. O que o índice mede

O índice mede quanto da verdade sobre um crime de Estado chegou ao público por canais do próprio país, com segurança para quem revelou, com reconhecimento oficial e com os documentos abertos. Vai de 0 a 100 por caso. Ele não mede a gravidade do crime nem o número de vítimas.

A data de corte é dezembro de 2026. Um caso é avaliado pelo estado em que está hoje, e não pelo que aconteceu na época do crime.

## 2. As quatro dimensões

Cada dimensão recebe 0, 0,5 ou 1. Sem informação, fica vazia. Nunca se preenche um vazio com zero ou com a média.

### 2.1 Revelação interna

Pergunta: a verdade veio de dentro do país responsável?

| Nota | Regra |
|---|---|
| 1 | A revelação decisiva saiu de imprensa, tribunal, parlamento, comissão, pesquisador, arquivo ou vítimas do próprio país. |
| 0,5 | Houve revelação de dentro e de fora, e as duas pesaram. |
| 0 | A verdade só chegou por governo estrangeiro, imprensa estrangeira, organismo internacional ou exilados. |

O campo atual `canal_revelacao` não separa a imprensa nacional da estrangeira. A rodada de preenchimento acrescenta o campo `origem_revelacao` (`interna`, `mista` ou `externa`), e é dele que a nota sai.

Casos de fronteira. Exilados que publicam de fora contam como externos, mesmo sendo cidadãos do país. Um vazamento de dentro publicado primeiro no exterior conta como misto. Num caso colonial, "dentro" é a metrópole (ver seção 4).

### 2.2 Segurança de quem revelou

Pergunta: o que aconteceu com quem revelou?

| Nota | Valores de `destino_denunciante` |
|---|---|
| 1 | `reconhecido`, `sem_consequencia` |
| 0,5 | `misto`, `processado` |
| 0 | `preso`, `exilado`, `morto` |

Quando várias pessoas revelaram, vale o destino da pessoa ou grupo cuja revelação foi decisiva. Quando não há denunciante individual, vale o destino do grupo ou da instituição do país que revelou (associação de vítimas, redação, comissão). Se a revelação foi só estrangeira, a dimensão fica vazia, porque não houve ninguém de dentro exposto a represália. Quem revelou é quem tornou o fato público, e não quem produziu o dado ou o documento. Se o destino variou ao longo do tempo (perseguido e depois reconhecido), a nota é 0,5 (`misto`), porque a dimensão mede se foi seguro revelar, e a reparação posterior não apaga a represália. Hoje este campo está vazio em 85 dos 151 casos, por isso ele é a prioridade da rodada de preenchimento.

### 2.3 Reconhecimento oficial

Pergunta: o Estado responsável admitiu o que fez?

| Nota | Valores de `reconhecimento.tipo` |
|---|---|
| 1 | `desculpas`, `lei`, `indenizacao`, `sentenca` |
| 0,5 | `comissao`, `memorial`, `parcial` |
| 0 | `nenhum`, `negacao` |

Conta só o Estado responsável ou o seu sucessor legal. Um reconhecimento depois revertido ou contestado pelo próprio Estado vale 0,5. Quando o responsável direto não é o Estado (uma universidade, uma empresa), conta o reconhecimento da instituição responsável, e o Estado entra como segundo responsável só se tiver participado. Desculpas de um governo estrangeiro ou sentença de tribunal internacional sem aceitação do Estado ficam com 0,5 no máximo.

### 2.4 Arquivos

Pergunta: os documentos estão acessíveis?

| Nota | Valores de `arquivos` |
|---|---|
| 1 | `abertos` |
| 0,5 | `parciais` |
| 0 | `lacrados`, `destruidos` |
| vazio | `desconhecido` |

## 3. Como a nota do caso é calculada

A nota do caso é a média das dimensões preenchidas, multiplicada por 100. O caso só entra no índice com pelo menos três das quatro dimensões preenchidas. Os pesos são iguais por padrão, e o site permite que o leitor mude os pesos e veja o resultado.

Para um país, a nota é a mediana dos seus casos, com o intervalo entre o primeiro e o terceiro quartil. Um país só aparece com três casos ou mais. Um caso que envolve dois Estados conta para os dois, cada um com a sua própria codificação.

## 4. Regra colonial

Num crime cometido numa colônia, o Estado responsável é a metrópole, e o regime medido é o da metrópole. O sucessor independente entra como segundo Estado apenas quando ele próprio herdou os arquivos ou a responsabilidade pelo crime.

## 5. Medida do regime

O índice de memória não pode ser explicado pelos quatro ambientes da biblioteca, porque os ambientes já carregam parte do resultado. Por isso o regime de cada país é medido por fontes externas, segundo a decisão de Thiago de 20/12/2026.

### 5.1 Fontes

| Fonte | Variável | Cobertura | Situação |
|---|---|---|---|
| V-Dem, versão 16 | `v2x_libdem` (democracia liberal) | 1789 a 2025 | obtida pelo pacote oficial `vdemdata` |
| Freedom House, Freedom in the World | 14 menos a soma das notas de direitos políticos e liberdades civis (1972 a 2024, planilha oficial); em 2025, a pontuação agregada publicada pela Our World in Data | 1972 a 2025 | obtida |
| EIU Democracy Index | pontuação geral de 0 a 10 | 2006 a 2025 | pendente: a Our World in Data não redistribui (licença da EIU); depende do relatório da EIU |

### 5.2 Composição

1. Para cada fonte e cada ano, a pontuação de cada país vira posição relativa, de 0 (pior do mundo naquele ano) a 1 (melhor). Isso põe as três escalas na mesma régua e neutraliza mudanças de método entre edições.
2. A nota composta do país no ano é a média das posições das fontes disponíveis naquele ano. O dado registra quantas fontes entraram.
3. Antes de 1972 só existe o V-Dem, e o dado sai marcado como fonte única.
4. Os três momentos usados na análise são o ano do crime, o ano da revelação e o ano de 2025. Para o ano do crime, quando ele é anterior a 1972, vale a regra 3.

### 5.3 Divergência entre fontes

Quando a diferença entre a maior e a menor posição relativa de um país num ano passar de 0,20, o dado sai marcado como divergente, e o site mostra as fontes separadas em vez da média.

### 5.4 Cautela com Brasil e África do Sul

Thiago considera que o V-Dem tem chegado a conclusões equivocadas sobre Brasil e África do Sul. Para esses dois países valem três regras.

1. O V-Dem nunca é usado sozinho. Nos anos em que só ele existe (antes de 1972), o caso fica fora das análises que dependem do regime e aparece com a observação "regime não medido".
2. A divergência entre fontes é mostrada sempre, mesmo abaixo do limite de 0,20.
3. Toda análise é rodada também sem esses dois países, e o relatório diz se o resultado muda.

Um exemplo do problema já aparece nos dados. No V-Dem 16, o índice de democracia liberal do Brasil sobe de 0,54 em 2022 para 0,70 em 2025. Em posição relativa, o V-Dem põe o Brasil de 2025 acima de 85% dos países, e o Freedom House acima de 60%. A diferença de 0,25 passa do limite de divergência.

## 6. Validação prevista

- Dupla codificação de 40 casos sorteados, com kappa de Cohen acima de 0,6 em cada dimensão. Abaixo disso, a regra da dimensão é reescrita antes de seguir.
- Sensibilidade aos pesos, com 1.000 sorteios de pesos e o índice recalculado sem cada dimensão.
- Coerência interna, pela correlação entre as dimensões.
- Curvas de sobrevivência do tempo entre o crime e o reconhecimento oficial, por tipo de regime, com os casos ainda sem reconhecimento tratados como censurados.

## 7. Registro de mudanças

- 0.1 (20/12/2026). Primeira versão.
- 0.4 (20/12/2026). A dupla codificação de 40 casos deu kappa 0,77 em revelação, 0,65 em reconhecimento, 0,82 em arquivos e 0,40 em segurança. A regra de segurança foi reescrita (quem revelou é quem tornou público; trajetória com represália vale 0,5) e a de reconhecimento ganhou dois casos de fronteira.
- 0.3 (20/12/2026). Regra para casos sem denunciante individual; primeira codificação de `origem_revelacao` em `codificacao/origem-revelacao-v1.csv`.
- 0.2 (20/12/2026). Fontes do Freedom House definidas; script `tools/regime.py` gera `dados-regime/regime.csv`.

## 8. Versão 2 · quatro degraus (21/12/2026)

A pedido de Thiago, o índice passou a usar quatro degraus inspirados nos Princípios da ONU contra a impunidade (E/CN.4/2005/102/Add.1) e no relatório A/HRC/45/45, que trata a memória como quinto pilar.

- **Saber**: média de revelação interna e arquivos (versão 1).
- **Julgar**: 1 se algum agente do Estado responsável foi condenado por tribunal do próprio Estado ou sucessor (híbridos nacionais contam); 0,5 se houve processo sem condenação, condenações só de escalão baixo com mandantes protegidos, ou condenação só no exterior; 0 se nada. Processo no exterior sem condenação vale 0 (regra estrita).
- **Reparar**: o reconhecimento da versão 1.
- **Lembrar**: 1 se há memorial, data, museu ou ensino oficial e falar do caso é seguro; 0,5 se só uma das duas coisas ou memória oficial distorcida; 0 se o tema é censurado ou quem lembra é perseguido.

O índice é a média dos degraus com dado, exigindo três. A segurança de quem revelou sai do índice e fica nos dados. A cor dos pontos no site passa a mostrar só Saber (verde a partir de 0,75, anel vermelho abaixo de 0,25).

Régua de instituições independentes (tools/regime.py com o argumento instituicoes): no V-Dem, média de v2x_rule e v2x_freexp_altinf; no Freedom House, só liberdades civis. A diferença média para a régua de democracia é de 0,03 no regime de hoje.

Codificação de Julgar e Lembrar em codificacao/degraus-v1.jsonl (roteiro em codificacao/degraus-roteiro.md), feita por agentes em quatro rodadas com fonte e trecho literal. Julgar tem dado em 120 casos e Lembrar em 129. Ainda sem dupla codificação.

Achado principal: Julgar não sobe com a independência das instituições. A média é 57 nos países que se abriram, 20 nas democracias antigas e 21 nos regimes fechados, o que bate com a "cascata da justiça" de Sikkink.
