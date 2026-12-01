# Espaço do problema e espaço da solução

Toda demanda que chega à TI mistura duas descrições: a situação que alguém quer mudar e a forma que alguém já imaginou para mudá-la. Esta página mostra como separar as duas antes de desenhar qualquer diagrama, porque o diagrama de contexto e os requisitos de qualidade das próximas páginas dependem dessa separação.

## Os dois espaços

O espaço do problema reúne o que acontece no mundo do negócio: quem sofre a dificuldade, em que situação ela aparece, que consequência ela traz e que resultado seria aceitável. Ele é descrito com palavras de quem trabalha no processo, como prazo, cliente, reclamação, pedido e instalação, e quase nunca com nomes de tecnologia.

O espaço da solução reúne as escolhas sobre a máquina que vai atuar nesse mundo: funcionalidades, telas, integrações, filas, bancos de dados e linguagens. Michael Jackson descreve essa divisão separando os requisitos, que falam de fenômenos do mundo onde o problema está, da especificação, que descreve o comportamento da máquina na fronteira com esse mundo ([Jackson, 2001](../referencia/bibliografia.md#jackson-2001-problem-frames)).

A distinção importa na prática porque uma frase do espaço da solução escrita cedo demais fecha alternativas. Se a demanda já chega dizendo "criar uma fila entre o portal e o CRM", a discussão passa a ser sobre a fila, e ninguém pergunta se o atraso vem da integração ou de uma etapa manual que a fila não resolve.

![O espaço do problema reúne quem sofre, a consequência e a medida, enquanto o espaço da solução reúne funcionalidade, integração e tecnologia, com o diagrama de contexto na fronteira entre os dois.](../assets/images/s1-espaco-problema-solucao.svg)

| Frase da demanda | Espaço | Sinal que denuncia o espaço |
|---|---|---|
| "O gestor não sabe em que etapa os pedidos ficam parados." | Problema | Descreve uma falta de informação de uma pessoa |
| "Pedidos atendidos depois de 48 horas geram multa contratual." | Problema | Descreve uma consequência de negócio com medida |
| "O painel vai mostrar os pedidos por vencimento." | Solução | Descreve uma funcionalidade proposta |
| "A integração será feita por mensageria." | Solução | Escolhe um mecanismo técnico |

!!! question "Antes de continuar"
    Pense na última demanda que chegou à sua equipe. A primeira frase dela descrevia uma dificuldade de alguém ou uma funcionalidade a construir? Se era uma funcionalidade, tente escrever a dificuldade que motivou o pedido em uma frase, sem citar sistema nem tecnologia.

## Separar os espaços numa demanda real

Uma leitura em três passos ajuda a separar o que está misturado. Primeiro, marque as frases que citam tecnologia, tela, integração ou funcionalidade; elas pertencem ao espaço da solução e ficam guardadas para depois. Em seguida, para cada frase marcada, pergunte que dificuldade ela pretende resolver e escreva essa dificuldade com as palavras do negócio. Por fim, confira se cada dificuldade tem uma consequência e, quando possível, um número que permita saber se ela foi resolvida, como um prazo, um volume ou um custo.

O resultado é um parágrafo curto sobre o problema, que serve de ponto de partida para o diagrama de contexto e para os cenários de qualidade. O [exercício 4](exercicios.md#4-contexto-e-cenarios-de-qualidade-de-uma-solucao-do-seu-trabalho) pede exatamente esse parágrafo, com até cinco linhas e sem citar tecnologia.

## A separação no restante da sessão

O diagrama de contexto do C4 fica na fronteira entre os dois espaços. Ele mostra as pessoas e os sistemas do mundo do problema e trata o sistema em escopo como uma única caixa, sem abrir as escolhas técnicas internas ([Brown, c4model.com](../referencia/bibliografia.md#brown-c4-model)). Os cenários de qualidade do QAW também começam no espaço do problema, porque o estímulo, o ambiente e a medida da resposta são descritos pelo que o negócio observa ([Bass, Clements e Kazman, 2021](../referencia/bibliografia.md#bass-2021-saip)).

As decisões de contêineres, componentes e mecanismos técnicos ficam para a sessão 2, quando a caixa do sistema for aberta. Até lá, toda vez que uma tecnologia aparecer na conversa, registre a decisão numa lista à parte e volte à pergunta sobre quem tem o problema e qual é a consequência dele.

!!! tip "Aplique agora"
    Leia o texto do [exercício 2](exercicios.md#2-diagrama-de-contexto-da-contratacao-de-banda-larga) e marque as frases que descrevem uma escolha técnica, como o motor de preços e o banco de propostas. Para cada uma, escreva ao lado a dificuldade do cliente ou da operadora que ela provavelmente tenta resolver.

**Próxima página:** [Modelo C4: diagrama de contexto](modelo-c4-contexto.md)
