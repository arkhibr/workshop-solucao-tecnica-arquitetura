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

- Dois encontros remotos de 120 minutos, numa quarta e numa sexta-feira da mesma semana.
- Ferramenta: draw.io no navegador (app.diagrams.net), sem instalação. O participante precisa de uma conta onde salvar arquivos (Google Drive, OneDrive ou o próprio computador).
- Só modelagem. Não há código nem ambiente para instalar.
- O caso público usado em aula é a jornada de uma reclamação registrada num portal de reclamações de consumidores (Reclame Aqui). A "solução atual" é um caso fictício. Nenhum material cita a empresa do público.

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
8. **Criar** o diagrama C4 nível 1 de uma solução do próprio trabalho, acompanhado de pelo menos três cenários de qualidade priorizados.

### Relação entre objetivos, blocos da agenda e exercícios

A agenda de 120 minutos foi definida pelo solicitante, e a tabela indica em que bloco cada objetivo é trabalhado e qual exercício o verifica; a posição exata de cada exercício no roteiro fica a critério do organizador.

| Bloco da agenda | Tempo | Objetivos | Exercícios | Como o exercício entra no bloco |
|---|---|---|---|---|
| Abertura e expectativas | 10 min | (diagnóstico) | enquete de pré-conhecimento | Quatro perguntas de sim ou não sobre C4, FURPS+, QAW e draw.io |
| Espaço do problema e espaço da solução | 15 min | 1 | 4 | Enquete com as seis frases do exercício 4, nos últimos 4 minutos |
| Representação das soluções atuais; C4 nível 1 | 15 min | 2 | 1, 6 | Exercício 1 como pergunta rápida no chat; exercício 6 como enquete |
| Exemplo Reclame Aqui | 20 min | 2, 6 | 9 (prévia) | O facilitador mostra o diagrama de contexto da jornada e pede ao grupo que aponte um problema do tipo cobrado no exercício 9 |
| Exemplo de uma solução atual | 20 min | 4 | 7 | Demonstração de 8 minutos e exercício 7 em duplas, em salas simultâneas, por 12 minutos |
| Organização de requisitos FURPS+ e QAW | 30 min | 3, 5 | 2, 3, 5, 8 | Exercícios 2, 3 e 5 como enquetes (8 min); exercício 8 em duplas (15 min); discussão de dois cenários (7 min) |
| Folga | 10 min | | | Perguntas e atraso de blocos |

Os exercícios 9, 10 e 11 ficam para depois da aula. O exercício 11 é obrigatório antes da sessão 2, porque o diagrama de contexto e os cenários produzidos nele são o ponto de partida dela. Os exercícios 9 e 10 são recomendados e servem de treino para o 11.

### Entregas da sessão 1 para a sessão 2

Cada participante chega à sessão 2 com:

- um arquivo `.drawio` com o diagrama de contexto de uma solução do seu trabalho, exportado também em PNG ou SVG;
- uma tabela com pelo menos três cenários de qualidade no formato do QAW, em pelo menos três categorias diferentes do FURPS+, com prioridade atribuída;
- um parágrafo que descreve o problema que a solução resolve, separado da descrição da solução.

A sessão 2 abre a caixa do sistema em escopo e desenha os contêineres e componentes. Os cenários de qualidade justificam as decisões desse detalhamento: um cenário de disponibilidade, por exemplo, leva a discutir fila, repetição e réplica.

### Avaliação

A avaliação é formativa e sem nota: as enquetes de Recordar e Compreender mostram ao facilitador o que precisa ser retomado no bloco seguinte. Os exercícios de Aplicar têm critérios de avaliação com pesos, para que as duplas confiram o próprio resultado antes da discussão. Os exercícios de Analisar, Avaliar e Criar são discutidos no início da sessão 2, com dois ou três participantes apresentando o próprio diagrama.

### Adaptações ao encontro remoto

- Enquetes da plataforma de videoconferência para Recordar e Compreender, com a resposta comentada logo em seguida.
- Salas simultâneas de duas pessoas para os exercícios de Aplicar. Uma pessoa compartilha a tela com o draw.io e a outra conduz a leitura do enunciado.
- Um modelo `.drawio` com as formas do C4 nível 1 (pessoa, sistema em escopo, sistema externo e legenda) é distribuído no início da sessão, para que a prática não gaste tempo com a montagem das formas. O modelo é produzido na oficina de ferramentas.

### Riscos pedagógicos

- **Descer de nível cedo demais.** Analistas que conhecem a solução por dentro tendem a desenhar banco de dados, API e fila no diagrama de contexto. Os exercícios 6 e 9 tratam esse ponto diretamente.
- **Requisito de qualidade vago.** Frases como "o sistema deve ser rápido" são comuns na documentação existente. O exercício 10 pede que o participante reescreva essas frases como cenários com medida.
- **Exposição de dados da empresa.** O diagrama do exercício 11 é de uso do participante e não é publicado. Quem for apresentar o próprio diagrama na sessão 2 pode trocar nomes de sistemas por nomes genéricos.

## Sessão 2: C4 de contêineres e componentes e mecanismos técnicos (proposta preliminar)

A sessão 2 ainda depende da aprovação do solicitante, por isso os objetivos abaixo são uma proposta inicial que pode mudar, e a sessão segue com `completa = false` em `workshop.toml` até a aprovação.

Ao final desta sessão, o participante deve ser capaz de:

1. **Explicar** a diferença entre contêiner e componente no modelo C4 e o público de cada diagrama.
2. **Aplicar** a notação do C4 níveis 2 e 3 no draw.io, partindo do diagrama de contexto produzido na sessão 1.
3. **Relacionar** cada cenário de qualidade da sessão 1 a um mecanismo técnico de arquitetura (integração por API ou mensageria, persistência, autenticação e autorização, cache, observabilidade, tratamento de falhas).
4. **Avaliar** duas alternativas de decomposição em contêineres contra os cenários de qualidade priorizados.
5. **Criar** os diagramas de contêineres e de componentes de uma solução do próprio trabalho, com o registro de uma decisão arquitetural que os justifique.

Os exercícios da sessão 2 serão escritos depois da aprovação desta proposta.
