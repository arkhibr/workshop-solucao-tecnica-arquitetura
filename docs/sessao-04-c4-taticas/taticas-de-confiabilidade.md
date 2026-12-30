# Táticas de confiabilidade

As táticas de confiabilidade (R, no FURPS+) mantêm a solução respondendo quando uma dependência fica lenta ou cai, e preservam o trabalho que não pôde ser concluído. Esta página reúne cinco fichas, todas sobre o Sistema de Coordenação de Reclamações do exemplo arquitetural: tempo limite, repetição, disjuntor, fila e failover. Na aula, a teoria 1 apresenta o tempo limite, o disjuntor e a fila, e as demais fichas ficam para consulta.

![Mapa das táticas de confiabilidade em quatro colunas: no diagrama de componentes, 1 tempo limite, 2 repetição e 3 disjuntor, na descrição do adaptador e na seta. No diagrama de contêineres, 4 fila, como contêiner novo. No diagrama de implantação, 5 failover, como nó em espera. No diagrama dinâmico, a ordem das tentativas e o disjuntor que abre.](../assets/images/s4-taticas-confiabilidade.svg)

As cinco fichas partem do mesmo cenário da S1: o CRM deixa de responder às consultas, e o sistema precisa manter o caso em tratamento e registrar o protocolo depois, com 100% dos protocolos registrados em até 1 h depois da volta do CRM ([cenários da S1](../sessao-01-c4-e-requisitos/cenarios-de-qualidade-qaw.md#tolerancia-a-falhas)), e cada tática responde a uma parte desse cenário.

## Tempo limite

| Campo | Conteúdo |
|---|---|
| Problema | A API de Casos chama o CRM e espera sem limite. Quando o CRM fica lento, as chamadas presas ocupam a API e a tela do analista para de responder |
| Cenário de qualidade | Fonte: CRM. Estímulo: passa a responder em mais de 30 s. Artefato: integração com o CRM. Ambiente: horário comercial. Resposta: a API desiste da chamada e segue com o caso. Medida: nenhuma tela do analista espera mais de 3 s pelo CRM |
| Nível do C4 | Componentes: descrição do Adaptador do CRM e tecnologia da seta, como `[JSON/HTTPS, limite de 2 s]` |
| Mecanismo comum | Tempo limite de conexão e tempo limite de resposta, configurados no cliente HTTP do adaptador |
| Efeito colateral | Um valor curto demais transforma lentidão passageira em falha. Uma chamada que estourou o tempo pode ter produzido efeito no CRM mesmo assim |
| Quando não usar | Chamadas remotas sempre levam tempo limite. A decisão é o valor, que sai da medida do cenário e do tempo normal de resposta do CRM |

A Amazon Builders' Library recomenda definir tempo limite em toda chamada remota, tanto para a conexão quanto para a resposta, e lembra que um tempo esgotado não prova que a operação deixou de acontecer no destino ([Amazon, *Timeouts, retries, and backoff with jitter*](../referencia/bibliografia.md#amazon-timeouts-retries)).

**Antes**

![Antes do tempo limite: dentro da fronteira da API de Casos, o Serviço de Casos pede o protocolo ao Adaptador do CRM, que consulta o cliente no CRM por JSON/HTTPS, sem limite de tempo.](../assets/images/s4-ficha-tempo-limite-antes.svg)

**Depois**

![Depois do tempo limite: o mesmo recorte, com a seta do adaptador ao CRM marcada com limite de 2 s e a etiqueta verde da tática ao lado do Adaptador do CRM.](../assets/images/s4-ficha-tempo-limite-depois.svg)

## Repetição

| Campo | Conteúdo |
|---|---|
| Problema | Uma perda momentânea de conexão faz o registro do protocolo falhar, e o analista precisa repetir a operação à mão |
| Cenário de qualidade | Fonte: rede da operadora. Estímulo: uma chamada ao CRM falha por perda momentânea de conexão. Artefato: integração com o CRM. Ambiente: operação normal. Resposta: o adaptador tenta de novo. Medida: 99% das falhas passageiras resolvidas sem ação do analista |
| Nível do C4 | Componentes: descrição do Adaptador do CRM e tecnologia da seta. No diagrama dinâmico, as tentativas aparecem na ordem |
| Mecanismo comum | Política de repetição no cliente HTTP, com número máximo de tentativas e espera crescente entre elas |
| Efeito colateral | Cada tentativa aumenta a carga sobre um serviço que pode já estar sobrecarregado. Uma operação que não pode ser repetida com segurança pode ser executada duas vezes |
| Quando não usar | Quando a falha tende a durar, como o CRM fora do ar por manutenção, e quando a operação não pode ser repetida sem efeito duplicado |

O padrão *Retry* da Microsoft trata a repetição como resposta a falhas passageiras e não a recomenda para falhas que tendem a durar. O mesmo texto pede atenção à operação que não pode ser repetida com segurança ([Microsoft, *Retry pattern*](../referencia/bibliografia.md#microsoft-retry)). A Amazon chama a repetição de "egoísta", porque cada nova tentativa ocupa mais tempo do servidor ([Amazon, *Timeouts, retries, and backoff with jitter*](../referencia/bibliografia.md#amazon-timeouts-retries)).

**Antes**

![Antes da repetição: o Adaptador do CRM registra o protocolo no CRM em uma única tentativa.](../assets/images/s4-ficha-repeticao-antes.svg)

**Depois**

![Depois da repetição: a seta do adaptador ao CRM traz até 3 tentativas, e a etiqueta verde diz que o adaptador faz até 2 novas tentativas, com espera de 1 s e depois de 2 s.](../assets/images/s4-ficha-repeticao-depois.svg)

## Disjuntor

| Campo | Conteúdo |
|---|---|
| Problema | O CRM está fora do ar há 20 minutos. Cada novo caso espera o tempo limite e as tentativas, falha do mesmo jeito e ainda sobrecarrega o CRM quando ele volta |
| Cenário de qualidade | Fonte: CRM. Estímulo: fica fora do ar. Artefato: integração com o CRM. Ambiente: horário comercial. Resposta: o sistema deixa de chamar o CRM e mantém o caso com protocolo pendente. Medida: cada caso responde em até 1 s enquanto o CRM está fora |
| Nível do C4 | Diagrama dinâmico, que mostra a chamada que deixa de acontecer, e descrição do adaptador no diagrama de componentes |
| Mecanismo comum | Disjuntor no adaptador, com três estados: fechado, aberto e meio-aberto |
| Efeito colateral | Enquanto o disjuntor está aberto, todas as chamadas falham na hora, inclusive as que poderiam passar. A equipe precisa decidir o que fazer com o pedido recusado, como guardar na fila |
| Quando não usar | Para recursos locais em memória e como substituto do tratamento de erros da regra de negócio |

O disjuntor abre depois de um número de falhas recentes, recusa as chamadas por um tempo, passa a meio-aberto para testar se o serviço voltou e fecha de novo quando os testes dão certo ([Microsoft, *Circuit Breaker pattern*](../referencia/bibliografia.md#microsoft-circuit-breaker) e [Fowler, 2014](../referencia/bibliografia.md#fowler-2014-circuit-breaker)). A ficha usa dois diagramas dinâmicos, porque a diferença está na ordem das chamadas e não nas caixas.

**Antes**

![Antes do disjuntor, diagrama dinâmico: 1, o Serviço de Casos pede o protocolo ao Adaptador do CRM. 2, o adaptador chama o CRM e espera 2 s, sem resposta, em seta vermelha tracejada. 3, o adaptador devolve o erro ao serviço.](../assets/images/s4-ficha-disjuntor-antes.svg)

**Depois**

![Depois do disjuntor, diagrama dinâmico: 1, o Serviço de Casos pede o protocolo ao Adaptador do CRM. 2, o adaptador devolve na hora CRM indisponível, sem chamar o CRM. A etiqueta verde diz que o disjuntor abre depois de 5 falhas seguidas e testa o CRM de novo a cada 30 s.](../assets/images/s4-ficha-disjuntor-depois.svg)

## Fila

| Campo | Conteúdo |
|---|---|
| Problema | O registro do protocolo depende do CRM no ar. Se o CRM cai, o pedido se perde e o analista precisa lembrar de registrá-lo depois |
| Cenário de qualidade | Fonte: CRM. Estímulo: deixa de responder. Artefato: integração com o CRM. Ambiente: horário comercial. Resposta: o sistema guarda o pedido e registra o protocolo quando o CRM volta. Medida: 100% dos protocolos registrados em até 1 h depois da volta do CRM |
| Nível do C4 | Contêineres: a Fila de Protocolos entra como contêiner dentro da fronteira, ligada à API de Casos |
| Mecanismo comum | Fila de mensagens com entrega garantida, como o RabbitMQ já usado no sistema |
| Efeito colateral | A resposta passa a ser assíncrona: o analista vê "protocolo pendente". A equipe opera mais um contêiner e precisa acompanhar o tamanho da fila |
| Quando não usar | Quando quem pede precisa da resposta na hora para continuar, como a consulta de cobertura antes de mostrar o preço |

Uma fila entre a tarefa e o serviço que ela chama absorve as variações de carga e evita que a tarefa falhe junto com o serviço ([Microsoft, *Queue-Based Load Leveling pattern*](../referencia/bibliografia.md#microsoft-queue-load-leveling)). A integração por mensageria e a entrega garantida estão descritas no catálogo de Hohpe e Woolf ([Hohpe e Woolf, 2003](../referencia/bibliografia.md#hohpe-woolf-2003-eip)). A S2 já mostra a fila como contêiner, e esta ficha mostra a razão de ela existir neste cenário.

**Antes**

![Antes da fila: dentro da fronteira do Sistema de Coordenação de Reclamações, a API de Casos registra o protocolo no CRM por JSON/HTTPS.](../assets/images/s4-ficha-fila-antes.svg)

**Depois**

![Depois da fila: a Fila de Protocolos, em RabbitMQ, entra na fronteira ao lado da API de Casos, que publica e consome os pedidos pendentes por AMQP e registra o protocolo quando o CRM responde. A etiqueta verde diz que a fila guarda o pedido enquanto o CRM está fora.](../assets/images/s4-ficha-fila-depois.svg)

## Failover

| Campo | Conteúdo |
|---|---|
| Problema | O Banco de Casos roda numa única zona do provedor de nuvem. Se essa zona cai, nenhum caso pode ser lido ou gravado |
| Cenário de qualidade | Fonte: provedor de nuvem. Estímulo: a zona A fica fora do ar. Artefato: Banco de Casos. Ambiente: operação normal. Resposta: a cópia em espera na zona B assume. Medida: casos voltam a ser gravados em até 2 min, sem perder caso já gravado |
| Nível do C4 | Implantação: um nó em espera em outra zona, com a seta de replicação |
| Mecanismo comum | Banco gerenciado com cópia em espera e troca automática |
| Efeito colateral | O custo do banco dobra. A replicação síncrona aumenta o tempo de cada gravação, e a assíncrona pode perder as últimas gravações |
| Quando não usar | Quando o tempo de recuperação aceito no cenário permite restaurar o banco a partir da cópia de segurança |

Scott e Kazman descrevem três formas de manter uma cópia pronta para assumir: redundância ativa, redundância passiva e reserva ([Scott e Kazman, 2009, seção 2.3, p. 10 e 11](../referencia/bibliografia.md#scott-kazman-2009-disponibilidade)). A página [Disponibilidade e ambientes](../sessao-03-c4-implantacao/disponibilidade-e-ambientes.md#failover) da S3 mostra como cada forma aparece no diagrama de implantação.

**Antes**

![Antes do failover: na nuvem pública, o pod da API com três réplicas grava casos por SQL no banco gerenciado, numa única zona.](../assets/images/s4-ficha-failover-antes.svg)

**Depois**

![Depois do failover: o banco gerenciado da zona A copia cada gravação, por replicação síncrona, para o banco em espera da zona B. A etiqueta verde diz que a cópia da zona B assume se a zona A cair.](../assets/images/s4-ficha-failover-depois.svg)

!!! question "Antes de continuar"
    Repetição e disjuntor atuam sobre a mesma chamada. O que acontece se o adaptador repetir três vezes cada pedido enquanto o CRM está fora do ar e não houver disjuntor? Pense antes de seguir. Cada caso passa a gerar três chamadas que falham, e o CRM recebe o triplo da carga quando volta. Por isso o exemplo arquitetural combina as duas táticas.

!!! tip "Aplique agora"
    Escolha uma integração da sua solução e preencha a linha "Nível do C4" de uma das fichas acima para ela. Se a resposta for "na descrição do componente", escreva também o número que define a tática.

**Próxima página:** [Exemplo arquitetural: a falha do CRM](exemplo-arquitetural.md)
