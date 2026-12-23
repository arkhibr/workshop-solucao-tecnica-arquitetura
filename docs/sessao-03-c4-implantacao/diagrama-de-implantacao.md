# Diagrama de implantação

Os diagramas de contexto, de contêineres e de componentes formam o modelo estático da solução: mostram do que ela é feita e com quem conversa. Esta página apresenta o diagrama de implantação do C4, que mostra onde cada contêiner roda num ambiente, como homologação ou produção, e por quais nós passa cada chamada.

## Do diagrama de contêineres ao de implantação

Segundo o site do modelo C4, o diagrama de implantação mostra como as instâncias de sistemas de software e de contêineres do modelo estático são implantadas na infraestrutura de um ambiente, como produção, homologação ou desenvolvimento ([Brown, c4model.com](../referencia/bibliografia.md#brown-c4-model)). O ponto de partida é o diagrama de contêineres da S2: cada contêiner desenhado uma vez no nível 2 aparece no diagrama de implantação como uma ou mais instâncias, dentro do nó em que roda.

![À esquerda, o diagrama de contêineres com a API e o banco dentro da fronteira do sistema. À direita, o mesmo sistema num ambiente: a API vira três instâncias dentro de um pod na nuvem, e o banco vira uma instância dentro de um servidor de banco. Setas tracejadas ligam cada contêiner à sua instância.](../assets/images/s3-conteineres-para-implantacao.svg)

O escopo do diagrama é um ou mais sistemas de software num único ambiente, e o público são as pessoas técnicas de dentro e de fora da equipe: arquitetos, desenvolvedores, arquitetos de infraestrutura e quem opera e dá suporte ([Brown, c4model.com](../referencia/bibliografia.md#brown-c4-model)). Por isso o título de cada diagrama traz o nome do ambiente, e cada ambiente tem o seu desenho.

## Nó de implantação, nó de infraestrutura e instância

O diagrama de implantação usa três tipos de elemento, além das setas e dos sistemas externos já conhecidos ([Brown, c4model.com](../referencia/bibliografia.md#brown-c4-model)):

| Elemento | O que representa | Exemplos |
|---|---|---|
| Nó de implantação | O lugar onde uma instância roda. Pode ser infraestrutura física, virtual, em contêiner ou um ambiente de execução, e um nó pode ficar dentro de outro | Datacenter, região de nuvem, sub-rede, servidor, máquina virtual, cluster, pod, servidor de banco de dados |
| Nó de infraestrutura | Um recurso que apoia a implantação sem ser contêiner do sistema | Balanceador de carga, firewall, DNS, gateway de VPN |
| Instância de contêiner | Uma cópia em execução de um contêiner do nível 2, dentro do nó em que roda | API de Casos dentro de um pod; Banco de Casos dentro de um servidor de banco |

![Três colunas numeradas: o nó de implantação como caixas aninhadas, de datacenter a máquina virtual e servidor de aplicação, o nó de infraestrutura com balanceador, firewall, DNS e gateway de VPN, e a instância de contêiner como uma caixa azul dentro de um nó.](../assets/images/s3-elementos-implantacao.svg)

Neste workshop, os diagramas usam uma notação única para os três elementos. O nó de implantação é uma caixa branca de borda cinza, com o nome e o rótulo `[Nó de implantação: tecnologia]`. O nó de infraestrutura é uma caixa cinza-azulada com o rótulo `[Nó de infraestrutura: tecnologia]`. A instância de contêiner repete a cor, a forma, o nome e a tecnologia do contêiner do nível 2, com o rótulo `[Instância de contêiner: tecnologia]`. Quando o mesmo nó se repete, o número de cópias aparece no canto da caixa, como `x3`. Esse marcador é uma convenção deste workshop, e a legenda de cada diagrama explica o que ele quer dizer.

!!! question "Antes de continuar"
    O balanceador de carga da sua solução é um contêiner ou um nó de infraestrutura? Decida antes de seguir. A equipe não escreve o código do balanceador nem o implanta como parte do sistema, porque ele apoia a implantação. Por isso fica como nó de infraestrutura, e não como caixa no diagrama de contêineres.

## Perguntas que o diagrama responde

Um diagrama de implantação bem feito responde, para um ambiente, às perguntas que a equipe de infraestrutura e a operação fazem com mais frequência:

- Em que local, rede e máquina cada contêiner roda.
- Quantas instâncias de cada contêiner existem.
- Que recursos de infraestrutura ficam no caminho de cada chamada.
- Que tecnologia e que protocolo cada seta usa, como no diagrama de contêineres.

As setas seguem a regra dos níveis 2 e 3: direção, verbo e tecnologia entre colchetes. Quando uma chamada atravessa uma VPN ou um firewall, a seta pode passar pelo nó de infraestrutura ou trazer o caminho na tecnologia, como `[JSON/HTTPS, pela VPN]`.

Os cuidados mais comuns ao desenhar este diagrama se repetem de equipe para equipe:

- Instância solta, fora de qualquer nó, que deixa o leitor sem saber onde ela roda.
- Contêiner novo que não existe no diagrama de contêineres. Se apareceu uma aplicação nova, o nível 2 precisa ser atualizado primeiro.
- Balanceador, firewall ou gateway desenhado como contêiner do sistema.
- Dois ambientes no mesmo desenho, com homologação e produção misturadas.

!!! tip "Aplique agora"
    Pegue o diagrama de contêineres que você desenhou no exercício 1 da S2 e escreva, ao lado de cada contêiner, onde ele roda hoje na sua empresa: servidor, máquina virtual, cluster ou serviço de nuvem. Essa lista é o primeiro rascunho do diagrama de implantação.

**Próxima página:** [Docker e Kubernetes no C4](docker-e-kubernetes-no-c4.md)
