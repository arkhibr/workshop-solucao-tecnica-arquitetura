# S3 — Diagrama de implantação do C4: ambientes, rede e disponibilidade

> **Pergunta-guia:** Quando alguém pergunta onde a sua solução roda, quantas cópias dela existem e por onde passa cada chamada, que desenho você mostra?

## Problema

Os diagramas de contêineres e de componentes da S2 dizem do que a solução é feita, mas não dizem onde ela roda. A equipe de infraestrutura quer saber em que máquina, cluster ou serviço de nuvem fica cada contêiner, quais redes separam a internet dos dados e como o datacenter conversa com a nuvem. A operação quer saber quantas réplicas existem e o que acontece quando uma delas cai, e a equipe de testes quer saber em que a homologação difere da produção. Sem um diagrama de implantação por ambiente, essas respostas ficam espalhadas em planilhas, tíquetes e na memória de poucas pessoas.

## Objetivos de aprendizagem

Ao final desta sessão, o participante deve ser capaz de:

1. **Distinguir** nó de implantação, nó de infraestrutura e instância de contêiner, e situar contêiner Docker, pod e cluster do Kubernetes como nós de implantação.
2. **Aplicar** a notação do diagrama de implantação no draw.io, partindo do diagrama de contêineres da S2, para um ambiente de homologação.
3. **Analisar** a descrição de um ambiente de produção híbrido para decidir zonas de rede, réplicas, balanceador e *failover* (troca para a cópia de reserva), e comparar o resultado com a homologação.
4. **Relacionar** cenários de qualidade de disponibilidade, desempenho e segurança aos elementos do diagrama de implantação que os atendem.
5. **Criar** os diagramas de contexto, de contêineres, de componentes e de implantação de uma solução do próprio trabalho, com o registro de uma decisão arquitetural que compare duas alternativas.

## Roteiro da sessão

A sessão alterna teoria e prática em quatro blocos iguais, e cada prática resolve o exercício de mesmo número com o modelo `.drawio` da oficina correspondente.

| # | Página | Bloco | Tempo | Resultado esperado |
|---|---|---|---|---|
| 1 | [Diagrama de implantação](diagrama-de-implantacao.md), [Docker e Kubernetes no C4](docker-e-kubernetes-no-c4.md) e [Exemplo arquitetural](exemplo-arquitetural.md) | Teoria: nós, instâncias e contêineres | 30 min | Participante distingue os três elementos do diagrama, situa pod e cluster como nós e lê o diagrama de produção do exemplo montado em passos |
| 2 | [Oficina: implantação no draw.io](oficina-de-ferramentas.md) | Prática: um ambiente | 30 min | Duplas em salas simultâneas resolvem o [exercício 1](exercicios.md#1-ambiente-de-homologacao-do-sistema-de-contratacao) a partir do modelo `.drawio` distribuído |
| 3 | [Zonas de rede e nuvem híbrida](zonas-de-rede-e-nuvem-hibrida.md), [Disponibilidade e ambientes](disponibilidade-e-ambientes.md) e [Estudo de caso](estudo-de-caso.md) | Teoria: rede, réplicas e ambientes | 30 min | Participante lê zonas, firewall, VPN, réplicas e failover no estudo de caso e compara a produção com a homologação do mesmo sistema |
| 4 | [Oficina: o ambiente de produção](oficina-de-producao.md) | Prática: produção comparada à homologação | 30 min | Duplas resolvem o [exercício 2](exercicios.md#2-ambiente-de-producao-do-sistema-de-contratacao); combinação de qual solução cada participante usa no [exercício 4](exercicios.md#4-uma-solucao-do-seu-trabalho-nos-quatro-diagramas) |
| | [Exercícios](exercicios.md) e [Síntese e referências](sintese-e-referencias.md) | Depois da aula | fora da soma | O exercício 3 liga cenários de qualidade ao diagrama, o exercício 4 fecha o workshop, e a síntese reúne as ideias essenciais da sessão |
| | | | **120 min** | |

## Como conduzir

- Abra a teoria 1 pela pergunta "onde roda?". O grupo já sabe o que é contêiner no C4 desde a S2, e o diagrama de implantação mostra onde cada contêiner roda e quantas cópias dele existem num ambiente.
- Os quatro temas da sessão entram pelo que mudam no diagrama. Docker, Kubernetes e redes não recebem aula própria: se a turma puxar detalhes de configuração, registre a dúvida e volte ao desenho.
- A confusão mais comum é entre contêiner do C4 e contêiner Docker. Quando aparecer, volte à figura da página [Docker e Kubernetes no C4](docker-e-kubernetes-no-c4.md) e pergunte o que é aplicação e o que é infraestrutura.
- Nas práticas, a dupla tem uma pessoa no draw.io e outra lendo o enunciado. Visite as salas, aponte a instância fora do nó ou o balanceador desenhado como contêiner, e deixe a dupla corrigir.
- A sessão não tem folga. Se uma prática atrasar, a dupla segue a entrega mínima da oficina e completa o exercício depois da aula. Não tire tempo do bloco seguinte.
- Na prática 2, combine com cada participante qual solução do trabalho dele será usada no exercício 4, que agora inclui o diagrama de implantação.
- Diagramas de sistemas reais dos participantes não são publicados. Nomes de servidores, endereços e regras de firewall reais ficam fora do material da aula.
- Retome o que cada participante trouxe da S2: o diagrama de contêineres do exercício 1 é o ponto de partida do exercício 1 desta sessão.

**Próxima página:** [Diagrama de implantação](diagrama-de-implantacao.md)
