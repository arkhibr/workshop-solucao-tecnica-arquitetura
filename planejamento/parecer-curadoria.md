# Parecer de curadoria

Curadoria do workshop, feita pelo `wksp-curador`. A primeira parte trata da sessão 2 (estágio 12, ARKH-24), conferida sobre o commit `0fc1c6a` do ramo `wksp/ARKH-6`. A partir de "Veredito da sessão 1" ficam os registros da sessão 1, na ordem em que foram feitos.

## Sessão 2 (estágio 12)

**Veredito: pronto para revisão humana.** As 11 páginas da S2 e a página inicial foram conferidas. As citações batem com a bibliografia e com as fontes, nenhum trecho do capítulo anexado foi copiado, não há link quebrado nem informação frágil, e as 23 páginas do `nav` estão com `curadoria: ok`.

### Portões e site publicado

| Verificação | Resultado |
|---|---|
| G1 | ✅ 125 testes |
| G2 | ✅ 21 páginas, 44 imagens, 7 exercícios |
| G3 | ✅ sem avisos |
| G4 | ✅ `revisar_tom.py --estrito`, 0 ocorrências |
| G5 | ✅ 40 links externos, 0 falhas |
| G6 | ✅ |
| G7 | ✅ 23 páginas com hash conferido |
| Anonimização | ✅ |
| Links internos e âncoras no build local | ✅ 23 páginas, 1825 links, 0 erros |
| Site publicado (`0fc1c6a`, `Publicar site` com `success`, `build_type: workflow`, `mkdocs-material-9.7.6`) | ✅ 23 páginas, 1796 links e âncoras, 0 erros |
| Âncoras dos exercícios da S2 citadas em outras páginas | ✅ exercícios 1 (4 links), 2 (4), 3 (5) e 4 (4), todas existentes |

### Citações

- As páginas da S2 citam 18 das 23 fontes. Juntando as duas sessões, toda fonte da bibliografia é citada por pelo menos uma página, e toda citação aponta para uma entrada que existe.
- O campo "Páginas que citam" e a coluna do índice passaram a ser gerados a partir das citações reais e dos nomes do `nav`, para as duas sessões. A S2 deixou de aparecer como "em produção". Brown (2018) é citado só na S1, e a indicação de S2 saiu dessa entrada.
- **Afirmações atribuídas ao livro *The C4 Model* (Brown, 2026), conferidas contra o capítulo 5 anexado:**
  - o diagrama é apresentado por intenção, escopo, conteúdo, utilidade e público;
  - a tecnologia do componente é o *framework* ou a biblioteca;
  - os componentes refletem o estilo do código, seja em camadas, seja porta e adaptador;
  - o nível 3 é opcional, não serve para armazenamentos de dados nem para aplicações muito simples, e vale para aplicações maiores;
  - o exemplo do livro monta o diagrama de componentes fluxo a fluxo.

  O livro diz "Generally not" na pergunta sobre recomendação, mas também que recomenda o diagrama "to most engineering teams as an optional level of detail". A frase do workshop, "não o recomenda para toda equipe", fica entre as duas e foi aceita. Para o capítulo 4 (contêineres), conferi só a estrutura, pelo sumário publicado pela editora.
- **Cópia do PDF:** comparei todas as páginas e todos os SVGs de `docs/` com o texto do capítulo, por sequências de 6 palavras, e não houve coincidência. Os casos da S2 (Reclame Aqui, ativação de rede e contratação de banda larga) são do workshop, e o exemplo do livro não foi reproduzido. O PDF foi baixado numa pasta fora do repositório só para a conferência e apagado em seguida.
- As demais afirmações também conferem com as fontes citadas:
  - a definição de contêiner e de componente e o diagrama de implantação fora do escopo (c4model.com);
  - a definição de tática (Bass, Clements e Kazman);
  - os estados do disjuntor (Fowler, 2014);
  - a integração síncrona e a assíncrona (Hohpe e Woolf);
  - o padrão porta e adaptador (Cockburn).

### Informação frágil

A varredura cobriu as 11 páginas da S2, `docs/index.md` e os SVGs da S2. Fora da coluna Tempo e da linha de soma do roteiro, só apareceram medidas dos cenários ("até 2 minutos", "600 reclamações em uma hora", "até 30 min depois do fim da janela", "20 mil contratações por hora"), que são dados do exercício. As oficinas falam em "o bloco" e em "os minutos finais do bloco", sem número.

### Oficinas depois da R1 (`0fc1c6a`)

`oficina-de-ferramentas.md` e `oficina-de-componentes.md` agora dizem que o bloco comporta a entrega mínima e o experimento C, e que o restante fica para depois da aula. A redação bate com a estimativa do executor e com "Como conduzir". As duas foram conferidas por último, depois do commit do técnico.

### Revisão editorial

Usei o humanizer como lista de conferência no texto da S2, procurando travessões no corpo do texto, contrastes artificiais, inflação e vocabulário de chavão. Não encontrei ocorrências e não fiz correção pontual.

## Veredito da sessão 1

**Pronto para revisão humana.** A varredura final pela regra de informação frágil (revisão 4 da skill) não encontrou dia, data, horário nem total da agenda no texto publicado, e os minutos aparecem só na coluna Tempo do roteiro (veja [Varredura de informação frágil](#informacao-fragil)). As 4 páginas que voltaram a pendente foram conferidas, e as 13 páginas do `nav` estão com `curadoria: ok`. G1 a G7, a anonimização e os links do site publicado estão verdes. As seções que vêm depois da varredura registram as rodadas anteriores, e os números de exercício, tempos e casos citados nelas se referem a versões anteriores do material.

<a id="informacao-fragil"></a>

## Varredura de informação frágil (revisão 4 da skill)

A varredura foi feita sobre o commit `bc640a4`, que é também o commit publicado (execução 46701258944 de `Publicar site`, `success`).

**O que procurei:** dias da semana; datas e meses; horários (`1h51`, `das 10h`); totais por extenso (`120 minutos`, `duas horas`); minutos e horas em qualquer lugar; e palavras de agenda (semana, amanhã, próximo encontro, manhã, tarde, noite). A busca cobriu o Markdown de `docs/`, o texto e o `<desc>` dos 22 SVGs, `mkdocs.yml` e `workshop.toml`. No site publicado, conferi as páginas inicial, da S1, dos exercícios e da oficina.

| Onde apareceu | Classificação | Decisão |
|---|---|---|
| Coluna Tempo do roteiro da S1 e a linha de soma (**111 min**) | Permitido pela regra; a linha de soma é conferida pelo G1 | Fica |
| `docs/index.md`: "dois encontros remotos de cerca de duas horas cada" | Formulação indicada pela própria regra | Fica |
| Dias da semana e horários dentro dos casos e cenários: "Segunda-feira depois de feriado", "Manutenção de terça-feira, das 1h às 5h", "toda terça-feira, das 1h às 5h", "pico de segunda-feira de manhã", "Turno da noite", "Primeira semana de trabalho" | Dados do exercício | Ficam |
| Medidas dos cenários, dos exemplos do FURPS+ e das figuras ("até 2 min", "4 horas", "30 min de treinamento", "99% em 30 min") | Dados do exercício | Ficam |
| Anos nas citações (Grady, 1992; Bass et al., 2021) | Referência bibliográfica | Ficam |
| Pergunta-guia da S1 ("entender amanhã a solução") e visão geral da S2 ("conferir mais tarde") | Uso retórico, não é agenda | Ficam |

**Fora da coluna Tempo:** "Como conduzir" e a oficina falam só em "o tempo do bloco", "nos minutos finais do bloco" e "no tempo do bloco 9", sem número. O título do roteiro é `## Roteiro da sessão`, também no site publicado. Não sobrou "quarta", "sexta", "1h51", "120 min", "20 minutos" nem "fim dos 20" no Markdown nem no HTML publicado.

**Correções pontuais:** nenhuma foi necessária.

**Observação, sem devolução:** "Como conduzir" pede para distribuir o modelo `.drawio` "antes do bloco 5". No roteiro, o bloco 5 é o estudo de caso, e a oficina é o bloco 6. A instrução continua correta, porque o modelo chega antes da oficina, mas fica a dúvida se o número é intencional. Dono: organizador.

**Portões e links no `bc640a4`:** G1 ✅ (113 testes) · G2 ✅ · G3 ✅ · G4 ✅ (`--estrito`, 0 ocorrências) · G5 ✅ (19 links, 0 falhas) · G7 ✅ · anonimização ✅. Links internos e âncoras: 819 no build local e 832 no site publicado, sem erro (`build_type: workflow`, `mkdocs-material-9.7.6`).

**Curadoria:** `docs/index.md`, `sessao-01/index.md`, `exercicios.md` e `oficina-de-ferramentas.md` mudaram só para tirar informação frágil, sem citação nova. Agora estão com `curadoria: ok`.

<a id="revisao-de-links"></a>

## Revisão geral de links (F7-A4)

A revisão foi feita sobre o commit `f438409`, que é também o commit publicado.

| Verificação | Como | Resultado |
|---|---|---|
| Links locais e âncoras no Markdown | G2 (`validate_content.py --all`) | ✅ 11 páginas, 22 imagens, 3 exercícios, sem erro |
| Build sem aviso | G3 (`mkdocs build --strict`) | ✅ nenhum aviso de link ou âncora |
| Links internos e âncoras no HTML construído | Script do curador que percorre `site/` e confere cada `href` e `src` interno contra o arquivo e o `id` de destino | ✅ 13 páginas, 819 links, 0 erros |
| Âncoras de exercício citadas em outras páginas | Levantamento de todo link `exercicios.md#N-...` | ✅ `#1-...` (7 links), `#2-...` (9), `#3-requisitos-de-qualidade-no-formato-do-qaw` (8), todas existentes; nenhum link para o antigo exercício 4 |
| Links externos | G5 (`verificar_links.py`) | ✅ 19 links, 0 falhas, nenhum em `links_ignorados` |
| Site publicado | `build_type` = `workflow`; última execução de `Publicar site` (46651009185, `f438409`) com `success`; meta `generator` = `mkdocs-material-9.7.6`; o mesmo script percorreu https://arkhibr.github.io/workshop-solucao-tecnica-arquitetura/ | ✅ 13 páginas, 832 links e âncoras, 0 erros |

**Endereço antigo:** o endereço do tempo da origem "Deploy from a branch", como `.../docs/sessao-01-c4-e-requisitos/estudo-de-caso.html`, responde 404. A publicação por GitHub Actions usa endereços sem `docs/` e sem `.html` (`.../sessao-01-c4-e-requisitos/estudo-de-caso/`). Nenhuma página do site aponta para o formato antigo, mas um endereço salvo antes da troca de origem não abre mais.

**Correções de link:** nenhuma foi necessária.

## Curadoria das páginas ajustadas em F7-A1 a F7-A3

São 10 páginas: `docs/index.md`, as duas visões gerais de sessão, `exercicios.md`, `espaco-do-problema-e-da-solucao.md`, `modelo-c4-contexto.md`, `requisitos-furps.md`, `cenarios-de-qualidade-qaw.md`, `sintese-e-referencias.md` e `oficina-de-ferramentas.md`.

- As mudanças trocam as referências ao exercício 4, que foi removido, ajustam os tempos do roteiro e ampliam o exercício 3 para seis cenários. Nenhuma citação foi acrescentada ou removida, e as páginas que citam cada fonte continuam as mesmas da bibliografia.
- O roteiro da S1 soma 111 min (5, 10, 15, 15, 10, 20, 10, 6 e 20), igual a `duracao_min`.
- No exercício 3, o pedido E ("+") é tratado como restrição de interface, o que confere com a descrição do "+" em Eeles (2005). A observação sobre segurança em F segundo Eeles foi mantida.
- G4 com `--estrito` deu 0 ocorrências. Usei o humanizer como lista de conferência no texto novo e não fiz correção pontual.

<a id="revisao-apos-solicitante"></a>

## Revisão depois das alterações do solicitante

O solicitante alterou 12 páginas nos commits `2a18f08` a `f56e5aa`. Houve três tipos de mudança: o caso fictício passou a ser o Sistema de Ativação de Rede de uma operadora; os exercícios foram reduzidos a quatro, todos aplicados, com resposta em `??? success`; e entraram figuras SVG nas páginas de conceito, com os diagramas construídos em passos.

**Portões no `f56e5aa`, depois da marcação:** G1 ✅ · G2 ✅ · G3 ✅ sem avisos · G4 ✅ (`--estrito`, 0 ocorrências) · G5 ✅ (19 links, 0 falhas) · G6 ✅ · G7 ✅ · anonimização ✅. Nenhuma página tem marcador proibido.

**Citações:**

- Todas as citações apontam para uma das 10 âncoras da bibliografia, e cada fonte continua citada por pelo menos uma página.
- As páginas que citam cada fonte são as mesmas da rodada anterior, então a lista "Páginas que citam" da bibliografia não mudou. Só a data de conferência foi atualizada.
- As afirmações novas atribuídas a fontes conferem:
  - "segurança em F segundo Eeles", na página do QAW e na resposta do exercício 3;
  - "escalabilidade em P neste workshop", coerente com a observação sobre Eeles em `requisitos-furps.md`;
  - fronteira do sistema "pelo que uma equipe possui e implanta", no exemplo arquitetural e no estudo de caso, conforme a página de sistema de software do c4model.com;
  - rótulo de seta com verbo e objeto, conforme a lista de verificação do c4model.com.
- Os cenários por atributo e os números dos casos são dados ilustrativos dos sistemas do workshop e não dependem de fonte.

**Revisão editorial:** usei o humanizer como lista de conferência no texto novo, procurando travessões, contrastes artificiais, inflação e vocabulário de chavão. Não encontrei ocorrências e não fiz correção pontual.

**Observação, sem devolução:** o estudo de caso monta o diagrama em seis passos, e a seção 3.1 da skill fala em cinco passos para o diagrama de exemplo. O exemplo arquitetural segue os cinco passos. Como o estudo de caso foi aprovado pelo solicitante, deixo a decisão com a revisão humana.

## Portões

| Portão | Resultado | Observação |
|---|---|---|
| G1 | ✅ 111 testes | |
| G2 | ✅ | |
| G3 | ✅ sem avisos | |
| G4 | ✅ `revisar_tom.py --estrito`, 0 ocorrências em `docs/` | Nada a justificar |
| G5 | ✅ 19 links externos, 0 falhas | Nenhum link em `links_ignorados` |
| G6 | ✅ 3 diagramas | Conferido pelo executor na F5 |
| G7 | ✅ | Hash de todas as 13 páginas do `nav` conferido, também depois das devoluções |
| Anonimização | ✅ | |

## Bibliografia contra as citações

Todas as citações das páginas da sessão 1 apontam para uma âncora que existe em `docs/referencia/bibliografia.md`, e as 10 fontes da bibliografia são citadas por pelo menos uma página. Os links externos fora da bibliografia são só o endereço do draw.io no navegador (`docs/index.md` e a oficina), que consta da entrada `drawio-docs`.

Conferi cada afirmação atribuída a uma fonte contra o texto da fonte:

| Fonte | Afirmações conferidas | Resultado |
|---|---|---|
| Jackson (2001) | Requisitos descrevem o mundo do problema e a especificação descreve a máquina | Confere |
| Brown, c4model.com | Sistema em escopo como caixa única; nível 4 gerado por ferramenta; lista de verificação (título, legenda, rótulo com intenção); fronteira do sistema ligada à equipe que constrói, é dona e implanta | Confere com as páginas de abstrações, de código e de lista de verificação |
| Brown (2018) | Quatro níveis de zoom, analogia com mapa, tecnologia nas relações do nível 2 | Confere |
| Barbacci et al. (2003) | Oito etapas do QAW, aplicação antes de a arquitetura estar definida | Confere |
| Bass, Clements e Kazman (2021) | Cenário em seis partes | Confere |
| ISO/IEC 25010 | Interoperabilidade em compatibilidade, tolerância a falhas em confiabilidade, testabilidade em manutenibilidade, segurança como característica própria | Confere |
| draw.io | Biblioteca de formas C4 | Confere; o caminho do menu está impreciso (D3) |
| Grady (1992) e Eeles (2005) | Origem do FURPS+ e categorias | Diverge em dois pontos (D1 e D2) |

### Ajustes feitos na bibliografia

- A coluna e o campo "Sessões" viraram "Páginas que citam", com link para cada página de tema da S1. A S2 aparece como prevista nas fontes de C4, draw.io e cenários.
- A entrada do site do C4 ganhou as três páginas citadas que faltavam: lista de verificação, sistema de software e diagrama de código.
- As entradas de Grady e Eeles agora dizem que o "+" é de Grady (1992), como o próprio Eeles registra, e listam onde Eeles coloca segurança, testabilidade, manutenibilidade e escalabilidade.

## Devoluções da primeira rodada

| Item | Dono | Arquivo e trecho | Problema | Correção sugerida |
|---|---|---|---|---|
| F6-D1 | wksp-conteudista | `docs/sessao-01-c4-e-requisitos/requisitos-furps.md`, 2º parágrafo: "Peter Eeles retomou o modelo para requisitos de arquitetura e acrescentou o '+'" | O artigo de Eeles atribui o FURPS+ completo, com o "+", a Robert Grady, "as presented in Robert Grady, Practical Software Metrics…, 1992". Eeles não criou o "+". | Atribuir o FURPS+ a Grady (1992) e dizer que Eeles o aplica a requisitos de arquitetura e descreve o "+" como categorias que em geral representam restrições. Opcional, no 3º parágrafo: Eeles só diz que o "+" reúne restrições; o motivo ("vem de uma decisão já tomada, de um contrato ou de um sistema existente") é explicação do workshop, e a citação fica melhor logo depois da primeira oração. |
| F6-D2 | wksp-conteudista ‖ wksp-pedagogo | `requisitos-furps.md`, tabela dos oito atributos, linha "Escalabilidade" ‖ `docs/sessao-01-c4-e-requisitos/exercicios.md`, linha 117: "Escalabilidade costuma aparecer em P (capacidade)" | Eeles, a fonte do FURPS+ citada no material, lista escalabilidade em suportabilidade (S). A página diz que a categoria varia "conforme o autor" sem mostrar a variação, e o exercício afirma que P é o usual. | Manter P como escolha do workshop e registrar a alternativa. Na tabela, a observação pode dizer que Eeles lista escalabilidade em S e que o workshop adota P, como capacidade. No exercício, trocar "costuma aparecer em P" por uma frase que apresente P como a escolha do workshop e S como a classificação de Eeles. O gabarito do exercício 5 não muda. |
| F6-D3 | wksp-tecnico | `docs/sessao-01-c4-e-requisitos/oficina-de-ferramentas.md`, último parágrafo: "fica em **Mais formas > C4**" | Segundo a página oficial do draw.io, o caminho é *Mais formas*, depois a biblioteca C4 na seção *Software*, depois *Aplicar*. Sem o último passo a biblioteca não aparece. | Completar o caminho: **Mais formas**, marcar **C4** na seção *Software* e clicar em **Aplicar**. |

## Decisão F5-O3: abas "macOS" e "Windows e Linux"

**Decisão: as abas ficam como estão.** O padrão pede o par "macOS / Linux" e "Windows" porque, nas oficinas de terminal, os comandos de macOS e Linux são iguais. Nesta oficina não há comando de terminal. O conteúdo das abas são atalhos de teclado do draw.io no navegador, e nesse caso o par muda: o macOS usa Cmd, enquanto Windows e Linux usam Ctrl. Seguir o rótulo do padrão ao pé da letra poria o atalho errado na aba do Linux. A regra que importa no padrão é que o participante de cada plataforma encontre a sua aba, e isso se mantém. O G2 já aceita esse par e continua reprovando uma aba "macOS" sem par (teste do técnico na F4). A exceção vale para oficinas sem comandos de terminal e deve ser repetida, com o mesmo critério, se a S2 tiver oficina no draw.io.

## Revisão editorial

Usei o humanizer como lista de conferência nas 13 páginas do `nav`: contrastes artificiais, fechos de uma linha, tríades forçadas, inflação, excesso de negrito, travessões e vocabulário de chavão. Não encontrei ocorrências que peçam correção. O negrito aparece só nos rótulos exigidos pelo padrão e nos termos do exercício, e o texto mantém voz ativa e "você" nas oficinas e exercícios. Não fiz correção editorial pontual em página de outro autor.

<a id="conferencia-das-devolucoes"></a>

## Conferência das devoluções

| Item | Commit | Conferência | Resultado |
|---|---|---|---|
| F6-D1 | `dba510e` (wksp-conteudista) | O FURPS+ com o "+" agora é atribuído a Grady (1992), e Eeles aparece aplicando o modelo a requisitos de arquitetura e descrevendo o "+" como restrições, como está no artigo. O ajuste opcional também entrou: a citação de Eeles cobre só a lista das quatro restrições, e o motivo da separação aparece como explicação do workshop. | Resolvido |
| F6-D2 | `dba510e` (wksp-conteudista) e `15f8b2e` (wksp-pedagogo) | Na tabela dos oito atributos, P aparece como escolha do workshop, e a observação registra que Eeles lista escalabilidade em S, com link. No gabarito do exercício 5, a frase diz que Eeles classifica escalabilidade em S e que o workshop a coloca em P. As duas redações são coerentes, e o gabarito continua o mesmo. | Resolvido |
| F6-D3 | `694ed13` (wksp-tecnico) | O caminho agora é **Mais formas**, depois **C4** na seção *Software*, depois **Aplicar**, como indica a página oficial do draw.io. | Resolvido |

## Registro de curadoria (`revisao/registro.yml`)

As 13 páginas do `nav` estão com `curadoria: ok`. Dez foram marcadas na primeira rodada (`656c62f`). As outras três, `requisitos-furps.md`, `exercicios.md` e `oficina-de-ferramentas.md`, foram marcadas depois da conferência das devoluções.

## Riscos para a revisão humana

- **Jornada do Reclame Aqui sem citação.** O `exemplo-arquitetural.md` descreve o fluxo público do portal (reclamação, resposta, réplica e avaliação) sem fonte na bibliografia. O site do Reclame Aqui responde 403 a qualquer verificação automática, e uma citação dele reprovaria o G5 ou exigiria uma entrada em `links_ignorados`. Mantive a descrição sem fonte, porque ela registra o que qualquer visitante vê no portal e não faz afirmação técnica. Se o revisor preferir uma citação, a entrada é minha e a exceção no G5 é do técnico.
- **Links fora do site oficial.** Eeles (cópia no Internet Archive, porque a IBM desativou o endereço), Grady (registro no Internet Archive) e ISO/IEC 25010 (portal iso25000.com, porque o iso.org responde 403 à verificação automática). O motivo está escrito em cada entrada.
- **Fontes da S2.** Os mecanismos técnicos da S2 vão precisar de fontes novas depois que a proposta for aprovada.
