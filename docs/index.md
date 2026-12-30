---
template: home.html
title: "Início"
hide:
  - navigation
  - toc
  - footer
banner:
  title: "Solução técnica e arquitetura com o modelo C4"
  text: "Workshop para analistas de TI: representar uma solução com o modelo C4 no draw.io, do contexto à implantação, escrever requisitos de qualidade como cenários verificáveis e mostrar nos diagramas as táticas que os atendem."
  button:
    label: "Começar pela S1"
    link: "sessao-01-c4-e-requisitos/"
  button2:
    label: "Ir para a S4"
    link: "sessao-04-c4-taticas/"
cards_title: "Sessões do workshop"
cards:
  - section: "Encontro 1"
    icon: "lucide/layers"
    title: "S1 — C4 e requisitos"
    text: "Espaço do problema e da solução, diagrama de contexto do C4, requisitos com FURPS+ e cenários de qualidade (QAW)."
    link: "sessao-01-c4-e-requisitos/"
  - section: "Encontro 2"
    icon: "lucide/blocks"
    title: "S2 — Contêineres e componentes"
    text: "Diagramas de contêineres e de componentes do C4 e mecanismos técnicos de arquitetura."
    link: "sessao-02-c4-conteineres-e-componentes/"
  - section: "Encontro 3"
    icon: "lucide/server"
    title: "S3 — Implantação"
    text: "Diagrama de implantação do C4: nós e instâncias, Docker e Kubernetes, zonas de rede, nuvem híbrida, disponibilidade e ambientes."
    link: "sessao-03-c4-implantacao/"
  - section: "Encontro 4"
    icon: "lucide/shield-check"
    title: "S4 — Táticas"
    text: "Táticas de confiabilidade, desempenho e segurança nos diagramas de contêineres, de componentes e de implantação, e o diagrama dinâmico de uma falha."
    link: "sessao-04-c4-taticas/"
  - section: "Referência"
    icon: "lucide/book-open"
    title: "Bibliografia"
    text: "As fontes do workshop para aprofundar cada tema."
    link: "referencia/bibliografia/"
---

# Workshop: Solução técnica e arquitetura com o modelo C4

Este workshop prepara analistas de TI para descrever uma solução de software de modo que outra equipe, um arquiteto ou um gestor entenda o que ela faz, com quem conversa, onde roda e que qualidades precisa garantir. A representação usa o modelo C4 no draw.io, e os requisitos de qualidade são escritos como cenários verificáveis, organizados com FURPS+ e com o *Quality Attribute Workshop* (QAW).

**Público:** cerca de 20 analistas de TI, entre analistas de sistemas, analistas de negócio e desenvolvedores que mantêm ou evoluem soluções em produção.

**Formato:** quatro encontros remotos de cerca de duas horas cada, por videoconferência, com a modelagem feita no draw.io direto no navegador, sem código e sem instalação.

## Agenda

| Encontro | Tema |
|---|---|
| 1 | Espaço do problema e espaço da solução, diagrama de contexto do C4 e requisitos com FURPS+ e QAW |
| 2 | Diagramas de contêineres e de componentes do C4 e mecanismos técnicos de arquitetura |
| 3 | Diagrama de implantação do C4, com Docker e Kubernetes, zonas de rede, nuvem híbrida, disponibilidade e ambientes |
| 4 | Táticas de confiabilidade, desempenho e segurança nos diagramas do C4 e diagrama dinâmico |

## Sessões

| Sessão | Tema | Situação |
|---|---|---|
| [S1](sessao-01-c4-e-requisitos/index.md) | Espaço da solução, modelo C4 de contexto e requisitos FURPS+ | Roteiro completo |
| [S2](sessao-02-c4-conteineres-e-componentes/index.md) | Modelos C4 de contêineres e componentes e mecanismos técnicos | Roteiro completo |
| [S3](sessao-03-c4-implantacao/index.md) | Diagrama de implantação do C4: ambientes, rede e disponibilidade | Roteiro completo |
| [S4](sessao-04-c4-taticas/index.md) | Táticas de confiabilidade, desempenho e segurança nos diagramas do C4 | Roteiro completo |

## Pré-requisitos

Você deve chegar sabendo:

- descrever um processo de negócio da sua área e os sistemas que o apoiam;
- ler um diagrama de caixas e setas, como um fluxograma ou um diagrama de integração;
- explicar o que é uma integração entre sistemas, seja chamada de API, troca de arquivo ou mensagem.

Não é preciso conhecer o modelo C4, FURPS+, o QAW nem o draw.io: a abertura do primeiro encontro traz uma enquete rápida sobre esses quatro temas, e quem conduz ajusta a profundidade dos exemplos ao resultado.

## Preparação do participante

Antes do encontro 1:

1. Teste o acesso ao draw.io em <https://app.diagrams.net> no navegador que você vai usar na aula e crie um diagrama em branco.
2. Escolha onde salvar os arquivos: Google Drive, OneDrive ou o próprio computador.
3. Confira câmera, microfone e compartilhamento de tela na plataforma de videoconferência. Na prática em duplas, uma pessoa compartilha a tela com o draw.io.

Entre os encontros 1 e 2, termine o [exercício 3 da S1](sessao-01-c4-e-requisitos/exercicios.md#3-requisitos-de-qualidade-no-formato-do-qaw), com um cenário de qualidade para cada categoria do FURPS+, e, se puder, faça o exercício 2. Os cenários do exercício 3 e o diagrama de contexto do exercício 1 ou do exercício 2 são o ponto de partida do encontro 2.

Entre os encontros 2 e 3, termine o [exercício 1 da S2](sessao-02-c4-conteineres-e-componentes/exercicios.md#1-diagrama-de-conteineres-do-sistema-de-contratacao). O diagrama de contêineres desse exercício é o ponto de partida do encontro 3, e vale anotar onde rodam hoje os contêineres da solução que você conhece.

Entre os encontros 3 e 4, termine o [exercício 2 da S3](sessao-03-c4-implantacao/exercicios.md#2-ambiente-de-producao-do-sistema-de-contratacao). Os diagramas de componentes da S2 e de produção da S3 são o ponto de partida da prática 2 do encontro 4.

Depois do encontro 4, faça o [exercício 4 da S4](sessao-04-c4-taticas/exercicios.md#4-uma-solucao-do-seu-trabalho-com-taticas) com uma solução do seu trabalho. Pense desde já em qual solução você vai usar: ela precisa ser uma que você conhece bem e cujos nomes você possa trocar por nomes genéricos, porque os diagramas não são publicados.

## Critérios de sucesso

Ao final dos quatro encontros, cada participante tem:

- Um diagrama de contexto (C4 nível 1) em `.drawio`, exportado em PNG ou SVG, feito no exercício 1 ou no exercício 2.
- Um cenário de qualidade no formato do QAW para cada categoria do FURPS+, com medida da resposta.
- Os diagramas de implantação dos ambientes de homologação e de produção de um caso, com nós, instâncias, zonas de rede, réplicas e failover.
- O diagrama dinâmico da falha de uma dependência, com as chamadas numeradas, e as táticas de confiabilidade, desempenho e segurança de um caso marcadas nos diagramas de contêineres, de componentes e de implantação.
- Os diagramas de contexto, de contêineres, de componentes e de implantação e um diagrama dinâmico de uma solução do próprio trabalho, com três táticas e o registro de uma decisão arquitetural que compare duas alternativas.

## Fora de escopo

- Implementação, código e configuração de infraestrutura: o encontro 3 desenha onde a solução roda, sem ensinar a configurar Docker, Kubernetes, redes ou nuvem.
- Escolha de fornecedor de nuvem: os diagramas usam nós genéricos, sem serviços nem ícones de um provedor.
- O nível 4 do C4 (código) e notações como UML e ArchiMate.
- Ferramentas de modelagem além do draw.io.
- Avaliação formal ou nota: os exercícios servem para o próprio participante conferir o resultado.
- Publicação dos diagramas de sistemas reais dos participantes.
- Implementação das táticas, como a configuração de bibliotecas de resiliência, filas ou gateways: o encontro 4 mostra onde cada tática aparece no diagrama.
- Táticas de suportabilidade, usabilidade e restrições, cujos mecanismos estão na S2.
