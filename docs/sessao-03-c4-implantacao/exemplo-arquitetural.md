# Exemplo arquitetural: a produção do tratamento de reclamações

Esta página mostra onde rodam, em produção, os cinco contêineres do Sistema de Coordenação de Reclamações desenhados no [exemplo arquitetural da S2](../sessao-02-c4-conteineres-e-componentes/exemplo-arquitetural.md). A operadora do exemplo usa infraestrutura híbrida: o sistema roda numa nuvem pública, e o CRM e os sistemas de tratativa continuam no datacenter próprio. O ambiente é fictício e serve para mostrar a notação, e o diagrama é montado em quatro passos, como nas sessões anteriores.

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

## Construção do diagrama em quatro passos

Em cada figura, os elementos novos aparecem em cor plena e os elementos dos passos anteriores aparecem esmaecidos, nas mesmas posições do diagrama final.

### 1. Os nós de implantação

![O computador do analista com o navegador dentro, a nuvem pública com o cluster Kubernetes, os dois pods, a máquina virtual de mensageria e o banco gerenciado, e o datacenter da operadora à direita.](../assets/images/reclame-aqui-implantacao-passo-1.svg)

O desenho começa pelos lugares onde algo roda. Na nuvem pública ficam o cluster Kubernetes, com o pod do Integrador e o pod da API, a máquina virtual de mensageria e o banco gerenciado. O computador do analista contém o navegador. O datacenter da operadora aparece à direita, porque é lá que estão os sistemas de outras equipes. O pod da API traz `x3` no canto, e o pod do Integrador traz `x1`.

### 2. As instâncias de contêiner

![As cinco instâncias de contêiner entram dentro dos seus nós: a Aplicação de Atendimento no navegador, o Integrador e a API nos pods, a Fila de Respostas na máquina virtual e o Banco de Casos no banco gerenciado.](../assets/images/reclame-aqui-implantacao-passo-2.svg)

Cada contêiner do nível 2 entra dentro do nó em que roda, com o mesmo nome e a mesma tecnologia do diagrama de contêineres. As setas entre as instâncias são as mesmas da S2: o Integrador registra as reclamações na API, a API publica as respostas na fila e grava no banco.

### 3. O nó de infraestrutura

![O balanceador de carga entra no alto da nuvem, entre o navegador e o pod da API.](../assets/images/reclame-aqui-implantacao-passo-3.svg)

O balanceador de carga recebe as chamadas da Aplicação de Atendimento e as reparte entre as três réplicas da API. Ele é um nó de infraestrutura, gerenciado pelo provedor de nuvem, e por isso não aparecia no diagrama de contêineres.

### 4. Os sistemas externos

![O CRM e os sistemas de tratativa entram em cinza dentro do datacenter, e o portal Reclame Aqui e a plataforma de mensagens entram fora de todos os nós, na internet.](../assets/images/reclame-aqui-implantacao-passo-4.svg)

O CRM e os sistemas de tratativa ficam dentro do datacenter, e as setas que saem da API para eles levam `[JSON/HTTPS, pela VPN]`, porque a chamada sai da nuvem e entra na rede da operadora. O portal Reclame Aqui e a plataforma de mensagens ficam fora de todos os nós, porque estão na internet e são mantidos por outras empresas.

## O diagrama completo

![Diagrama de implantação C4 do Sistema de Coordenação de Reclamações em produção, com o navegador do analista, a nuvem pública com balanceador, cluster Kubernetes, máquina virtual de mensageria e banco gerenciado, o datacenter da operadora com CRM e sistemas de tratativa, e o portal e a plataforma de mensagens na internet, com legenda](../assets/images/reclame-aqui-implantacao.svg)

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
