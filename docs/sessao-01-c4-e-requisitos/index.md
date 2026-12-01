# S1 — Espaço da solução, modelo C4 de contexto e requisitos FURPS+

> **Pergunta-guia:** Se outra equipe precisasse entender amanhã a solução que você mantém, que desenho e que requisitos você mostraria primeiro?

## Problema

Boa parte das soluções em produção existe na cabeça de quem as mantém. A documentação mistura a necessidade do negócio com detalhes de banco de dados e de integração, os diagramas de caixas e setas não dizem o que cada caixa é, e os requisitos de qualidade aparecem como frases do tipo "o sistema deve ser rápido". Quando uma demanda nova chega, cada equipe desenha a solução de um jeito, ninguém consegue comparar as propostas e as decisões de arquitetura ficam sem critério que as sustente.

## Objetivos de aprendizagem

Ao final desta sessão, o participante deve ser capaz de:

1. **Distinguir** afirmações do espaço do problema das afirmações do espaço da solução numa descrição de demanda.
2. **Explicar** o propósito do diagrama de contexto do C4 (nível 1) e os elementos que ele admite: pessoa, sistema em escopo, sistema externo e relacionamento rotulado.
3. **Classificar** requisitos nas categorias do FURPS+.
4. **Aplicar** a notação do C4 nível 1 no draw.io para representar uma solução descrita em texto.
5. **Escrever** cenários de atributos de qualidade com as seis partes do QAW: fonte do estímulo, estímulo, artefato, ambiente, resposta e medida da resposta.
6. **Analisar** um diagrama de contexto para encontrar elementos fora do nível, relacionamentos sem rótulo e fronteiras mal traçadas.
7. **Avaliar** se um cenário de qualidade pode ser verificado, a partir da medida da resposta.
8. **Criar** o diagrama C4 nível 1 de uma solução do próprio trabalho, acompanhado de pelo menos três cenários de qualidade priorizados.

![Cinco etapas da sessão em sequência: espaço do problema, diagrama de contexto C4, FURPS+, cenários do QAW e exercício 3, com um cenário para cada categoria do FURPS+, cada etapa com o produto que gera.](../assets/images/s1-percurso-sessao.svg)

## Roteiro da sessão (1h51, quarta-feira)

| # | Página | Bloco | Tempo | Resultado esperado |
|---|---|---|---|---|
| 1 | Esta visão geral | Abertura e expectativas | 5 min | Turma apresentada, expectativas registradas no chat e enquete de pré-conhecimento sobre C4, FURPS+, QAW e draw.io respondida |
| 2 | [Espaço do problema e espaço da solução](espaco-do-problema-e-da-solucao.md) | Espaço do problema e espaço da solução | 10 min | Participante separa necessidade de resposta técnica; frases técnicas do texto do [exercício 2](exercicios.md#2-diagrama-de-contexto-da-contratacao-de-banda-larga) marcadas nos minutos finais |
| 3 | [Modelo C4: diagrama de contexto](modelo-c4-contexto.md) | Representação das soluções atuais; C4 nível 1 | 15 min | Participante reconhece os quatro elementos do nível 1; turma diz no chat o que fica fora da caixa do sistema |
| 4 | [Exemplo arquitetural: a jornada de uma reclamação](exemplo-arquitetural.md) | Exemplo Reclame Aqui | 15 min | Diagrama de contexto da jornada lido em conjunto; turma identifica os elementos que ficam dentro da caixa do sistema |
| 5 | [Estudo de caso: uma solução atual](estudo-de-caso.md) | Exemplo de uma solução atual | 10 min | Demonstração da passagem do texto da ativação de rede para o diagrama de contexto |
| 6 | [Oficina: C4 nível 1 no draw.io](oficina-de-ferramentas.md) | Exemplo de uma solução atual | 20 min | Duplas em salas simultâneas resolvem o [exercício 1](exercicios.md#1-diagrama-de-contexto-da-jornada-de-uma-reclamacao) a partir do modelo `.drawio` distribuído |
| 7 | [Requisitos com FURPS+](requisitos-furps.md) | Organização de requisitos | 10 min | Oito atributos da agenda situados nas categorias do FURPS+, com enquete rápida sobre a categoria de cada atributo |
| 8 | [Cenários de atributos de qualidade (QAW)](cenarios-de-qualidade-qaw.md) | Organização de requisitos | 6 min | Participante nomeia as seis partes de um cenário, a partir do exemplo completo da página; primeiro cenário do [exercício 3](exercicios.md#3-requisitos-de-qualidade-no-formato-do-qaw) iniciado em conjunto |
| 9 | [Exercícios](exercicios.md) | Organização de requisitos | 20 min | Duplas escrevem os cenários do [exercício 3](exercicios.md#3-requisitos-de-qualidade-no-formato-do-qaw) no formato do QAW, um para cada categoria do FURPS+ |
| | [Síntese e referências](sintese-e-referencias.md) | Depois da aula | fora da soma | Leitura de revisão das ideias essenciais e checklist antes da S2 |
| | | | **111 min** | |

Depois da aula, fora da soma: termine os cenários do [exercício 3](exercicios.md#3-requisitos-de-qualidade-no-formato-do-qaw) que ficaram incompletos em aula e faça o [exercício 2](exercicios.md#2-diagrama-de-contexto-da-contratacao-de-banda-larga), que é recomendado. A S2 parte dos cenários do exercício 3 e do diagrama de contexto do exercício 1 ou do exercício 2.

## Como conduzir

- Abra o encontro com a enquete de pré-conhecimento e use o resultado para decidir quanto tempo gastar nos conceitos de cada bloco. Se a maioria já conhece o C4, encurte a página de teoria e estenda a leitura do exemplo.
- Distribua o modelo `.drawio` com as formas do C4 nível 1 antes do bloco 5. Sem ele, as duplas gastam a prática montando formas.
- Nas enquetes, comente a resposta logo em seguida. O resultado mostra o que precisa ser retomado no bloco seguinte e não vale nota.
- Nas salas simultâneas, cada dupla tem uma pessoa no draw.io e outra lendo o enunciado. Visite as salas e não desenhe pelo participante: aponte o elemento fora do nível ou o relacionamento sem rótulo e deixe a dupla corrigir.
- Quando alguém desenhar banco de dados, fila ou API no diagrama de contexto, pare e pergunte quem é o usuário daquela caixa. Esse é o erro mais comum do grupo e volta na S2, quando a caixa do sistema for aberta.
- Na oficina, avise as salas quando faltarem 3 minutos para o fim dos 20. Nesse momento, cada dupla para de desenhar onde estiver e segue a [entrega mínima no tempo da aula](oficina-de-ferramentas.md#entrega-minima-no-tempo-da-aula): confere o que a oficina pede como mínimo, passa ao experimento C e salva e exporta o que tiver. O restante do diagrama fica para depois da aula. Não tire minutos do bloco de requisitos para estender a oficina.
- No bloco de requisitos, os 10 minutos do FURPS+ cobrem a leitura dos oito atributos e a enquete sobre a categoria de cada um. Se a enquete mostrar que a turma já domina as categorias, passe direto aos cenários e dê o tempo ganho ao exercício 3. A dupla que não terminar todos os cenários nos 20 minutos do bloco 9 completa os que faltam depois da aula, antes da S2.
- Feche o encontro lembrando o que cada participante traz para a S2: os cenários do exercício 3 e o diagrama de contexto do exercício 1 ou do exercício 2.
- Diagramas de sistemas reais dos participantes não são publicados. Quem quiser mostrar o próprio trabalho na S2 pode trocar os nomes por nomes genéricos.

**Próxima página:** [Espaço do problema e espaço da solução](espaco-do-problema-e-da-solucao.md)
