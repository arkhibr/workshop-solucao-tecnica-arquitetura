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

## Sessão 2: C4 de contêineres e componentes e mecanismos técnicos

A sessão 2 abre a caixa do sistema que a sessão 1 deixou fechada. Ela usa o capítulo sobre o diagrama de componentes do livro do autor do C4 como referência do nível 3; o texto e as figuras do capítulo não são copiados, e a fonte entra na bibliografia pelo curador. O caso continua o Sistema de Contratação de Banda Larga da Operadora Horizonte, do exercício 2 da sessão 1, e os seis cenários de qualidade do exercício 3 da sessão 1 viram a pauta dos mecanismos técnicos.

### Objetivos de aprendizagem

Ao final desta sessão, o participante deve ser capaz de:

1. **Explicar** a diferença entre contêiner e componente no modelo C4 e o público de cada diagrama.
2. **Aplicar** a notação do C4 nível 2 no draw.io, partindo do diagrama de contexto do exercício 1 ou do exercício 2 da sessão 1.
3. **Analisar** a descrição de um contêiner para separar os componentes dele, os outros contêineres do sistema e os sistemas externos.
4. **Relacionar** cada cenário de qualidade do exercício 3 da sessão 1 a um mecanismo técnico de arquitetura e ao contêiner ou componente onde ele aparece.
5. **Criar** os diagramas de contexto, de contêineres e de componentes de uma solução do próprio trabalho, com o registro de uma decisão arquitetural que compare duas alternativas.

A proposta preliminar trazia um objetivo próprio para avaliar alternativas de decomposição. Ele passou a fazer parte do objetivo 5, porque a decisão arquitetural do exercício 4 pede duas alternativas e a justificativa da escolhida.

### Sequência dos blocos

A sessão tem seis blocos iguais, três de teoria e três de prática, alternados. Cada prática resolve o exercício do mesmo número, com o modelo `.drawio` da oficina correspondente.

| # | Bloco | Tempo | Tema | Objetivos | Produto |
|---|---|---|---|---|---|
| 1 | Teoria 1 | 20 min | Diagrama de contêineres: o que é contêiner (aplicação ou armazenamento de dados que roda ou guarda dados por conta própria), tecnologia em cada caixa, protocolo nas setas e fronteira do sistema | 1, 2 | Leitura guiada do diagrama de contêineres do exemplo arquitetural, montado em passos |
| 2 | Prática 1 | 20 min | Do contexto aos contêineres | 2 | Exercício 1 em duplas: contêineres do Sistema de Contratação |
| 3 | Teoria 2 | 20 min | Diagrama de componentes: um diagrama por contêiner, nome, tecnologia e responsabilidade de cada componente, fronteira do contêiner, setas sem tecnologia dentro do mesmo processo, quando vale e quando não vale desenhar o nível 3, e montagem em passos, um fluxo de cada vez | 1, 3 | Leitura guiada do diagrama de componentes do estudo de caso, montado por fluxo |
| 4 | Prática 2 | 20 min | O que fica dentro do contêiner | 3 | Exercício 2 em duplas: componentes da API de Contratação |
| 5 | Teoria 3 | 20 min | Mecanismos técnicos de arquitetura e onde cada um aparece nos níveis 2 e 3 | 4 | Tabela de mecanismos e um cenário da sessão 1 resolvido em conjunto |
| 6 | Prática 3 | 20 min | Dos cenários aos mecanismos | 4 | Exercício 3 em duplas e combinação do exercício 4 |
| | **Total** | **120 min** | | | |

O exercício 4 fica para depois da aula e fecha o workshop: cada participante aplica os três níveis e os mecanismos a uma solução do próprio trabalho. A sessão não tem folga. Se um bloco de prática atrasar, a dupla segue a entrega mínima da oficina e completa o exercício depois da aula.

### Mecanismos técnicos propostos

O solicitante deixou a escolha dos mecanismos para a squad, e esta proposta, que cobre os seis cenários da sessão 1, fica sujeita à aprovação dele.

| Mecanismo | O que resolve | Onde aparece no C4 | Cenário da sessão 1 |
|---|---|---|---|
| Integração síncrona por API | Consulta que precisa de resposta na hora | Seta com protocolo no nível 2; adaptador no nível 3 | E |
| Integração assíncrona por fila de mensagens | Trabalho que pode esperar ou depende de sistema instável | Fila e consumidor como contêineres no nível 2 | B |
| Tratamento de falhas (tempo limite, repetição, disjuntor) | Dependência externa lenta ou fora do ar | Descrição do contêiner ou do adaptador | B, E |
| Isolamento de integrações (porta e adaptador) | Troca de fornecedor sem mexer no resto | Componente adaptador no nível 3 | D |
| Persistência própria | Dados que o sistema possui | Banco como contêiner no nível 2; repositório no nível 3 | (todos) |
| Autenticação e autorização | Acesso por perfil e registro de tentativas | Provedor de identidade como sistema externo; componente de segurança no nível 3 | C |
| Escala horizontal e cache | Picos de carga | Descrição do contêiner (instâncias) e componente que lê do cache | A |
| Observabilidade (registros, métricas e correlação) | Localizar uma proposta ou uma falha entre contêineres | Descrição dos contêineres; sistema de monitoração como externo, quando existir | B, C |
| Validação imediata na interface | Erro de cadastro descoberto tarde | Descrição do contêiner de interface | F |

O cenário F, de usabilidade, depende mais do desenho da tela do que da arquitetura. Ele fica na lista para mostrar que nem todo cenário gera caixa nova no diagrama.

### Exercícios em degraus

| Degrau | Exercício | Parte de | Chega a |
|---|---|---|---|
| Primeiro contato | 1. Contêineres do Sistema de Contratação | Diagrama de contexto do exercício 2 da sessão 1 | Elementos e setas já classificados; a dupla só desenha |
| Fronteira | 2. Componentes da API de Contratação | Contêiner do exercício 1 | Texto corrido com componentes, outros contêineres, sistemas externos e elementos que não entram no diagrama |
| Requisitos de qualidade | 3. Mecanismos para os seis cenários | Cenários do exercício 3 da sessão 1 | Um mecanismo por cenário e o lugar dele nos diagramas dos exercícios 1 e 2 |
| Sistema do participante | 4. Uma solução do seu trabalho nos três níveis | Todo o percurso dos dois encontros | Problema, três diagramas, três cenários com mecanismo e uma decisão arquitetural |

### Riscos pedagógicos

- **Contêiner confundido com contêiner Docker.** O grupo tende a ler "contêiner" como unidade de implantação. A teoria 1 define o termo do C4 antes do primeiro desenho.
- **Componente confundido com classe ou com contêiner.** No exercício 2, o Motor de Preços e o Worker de Integrações foram colocados para provocar essa decisão.
- **Diagrama de componentes poluído.** O capítulo de referência recomenda poucos componentes por diagrama e montagem por fluxo. O exercício 2 tem oito componentes, no limite do legível.
- **Exercício 4 grande.** Ele reúne os dois encontros e fica para depois da aula. O facilitador combina na prática 3 qual solução cada participante vai usar.
- **Material do participante exposto.** Os diagramas do exercício 4 não são publicados, e a orientação de trocar nomes internos por nomes genéricos se repete na página.
