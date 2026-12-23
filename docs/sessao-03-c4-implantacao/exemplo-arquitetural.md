# Exemplo arquitetural: a produção do tratamento de reclamações

Esta página mostra onde rodam, em produção, os cinco contêineres do Sistema de Coordenação de Reclamações desenhados no [exemplo arquitetural da S2](../sessao-02-c4-conteineres-e-componentes/exemplo-arquitetural.md). A operadora do exemplo usa infraestrutura híbrida: o sistema roda numa nuvem pública, e o CRM e os sistemas de tratativa continuam no datacenter próprio. O ambiente é fictício e serve para mostrar a notação, e o diagrama é montado em seis passos, como nas sessões anteriores.

## O ponto de partida

O diagrama de contêineres da S2 traz cinco contêineres. A tabela abaixo repete o nome e a tecnologia de cada um e diz onde ele roda em produção.

| Contêiner | Tecnologia | Nó em que roda | Instâncias |
|---|---|---|---|
| Aplicação de Atendimento | Aplicação de página única no navegador | Navegador, no computador do analista ou do gestor | Uma por navegador aberto |
| API de Casos | Java e Spring Boot | Pod da API, no cluster Kubernetes da nuvem | 3 |
| Integrador do Portal | Java e Spring Boot, processo agendado | Pod do Integrador, no mesmo cluster | 1 |
| Fila de Respostas | RabbitMQ | Máquina virtual de mensageria, na nuvem | 1 |
| Banco de Casos | PostgreSQL | Banco gerenciado pelo provedor de nuvem | 1 |

O Integrador do Portal tem uma única instância porque é um processo agendado: duas cópias buscariam as mesmas reclamações no portal ao mesmo tempo. A API de Casos tem três, atrás de um balanceador, para atender o volume de chamadas dos analistas.

## Construção do diagrama em seis passos

O diagrama começa por uma única cadeia de nós e ganha uma parte a cada passo. Cada nó entra junto com a instância que roda nele. Os elementos novos aparecem em cor plena, e os dos passos anteriores aparecem esmaecidos, nas mesmas posições do diagrama final.

### 1. O computador do analista

![O computador do analista, com o navegador dentro dele e, dentro do navegador, a instância da Aplicação de Atendimento.](../assets/images/reclame-aqui-implantacao-passo-1.svg)

O desenho começa por onde o analista trabalha. O computador do analista contém o navegador, que é outro nó de implantação, e dentro do navegador roda a Aplicação de Atendimento, com o mesmo nome e a mesma tecnologia do diagrama de contêineres.

### 2. A nuvem e a API de Casos

![A nuvem pública entra à direita, com o cluster Kubernetes, o pod da API marcado com x3 e a instância da API de Casos dentro dele. O computador do analista aparece esmaecido.](../assets/images/reclame-aqui-implantacao-passo-2.svg)

A nuvem pública recebe o cluster Kubernetes, e dentro dele fica o pod da API. O `x3` no canto do pod diz que rodam três cópias iguais da API de Casos.

### 3. O Integrador do Portal

![O pod do Integrador, marcado com x1, entra no cluster ao lado do pod da API, com a instância do Integrador do Portal e a seta que registra as reclamações na API.](../assets/images/reclame-aqui-implantacao-passo-3.svg)

O Integrador do Portal roda num pod próprio, com uma única cópia, porque é um processo agendado e duas cópias buscariam as mesmas reclamações no portal. A seta para a API é a mesma do diagrama de contêineres.

### 4. A fila e o banco

![O servidor de mensageria com a Fila de Respostas entra no alto da nuvem, e o banco gerenciado com o Banco de Casos entra abaixo do cluster, com as setas da API e do Integrador.](../assets/images/reclame-aqui-implantacao-passo-4.svg)

A Fila de Respostas roda num servidor de mensageria com Linux e RabbitMQ, e o Banco de Casos roda num PostgreSQL gerenciado pelo provedor. Entram também as setas que publicam e consomem as respostas e a que grava os casos no banco.

### 5. O balanceador de carga

![O balanceador de carga entra no alto da nuvem, ligado à Aplicação de Atendimento e ao pod da API.](../assets/images/reclame-aqui-implantacao-passo-5.svg)

O balanceador de carga recebe as chamadas da Aplicação de Atendimento e as reparte entre as três réplicas da API. Ele é um nó de infraestrutura, gerenciado pelo provedor de nuvem, e por isso não aparecia no diagrama de contêineres.

### 6. O datacenter e os sistemas externos

![O datacenter da operadora entra à esquerda, com o CRM e os sistemas de tratativa, e a plataforma de mensagens e o portal Reclame Aqui entram fora de todos os nós, na internet.](../assets/images/reclame-aqui-implantacao-passo-6.svg)

O CRM e os sistemas de tratativa ficam no datacenter da operadora, e as setas que saem da API para eles levam `[JSON/HTTPS, pela VPN]`, porque a chamada sai da nuvem e entra na rede da operadora. A plataforma de mensagens e o portal Reclame Aqui ficam fora de todos os nós, porque estão na internet e são mantidos por outras empresas.

## O diagrama completo

![Diagrama de implantação C4 do Sistema de Coordenação de Reclamações em produção, com o computador do analista e o datacenter da operadora à esquerda, a nuvem pública à direita com o balanceador, o servidor de mensageria, o cluster Kubernetes e o banco gerenciado, e a plataforma de mensagens e o portal Reclame Aqui na internet, com legenda](../assets/images/reclame-aqui-implantacao.svg)

O arquivo editável está em [reclame-aqui-implantacao.drawio](../assets/diagramas/reclame-aqui-implantacao.drawio). A tabela abaixo traz as setas do diagrama em texto, para quem acompanha a aula com leitor de tela.

| Origem | Destino | Rótulo | Tecnologia |
|---|---|---|---|
| Aplicação de Atendimento | Balanceador de carga | lê e atualiza os casos por | JSON/HTTPS |
| Balanceador de carga | API de Casos | reparte as chamadas entre as réplicas da | HTTPS |
| Integrador do Portal | API de Casos | registra as reclamações e réplicas novas por | JSON/HTTPS |
| API de Casos | Fila de Respostas | publica as respostas aprovadas em | AMQP |
| Integrador do Portal | Fila de Respostas | consome as respostas a publicar de | AMQP |
| API de Casos | Banco de Casos | lê e grava casos, prazos e respostas em | SQL |
| Integrador do Portal | Portal Reclame Aqui | busca as reclamações novas e publica as respostas em | JSON/HTTPS |
| API de Casos | CRM | consulta o cliente e registra o protocolo em | JSON/HTTPS, pela VPN |
| API de Casos | Sistemas de tratativa | consulta a situação e abre a tratativa em | JSON/HTTPS, pela VPN |
| API de Casos | Plataforma de mensagens | envia contato ao consumidor por | JSON/HTTPS |

!!! question "Antes de continuar"
    O analista e o gestor não aparecem no diagrama. Por quê? Pense antes de seguir. O diagrama de implantação mostra onde o software roda. As pessoas continuam nos diagramas de contexto e de contêineres, e aqui aparece o nó em que a aplicação delas roda: o navegador do computador.

## Leitura guiada

Na aula, a leitura do diagrama completo segue quatro perguntas:

1. **Onde roda cada contêiner?** Siga cada instância azul até o nó mais externo que a contém. A API de Casos, por exemplo, roda num pod, dentro do cluster, dentro da nuvem pública.
2. **Quantas cópias existem?** Procure o número no canto dos nós. Só o pod da API tem mais de uma cópia.
3. **O que fica no caminho das chamadas?** O balanceador está entre o navegador e a API. A VPN está entre a API e o datacenter.
4. **O que está fora do controle da equipe?** O banco gerenciado e o balanceador são do provedor de nuvem, e os sistemas externos são de outras equipes e empresas.

## Decisões registradas no diagrama

As três réplicas atrás do balanceador respondem ao cenário de desempenho em que 95% dos casos são distribuídos em até 2 minutos quando chegam 600 reclamações em uma hora. Na S2, a [página de mecanismos técnicos](../sessao-02-c4-conteineres-e-componentes/mecanismos-tecnicos.md) registrou "mais instâncias da API" na descrição do contêiner, e este diagrama mostra onde essas instâncias estão. A única instância do Integrador do Portal também é uma decisão, e o diagrama deixa visível que, se esse pod parar, nenhuma reclamação nova entra até ele voltar.

O diagrama não mostra zonas de rede nem o que acontece quando o banco gerenciado fica fora do ar. A segunda teoria trata disso nas páginas de [zonas de rede](zonas-de-rede-e-nuvem-hibrida.md) e de [disponibilidade e ambientes](disponibilidade-e-ambientes.md).

!!! tip "Aplique agora"
    Escolha um nó do diagrama e escreva, em uma frase, o que acontece com o tratamento das reclamações se ele parar. Compare o pod da API, que tem três cópias, com o pod do Integrador, que tem uma.

**Próxima página:** [Oficina: implantação no draw.io](oficina-de-ferramentas.md)
