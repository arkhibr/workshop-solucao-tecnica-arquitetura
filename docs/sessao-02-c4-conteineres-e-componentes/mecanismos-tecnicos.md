# Mecanismos técnicos de arquitetura

Os cenários de qualidade da sessão 1 dizem o que o sistema precisa garantir, com fonte, estímulo, ambiente e medida, mas não dizem como. Esta página liga cada cenário a um mecanismo técnico de arquitetura, uma solução conhecida para um tipo de problema de qualidade, e mostra onde esse mecanismo aparece nos diagramas de contêineres e de componentes.

## Do cenário ao mecanismo

Bass, Clements e Kazman chamam de tática a decisão de projeto que influencia a resposta do sistema a um estímulo de qualidade, e organizam as táticas por atributo: disponibilidade, desempenho, segurança, modificabilidade, testabilidade e usabilidade, entre outros ([Bass, Clements e Kazman, 2021](../referencia/bibliografia.md#bass-2021-saip)). Neste workshop, mecanismo técnico é a forma concreta que uma ou mais táticas assumem na solução, como uma fila de mensagens, um disjuntor ou um adaptador.

![Percurso em quatro cartões numerados: cenário de qualidade da sessão 1, tática do atributo, mecanismo técnico escolhido e o lugar do mecanismo nos diagramas de contêineres e de componentes.](../assets/images/s2-cenario-para-mecanismo.svg)

Nos quatro passos do percurso, o cenário diz o atributo e a medida, a tática diz o tipo de resposta que atende ao atributo, o mecanismo diz como a equipe implementa a tática e o diagrama registra onde o mecanismo está, para que outra equipe encontre a resposta a cada cenário sem precisar ler o código.

## Os nove mecanismos desta sessão

A tabela abaixo reúne os mecanismos usados nos exemplos e nos exercícios. Cada linha traz o problema que o mecanismo resolve, o lugar dele no C4 e a fonte que o descreve.

| Mecanismo | O que resolve | Onde aparece no C4 | Fonte |
|---|---|---|---|
| Integração síncrona por API | Consulta que precisa de resposta na hora | Seta com protocolo no nível 2; adaptador no nível 3 | [Fielding, 2000](../referencia/bibliografia.md#fielding-2000-rest); [OpenAPI](../referencia/bibliografia.md#openapi-3-2) |
| Integração assíncrona por fila de mensagens | Trabalho que pode esperar ou depende de sistema instável | Fila e consumidor como contêineres no nível 2 | [Hohpe e Woolf, 2003](../referencia/bibliografia.md#hohpe-woolf-2003-eip) |
| Tratamento de falhas: tempo limite, repetição e disjuntor | Dependência externa lenta ou fora do ar | Descrição do contêiner ou do adaptador que faz a chamada | [Nygard, 2018](../referencia/bibliografia.md#nygard-2018-release-it); [Fowler, 2014](../referencia/bibliografia.md#fowler-2014-circuit-breaker) |
| Isolamento de integrações por porta e adaptador | Troca de fornecedor sem mexer no restante do código | Componente adaptador no nível 3 | [Cockburn, 2005](../referencia/bibliografia.md#cockburn-2005-hexagonal) |
| Persistência própria | Dados que pertencem ao sistema | Banco como contêiner no nível 2; repositório no nível 3 | [Fowler, 2002](../referencia/bibliografia.md#fowler-2002-poeaa) |
| Autenticação e autorização | Acesso por perfil e registro das tentativas | Provedor de identidade como sistema externo; componente de segurança no nível 3 | [RFC 6749](../referencia/bibliografia.md#hardt-2012-oauth2); [OpenID Connect](../referencia/bibliografia.md#sakimura-2014-oidc) |
| Escala horizontal e cache | Picos de carga | Descrição do contêiner, com as várias instâncias, e componente que lê do cache | [Bass, Clements e Kazman, 2021](../referencia/bibliografia.md#bass-2021-saip); [RFC 9111](../referencia/bibliografia.md#fielding-2022-rfc9111); [cache-aside](../referencia/bibliografia.md#microsoft-cache-aside) |
| Observabilidade: registros, métricas e rastros | Localizar uma falha ou um pedido entre contêineres | Descrição dos contêineres; sistema de monitoração como externo, quando existir | [OpenTelemetry](../referencia/bibliografia.md#opentelemetry-observabilidade) |
| Validação imediata na interface | Erro de cadastro descoberto tarde | Descrição do contêiner de interface | [Bass, Clements e Kazman, 2021](../referencia/bibliografia.md#bass-2021-saip) |

![Diagrama de contêineres genérico com o lugar de cada um dos nove mecanismos marcado por selos numerados: setas síncronas, fila e consumidor, adaptador com disjuntor, banco e repositório, provedor de identidade, instâncias e cache, monitoração e validação na tela.](../assets/images/s2-mecanismos-no-c4.svg)

Alguns mecanismos não criam caixa nova no diagrama. A fila de mensagens e o banco aparecem como contêineres, o provedor de identidade aparece como sistema externo, e mecanismos como disjuntor, cache e validação na tela ficam registrados na descrição do contêiner ou do componente que já existe. Quando o mecanismo não ganha caixa, escrever a descrição com cuidado é o que permite ao leitor encontrar a resposta a cada cenário.

!!! question "Antes de continuar"
    O cenário de desempenho do Sistema de Coordenação de Reclamações pede que 95% dos casos sejam distribuídos em até 2 minutos quando chegam 600 reclamações em uma hora. Esse cenário cria uma caixa nova no diagrama de contêineres do [exemplo arquitetural](exemplo-arquitetural.md)? Responda antes de seguir. Provavelmente não: a distribuição acontece na API de Casos, e o mecanismo, como mais instâncias da API, fica registrado na descrição desse contêiner.

## Um cenário resolvido do início ao fim

O cenário de tolerância a falhas do Sistema de Ativação de Rede, na [sessão 1](../sessao-01-c4-e-requisitos/cenarios-de-qualidade-qaw.md#tolerancia-a-falhas), trata da janela de manutenção da Gerência de Rede: durante a janela, a gerência fica fora do ar, e todas as configurações precisam ser reenviadas em até 30 minutos depois que ela volta. No [estudo de caso](estudo-de-caso.md), o Adaptador da Gerência de Rede chama a gerência diretamente, e a ativação para quando a chamada falha.

| Passo | Decisão |
|---|---|
| Cenário | Fonte: Gerência de Rede. Estímulo: fica fora do ar. Ambiente: janela de manutenção. Medida: 100% das configurações reenviadas em até 30 min depois do fim da janela |
| Tática | Disponibilidade: guardar o trabalho e tentar de novo quando a dependência voltar, sem prender quem pediu ([Bass, Clements e Kazman, 2021](../referencia/bibliografia.md#bass-2021-saip)) |
| Mecanismo | Integração assíncrona por fila, com repetição e disjuntor na chamada à gerência ([Hohpe e Woolf, 2003](../referencia/bibliografia.md#hohpe-woolf-2003-eip); [Nygard, 2018](../referencia/bibliografia.md#nygard-2018-release-it)) |
| Nível 2 | Entra a Fila de Configurações [RabbitMQ] dentro da fronteira. O Orquestrador de Ativação publica cada configuração na fila e consome as mensagens quando a gerência está disponível |
| Nível 3 | O Coordenador de Ativação deixa de chamar o adaptador e publica na fila. O Adaptador da Gerência de Rede passa a ler da fila, e a descrição dele registra a repetição e o disjuntor |
| Verificação | Um teste desliga a gerência simulada, gera ativações, religa a gerência e mede o tempo até a última configuração ser aceita |

O disjuntor completa a fila. Enquanto a gerência está fora do ar, ele para de enviar chamadas que falhariam e testa de tempos em tempos se ela voltou, o que evita sobrecarregar a gerência quando a janela termina ([Fowler, 2014](../referencia/bibliografia.md#fowler-2014-circuit-breaker)).

## Mecanismos para os outros cenários dos exemplos

A mesma leitura vale para os demais cenários dos dois sistemas usados como exemplo. A tabela traz um mecanismo para cada cenário escolhido e o lugar dele no diagrama, para servir de modelo ao [exercício 3](exercicios.md#3-mecanismos-tecnicos-para-os-cenarios-de-qualidade), que faz o mesmo com o Sistema de Contratação.

| Sistema | Cenário da sessão 1 | Mecanismo | Onde aparece |
|---|---|---|---|
| Reclamações | CRM deixa de responder às consultas | Tratamento de falhas, com protocolo pendente e repetição | Descrição da API de Casos |
| Reclamações | Analista de outro canal tenta abrir um caso fora da sua fila | Autorização por perfil, com registro da tentativa | Provedor de identidade como sistema externo; componente de segurança na API de Casos |
| Ativação | Campanha eleva o volume de ativações | Escala horizontal do orquestrador e fila entre as etapas | Descrição do Orquestrador de Ativação e Fila de Configurações |
| Ativação | OLT de outro fabricante entra na rede | Isolamento por porta e adaptador | Componente Adaptador da Gerência de Rede |
| Ativação | Analista do NOC procura uma ativação com falha | Observabilidade, com identificador de correlação em cada etapa | Descrição do Orquestrador de Ativação e do Painel de Ativação |

## Cuidados ao escolher mecanismos

- Mecanismo escolhido antes do cenário. A fila só se justifica quando um cenário pede que o trabalho espere ou sobreviva a uma falha.
- Mecanismo sem lugar no diagrama. Se a equipe não consegue apontar o contêiner ou o componente, o mecanismo ainda é uma intenção.
- Um mecanismo para todos os cenários. Cache não resolve falha de integração, e fila não resolve controle de acesso.
- Cenário sem verificação. A medida da resposta precisa virar um teste ou uma métrica observável, e os sinais de observabilidade servem para isso ([OpenTelemetry](../referencia/bibliografia.md#opentelemetry-observabilidade)).

!!! tip "Aplique agora"
    Escolha um dos seis cenários de qualidade que você escreveu no exercício 3 da sessão 1 e preencha uma linha da tabela "Um cenário resolvido do início ao fim" para ele: tática, mecanismo, o que muda no nível 2 e o que muda no nível 3. Essa linha é o primeiro passo do [exercício 3](exercicios.md#3-mecanismos-tecnicos-para-os-cenarios-de-qualidade) desta sessão.

**Próxima página:** [Oficina: mecanismos nos diagramas](oficina-de-mecanismos.md)
