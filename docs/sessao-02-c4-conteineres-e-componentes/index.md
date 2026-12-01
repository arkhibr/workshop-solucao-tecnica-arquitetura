# S2 — Modelos C4 de contêineres e componentes e mecanismos técnicos

> **Pergunta-guia:** Depois de mostrar com quem a sua solução conversa, como você explica o que existe dentro dela e por que ela foi montada assim?

## Problema

O diagrama de contexto da S1 mostra a solução como uma caixa só. Para discutir desempenho, disponibilidade ou segurança, é preciso abrir essa caixa: saber quais aplicações, bancos de dados e filas a compõem, que componentes existem dentro de cada aplicação e que mecanismo técnico atende cada cenário de qualidade. Sem esse detalhamento, as decisões de arquitetura continuam sem uma justificativa registrada que outra equipe possa conferir mais tarde.

## Objetivos de aprendizagem

Ao final desta sessão, o participante deve ser capaz de:

1. **Explicar** a diferença entre contêiner e componente no modelo C4 e o público de cada diagrama.
2. **Aplicar** a notação do C4 nível 2 no draw.io, partindo do diagrama de contexto do exercício 1 ou do exercício 2 da sessão 1.
3. **Analisar** a descrição de um contêiner para separar os componentes dele, os outros contêineres do sistema e os sistemas externos.
4. **Relacionar** cada cenário de qualidade do exercício 3 da sessão 1 a um mecanismo técnico de arquitetura e ao contêiner ou componente onde ele aparece.
5. **Criar** os diagramas de contexto, de contêineres e de componentes de uma solução do próprio trabalho, com o registro de uma decisão arquitetural que compare duas alternativas.

## Roteiro da sessão

A sessão alterna teoria e prática em seis blocos iguais, e cada prática resolve o exercício de mesmo número com o modelo `.drawio` da oficina correspondente.

| # | Página | Bloco | Tempo | Resultado esperado |
|---|---|---|---|---|
| 1 | [Diagrama de contêineres](diagrama-de-conteineres.md) e [Exemplo arquitetural](exemplo-arquitetural.md) | Teoria: contêineres | 20 min | Participante define contêiner no C4, lê o diagrama de contêineres do exemplo montado em passos e aponta a tecnologia de cada caixa e o protocolo de cada seta |
| 2 | [Oficina: contêineres no draw.io](oficina-de-ferramentas.md) | Prática: do contexto aos contêineres | 20 min | Duplas em salas simultâneas resolvem o [exercício 1](exercicios.md#1-diagrama-de-conteineres-do-sistema-de-contratacao) a partir do modelo `.drawio` distribuído |
| 3 | [Diagrama de componentes](diagrama-de-componentes.md) e [Estudo de caso](estudo-de-caso.md) | Teoria: componentes | 20 min | Participante lê o diagrama de componentes do estudo de caso montado por fluxo e decide quando vale e quando não vale desenhar o nível 3 |
| 4 | [Oficina: componentes no draw.io](oficina-de-componentes.md) | Prática: o que fica dentro do contêiner | 20 min | Duplas resolvem o [exercício 2](exercicios.md#2-diagrama-de-componentes-da-api-de-contratacao), separando componentes, outros contêineres e sistemas externos |
| 5 | [Mecanismos técnicos de arquitetura](mecanismos-tecnicos.md) | Teoria: mecanismos técnicos | 20 min | Tabela de mecanismos lida em conjunto e um cenário de qualidade da S1 resolvido com a turma, com o lugar do mecanismo nos níveis 2 e 3 |
| 6 | [Oficina: mecanismos nos diagramas](oficina-de-mecanismos.md) | Prática: dos cenários aos mecanismos | 20 min | Duplas resolvem o [exercício 3](exercicios.md#3-mecanismos-tecnicos-para-os-cenarios-de-qualidade); combinação de qual solução cada participante usa no [exercício 4](exercicios.md#4-uma-solucao-do-seu-trabalho-nos-tres-niveis) |
| | [Exercícios](exercicios.md) e [Síntese e referências](sintese-e-referencias.md) | Depois da aula | fora da soma | O exercício 4 fecha o workshop, e a síntese reúne as ideias essenciais dos dois encontros |
| | | | **120 min** | |

## Como conduzir

- Abra a teoria 1 com a definição de contêiner do C4 antes de qualquer desenho. O grupo tende a ler "contêiner" como contêiner de implantação, e a confusão se desfaz quando a página mostra que o termo cobre uma aplicação ou um armazenamento de dados.
- Nas práticas, a dupla tem uma pessoa no draw.io e outra lendo o enunciado. Visite as salas, aponte o elemento fora do nível ou a seta sem rótulo e deixe a dupla corrigir.
- Na prática 2, o Motor de Preços e o Worker de Integrações foram colocados para provocar a decisão entre componente e contêiner. Deixe a dupla discutir antes de revelar a resposta.
- Mantenha poucos componentes por diagrama e monte o diagrama por fluxo, um de cada vez. Se a dupla encher o diagrama, pergunte que fluxo cada seta atende.
- A sessão não tem folga. Se uma prática atrasar, a dupla segue a entrega mínima da oficina correspondente e completa o exercício depois da aula. Não tire tempo do bloco seguinte.
- Na prática 3, combine com cada participante qual solução do trabalho dele será usada no exercício 4, para que ninguém comece o exercício sem escolha feita.
- Diagramas de sistemas reais dos participantes não são publicados. Quem quiser mostrar o próprio trabalho pode trocar os nomes por nomes genéricos.
- Retome o que cada participante trouxe da S1: o diagrama de contexto do exercício 1 ou do exercício 2 e os cenários de qualidade do exercício 3. Eles são o ponto de partida dos exercícios 1 e 3 desta sessão.

**Próxima página:** [Diagrama de contêineres](diagrama-de-conteineres.md)
