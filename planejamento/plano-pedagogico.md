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

- Três encontros remotos de cerca de duas horas cada. Os dois primeiros acontecem na mesma semana; o terceiro foi acrescentado depois, na ARKH-168. O roteiro da sessão 1 não ocupa todo o encontro, e o tempo restante fica sem bloco. Pela regra de informação frágil, dia da semana, data, horário e total por extenso não aparecem no material publicado; os minutos de cada bloco ficam só na coluna Tempo do roteiro.
- Ferramenta: draw.io no navegador (app.diagrams.net), sem instalação. O participante precisa de uma conta onde salvar arquivos (Google Drive, OneDrive ou o próprio computador).
- Só modelagem. Não há código nem ambiente para instalar.
- O caso público usado em aula é a jornada de uma reclamação registrada no portal Reclame Aqui. A "solução atual" e os exercícios usam a Operadora Horizonte, uma operadora de telecomunicações fictícia. Nenhum material cita a empresa do público.

## Objetivo geral

Ao final dos três encontros, o participante representa uma solução do seu trabalho em diagramas C4 (contexto, contêineres, componentes e implantação) e documenta os atributos de qualidade dela como cenários verificáveis.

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

A proposta preliminar trazia um objetivo próprio para avaliar alternativas de decomposição. Ele passou a fazer parte do objetivo de criação, porque a decisão arquitetural do exercício final pede duas alternativas e a justificativa da escolhida. Com a sessão 3 (ARKH-168), esse objetivo e o exercício que o pratica passaram para o fim da sessão 3, que acrescenta o diagrama de implantação.

### Sequência dos blocos

A sessão tem seis blocos iguais, três de teoria e três de prática, alternados. Cada prática resolve o exercício do mesmo número, com o modelo `.drawio` da oficina correspondente.

| # | Bloco | Tempo | Tema | Objetivos | Produto |
|---|---|---|---|---|---|
| 1 | Teoria 1 | 20 min | Diagrama de contêineres: o que é contêiner (aplicação ou armazenamento de dados que roda ou guarda dados por conta própria), tecnologia em cada caixa, protocolo nas setas e fronteira do sistema | 1, 2 | Leitura guiada do diagrama de contêineres do exemplo arquitetural, montado em passos |
| 2 | Prática 1 | 20 min | Do contexto aos contêineres | 2 | Exercício 1 em duplas: contêineres do Sistema de Contratação |
| 3 | Teoria 2 | 20 min | Diagrama de componentes: um diagrama por contêiner, nome, tecnologia e responsabilidade de cada componente, fronteira do contêiner, setas sem tecnologia dentro do mesmo processo, quando vale e quando não vale desenhar o nível 3, e montagem em passos, um fluxo de cada vez | 1, 3 | Leitura guiada do diagrama de componentes do estudo de caso, montado por fluxo |
| 4 | Prática 2 | 20 min | O que fica dentro do contêiner | 3 | Exercício 2 em duplas: componentes da API de Contratação |
| 5 | Teoria 3 | 20 min | Mecanismos técnicos de arquitetura e onde cada um aparece nos níveis 2 e 3 | 4 | Tabela de mecanismos e um cenário da sessão 1 resolvido em conjunto |
| 6 | Prática 3 | 20 min | Dos cenários aos mecanismos | 4 | Exercício 3 em duplas e combinação do exercício 4 da sessão 3 |
| | **Total** | **120 min** | | | |

O exercício que fecha o workshop, com uma solução do próprio trabalho, passou para a sessão 3, onde ganha o diagrama de implantação. A sessão não tem folga. Se um bloco de prática atrasar, a dupla segue a entrega mínima da oficina e completa o exercício depois da aula.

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

O degrau do sistema do participante é o exercício 4 da sessão 3, que reúne os três encontros.

### Riscos pedagógicos

- **Contêiner confundido com contêiner Docker.** O grupo tende a ler "contêiner" como unidade de implantação. A teoria 1 define o termo do C4 antes do primeiro desenho.
- **Componente confundido com classe ou com contêiner.** No exercício 2, o Motor de Preços e o Worker de Integrações foram colocados para provocar essa decisão.
- **Diagrama de componentes poluído.** O capítulo de referência recomenda poucos componentes por diagrama e montagem por fluxo. O exercício 2 tem oito componentes, no limite do legível.
- **Exercício final grande.** Ele fica na sessão 3 e reúne os três encontros. O facilitador já combina na prática 3 desta sessão qual solução cada participante vai usar.

## Sessão 3: Diagrama de implantação do C4

A sessão 3 (ARKH-168) mostra onde a solução roda. O solicitante definiu 120 min em quatro blocos de 30 min, dois de teoria alternados com dois de prática, infraestrutura híbrida (datacenter próprio e nuvem, com nós genéricos, sem fornecedor) e quatro temas além da notação: Docker e Kubernetes no C4, zonas de rede e segurança, disponibilidade e escala, e um diagrama por ambiente. Para caberem em dois blocos de teoria, os quatro temas entram pelo que mudam no diagrama, sem aula de Kubernetes nem de redes. Os casos continuam os da sessão 2, com os mesmos contêineres, nomes e tecnologias: Reclame Aqui no exemplo, Ativação de Rede no estudo de caso e Contratação de Banda Larga nos exercícios. Os ambientes são fictícios.

### Objetivos de aprendizagem

Ao final desta sessão, o participante deve ser capaz de:

1. **Distinguir** nó de implantação, nó de infraestrutura e instância de contêiner, e situar contêiner Docker, pod e cluster do Kubernetes como nós de implantação.
2. **Aplicar** a notação do diagrama de implantação no draw.io, partindo do diagrama de contêineres da S2, para um ambiente de homologação.
3. **Analisar** a descrição de um ambiente de produção híbrido para decidir zonas de rede, réplicas, balanceador e *failover* (troca para a cópia de reserva), e comparar o resultado com a homologação.
4. **Relacionar** cenários de qualidade de disponibilidade, desempenho e segurança aos elementos do diagrama de implantação que os atendem.
5. **Criar** os diagramas de contexto, de contêineres, de componentes e de implantação de uma solução do próprio trabalho, com o registro de uma decisão arquitetural que compare duas alternativas.

### Sequência dos blocos

| # | Bloco | Tempo | Tema | Objetivos | Produto |
|---|---|---|---|---|---|
| 1 | Teoria 1 | 30 min | Notação, nós e instâncias, passagem do diagrama de contêineres para o de implantação, contêiner do C4 e contêiner Docker, cluster e pod | 1 | Leitura guiada do diagrama de produção do exemplo arquitetural, montado em passos |
| 2 | Prática 1 | 30 min | Um ambiente | 2 | Exercício 1 em duplas: homologação do Sistema de Contratação |
| 3 | Teoria 2 | 30 min | Zonas de rede e ligação entre datacenter e nuvem, réplicas, balanceador e failover, diferenças entre homologação e produção | 1, 3, 4 | Leitura guiada da produção e da homologação do estudo de caso |
| 4 | Prática 2 | 30 min | Produção comparada à homologação | 3 | Exercício 2 em duplas e combinação do exercício 4 |
| | **Total** | **120 min** | | | |

O exercício 3 (objetivo 4) e o exercício 4 (objetivo 5) ficam para depois da aula. A sessão não tem folga.

### Onde cada tema aparece

| Tema | Teoria | Diagrama ou exercício |
|---|---|---|
| Docker e Kubernetes no C4 | Docker e Kubernetes no C4 | Clusters e pods do exemplo e dos exercícios 1 e 2 |
| Zonas de rede e segurança | Zonas de rede e nuvem híbrida | Estudo de caso (rede de gerência e firewall), exercício 2 (DMZ, aplicações e dados), pedido C do exercício 3 |
| Disponibilidade e escala | Disponibilidade e ambientes | Réplicas do exemplo, failover do estudo de caso, banco em espera do exercício 2, pedidos A e B do exercício 3 |
| Um diagrama por ambiente | Disponibilidade e ambientes | Produção e homologação do estudo de caso, exercícios 1 e 2 e pedido D do exercício 3 |

### Exercícios em degraus

| Degrau | Exercício | Parte de | Chega a |
|---|---|---|---|
| Primeiro contato | 1. Ambiente de homologação do Sistema de Contratação | Diagrama de contêineres do exercício 1 da sessão 2 | Nós, instâncias, infraestrutura e setas já classificados; a dupla só desenha |
| Fronteira | 2. Ambiente de produção do Sistema de Contratação | Diagrama do exercício 1 | Tabela de elementos sem o tipo, com nós, infraestrutura, réplicas e rotinas que não entram no diagrama, e a tabela que compara os ambientes |
| Requisitos de qualidade | 3. Cenários de qualidade no diagrama de implantação | Pedidos vagos do patrocinador | Cenários em seis partes, categoria do FURPS+ e o elemento do diagrama de produção que atende cada um |
| Sistema do participante | 4. Uma solução do seu trabalho nos quatro diagramas | Todo o percurso dos três encontros | Problema, quatro diagramas, três cenários com mecanismo e elemento do diagrama, e uma decisão arquitetural |

### Riscos pedagógicos

- **Contêiner do C4 confundido com contêiner Docker.** A teoria 1 separa os dois sentidos numa página própria, e a figura mostra onde cada termo entra no diagrama.
- **Quatro temas em dois blocos de teoria.** Cada tema entra pelo que muda no desenho. Dúvidas de configuração de Kubernetes, redes ou nuvem ficam registradas e não ocupam o bloco.
- **Diagrama de produção carregado.** O estudo de caso e o exercício 2 têm muitos nós. O exemplo e o estudo de caso são montados em seis passos, com no máximo três nós novos por passo, e a oficina da prática 2 pede uma entrega mínima com sub-redes, balanceador, réplicas da API e o banco em espera.
- **Exercício 4 grande.** Ele reúne os três encontros e fica para depois da aula. O facilitador combina na prática 3 da sessão 2 e confirma na prática 2 desta sessão qual solução cada participante vai usar.
- **Material do participante exposto.** Os diagramas do exercício 4 não são publicados. Nomes de servidores, endereços e regras de firewall reais ficam fora do material.

> **Atualização da S4 (ARKH-176):** o exercício 4 da S3 passou a fechar a S4 e ganhou as táticas e o diagrama dinâmico. A S3 ficou com três exercícios e quatro objetivos.

## Sessão 4: táticas nos diagramas do C4 (ARKH-176)

### Público e pré-conhecimento

O mesmo público das sessões anteriores. O participante chega sabendo escrever cenários de qualidade (S1), registrar mecanismos nos diagramas de contêineres e de componentes (S2) e desenhar o diagrama de implantação de um ambiente (S3). O diagrama dinâmico é notação nova.

### Objetivos (Bloom)

1. **Distinguir** tática e mecanismo e indicar em que diagrama do C4 cada uma das 13 táticas aparece.
2. **Aplicar** a notação do diagrama dinâmico no draw.io para mostrar, com as chamadas numeradas, a falha de uma dependência.
3. **Analisar** pedidos de pico de carga e de controle de acesso para escolher táticas de desempenho e de segurança e marcá-las nos diagramas de componentes e de implantação.
4. **Avaliar** o conflito entre duas táticas e registrar o efeito colateral de cada escolha.
5. **Criar** os diagramas de uma solução do próprio trabalho, com diagrama dinâmico, três táticas e uma decisão arquitetural.

### Progressão em quatro blocos

| # | Bloco | Conteúdo | Objetivo | Exercício |
|---|---|---|---|---|
| 1 | Teoria 1 | Do cenário ao diagrama, diagrama dinâmico, fichas de confiabilidade e exemplo Reclame Aqui | 1 e 2 | |
| 2 | Prática 1 | Falha do Inventário de Rede na Contratação | 2 | 1 |
| 3 | Teoria 2 | Fichas de desempenho e de segurança, estudo de caso da Ativação de Rede e conflitos | 3 e 4 | |
| 4 | Prática 2 | Pico de carga e controle de acesso na Contratação | 3 | 2 |

O exercício 3 (objetivos 3 e 4) e o exercício 4 (objetivo 5) ficam para depois da aula. A sessão não tem folga.

### Onde cada grupo de táticas aparece

| Grupo | Fichas | Exemplo, estudo de caso ou exercício |
|---|---|---|
| Confiabilidade (R) | Tempo limite, repetição, disjuntor, fila e failover | Exemplo arquitetural, exercício 1 e pedido A do exercício 3 |
| Desempenho (P) | Cache, réplicas, processamento assíncrono e limite de requisições | Estudo de caso, exercício 2 e pedido B do exercício 3 |
| Segurança (F) | Autenticação, autorização por perfil, gateway de API e trilha de auditoria | Estudo de caso, exercício 2 e pedidos C e D do exercício 3 |

### Exercícios em degraus

| Degrau | Exercício | Parte de | Chega a |
|---|---|---|---|
| Primeiro contato | 1. Falha do Inventário de Rede na Contratação | Diagrama de contêineres do exercício 1 da S2 | Elementos, táticas e chamadas numeradas já dados em tabela. A dupla só desenha |
| Fronteira | 2. Pico de carga e controle de acesso na Contratação | Diagramas de componentes da S2 e de produção da S3 | Sete pedidos sem a tática, um deles fora da arquitetura. A dupla decide a tática, o grupo e o diagrama |
| Requisitos de qualidade | 3. Pedidos do patrocinador em táticas | Pedidos vagos do patrocinador | Cenários em seis partes, categoria do FURPS+, tática e diagrama |
| Sistema do participante | 4. Uma solução do seu trabalho com táticas | Todo o percurso dos quatro encontros | Cinco diagramas, três cenários com tática e uma decisão com o efeito colateral |

### Riscos pedagógicos

- **Notação nova no meio da sessão.** O diagrama dinâmico tem página curta e figura própria, e o exemplo usa as mesmas caixas do diagrama de componentes.
- **Treze fichas em dois blocos de teoria.** A aula apresenta sete fichas, e as demais ficam para consulta depois da aula.
- **Etiqueta tomada como notação do C4.** As páginas e as legendas dizem que a etiqueta verde e a seta vermelha tracejada são convenções do workshop.
- **Fonte das táticas.** O texto do livro de Bass, Clements e Kazman não foi conferido. A definição de tática e as táticas de disponibilidade vêm do relatório aberto de Scott e Kazman, e as demais táticas vêm de catálogos abertos registrados na bibliografia.
