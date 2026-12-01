# Plano pedagógico

Este plano define o público, o conhecimento prévio esperado, os objetivos de aprendizagem de cada sessão e a progressão entre elas; o organizador copia os objetivos da sessão para o `index.md` correspondente sem reescrevê-los, e os exercícios ficam em `docs/sessao-NN-*/exercicios.md`.

## Público-alvo

Cerca de 20 analistas de TI: analistas de sistemas, analistas de negócio e desenvolvedores que mantêm ou evoluem soluções em produção. O grupo conhece bem os processos e os sistemas da própria área. O workshop o prepara para descrever uma solução de forma que outra equipe, um arquiteto ou um gestor consiga entender o que ela faz, com quem conversa e que qualidades precisa garantir.

## Pré-conhecimento esperado

O participante deve chegar sabendo:

- descrever um processo de negócio da sua área e os sistemas que o apoiam;
- ler um diagrama de caixas e setas, como um fluxograma ou um diagrama de integração;
- explicar o que é uma integração entre sistemas (chamada de API, troca de arquivo, mensagem).

Não é preciso conhecer o modelo C4, FURPS+, o *Quality Attribute Workshop* (QAW) nem o draw.io. A abertura da sessão 1 traz uma enquete rápida sobre esses quatro temas, e o facilitador ajusta a profundidade dos exemplos ao resultado.

## Formato e restrições

- Dois encontros remotos de cerca de duas horas cada, na mesma semana. O roteiro da sessão 1 não ocupa todo o encontro, e o tempo restante fica sem bloco. Pela regra de informação frágil, dia da semana, data, horário e total por extenso não aparecem no material publicado; os minutos de cada bloco ficam só na coluna Tempo do roteiro.
- Ferramenta: draw.io no navegador (app.diagrams.net), sem instalação. O participante precisa de uma conta onde salvar arquivos (Google Drive, OneDrive ou o próprio computador).
- Só modelagem. Não há código nem ambiente para instalar.
- O caso público usado em aula é a jornada de uma reclamação registrada no portal Reclame Aqui. A "solução atual" e os exercícios usam a Operadora Horizonte, uma operadora de telecomunicações fictícia. Nenhum material cita a empresa do público.

## Objetivo geral

Ao final dos dois encontros, o participante representa uma solução do seu trabalho em diagramas C4 (contexto, contêineres e componentes) e documenta os atributos de qualidade dela como cenários verificáveis.

## Sessão 1: Espaço da solução, C4 de contexto e requisitos FURPS+

### Objetivos de aprendizagem

Ao final desta sessão, o participante deve ser capaz de:

1. **Distinguir** afirmações do espaço do problema das afirmações do espaço da solução numa descrição de demanda.
2. **Explicar** o propósito do diagrama de contexto do C4 (nível 1) e os elementos que ele admite: pessoa, sistema em escopo, sistema externo e relacionamento rotulado.
3. **Classificar** requisitos nas categorias do FURPS+.
4. **Aplicar** a notação do C4 nível 1 no draw.io para representar uma solução descrita em texto.
5. **Escrever** cenários de atributos de qualidade com as seis partes do QAW: fonte do estímulo, estímulo, artefato, ambiente, resposta e medida da resposta.
6. **Analisar** um diagrama de contexto para encontrar elementos fora do nível, relacionamentos sem rótulo e fronteiras mal traçadas.
7. **Avaliar** se um cenário de qualidade pode ser verificado, a partir da medida da resposta.

O objetivo de criar o diagrama de contexto de uma solução do próprio trabalho saiu da sessão 1 junto com o exercício que o praticava. Ele passa para a sessão 2, no objetivo 5.

### Relação entre objetivos, roteiro e exercícios

Os tempos do roteiro foram definidos pelo solicitante na revisão do material. A tabela indica em que linha do roteiro cada objetivo é trabalhado e qual exercício o pratica.

| # | Bloco do roteiro | Tempo | Objetivos | Exercício |
|---|---|---|---|---|
| 1 | Abertura e expectativas | 5 min | (diagnóstico) | Enquete de pré-conhecimento sobre C4, FURPS+, QAW e draw.io |
| 2 | Espaço do problema e espaço da solução | 10 min | 1 | Frases técnicas do texto do exercício 2 marcadas nos minutos finais |
| 3 | Modelo C4: diagrama de contexto | 15 min | 2 | Turma diz no chat o que fica fora da caixa do sistema |
| 4 | Exemplo arquitetural (Reclame Aqui) | 15 min | 2, 6 | Leitura do diagrama da jornada e dos elementos que ficam dentro da caixa |
| 5 | Estudo de caso (ativação de rede) | 10 min | 4, 6 | Demonstração da passagem do texto para o diagrama |
| 6 | Oficina de C4 nível 1 no draw.io | 20 min | 4 | Exercício 1 em duplas, em salas simultâneas |
| 7 | Requisitos com FURPS+ | 10 min | 3 | Enquete com as categorias dos seis pedidos do exercício 3 |
| 8 | Cenários de atributos de qualidade (QAW) | 6 min | 5, 7 | Primeiro cenário do exercício 3 iniciado em conjunto |
| 9 | Exercícios | 20 min | 5, 7 | Exercício 3 em duplas: seis cenários, um por categoria do FURPS+ |
| | **Total** | **111 min** | | |

O exercício 2 fica para depois da aula, antes da sessão 2. Ele repete o objetivo 4 com uma decisão de fronteira mais difícil (objetivo 6): o texto traz elementos que ficam dentro da caixa do sistema, como o motor de preços e o banco de propostas.

### Entregas da sessão 1 para a sessão 2

Cada dupla chega à sessão 2 com:

- o diagrama de contexto do exercício 1 ou do exercício 2, em `.drawio` e exportado em PNG ou SVG;
- os seis cenários de qualidade do exercício 3, cada um com a categoria do FURPS+.

A sessão 2 abre a caixa do sistema em escopo e desenha os contêineres e componentes. Os cenários de qualidade justificam as decisões desse detalhamento: o cenário B do exercício 3, sobre a queda do birô de crédito, leva a discutir fila, repetição e proposta pendente.

### Avaliação

Sem nota: as enquetes mostram ao facilitador o que precisa ser retomado no bloco seguinte. Os exercícios não têm critérios de avaliação: cada um traz a resposta num bloco recolhido, e a dupla compara o próprio resultado com ela depois de terminar.

### Adaptações ao encontro remoto

- Enquetes da plataforma de videoconferência na abertura e no bloco de FURPS+, com a resposta comentada logo em seguida.
- Salas simultâneas de duas pessoas na oficina e no exercício 3. Uma pessoa compartilha a tela e a outra conduz a leitura do enunciado.
- Um modelo `.drawio` com as formas do C4 nível 1 (pessoa, sistema em escopo, sistema externo e legenda) é distribuído antes da oficina, para que a prática não gaste tempo com a montagem das formas.

### Riscos pedagógicos

- **Descer de nível cedo demais.** Analistas que conhecem a solução por dentro tendem a desenhar banco de dados, API e fila no diagrama de contexto. O exercício 2 trata esse ponto, porque o texto cita o banco de propostas e o motor de preços.
- **Seis cenários num bloco curto.** No tempo do bloco do exercício 3, cada cenário tem pouco mais de 3 minutos. Se a dupla não terminar, entrega em aula os pedidos A a D e completa E e F antes da sessão 2.
- **Pedido "+" pouco familiar.** O pedido E é uma restrição de interface, e o grupo tende a não ver nele um requisito de qualidade. A resposta explica que o cenário confere se a restrição é respeitada.

## Sessão 2: C4 de contêineres e componentes e mecanismos técnicos (proposta preliminar)

A sessão 2 ainda depende da aprovação do solicitante, por isso os objetivos abaixo são uma proposta inicial que pode mudar, e a sessão segue com `completa = false` em `workshop.toml` até a aprovação.

Ao final desta sessão, o participante deve ser capaz de:

1. **Explicar** a diferença entre contêiner e componente no modelo C4 e o público de cada diagrama.
2. **Aplicar** a notação do C4 níveis 2 e 3 no draw.io, partindo do diagrama de contexto do exercício 1 ou do exercício 2 da sessão 1.
3. **Relacionar** cada cenário de qualidade do exercício 3 da sessão 1 a um mecanismo técnico de arquitetura (integração por API ou mensageria, persistência, autenticação e autorização, cache, observabilidade, tratamento de falhas).
4. **Avaliar** duas alternativas de decomposição em contêineres contra os cenários de qualidade priorizados.
5. **Criar** os diagramas de contexto, de contêineres e de componentes de uma solução do próprio trabalho, com o registro de uma decisão arquitetural que os justifique.

Os exercícios da sessão 2 serão escritos depois da aprovação desta proposta.
