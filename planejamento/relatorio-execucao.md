# Relatório de execução

Este relatório registra a execução da sessão 1 como participante, feita por `wksp-executor`. A versão vigente é a reexecução da F7, sobre o commit `f438409` do ramo `wksp/ARKH-6`, depois dos ajustes de tempo e de exercícios pedidos pelo solicitante. A primeira execução (F5, commit `e4e40e3`) está resumida no fim, com a situação de cada item. A sessão 2 continua como visão geral e não foi executada.

**Veredito da reexecução:** aprovado. Não há falhas. Ficam 2 riscos de ritmo, já previstos no material, e 2 observações.

## Ambiente

- Linux, Python 3.11.2, venv com `pip install -r requirements.txt` (mkdocs-material 9.7.6), seguindo o `README.md`.
- Os pré-requisitos de `docs/index.md` pedem só navegador e draw.io no navegador, sem código nem instalação.
- O runtime não tem navegador nem draw.io. O que depende deles está em [O que não pôde ser reproduzido](#o-que-nao-pode-ser-reproduzido).

## Portões

| Portão | Comando | Local | CI | Evidência |
|---|---|---|---|---|
| G1 | `python -m unittest discover -s tests` | ok | ok | 113 testes, OK |
| Anonimização | `python scripts/verificar_anonimizacao.py` | ok | ok | 1 termo vetado conferido |
| G2 | `python scripts/validate_content.py --all` | ok | ok | 11 páginas, 22 imagens, 3 exercícios, sem erros |
| G3 | `mkdocs build --strict` | ok | ok | build sem avisos |
| G4 | `python scripts/revisar_tom.py --estrito` | ok | ok (`--resumo`) | 0 ocorrências |
| G5 | `python scripts/verificar_links.py` | ok | ok | 19 links externos, 0 falhas |
| G6 | `python scripts/validar_diagramas.py` | ok | ok | 5 diagramas verificados |
| G7 | `python -m unittest tests.registro_revisao` | ok | ok | OK |
| Diagramas atualizados | `python scripts/gerar_diagramas.py --verificar` | ok | (dentro do G1) | sem diferença entre script, `.drawio`, cópia e SVG |

**CI:** disparei o `validar.yml` por `workflow_dispatch` no ramo `wksp/ARKH-6`. A execução [46699896277](https://github.com/arkhibr/workshop-solucao-tecnica-arquitetura/actions/runs/46699896277), no `f438409`, terminou com `success` nos dois jobs. No mesmo commit também passaram o `validar.yml` do *pull request* e o `Publicar site no GitHub Pages`. A CI confere a estrutura dos arquivos e o build. O passo a passo do participante no draw.io ela não reproduz.

## Roteiro: 111 min, linha a linha com a tabela do solicitante

Comparei `docs/sessao-01-c4-e-requisitos/index.md` com a tabela do comentário do solicitante sobre a temporização.

| # | Bloco | Tempo do solicitante | Tempo no roteiro | Texto do resultado esperado |
|---|---|---|---|---|
| 1 | Abertura e expectativas | 5 min | 5 min | igual |
| 2 | Espaço do problema e espaço da solução | 10 min | 10 min | igual |
| 3 | Modelo C4: diagrama de contexto | 15 min | 15 min | igual |
| 4 | Exemplo Reclame Aqui | 15 min | 15 min | igual |
| 5 | Estudo de caso | 10 min | 10 min | igual |
| 6 | Oficina draw.io | 20 min | 20 min | igual |
| 7 | Requisitos com FURPS+ | 10 min | 10 min | adaptado (O1) |
| 8 | Cenários do QAW | 6 min | 6 min | igual |
| 9 | Exercícios | 20 min | 20 min | "os quatro cenários" passou a "um para cada categoria do FURPS+", como pede o exercício 3 novo |
| 10 e 11 | Discussão e folga | removidas | removidas | ok |

- A soma é 5 + 10 + 15 + 15 + 10 + 20 + 10 + 6 + 20 = **111 min**. Ela é igual à linha de total do roteiro, ao título "1h51" e a `duracao_min = 111` em `workshop.toml`.
- A síntese ficou numa linha sem número, marcada "Depois da aula" e "fora da soma".
- O G1 aceita o roteiro sem linha de intervalo, pela exceção declarada em `[portoes]`.

## Exercícios resolvidos como participante

| Exercício | Dados na página | Resultado |
|---|---|---|
| 1. Contexto da jornada de uma reclamação | 2 tabelas: 5 elementos já classificados e 5 setas já rotuladas | Resolvido só com as tabelas. A resposta (`reclamacoes-exercicio-1.svg`) tem os mesmos 5 elementos e as mesmas 5 setas, com rótulos idênticos aos da tabela |
| 2. Contexto da contratação de banda larga | Texto corrido e tabela de condições de operação | Resolvido: 3 pessoas (cliente, vendedor, analista de backoffice), 7 sistemas externos (Inventário, Despacho, CRM, Gestão de Pedidos, birô, gateway, assinatura) e, dentro da caixa, a loja on-line, as telas, o motor de preços e o banco de propostas. Coincide com o diagrama e com a tabela de decisões da resposta |
| 3. Requisitos de qualidade no formato do QAW | 6 pedidos (A a F) e a tabela de condições do exercício 2 | Seis cenários, um por categoria. A resposta está em `??? success` e é coerente: A→P, B→R, C→F, D→S, E→+, F→U. Cada medida tem número e unidade, e os ambientes usam as condições do caso (Black Friday com 20 mil/h, birô instável no pico, dados pessoais) |

Conferências da página `exercicios.md`:

- tem só três exercícios e nenhuma referência ao antigo exercício 4;
- nenhuma página do site cita exercício acima do 3;
- toda âncora `exercicios.md#N-...` citada em outras páginas aponta para 1, 2 ou 3, e o G2 conferiu essas âncoras;
- não há `<details>` cru nem rubrica.

Os dados de cada pedido do exercício 3 estão no texto e na tabela do exercício 2. O participante lê esse texto no bloco 2, quando marca as frases técnicas dele, antes de fazer o exercício 3.

## Oficina: cabe nos 20 min

O exercício 1 ficou com 5 elementos e 5 setas, e o modelo `.drawio` já traz uma pessoa, a caixa azul, uma caixa cinza e duas setas. Estimei o tempo pelas ações de uma dupla:

| Ação | Estimativa |
|---|---|
| Entrar na sala e compartilhar a tela | 1 a 2 min |
| Experimento A: baixar e abrir o modelo | 1 a 2 min |
| Título e caixa do sistema | 1 min |
| Duplicar e editar 1 pessoa e 1 sistema externo a mais | 1 a 2 min |
| 5 setas rotuladas (2 já existem no modelo) | 3 a 4 min |
| Apagar as sobras e ler "Antes de entregar, confira:" | 1 a 2 min |
| Experimento C: salvar e exportar o PNG | 1 a 2 min |
| "Aplique agora" | 1 a 2 min |
| **Total** | **10 a 17 min** |

Cabe nos 20 min, com folga para quem usa o draw.io pela primeira vez. Para quem não terminar, a oficina tem agora a seção "Entrega mínima no tempo da aula", e o "Como conduzir" manda avisar as salas faltando 3 min. Isso resolve o risco R1 da F5. Os nomes de arquivo (`reclamacoes-contexto.drawio` e `.png`) são os mesmos nos experimentos e na entrega mínima. A saída esperada do experimento B (2 pessoas, 1 caixa azul, 2 cinza e 5 setas) bate com a tabela do exercício.

## Coerência entre cada `.drawio` e o SVG publicado

Usei o mesmo script de comparação da F5, que não depende de `scripts/gerar_diagramas.py`. Ele confere o texto de cada forma, cada relação (origem, destino, rótulo e ponta de seta), linhas e textos sem origem, e posição, tamanho e cor de cada forma.

| Diagrama | Relações (com a da legenda) | Divergências de texto e relação | Divergências de geometria e cor | Cópia em `docs/assets/diagramas/` |
|---|---|---|---|---|
| `ativacao-rede-contexto` | 11 | 0 | 0 | idêntica |
| `contratacao-banda-larga-contexto` | 11 | 0 | 0 | idêntica |
| `modelo-c4-nivel-1` | 3 | 0 | 0 | idêntica |
| `reclamacoes-exercicio-1` | 6 | 0 | 0 | idêntica |
| `reclame-aqui-contexto` | 9 | 0 | 0 | idêntica |

## Riscos e observações (não bloqueiam)

- **R3. Seis cenários em 20 min (bloco 9).** Dá pouco mais de 3 min por cenário. O risco já está previsto: o `plano-pedagogico.md` manda entregar A a D em aula e completar E e F depois, o "Como conduzir" diz que a dupla completa os cenários depois da aula, e o bloco 8 começa o primeiro cenário em conjunto. Não pede mudança.
- **R4. Exercício 3 apoiado no caso do exercício 2.** O exercício 2 é feito depois da aula, mas os dados do exercício 3 vêm do texto dele. O bloco 2 já faz a turma ler esse texto, então o risco é baixo. Dono, se quiser reforçar: `wksp-organizador`, que pode lembrar no bloco 8 de abrir o texto do exercício 2.
- **O1. Texto do bloco 7 diferente da tabela do solicitante.**
  - Arquivo: `docs/sessao-01-c4-e-requisitos/index.md`, linha 7 do roteiro.
  - O solicitante escreveu "letras dos pedidos do exercício 3 como enquete". O roteiro diz "enquete rápida sobre a categoria de cada atributo".
  - A adaptação faz sentido, porque no exercício 3 novo a categoria é a resposta que a dupla precisa dar. Mesmo assim, o texto difere da tabela, e o solicitante deve confirmar.
  - Dono: `wksp-organizador`.
- **O2. Agenda com 120 min e sessão com 111.**
  - Arquivo: `docs/index.md`, linhas 7 e 13.
  - O "Formato" e a agenda dizem 120 min para o encontro 1. A S1 declara 111.
  - A líder registrou isso como decisão padrão: o encontro continua marcado para 2h, com 9 min sem bloco. Fica para o solicitante confirmar.
  - Dono: `wksp-organizador`.
- **O3. "Entrega mínima" ambígua.**
  - Arquivo: `oficina-de-ferramentas.md`, seção "Entrega mínima no tempo da aula".
  - O texto diz "o portal Reclame Aqui com as duas setas da reclamação", mas o portal tem três setas no exercício: consumidor → portal, portal → sistema e sistema → portal. Quem conduz pode precisar dizer quais são as duas.
  - Dono: `wksp-tecnico`.

<a id="o-que-nao-pode-ser-reproduzido"></a>

## O que não pôde ser reproduzido

- **Abertura dos `.drawio` em app.diagrams.net:** sem navegador nem draw.io no runtime. A coerência foi conferida pelo XML. Falta confirmar no app a posição dos rótulos, o traçado das setas e a exportação PNG.
- **Renderização dos SVGs no navegador:** os SVGs são XML válido e o site os publica, mas não os vi renderizados. O símbolo "✕" de `s1-c4-elementos-nivel-1.svg`, que a líder citou, continua sem conferência visual.
- **Tempo real da oficina e do exercício 3:** as estimativas vêm da contagem de ações. Não cronometrei uma dupla.
- **Dinâmica remota:** videoconferência, enquetes, chat e salas em duplas.
- **Links no site publicado:** essa conferência é do curador, na F7-A4.

## Histórico: primeira execução (F5, `e4e40e3`)

| Item da F5 | Situação no `f438409` |
|---|---|
| F1. Rubrica do exercício 8 sem coluna FURPS+ | Superado. Os exercícios não têm mais rubrica, e o exercício 3 tem a coluna FURPS+ |
| R1. Oficina em 12 min, sem plano para quem não termina | Resolvido. A oficina tem 20 min, entrega mínima e aviso faltando 3 min |
| R2. FURPS+ em 6 min | Resolvido. O bloco tem 10 min |
| O2. Rótulo divergente no estudo de caso das vistorias | Superado. O estudo de caso agora é a ativação de rede |
| O3. Abas "macOS" e "Windows e Linux" | Resolvido. A skill passou a aceitar o par |
| O4. Imagens da S1 não declaradas | Resolvido. `imagens` da S1 lista as figuras |
