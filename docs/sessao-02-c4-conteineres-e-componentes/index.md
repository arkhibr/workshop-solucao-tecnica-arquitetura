# S2 — Modelos C4 de contêineres e componentes e mecanismos técnicos

> **Pergunta-guia:** Depois de mostrar com quem a sua solução conversa, como você explica o que existe dentro dela e por que ela foi montada assim?

## Problema

O diagrama de contexto da S1 mostra a solução como uma caixa só. Para discutir desempenho, disponibilidade ou segurança, é preciso abrir essa caixa: saber quais aplicações, bancos de dados e filas a compõem, que componentes existem dentro de cada aplicação e que mecanismo técnico atende cada cenário de qualidade. Sem esse detalhamento, as decisões de arquitetura continuam sem uma justificativa registrada que outra equipe possa conferir mais tarde.

## Visão geral

A S2 parte do que cada participante produziu no exercício 11 da S1: o diagrama de contexto de uma solução do próprio trabalho e pelo menos três cenários de qualidade priorizados. Com esse material, o encontro desenha os níveis 2 (contêineres) e 3 (componentes) do modelo C4 no draw.io e relaciona os cenários de qualidade a mecanismos técnicos de arquitetura, como integração por API ou mensageria, persistência, autenticação e autorização, cache, observabilidade e tratamento de falhas.

Os objetivos de aprendizagem, o roteiro cronometrado e a prática desta sessão ainda aguardam aprovação, e esta página recebe o roteiro completo assim que a proposta for aprovada.

## Material trazido da S1

- O arquivo `.drawio` com o diagrama de contexto, exportado também em PNG ou SVG.
- A tabela com pelo menos três cenários de qualidade no formato do QAW, em categorias diferentes do FURPS+, com prioridade atribuída.
- O parágrafo que descreve o problema que a solução resolve, separado da descrição da solução.
