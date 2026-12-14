---
template: home.html
title: "Início"
hide:
  - navigation
  - toc
  - footer
banner:
  title: "Solução técnica e arquitetura com o modelo C4"
  text: "Workshop para analistas de TI: representar uma solução com o modelo C4 no draw.io e escrever requisitos de qualidade como cenários verificáveis."
  button:
    label: "Começar pela S1"
    link: "sessao-01-c4-e-requisitos/"
  button2:
    label: "Ir para a S2"
    link: "sessao-02-c4-conteineres-e-componentes/"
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
  - section: "Referência"
    icon: "lucide/book-open"
    title: "Bibliografia"
    text: "As fontes do workshop para aprofundar cada tema."
    link: "referencia/bibliografia/"
---

# Workshop: Solução técnica e arquitetura com o modelo C4

Este workshop prepara analistas de TI para descrever uma solução de software de modo que outra equipe, um arquiteto ou um gestor entenda o que ela faz, com quem conversa e que qualidades precisa garantir. A representação usa o modelo C4 no draw.io, e os requisitos de qualidade são escritos como cenários verificáveis, organizados com FURPS+ e com o *Quality Attribute Workshop* (QAW).

**Público:** cerca de 20 analistas de TI, entre analistas de sistemas, analistas de negócio e desenvolvedores que mantêm ou evoluem soluções em produção.

**Formato:** dois encontros remotos de cerca de duas horas cada, por videoconferência, com a modelagem feita no draw.io direto no navegador, sem código e sem instalação.

## Agenda

| Encontro | Tema |
|---|---|
| 1 | Espaço do problema e espaço da solução, diagrama de contexto do C4 e requisitos com FURPS+ e QAW |
| 2 | Diagramas de contêineres e de componentes do C4 e mecanismos técnicos de arquitetura |

## Sessões

| Sessão | Tema | Situação |
|---|---|---|
| [S1](sessao-01-c4-e-requisitos/index.md) | Espaço da solução, modelo C4 de contexto e requisitos FURPS+ | Roteiro completo |
| [S2](sessao-02-c4-conteineres-e-componentes/index.md) | Modelos C4 de contêineres e componentes e mecanismos técnicos | Roteiro completo |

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

Depois do encontro 2, faça o exercício 4 da S2 com uma solução do seu trabalho. Pense desde já em qual solução você vai usar: ela precisa ser uma que você conhece bem e cujos nomes você possa trocar por nomes genéricos, porque os diagramas não são publicados.

## Critérios de sucesso

Ao final dos dois encontros, cada participante tem:

- um diagrama de contexto (C4 nível 1) em `.drawio`, exportado em PNG ou SVG, feito no exercício 1 ou no exercício 2;
- um cenário de qualidade no formato do QAW para cada categoria do FURPS+, com medida da resposta;
- os diagramas de contexto, de contêineres e de componentes de uma solução do próprio trabalho, com o registro de uma decisão arquitetural que compare duas alternativas.

## Fora de escopo

- Implementação, código e configuração de infraestrutura.
- O nível 4 do C4 (código) e notações como UML e ArchiMate.
- Ferramentas de modelagem além do draw.io.
- Avaliação formal ou nota: os exercícios servem para o próprio participante conferir o resultado.
- Publicação dos diagramas de sistemas reais dos participantes.
