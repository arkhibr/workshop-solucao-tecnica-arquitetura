# Exemplo arquitetural: a falha do CRM

Esta página aplica as táticas de confiabilidade ao Sistema de Coordenação de Reclamações, o mesmo do exemplo arquitetural das sessões anteriores. O cenário é a falha do CRM durante o horário comercial. O diagrama de componentes da API de Casos é montado em quatro passos, e um diagrama dinâmico mostra, em ordem, o que acontece quando o analista abre um caso com o CRM fora do ar. As táticas e os números que as definem, como os 2 s do tempo limite, são decisões deste caso fictício.

## O cenário e as táticas escolhidas

O cenário vem da S1: o CRM deixa de responder às consultas, e o sistema mantém o caso em tratamento e registra o protocolo depois, com 100% dos protocolos registrados em até 1 h depois da volta do CRM ([cenários da S1](../sessao-01-c4-e-requisitos/cenarios-de-qualidade-qaw.md#tolerancia-a-falhas)). Na S2, a [página de mecanismos](../sessao-02-c4-conteineres-e-componentes/mecanismos-tecnicos.md#mecanismos-para-os-outros-cenarios-dos-exemplos) registrou "tratamento de falhas, com protocolo pendente e repetição" na descrição da API de Casos. A equipe detalhou esse registro em quatro táticas, cada uma com o número que a define e o lugar onde ela fica no diagrama:

| Tática | Decisão | Onde fica |
|---|---|---|
| Tempo limite | O adaptador desiste da chamada ao CRM depois de 2 s | Adaptador do CRM e tecnologia da seta |
| Repetição | Até 2 novas tentativas, com espera de 1 s e depois de 2 s | Adaptador do CRM |
| Disjuntor | Abre depois de 5 falhas seguidas e testa o CRM a cada 30 s | Adaptador do CRM |
| Fila | O pedido de protocolo pendente fica na Fila de Protocolos até o CRM voltar | Contêiner novo, ligado ao adaptador |

A Fila de Protocolos é um contêiner novo. Por isso ela entra primeiro no diagrama de contêineres do sistema, como mostra a ficha da [fila](taticas-de-confiabilidade.md#fila), e depois neste recorte de componentes.

## Construção do diagrama em quatro passos

O recorte mostra só os componentes da API de Casos que participam da chamada ao CRM. Os elementos novos aparecem em cor plena, e os dos passos anteriores, esmaecidos, nas mesmas posições do diagrama final.

### 1. A fronteira e a chamada ao CRM

![A fronteira da API de Casos com o Serviço de Casos e o Adaptador do CRM, ligados pela seta pede o protocolo ao.](../assets/images/reclame-aqui-taticas-componentes-passo-1.svg)

O desenho começa pela chamada que a falha afeta. O Serviço de Casos registra o caso e pede o protocolo ao Adaptador do CRM, o único componente que conversa com o CRM.

### 2. Quem pede e quem responde

![A Aplicação de Atendimento entra acima da fronteira, o Controlador de Casos entra à esquerda do serviço e o CRM entra abaixo do adaptador.](../assets/images/reclame-aqui-taticas-componentes-passo-2.svg)

A Aplicação de Atendimento chama o Controlador de Casos, que entrega o caso ao serviço, e o CRM fica fora da fronteira, porque é mantido por outra equipe.

### 3. As táticas da chamada ao CRM

![Três etiquetas verdes entram à direita do Adaptador do CRM: tempo limite, repetição e disjuntor, cada uma com o número que a define.](../assets/images/reclame-aqui-taticas-componentes-passo-3.svg)

As três táticas ficam no adaptador e não criam caixa. As etiquetas ficam ao lado dele, e a seta para o CRM passa a dizer o limite de 2 s na tecnologia.

### 4. O pedido pendente

![A Fila de Protocolos entra abaixo e à esquerda da fronteira, ligada ao adaptador, com a etiqueta verde da fila.](../assets/images/reclame-aqui-taticas-componentes-passo-4.svg)

Quando o disjuntor está aberto, o adaptador publica o pedido de protocolo na Fila de Protocolos e o consome quando o CRM volta.

## O diagrama completo

![Diagrama de componentes da API de Casos com as táticas de confiabilidade: a Aplicação de Atendimento chama o Controlador de Casos, que entrega o caso ao Serviço de Casos, que pede o protocolo ao Adaptador do CRM. O adaptador registra o protocolo no CRM com limite de 2 s e publica e consome os pedidos pendentes na Fila de Protocolos. Etiquetas verdes marcam tempo limite, repetição e disjuntor no adaptador e a fila, com legenda.](../assets/images/reclame-aqui-taticas-componentes.svg)

O arquivo editável está em [reclame-aqui-taticas-componentes.drawio](../assets/diagramas/reclame-aqui-taticas-componentes.drawio), e a tabela abaixo traz as setas em texto, para quem acompanha a aula com leitor de tela.

| Origem | Destino | Rótulo | Tecnologia |
|---|---|---|---|
| Aplicação de Atendimento | Controlador de Casos | abre e trata os casos por | JSON/HTTPS |
| Controlador de Casos | Serviço de Casos | entrega o caso ao | |
| Serviço de Casos | Adaptador do CRM | pede o protocolo ao | |
| Adaptador do CRM | CRM | registra o protocolo em | JSON/HTTPS, limite de 2 s |
| Adaptador do CRM | Fila de Protocolos | publica e consome os pedidos pendentes em | AMQP |

## A falha em ordem

O diagrama de componentes diz onde as táticas ficam, mas não mostra a ordem em que elas agem. O diagrama dinâmico abaixo mostra um caso aberto pelo analista logo depois que o CRM sai do ar, quando o disjuntor ainda está fechado.

![Diagrama dinâmico da falha do CRM: 1, a Aplicação de Atendimento abre o caso no Controlador de Casos. 2, o controlador entrega o caso ao Serviço de Casos. 3, o serviço pede o protocolo ao Adaptador do CRM. 4, o adaptador chama o CRM 3 vezes e espera 2 s em cada uma, sem resposta, em seta vermelha tracejada. 5, o adaptador abre o disjuntor e publica o pedido pendente na Fila de Protocolos. 6, o adaptador devolve protocolo pendente ao serviço, com legenda.](../assets/images/reclame-aqui-falha-crm-dinamico.svg)

O arquivo editável está em [reclame-aqui-falha-crm-dinamico.drawio](../assets/diagramas/reclame-aqui-falha-crm-dinamico.drawio).

| Nº | Origem | Destino | O que acontece |
|---|---|---|---|
| 1 | Aplicação de Atendimento | Controlador de Casos | O analista abre o caso do consumidor |
| 2 | Controlador de Casos | Serviço de Casos | O controlador entrega o caso ao serviço |
| 3 | Serviço de Casos | Adaptador do CRM | O serviço pede o protocolo |
| 4 | Adaptador do CRM | CRM | O adaptador chama o CRM 3 vezes, com limite de 2 s em cada uma, e não recebe resposta |
| 5 | Adaptador do CRM | Fila de Protocolos | Somadas às falhas do caso anterior, as falhas seguidas chegam a 5, o disjuntor abre e o pedido pendente vai para a fila |
| 6 | Adaptador do CRM | Serviço de Casos | O adaptador devolve "protocolo pendente", e o caso segue em tratamento |

Enquanto o disjuntor está aberto, os casos seguintes pulam a chamada 4: o adaptador publica o pedido na fila e devolve "protocolo pendente" na hora, como mostra a ficha do [disjuntor](taticas-de-confiabilidade.md#disjuntor). Quando o CRM volta, o disjuntor fecha e o adaptador consome a fila e registra os protocolos pendentes, o que atende a medida de 1 h do cenário.

!!! question "Antes de continuar"
    Na chamada 4, o analista espera até três tentativas de 2 s, mais as esperas entre elas. Esse tempo cabe no que a tela do analista aceita? Pense antes de seguir. A soma passa de 6 s e ultrapassa a medida de 3 s da ficha do [tempo limite](taticas-de-confiabilidade.md#tempo-limite). A equipe tem duas saídas: reduzir as tentativas na chamada feita durante a tela ou deixar a repetição só para o consumo da fila, fora da espera do analista.

## Leitura guiada

Na aula, a leitura dos dois diagramas segue três perguntas:

1. **Onde fica cada tática?** Três no adaptador, como etiquetas, e uma como contêiner novo, a fila.
2. **Em que ordem elas agem?** Primeiro o tempo limite e a repetição, depois o disjuntor e, por fim, a fila, como mostram os números do diagrama dinâmico.
3. **Qual é o efeito colateral?** O analista vê "protocolo pendente" e precisa saber o que isso significa, e a equipe passa a operar e acompanhar mais uma fila.

!!! tip "Aplique agora"
    Escreva em uma frase o que o analista vê na tela no passo 6 e o que precisaria ser explicado no treinamento dele. Essa frase vira a resposta do cenário de usabilidade, que esta sessão não trata.

**Próxima página:** [Oficina: a falha de uma dependência](oficina-de-ferramentas.md)
