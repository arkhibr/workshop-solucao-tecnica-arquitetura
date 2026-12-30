# Táticas de desempenho

As táticas de desempenho (P, no FURPS+) mantêm o tempo de resposta e a vazão dentro da medida do cenário quando a carga cresce. Esta página reúne quatro fichas, todas sobre o Sistema de Ativação de Rede do estudo de caso: cache, réplicas, processamento assíncrono e limite de requisições. Na aula, a teoria 2 apresenta o cache e o limite de requisições, e as demais fichas ficam para consulta.

![Mapa das táticas de desempenho em quatro colunas: no diagrama de componentes, 1 cache, na descrição de quem lê, e 2 limite de requisições, na descrição e na seta. No diagrama de contêineres, 3 processamento assíncrono, com a fila como contêiner. No diagrama de implantação, 4 réplicas, com o número de cópias no canto do nó. No diagrama dinâmico, o pico em ordem, quando a fila acumula.](../assets/images/s4-taticas-desempenho.svg)

As quatro fichas partem do cenário de escalabilidade da S1: uma campanha eleva o volume de 2 mil para 8 mil ativações por dia, e 95% dos serviços precisam estar ativos em até 4 h depois da instalação ([cenários da S1](../sessao-01-c4-e-requisitos/cenarios-de-qualidade-qaw.md#escalabilidade)).

## Cache

| Campo | Conteúdo |
|---|---|
| Problema | Em cada ativação, o Adaptador do Inventário lê no Inventário de Rede o perfil de configuração do modelo de OLT, um dado que muda poucas vezes por mês. Na campanha, essas leituras quadruplicam |
| Cenário de qualidade | Fonte: área comercial. Estímulo: a campanha quadruplica as ativações. Artefato: integração com o Inventário de Rede. Ambiente: campanha de vendas. Resposta: o perfil da OLT é lido da memória do orquestrador. Medida: no máximo uma leitura de perfil por modelo de OLT a cada hora |
| Nível do C4 | Componentes: descrição do Adaptador do Inventário e rótulo da seta, que passa a ler só o que não está no cache |
| Mecanismo comum | Cache na memória do adaptador, com validade de 1 hora, lido antes da chamada ao inventário |
| Efeito colateral | O dado pode ficar desatualizado até o fim da validade, e cada réplica do orquestrador guarda a sua cópia |
| Quando não usar | Para dados que mudam a cada consulta, como a reserva da porta da OLT, que precisa ser feita no inventário em todas as ativações |

No padrão *Cache-Aside*, a aplicação procura o dado no cache e, quando não o encontra, lê da origem e guarda uma cópia ([Microsoft, *Cache-Aside pattern*](../referencia/bibliografia.md#microsoft-cache-aside)). A validade do dado guardado é a mesma ideia de tempo de vida que a especificação de cache do HTTP define ([Fielding, Nottingham e Reschke, 2022](../referencia/bibliografia.md#fielding-2022-rfc9111)).

**Antes**

![Antes do cache: dentro do Orquestrador de Ativação, o Coordenador de Ativação pede o perfil da OLT ao Adaptador do Inventário, que lê o perfil no Inventário de Rede a cada ativação.](../assets/images/s4-ficha-cache-antes.svg)

**Depois**

![Depois do cache: o adaptador lê no Inventário de Rede só os perfis fora do cache, e a etiqueta verde diz que ele guarda o perfil de cada modelo de OLT por 1 hora.](../assets/images/s4-ficha-cache-depois.svg)

## Réplicas

| Campo | Conteúdo |
|---|---|
| Problema | O orquestrador roda num único servidor de aplicação. Na campanha, esse servidor não dá conta das ativações, e qualquer parada interrompe todas elas |
| Cenário de qualidade | O cenário de escalabilidade da S1, sem mudança |
| Nível do C4 | Implantação: número de cópias no canto do nó e balanceador como nó de infraestrutura |
| Mecanismo comum | Servidores iguais atrás de um balanceador. Num cluster Kubernetes, o escalonamento horizontal automático cria e remove pods conforme a carga |
| Efeito colateral | Estado guardado na memória de uma réplica não aparece nas outras, e o banco passa a receber as chamadas de todas as cópias |
| Quando não usar | Para processos que não podem rodar em duas cópias ao mesmo tempo, como o Integrador do Portal da S3 |

O escalonamento horizontal responde ao aumento de carga com mais pods, e o *HorizontalPodAutoscaler* do Kubernetes ajusta o número de cópias automaticamente ([Kubernetes, *Horizontal Pod Autoscaling*](../referencia/bibliografia.md#kubernetes-hpa)). A página [Disponibilidade e ambientes](../sessao-03-c4-implantacao/disponibilidade-e-ambientes.md#replicas-e-balanceador) da S3 mostra como réplicas e balanceador aparecem no diagrama de implantação.

**Antes**

![Antes das réplicas: o Painel de Ativação, na estação do NOC, pede os reenvios ao Orquestrador de Ativação, que roda num único servidor de aplicação, marcado com x1, no datacenter.](../assets/images/s4-ficha-replicas-antes.svg)

**Depois**

![Depois das réplicas: o painel chama o balanceador interno, que reparte as chamadas entre as réplicas do orquestrador, no servidor de aplicação marcado com x2. A etiqueta verde diz que são duas cópias atrás do balanceador e que a campanha pede mais.](../assets/images/s4-ficha-replicas-depois.svg)

## Processamento assíncrono

| Campo | Conteúdo |
|---|---|
| Problema | O Coordenador de Ativação pede a configuração e espera a resposta da Gerência de Rede, que pode levar dezenas de segundos. Na campanha, as ativações esperando ocupam o orquestrador |
| Cenário de qualidade | O cenário de escalabilidade da S1, com a resposta "o coordenador segue para a próxima ativação sem esperar a gerência" |
| Nível do C4 | Componentes, com a Fila de Configurações como contêiner, e diagrama dinâmico quando a ordem importa |
| Mecanismo comum | Fila de mensagens entre quem pede e quem executa, como a Fila de Configurações sugerida na S2 |
| Efeito colateral | O resultado chega depois, e o painel precisa mostrar a ativação como "em andamento". A fila pode acumular, e alguém precisa acompanhar o tamanho dela |
| Quando não usar | Quando o próximo passo depende da resposta imediata, como a reserva da porta antes da visita técnica |

A fila serve aqui ao desempenho: ela absorve os picos e deixa o serviço chamado trabalhar no próprio ritmo ([Microsoft, *Queue-Based Load Leveling pattern*](../referencia/bibliografia.md#microsoft-queue-load-leveling)). É o mesmo mecanismo da ficha de [fila](taticas-de-confiabilidade.md#fila), a serviço de outra tática, como explica a página [Do cenário ao diagrama](do-cenario-ao-diagrama.md#tatica-e-mecanismo).

**Antes**

![Antes do processamento assíncrono: o Coordenador de Ativação pede a configuração e espera o Adaptador da Gerência, que envia a configuração à Gerência de Rede e espera a resposta.](../assets/images/s4-ficha-processamento-assincrono-antes.svg)

**Depois**

![Depois do processamento assíncrono: o coordenador publica cada configuração na Fila de Configurações, fora do orquestrador, e o Adaptador da Gerência consome as configurações da fila e as envia à Gerência de Rede. A etiqueta verde diz que o coordenador publica e segue.](../assets/images/s4-ficha-processamento-assincrono-depois.svg)

## Limite de requisições

| Campo | Conteúdo |
|---|---|
| Problema | A API do fornecedor da Gerência de Rede aceita até 60 configurações por minuto. Com a fila cheia depois de uma campanha, o adaptador enviaria tudo de uma vez e teria as chamadas recusadas |
| Cenário de qualidade | Fonte: Fila de Configurações. Estímulo: 3 mil configurações acumuladas. Artefato: integração com a Gerência de Rede. Ambiente: fim da campanha. Resposta: o adaptador envia no ritmo aceito pela gerência. Medida: nenhuma chamada recusada por excesso, e a fila esvaziada em até 1 h |
| Nível do C4 | Componentes: descrição do Adaptador da Gerência e tecnologia da seta, como `[API do fornecedor, até 60 por minuto]` |
| Mecanismo comum | Controle de ritmo no adaptador, compartilhado entre as réplicas, com o excedente esperando na fila |
| Efeito colateral | O trabalho demora mais para terminar, e o limite precisa valer para a soma das réplicas, e não para cada uma |
| Quando não usar | Quando o serviço chamado aguenta com folga a maior carga prevista e não impõe limite |

O padrão *Rate Limiting* controla o ritmo com que a aplicação chama um serviço, para ficar dentro do limite dele e evitar chamadas recusadas ([Microsoft, *Rate Limiting pattern*](../referencia/bibliografia.md#microsoft-rate-limiting)). No serviço que recebe as chamadas, o padrão *Throttling* recusa as requisições de quem passou da cota, como o gateway de API faz na ficha de [segurança](taticas-de-seguranca.md#gateway-de-api) ([Microsoft, *Throttling pattern*](../referencia/bibliografia.md#microsoft-throttling)).

**Antes**

![Antes do limite de requisições: o Adaptador da Gerência consome as configurações da Fila de Configurações e envia cada configuração à Gerência de Rede, que aceita até 60 por minuto.](../assets/images/s4-ficha-limite-de-requisicoes-antes.svg)

**Depois**

![Depois do limite de requisições: a seta do adaptador à gerência traz até 60 por minuto, e a etiqueta verde diz que o limite soma todas as réplicas e que o resto espera na fila.](../assets/images/s4-ficha-limite-de-requisicoes-depois.svg)

!!! question "Antes de continuar"
    O orquestrador tem duas réplicas, e cada uma tem o seu Adaptador da Gerência. Se cada adaptador respeitar o limite de 60 por minuto sozinho, quantas configurações a gerência recebe? Pense antes de seguir. Recebe até 120 por minuto, o dobro do aceito. Por isso a etiqueta diz que o limite soma todas as réplicas, e o estudo de caso volta a esse conflito.

!!! tip "Aplique agora"
    Escolha um sistema externo que a sua solução chama e anote se ele tem limite de chamadas por minuto. Se tiver, escreva onde o limite estaria no seu diagrama de componentes.

**Próxima página:** [Táticas de segurança](taticas-de-seguranca.md)
