# Estudo de caso: a ativação de rede em dois ambientes

Este estudo de caso continua o Sistema de Ativação de Rede da Operadora Horizonte, do [estudo de caso da S2](../sessao-02-c4-conteineres-e-componentes/estudo-de-caso.md). Aqui você acompanha a montagem do diagrama de implantação da produção, com zonas de rede, firewall, réplicas e um site de contingência na nuvem, e depois compara a produção com a homologação do mesmo sistema, em dois ambientes fictícios.

## Os contêineres e onde eles rodam

O diagrama de contêineres da S2 tem três contêineres. A Fila de Configurações, sugerida na página de [mecanismos técnicos](../sessao-02-c4-conteineres-e-componentes/mecanismos-tecnicos.md#um-cenario-resolvido-do-inicio-ao-fim), não entra aqui: se a equipe adotar a fila, ela entra primeiro no diagrama de contêineres e só depois ganha uma instância no diagrama de implantação.

| Contêiner | Tecnologia | Produção | Homologação |
|---|---|---|---|
| Painel de Ativação | Aplicação de página única no navegador | Navegador da estação do NOC | Navegador da estação do NOC |
| Orquestrador de Ativação | Java e Spring Boot | 2 servidores de aplicação no datacenter, atrás de balanceador, e 1 servidor de contingência na nuvem | 1 servidor de aplicação no datacenter |
| Banco de Ativações | PostgreSQL | Banco primário no datacenter e réplica na nuvem | 1 servidor de banco, sem réplica |

## As decisões que o diagrama precisa mostrar

A equipe da ativação tomou quatro decisões de infraestrutura para a produção. Cada uma responde a um cenário de qualidade e muda o diagrama de implantação.

| Decisão | Cenário que ela atende | O que muda no diagrama |
|---|---|---|
| Duas réplicas do orquestrador atrás de um balanceador interno | Campanha eleva o volume de 2 mil para 8 mil ativações por dia, na [S1](../sessao-01-c4-e-requisitos/cenarios-de-qualidade-qaw.md#escalabilidade) | Nó `x2` e nó de infraestrutura do balanceador |
| Gerência de Rede numa rede isolada, atrás de um firewall interno | A gerência configura os equipamentos da rede de todos os clientes, e só o orquestrador pode chamá-la | Zona "Rede de gerência" e firewall entre as zonas |
| Site de contingência na nuvem, com réplica do banco e um orquestrador em espera | Se o datacenter principal parar, as ativações voltam a ser feitas na nuvem em até 1 hora, com perda de no máximo 5 minutos de dados | Nó da nuvem, gateways de VPN, réplica e setas que só valem no failover |
| Homologação com simulador da Gerência de Rede | A equipe testa o fluxo completo em até 15 minutos, sem equipamento físico, na [S1](../sessao-01-c4-e-requisitos/cenarios-de-qualidade-qaw.md#testabilidade) | Diagrama próprio da homologação, com o simulador no lugar da gerência |

O cenário do site de contingência é novo nesta sessão. Fonte: falha de energia. Estímulo: o datacenter principal para. Artefato: o Sistema de Ativação de Rede. Ambiente: operação normal. Resposta: as ativações passam a ser feitas na nuvem. Medida: em até 1 hora, com perda de no máximo 5 minutos de gravações.

## Construção do diagrama de produção em seis passos

O diagrama começa pela estação do NOC e ganha uma parte a cada passo, com cada nó junto da instância que roda nele. Os elementos novos aparecem em cor plena, e os dos passos anteriores aparecem esmaecidos, nas mesmas posições do diagrama final.

### 1. A estação do NOC

![A estação do NOC, com o navegador dentro dela e, dentro do navegador, a instância do Painel de Ativação.](../assets/images/ativacao-rede-implantacao-passo-1.svg)

O desenho começa pela estação do analista do NOC, que contém o navegador onde roda o Painel de Ativação, com o mesmo nome e a mesma tecnologia do diagrama de contêineres.

### 2. O datacenter e o orquestrador

![O datacenter da operadora entra à direita, com a rede de aplicações e o servidor de aplicação marcado com x2, que contém a instância do Orquestrador de Ativação.](../assets/images/ativacao-rede-implantacao-passo-2.svg)

O datacenter da operadora é o site principal. Dentro dele, a rede de aplicações é uma zona de rede, e nela fica o servidor de aplicação. O `x2` no canto diz que o orquestrador roda em dois servidores iguais.

### 3. O balanceador e o banco primário

![O balanceador interno entra no alto da rede de aplicações, ligado ao painel e ao orquestrador, e o servidor de banco primário entra à esquerda, com o Banco de Ativações.](../assets/images/ativacao-rede-implantacao-passo-3.svg)

O balanceador interno recebe as chamadas do painel e as reparte entre as duas réplicas do orquestrador. O Banco de Ativações roda num servidor próprio, na mesma zona, e recebe todas as gravações.

### 4. O firewall e os sistemas de outras equipes

![Os sistemas corporativos e o firewall interno entram abaixo da rede de aplicações, e a rede de gerência entra com a Gerência de Rede dentro dela.](../assets/images/ativacao-rede-implantacao-passo-4.svg)

Os cinco sistemas corporativos que o orquestrador chama, Gestão de Pedidos, Inventário de Rede, Despacho de Campo, Autenticação de Assinantes e Faturamento, ficam na rede interna do datacenter e aparecem numa única caixa, porque o caminho de rede até eles é o mesmo. A Gerência de Rede fica na rede de gerência, isolada, e a seta do orquestrador passa pelo firewall interno, que só deixa passar a API do fornecedor.

### 5. A ligação com a nuvem

![O gateway de VPN do datacenter entra no canto do datacenter, e a nuvem pública entra abaixo dele, com o gateway de VPN da nuvem, ligado ao do datacenter por uma seta.](../assets/images/ativacao-rede-implantacao-passo-5.svg)

A nuvem pública é o site de contingência. Um gateway de VPN em cada ponta liga o datacenter à nuvem por um túnel IPsec.

### 6. A contingência na nuvem

![O servidor de contingência com o orquestrador em espera e o servidor de banco réplica com a réplica do Banco de Ativações entram na nuvem, com a seta de replicação vinda do banco primário e a seta do painel que vale no failover.](../assets/images/ativacao-rede-implantacao-passo-6.svg)

O banco primário copia cada gravação para a réplica na nuvem pela VPN, sem esperar a confirmação da réplica, e por isso a medida do cenário admite perder alguns minutos de dados. O orquestrador de contingência fica em espera. A seta do painel para ele só vale no failover: se o datacenter parar, o balanceador interno e o gateway de VPN param junto, e o painel passa a chamar a nuvem diretamente.

## O diagrama completo

![Diagrama de implantação C4 do Sistema de Ativação de Rede em produção, com a estação do NOC à esquerda, o datacenter à direita com a rede de aplicações, o balanceador, o orquestrador x2, o banco primário, os sistemas corporativos, o firewall e a rede de gerência, e a nuvem pública abaixo, com os gateways de VPN, o orquestrador em espera e a réplica do banco, com legenda](../assets/images/ativacao-rede-implantacao-producao.svg)

O arquivo editável está em [ativacao-rede-implantacao-producao.drawio](../assets/diagramas/ativacao-rede-implantacao-producao.drawio). A tabela abaixo traz as setas do diagrama em texto, para quem acompanha a aula com leitor de tela.

| Origem | Destino | Rótulo | Tecnologia |
|---|---|---|---|
| Painel de Ativação | Balanceador interno | consulta as ativações e pede reenvios por | JSON/HTTPS |
| Balanceador interno | Orquestrador de Ativação | reparte as chamadas entre as réplicas do | HTTPS |
| Orquestrador de Ativação | Banco de Ativações (primário) | lê e grava em | SQL |
| Orquestrador de Ativação | Sistemas corporativos | integra pedidos, visitas, credenciais e cobrança com | JSON/HTTPS |
| Orquestrador de Ativação | Firewall interno | envia a configuração da porta e do modem por | API do fornecedor |
| Firewall interno | Gerência de Rede | repassa o tráfego liberado para | API do fornecedor |
| Gateway de VPN (datacenter) | Gateway de VPN (nuvem) | liga o datacenter à nuvem por | VPN IPsec |
| Banco de Ativações (primário) | Banco de Ativações (réplica) | copia cada gravação, sem esperar a réplica, para | replicação do PostgreSQL, pela VPN |
| Painel de Ativação | Orquestrador de Ativação (contingência) | chama, no failover, o | JSON/HTTPS |
| Orquestrador de Ativação (contingência) | Banco de Ativações (réplica) | lê e grava, depois do failover, em | SQL |

!!! question "Antes de continuar"
    Por que a seta do painel para o orquestrador de contingência não passa pelo balanceador interno nem pela VPN? Pense antes de seguir. Os dois ficam no datacenter, e o failover existe justamente para o caso em que o datacenter para. Um caminho de contingência que depende do site principal não funciona quando é preciso, e o diagrama de implantação é o lugar onde esse erro aparece antes do incidente.

## Produção e homologação lado a lado

A homologação usa os mesmos três contêineres, com menos infraestrutura. O orquestrador e o banco rodam num servidor cada, sem réplica nem contingência, e os sistemas externos são os ambientes de teste das outras equipes. A Gerência de Rede é substituída por um simulador que responde como ela, sem configurar equipamento, o que atende o cenário de testabilidade da S1.

![Diagrama de implantação C4 do Sistema de Ativação de Rede em homologação, com a estação do NOC e o datacenter com a rede de homologação, um servidor de aplicação x1, um servidor de banco, os sistemas corporativos de homologação e o simulador da Gerência de Rede, com legenda](../assets/images/ativacao-rede-implantacao-homologacao.svg)

O arquivo editável está em [ativacao-rede-implantacao-homologacao.drawio](../assets/diagramas/ativacao-rede-implantacao-homologacao.drawio).

| Aspecto | Produção | Homologação | A diferença é aceitável? |
|---|---|---|---|
| Orquestrador | 2 réplicas e 1 em espera na nuvem | 1 instância | Sim para testar o fluxo; não para testar o failover |
| Banco de Ativações | Primário e réplica na nuvem | 1 instância | Sim, com o mesmo PostgreSQL e a mesma versão |
| Zonas de rede | Rede de aplicações e rede de gerência, com firewall | Uma rede de homologação | Sim, desde que as regras do firewall sejam testadas antes de cada mudança |
| Gerência de Rede | Sistema real | Simulador | Sim, é a decisão do cenário de testabilidade |
| Dados | Pedidos reais | Pedidos de teste | Sim |

A coluna da direita é a parte mais útil da comparação. Cada "não" vira uma pergunta para a equipe: onde e quando o failover é testado, se a homologação não tem contingência?

!!! tip "Aplique agora"
    Escolha uma linha da tabela acima e escreva um teste que a equipe poderia fazer para cobrir a diferença entre os ambientes. Para o orquestrador, por exemplo: desligar uma das réplicas em produção, numa janela combinada, e medir se o painel continua respondendo.

**Próxima página:** [Oficina: o ambiente de produção](oficina-de-producao.md)
