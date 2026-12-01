# S2 — Modelos C4 de contêineres e componentes e mecanismos técnicos

> **Pergunta-guia:** Depois de mostrar com quem a sua solução conversa, como você explica o que existe dentro dela e por que ela foi montada assim?

## Problema

O diagrama de contexto da S1 mostra a solução como uma caixa só. Para discutir desempenho, disponibilidade ou segurança, é preciso abrir essa caixa: saber quais aplicações, bancos de dados e filas a compõem, que componentes existem dentro de cada aplicação e que mecanismo técnico atende cada cenário de qualidade. Sem esse detalhamento, as decisões de arquitetura continuam sem uma justificativa registrada que outra equipe possa conferir mais tarde.

## Visão geral

A S2 parte do que cada participante produziu na S1: o diagrama de contexto do exercício 1 ou do exercício 2 e os cenários de qualidade do exercício 3, um para cada categoria do FURPS+. Com esse material, o encontro desenha os níveis 2 (contêineres) e 3 (componentes) do modelo C4 no draw.io e relaciona os cenários de qualidade a mecanismos técnicos de arquitetura, como integração por API ou mensageria, persistência, autenticação e autorização, cache, observabilidade e tratamento de falhas. Ao final, cada participante aplica o mesmo percurso a uma solução do próprio trabalho: desenha os diagramas de contexto, de contêineres e de componentes e registra uma decisão arquitetural que os justifique.

Os objetivos de aprendizagem, o roteiro cronometrado e a prática desta sessão ainda aguardam aprovação, e esta página recebe o roteiro completo assim que a proposta for aprovada.

## Material trazido da S1

- O arquivo `.drawio` com o diagrama de contexto do exercício 1 ou do exercício 2, exportado também em PNG ou SVG.
- Os cenários de qualidade do exercício 3, no formato do QAW, um para cada categoria do FURPS+.
