# Exercícios da sessão 3

Os quatro exercícios desta página levam o Sistema de Contratação de Banda Larga da Operadora Horizonte, o mesmo dos exercícios da S2, para dois ambientes fictícios de infraestrutura híbrida. Os dois primeiros são feitos em dupla, nos blocos de prática, e trazem a resposta num bloco recolhido. O terceiro liga pedidos do patrocinador ao diagrama de implantação. O último aplica o percurso das três sessões a uma solução do seu trabalho e fecha o workshop.

| Exercício | Produto | Quando |
|---|---|---|
| 1 | Diagrama de implantação do ambiente de homologação | Na prática 1 |
| 2 | Diagrama de implantação do ambiente de produção e tabela comparativa | Na prática 2 |
| 3 | Cenários de qualidade ligados ao diagrama de implantação | Depois da aula |
| 4 | Contexto, contêineres, componentes, implantação e uma decisão de uma solução do seu trabalho | Depois da aula |

## Exercícios aplicados

### 1. Ambiente de homologação do Sistema de Contratação

Desenhe no draw.io o diagrama de implantação do ambiente de homologação do Sistema de Contratação de Banda Larga, usando os elementos e as setas das duas tabelas abaixo. Os contêineres são os do exercício 1 da S2.

| Elemento | Tipo | Dentro de | Tecnologia | Cópias |
|---|---|---|---|---|
| Computador do cliente | Nó de implantação | | Computador ou celular | |
| Navegador | Nó de implantação | Computador do cliente | Qualquer navegador atual | |
| Nuvem pública | Nó de implantação | | Região principal do provedor | |
| Cluster Kubernetes de homologação | Nó de implantação | Nuvem pública | Kubernetes gerenciado | |
| Pod do Portal | Nó de implantação | Cluster Kubernetes de homologação | Pod do Kubernetes | x1 |
| Pod da API | Nó de implantação | Cluster Kubernetes de homologação | Pod do Kubernetes | x1 |
| Pod do Worker | Nó de implantação | Cluster Kubernetes de homologação | Pod do Kubernetes | x1 |
| Máquina virtual de dados | Nó de implantação | Nuvem pública | Linux com RabbitMQ e PostgreSQL | |
| Datacenter da operadora | Nó de implantação | | Datacenter próprio | |
| Balanceador de carga | Nó de infraestrutura | Nuvem pública | Balanceador gerenciado | |
| Loja On-line | Instância de contêiner | Navegador | Aplicação de página única no navegador | |
| Portal de Vendas | Instância de contêiner | Pod do Portal | Aplicação web | |
| API de Contratação | Instância de contêiner | Pod da API | Java e Spring Boot | |
| Worker de Integrações | Instância de contêiner | Pod do Worker | Java e Spring Boot | |
| Fila de Pendências | Instância de contêiner | Máquina virtual de dados | RabbitMQ | |
| Banco de Propostas | Instância de contêiner | Máquina virtual de dados | PostgreSQL | |
| Inventário de Rede | Sistema externo | Datacenter da operadora | | |
| Birô de Crédito | Sistema externo | | | |

| Origem | Destino | Rótulo da seta | Tecnologia |
|---|---|---|---|
| Loja On-line | Balanceador de carga | envia as propostas para | JSON/HTTPS |
| Balanceador de carga | Portal de Vendas | encaminha o acesso dos vendedores para | HTTPS |
| Balanceador de carga | API de Contratação | encaminha as propostas da loja para | JSON/HTTPS |
| Portal de Vendas | API de Contratação | envia as propostas para | JSON/HTTPS |
| API de Contratação | Fila de Pendências | publica os pedidos de análise de crédito em | AMQP |
| Worker de Integrações | Fila de Pendências | consome os pedidos de análise de crédito de | AMQP |
| API de Contratação | Banco de Propostas | lê e grava propostas em | SQL |
| Worker de Integrações | Banco de Propostas | atualiza a situação da proposta em | SQL |
| API de Contratação | Inventário de Rede | consulta a cobertura em | JSON/HTTPS, pela VPN |
| Worker de Integrações | Birô de Crédito | consulta a pontuação de crédito em | JSON/HTTPS |

??? success "Ver resposta"
    | Conferência | O que o diagrama mostra |
    |---|---|
    | Título | Nome do sistema e "ambiente de homologação" |
    | Nós de implantação | Três por fora: computador do cliente, nuvem pública e datacenter. Dentro deles, o navegador, o cluster com os três pods `x1` e a máquina virtual de dados |
    | Nó de infraestrutura | O balanceador, na nuvem, em cinza-azulado, e não como instância |
    | Instâncias | As seis instâncias, cada uma dentro do nó em que roda, com o nome e a tecnologia do diagrama de contêineres |
    | Sistemas externos | O Inventário de Rede dentro do datacenter e o Birô de Crédito fora de todos os nós |
    | Setas | As dez setas com direção, verbo e tecnologia entre colchetes |

    ![Diagrama de implantação do Sistema de Contratação de Banda Larga em homologação, com o navegador do cliente, a nuvem pública com balanceador, cluster com os pods do Portal, da API e do Worker, e a máquina virtual de dados com fila e banco, o datacenter com o Inventário de Rede e o Birô de Crédito fora, com legenda](../assets/images/contratacao-implantacao-homologacao.svg)

    O arquivo editável está em [contratacao-implantacao-homologacao.drawio](../assets/diagramas/contratacao-implantacao-homologacao.drawio). A fila e o banco dividem a mesma máquina virtual para economizar na homologação, uma diferença que o exercício 2 compara com a produção.

### 2. Ambiente de produção do Sistema de Contratação

Desenhe no draw.io o diagrama de implantação do ambiente de produção com os elementos da tabela abaixo e preencha a tabela que o compara com a homologação do exercício 1. Decida o tipo de cada elemento e quais linhas não entram no diagrama.

| Elemento | Dentro de | Tecnologia ou detalhe | Cópias |
|---|---|---|---|
| Computador do cliente | | Computador ou celular | |
| Navegador | Computador do cliente | Qualquer navegador atual | |
| Loja On-line | Navegador | Aplicação de página única no navegador | |
| Nuvem pública | | Região principal do provedor | |
| Sub-rede pública (DMZ) | Nuvem pública | Sub-rede | |
| Firewall de aplicação web | Sub-rede pública (DMZ) | Firewall gerenciado, barra requisições maliciosas | |
| Balanceador de carga | Sub-rede pública (DMZ) | Balanceador gerenciado | |
| Sub-rede de aplicações | Nuvem pública | Sub-rede privada | |
| Cluster Kubernetes de produção | Sub-rede de aplicações | Kubernetes gerenciado, nós em duas zonas de disponibilidade | |
| Pod do Portal | Cluster Kubernetes de produção | Pod do Kubernetes | 2 |
| Portal de Vendas | Pod do Portal | Aplicação web | |
| Pod da API | Cluster Kubernetes de produção | Pod do Kubernetes | 4 |
| API de Contratação | Pod da API | Java e Spring Boot | |
| Pod do Worker | Cluster Kubernetes de produção | Pod do Kubernetes | 2 |
| Worker de Integrações | Pod do Worker | Java e Spring Boot | |
| Sub-rede de dados | Nuvem pública | Sub-rede privada | |
| Máquinas de mensageria | Sub-rede de dados | Linux com RabbitMQ em cluster | 3 |
| Fila de Pendências | Máquinas de mensageria | RabbitMQ | |
| Banco primário | Sub-rede de dados | PostgreSQL gerenciado, zona A | |
| Banco de Propostas | Banco primário | PostgreSQL | |
| Banco em espera | Sub-rede de dados | PostgreSQL gerenciado, zona B, assume se o primário cair | |
| Banco de Propostas, cópia em espera | Banco em espera | PostgreSQL | |
| Gateway de VPN da nuvem | Nuvem pública | VPN gerenciada do provedor | |
| Datacenter da operadora | | Datacenter próprio | |
| Gateway de VPN do datacenter | Datacenter da operadora | VPN IPsec | |
| Inventário de Rede | Datacenter da operadora | Sistema de outra equipe | |
| Birô de Crédito | | Empresa contratada, na internet | |
| Cópia de segurança diária do banco | | Rotina do provedor | |
| Revisão trimestral das regras do firewall | | Rotina da equipe de segurança | |

As setas são as dez do exercício 1, com duas mudanças: a Loja On-line passa a se ligar ao firewall de aplicação web, e a seta do balanceador para a API passa a dizer "reparte as propostas entre as réplicas da". Entram ainda as três setas abaixo.

| Origem | Destino | Rótulo da seta | Tecnologia |
|---|---|---|---|
| Firewall de aplicação web | Balanceador de carga | repassa as requisições filtradas para | HTTPS |
| Banco de Propostas (primário) | Banco de Propostas (em espera) | copia cada gravação para | replicação síncrona |
| Gateway de VPN da nuvem | Gateway de VPN do datacenter | liga a nuvem ao datacenter por | VPN IPsec |

| Aspecto | Homologação | Produção | A diferença é aceitável para os testes? |
|---|---|---|---|
| Instâncias | | | |
| Zonas de rede | | | |
| Banco de dados | | | |
| Ligação com o datacenter | | | |

??? success "Ver resposta"
    | Elemento da tabela | Decisão |
    |---|---|
    | Nuvem pública, sub-rede pública (DMZ), sub-rede de aplicações, sub-rede de dados, cluster, pods, máquinas de mensageria, banco primário, banco em espera e datacenter | Nós de implantação, aninhados nessa ordem: sub-redes dentro da nuvem, cluster dentro da sub-rede de aplicações, pods dentro do cluster |
    | Firewall de aplicação web, balanceador de carga e os dois gateways de VPN | Nós de infraestrutura: o firewall e o balanceador na DMZ, um gateway na nuvem e outro no datacenter |
    | Pods do Portal, da API e do Worker e máquinas de mensageria | Réplicas no canto do nó: `x2`, `x4`, `x2` e `x3` |
    | Banco em espera na zona B | Nó com a sua instância e uma seta de replicação síncrona vinda do primário |
    | Cópia de segurança diária e revisão trimestral do firewall | Fora do diagrama: são rotinas de operação, e não lugares onde algo roda |

    | Aspecto | Homologação | Produção | A diferença é aceitável para os testes? |
    |---|---|---|---|
    | Instâncias | Uma de cada | Réplicas de 2 a 4 por pod e 3 máquinas de mensageria | Sim para o fluxo. O comportamento com réplicas precisa de teste de carga à parte |
    | Zonas de rede | Sem sub-redes separadas | DMZ, aplicações e dados | Só se as regras entre as zonas forem testadas em outro ambiente |
    | Banco de dados | PostgreSQL numa máquina virtual compartilhada com a fila | PostgreSQL gerenciado, com primário e banco em espera | Sim, se a versão do PostgreSQL for a mesma. O failover não é testado |
    | Ligação com o datacenter | VPN com o Inventário de Rede de homologação | VPN com o Inventário de Rede real | Sim |

    ![Diagrama de implantação do Sistema de Contratação de Banda Larga em produção, com a nuvem pública dividida em sub-rede pública com firewall de aplicação web e balanceador, sub-rede de aplicações com o cluster e os pods x2, x4 e x2, e sub-rede de dados com as máquinas de mensageria x3, o banco primário e o banco em espera, os gateways de VPN, o datacenter com o Inventário de Rede e o Birô de Crédito fora, com legenda](../assets/images/contratacao-implantacao-producao.svg)

    O arquivo editável está em [contratacao-implantacao-producao.drawio](../assets/diagramas/contratacao-implantacao-producao.drawio).

### 3. Cenários de qualidade no diagrama de implantação

Reescreva cada pedido do patrocinador como um cenário de qualidade em seis partes, indique a categoria do FURPS+ e aponte o elemento do diagrama de produção do exercício 2 que atende o cenário.

| Pedido | O que o patrocinador disse |
|---|---|
| A | "A loja não pode cair se der problema num dos datacenters do provedor de nuvem." |
| B | "Na Black Friday o site tem que aguentar." |
| C | "Ninguém de fora pode chegar no banco de propostas." |
| D | "O teste tem que ser igual à produção." |

| Pedido | Fonte | Estímulo | Artefato | Ambiente | Resposta | Medida | FURPS+ | Elemento do diagrama |
|---|---|---|---|---|---|---|---|---|
| A | | | | | | | | |
| B | | | | | | | | |
| C | | | | | | | | |
| D | | | | | | | | |

??? success "Ver resposta"
    | Pedido | Fonte | Estímulo | Artefato | Ambiente | Resposta | Medida | FURPS+ | Elemento do diagrama |
    |---|---|---|---|---|---|---|---|---|
    | A | Provedor de nuvem | A zona de disponibilidade A fica fora do ar | API de Contratação e Banco de Propostas | Operação normal | Os pods da zona B atendem e o banco em espera assume | Contratações voltam em até 2 min, sem perder proposta gravada | R | Cluster com nós em duas zonas e banco em espera na zona B, com replicação síncrona |
    | B | Clientes | Até 20 mil contratações por hora | Sistema de Contratação | Black Friday | Conclui as contratações | 95% concluídas em até 3 min | P | Pod da API com réplicas atrás do balanceador, e mais réplicas na campanha |
    | C | Pessoa externa | Tenta se conectar ao banco a partir da internet | Banco de Propostas | Operação normal | Recusa a conexão e registra a tentativa | 100% das tentativas recusadas e registradas | F | Banco na sub-rede de dados, sem seta vinda da internet; entrada só pela DMZ |
    | D | Equipe de testes | Homologa uma versão nova | Ambiente de homologação | Antes de cada implantação em produção | Usa os mesmos serviços de apoio da produção | 100% dos bancos e filas no mesmo produto e na mesma versão da produção | S | Comparação dos diagramas de homologação e de produção |

    O pedido B repete o cenário A do exercício 3 da S2: o mecanismo de escala horizontal já estava na descrição da API, e o diagrama de implantação mostra onde ficam as réplicas. O pedido D é de suportabilidade porque trata da capacidade de testar a solução, e a resposta não está num elemento só, mas na comparação entre os dois diagramas.

### 4. Uma solução do seu trabalho nos quatro diagramas

Escolha uma solução que você mantém e produza no draw.io os diagramas de contexto, de contêineres, de componentes do contêiner principal e de implantação do ambiente de produção, junto com os produtos da tabela abaixo.

| Produto | Conteúdo |
|---|---|
| Problema | Até cinco linhas, sem tecnologia |
| Diagrama de contexto | Pessoas, sistema em escopo e sistemas externos, com setas rotuladas |
| Diagrama de contêineres | Contêineres com tecnologia e a fronteira do sistema |
| Diagrama de componentes | Os componentes de um único contêiner, com a fronteira desse contêiner |
| Diagrama de implantação | O ambiente de produção, com os nós, as instâncias de todos os contêineres, os nós de infraestrutura e o número de réplicas |
| Cenários de qualidade | Três cenários no formato do QAW, em três categorias do FURPS+, cada um com o mecanismo escolhido e o elemento do diagrama onde ele aparece |
| Decisão arquitetural | A decisão mais importante, duas alternativas consideradas, a escolhida e a consequência dela |

Os diagramas são seus e não são publicados. Se for mostrar o material a outra equipe, troque os nomes dos sistemas internos por nomes genéricos como "CRM" e retire nomes de servidores, endereços e regras de firewall reais.
