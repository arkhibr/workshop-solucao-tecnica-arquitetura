# Docker e Kubernetes no C4

Muitas soluções rodam hoje em imagens Docker orquestradas por Kubernetes, e a palavra "contêiner" passa a ter dois sentidos na mesma conversa. Esta página separa os dois e mostra onde contêiner Docker, pod, nó do cluster e cluster entram no diagrama de implantação. O objetivo é desenhar e ler o diagrama, sem ensinar a configurar essas ferramentas.

## Contêiner do C4 e contêiner Docker

No C4, contêiner é uma aplicação ou um armazenamento de dados, e o site do modelo deixa claro que o termo não se refere ao Docker ([Brown, c4model.com](../referencia/bibliografia.md#brown-c4-model)). A documentação do Docker define contêiner como um processo comum do computador que roda isolado dos demais ([Docker, *What is a container?*](../referencia/bibliografia.md#docker-container)). O primeiro sentido é uma decisão de arquitetura sobre as partes da solução, e o segundo é uma forma de empacotar e executar essas partes num servidor ou num cluster.

| Termo | Sentido | Onde entra no C4 |
|---|---|---|
| Contêiner do C4 | Aplicação ou armazenamento de dados da solução | Caixa no diagrama de contêineres; instância no diagrama de implantação |
| Contêiner Docker | Processo isolado que executa a imagem de uma aplicação | Nó de implantação, do tipo infraestrutura em contêiner |

O próprio site do C4 cita o contêiner Docker como exemplo de nó de implantação ([Brown, c4model.com](../referencia/bibliografia.md#brown-c4-model)). Muitas vezes há um contêiner Docker para cada contêiner do C4, mas a correspondência não é obrigatória: um banco de dados pode rodar num servidor sem Docker, e uma aplicação de página única roda no navegador do usuário.

## Pod, nó do cluster e cluster

A documentação do Kubernetes define o pod como a menor unidade implantável que se cria e gerencia no Kubernetes, um grupo de um ou mais contêineres que compartilham armazenamento e rede ([Kubernetes, Pods](../referencia/bibliografia.md#kubernetes-docs)). O cluster reúne um plano de controle e um conjunto de máquinas de trabalho, chamadas nós, que rodam as aplicações em contêiner, e cada nó pode ser uma máquina virtual ou física ([Kubernetes, Cluster Architecture e Nodes](../referencia/bibliografia.md#kubernetes-docs)).

No diagrama de implantação, os quatro aparecem como nós de implantação, um dentro do outro:

![À esquerda, caixas aninhadas: cluster Kubernetes, nó do cluster numa máquina virtual, pod, contêiner Docker e, dentro dele, a instância da API de Casos em azul. À direita, cinco cartões ligam cada termo ao seu lugar no C4. O contêiner do C4 vira instância, e contêiner Docker, pod, nó do cluster e cluster são nós de implantação.](../assets/images/s3-conteiner-c4-docker-kubernetes.svg)

| Termo do Kubernetes | Elemento do diagrama | Rótulo sugerido |
|---|---|---|
| Cluster | Nó de implantação que contém os nós do cluster | `[Nó de implantação: Kubernetes]` |
| Nó do cluster | Nó de implantação, máquina virtual ou física | `[Nó de implantação: máquina virtual Linux]` |
| Pod | Nó de implantação com o número de réplicas no canto | `[Nó de implantação: Pod do Kubernetes]` e `x3` |
| Contêiner Docker | Nó de implantação dentro do pod | `[Nó de implantação: contêiner Docker]` |
| Aplicação que roda no pod | Instância de contêiner | `[Instância de contêiner: Java e Spring Boot]` |

## Quanto detalhe mostrar

Mostrar todos os níveis do Kubernetes costuma poluir o desenho sem ajudar quem lê. Os diagramas deste workshop desenham só `Cluster Kubernetes > Pod > instância`, porque a pergunta que interessa à arquitetura é quantas cópias de cada contêiner rodam e em que cluster. O nó do cluster e o contêiner Docker entram quando a resposta depende deles, por exemplo quando a equipe precisa mostrar que as réplicas ficam em máquinas diferentes.

O mesmo vale para o resto da infraestrutura. O diagrama de implantação mostra as decisões que alguém de outra equipe precisa entender, e os detalhes de configuração continuam no arquivo do cluster e no inventário de servidores.

!!! question "Antes de continuar"
    Um pod com a API de Casos e um segundo contêiner que coleta os registros dessa API vira dois contêineres no diagrama de contêineres? Pense antes de seguir. Provavelmente não: o coletor é infraestrutura de operação, e não uma aplicação da solução. No diagrama de implantação ele pode aparecer como detalhe do pod, se a equipe precisar dele para explicar a observabilidade.

!!! tip "Aplique agora"
    Na lista que você fez na página anterior, marque quais contêineres da sua solução rodam em Docker ou Kubernetes. Para cada um, escreva a cadeia de nós que você desenharia, como `Nuvem > Cluster > Pod > instância`, e risque os níveis que não ajudam quem vai ler.

**Próxima página:** [Exemplo arquitetural: a produção do tratamento de reclamações](exemplo-arquitetural.md)
