# Exemplo arquitetural: os contêineres do tratamento de reclamações

Esta página abre a caixa do Sistema de Coordenação de Reclamações, o sistema do [exemplo arquitetural da sessão 1](../sessao-01-c4-e-requisitos/exemplo-arquitetural.md), que recebe as reclamações publicadas no portal Reclame Aqui, distribui os casos entre os analistas da operadora, controla os prazos e publica as respostas. O diagrama de contêineres é montado em passos, na mesma ordem usada no diagrama de contexto.

## O ponto de partida

No diagrama de contexto, o sistema aparece como uma caixa azul ligada a duas pessoas, o analista de atendimento e o gestor do canal, e a quatro sistemas externos: o portal Reclame Aqui, o CRM, os sistemas de tratativa e a plataforma de mensagens. A equipe que constrói o sistema decidiu dividi-lo em cinco contêineres, descritos na tabela abaixo.

| Contêiner | Tecnologia | Responsabilidade |
|---|---|---|
| Aplicação de Atendimento | Aplicação de página única no navegador | Tela do analista para tratar os casos e painel do gestor para acompanhar prazos |
| API de Casos | Java e Spring Boot | Registra os casos, distribui entre os analistas, controla prazos e integra com CRM, tratativa e mensagens |
| Integrador do Portal | Java e Spring Boot, processo agendado | Busca as reclamações e réplicas novas no portal e publica as respostas aprovadas |
| Fila de Respostas | RabbitMQ | Guarda as respostas aprovadas até o Integrador do Portal publicá-las |
| Banco de Casos | PostgreSQL | Guarda casos, prazos, histórico e respostas |

O consumidor, que aparecia no diagrama de contexto ligado ao portal, sai do diagrama de contêineres porque não se liga a nenhum contêiner do sistema. O diagrama do nível 2 mostra as pessoas e os sistemas externos que se relacionam com algum contêiner, e o caminho do consumidor até a operadora continua registrado no nível 1 ([Brown, c4model.com](../referencia/bibliografia.md#brown-c4-model)).

## Construção do diagrama em cinco passos

Em cada figura, os elementos novos aparecem em cor plena e os elementos dos passos anteriores aparecem esmaecidos, nas mesmas posições do diagrama final.

### 1. A fronteira e os contêineres

![A fronteira tracejada do Sistema de Coordenação de Reclamações com os cinco contêineres dentro dela e as setas entre eles.](../assets/images/reclame-aqui-conteineres-passo-1.svg)

O desenho começa pela fronteira tracejada com o nome do sistema e pelos cinco contêineres, cada um com nome, tecnologia e responsabilidade. As setas internas ligam a Aplicação de Atendimento à API de Casos, a API ao Banco de Casos e à Fila de Respostas, e o Integrador do Portal à API e à fila.

### 2. Quem usa o sistema

![O analista de atendimento e o gestor do canal entram acima da fronteira, ligados à Aplicação de Atendimento.](../assets/images/reclame-aqui-conteineres-passo-2.svg)

As duas pessoas que, no nível 1, se ligavam ao sistema inteiro agora se ligam à Aplicação de Atendimento, a única tela do sistema. Nenhuma pessoa se liga direto à API de Casos, porque o analista e o gestor sempre passam pela aplicação no navegador.

### 3. De onde vêm as reclamações

![O portal Reclame Aqui entra em cinza à esquerda, ligado ao Integrador do Portal por uma seta com protocolo.](../assets/images/reclame-aqui-conteineres-passo-3.svg)

No nível 1 havia duas setas entre o portal e o sistema, uma em cada direção. No nível 2 fica claro que as duas passam pelo Integrador do Portal, que busca as reclamações novas e publica as respostas, e por isso uma única seta, do integrador para o portal, descreve as duas operações com o protocolo da integração.

### 4. Sistemas internos de outras equipes

![O CRM e os sistemas de tratativa entram em cinza abaixo da fronteira, ligados à API de Casos.](../assets/images/reclame-aqui-conteineres-passo-4.svg)

O CRM e os sistemas de tratativa continuam fora da fronteira, porque são mantidos por outras equipes da operadora. As setas saem da API de Casos, que é o contêiner que de fato consulta o cliente, registra o protocolo e abre a tratativa.

### 5. Sistemas de outras empresas

![A plataforma de mensagens entra em cinza abaixo da fronteira, ligada à API de Casos, e completa o diagrama.](../assets/images/reclame-aqui-conteineres-passo-5.svg)

A plataforma de mensagens, um serviço contratado, completa o diagrama. A API de Casos chama a plataforma quando o analista decide contatar o consumidor antes de publicar a resposta.

## O diagrama completo

![Diagrama de contêineres C4 do Sistema de Coordenação de Reclamações com cinco contêineres dentro da fronteira, duas pessoas e quatro sistemas externos, com legenda](../assets/images/reclame-aqui-conteineres.svg)

A tabela abaixo traz as setas do diagrama em texto, para quem acompanha a aula com leitor de tela.

| Origem | Destino | Rótulo | Tecnologia |
|---|---|---|---|
| Analista de atendimento | Aplicação de Atendimento | trata os casos e redige as respostas em | HTTPS |
| Gestor do canal | Aplicação de Atendimento | acompanha prazos e avaliações em | HTTPS |
| Aplicação de Atendimento | API de Casos | lê e atualiza os casos por | JSON/HTTPS |
| API de Casos | Banco de Casos | lê e grava casos, prazos e respostas em | SQL |
| API de Casos | Fila de Respostas | publica as respostas aprovadas em | AMQP |
| Integrador do Portal | Fila de Respostas | consome as respostas a publicar de | AMQP |
| Integrador do Portal | API de Casos | registra as reclamações e réplicas novas por | JSON/HTTPS |
| Integrador do Portal | Portal Reclame Aqui | busca as reclamações novas e publica as respostas em | JSON/HTTPS |
| API de Casos | CRM | consulta o cliente e registra o protocolo em | JSON/HTTPS |
| API de Casos | Sistemas de tratativa | consulta a situação e abre a tratativa em | JSON/HTTPS |
| API de Casos | Plataforma de mensagens | envia contato ao consumidor por | JSON/HTTPS |

!!! question "Antes de continuar"
    Por que a resposta aprovada passa pela Fila de Respostas em vez de a API de Casos chamar o portal diretamente? Pense antes de seguir. A fila separa a aprovação da publicação: se o portal estiver fora do ar, a resposta fica guardada e o Integrador do Portal tenta de novo, sem que o analista perca o trabalho.

## Leitura guiada

Na aula, a leitura do diagrama completo segue quatro perguntas, na ordem em que um leitor técnico novo olha o desenho:

1. **Quais contêineres formam o sistema?** Os cinco dentro da fronteira, três aplicações e dois armazenamentos, cada um com a tecnologia escrita na caixa.
2. **Por onde entra cada pessoa?** Pela Aplicação de Atendimento. Uma pessoa ligada à API seria sinal de uma tela que ficou de fora.
3. **Qual contêiner fala com cada sistema externo?** O Integrador do Portal fala com o portal, e a API de Casos fala com os outros três.
4. **Que setas são síncronas e quais são assíncronas?** As setas em JSON/HTTPS esperam a resposta na hora. As setas em AMQP passam pela fila e deixam o trabalho para depois ([Hohpe e Woolf, 2003](../referencia/bibliografia.md#hohpe-woolf-2003-eip)).

## Decisões registradas no diagrama

A fila entre a API e o integrador é a resposta do diagrama ao cenário de tolerância a falhas da sessão 1, em que o portal fica indisponível quando o sistema tenta publicar uma resposta ([cenário escrito do início ao fim](../sessao-01-c4-e-requisitos/cenarios-de-qualidade-qaw.md#um-cenario-escrito-do-inicio-ao-fim)). O mesmo diagrama mostra uma decisão que ainda não foi tomada: a API de Casos chama o CRM diretamente, e o cenário em que o CRM deixa de responder pede um mecanismo que a página de [mecanismos técnicos](mecanismos-tecnicos.md) discute.

O diagrama não mostra servidores, quantidade de instâncias nem a rede em que os contêineres rodam. Essas informações pertencem ao diagrama de implantação do C4, tema da [sessão 3](../sessao-03-c4-implantacao/index.md) ([Brown, c4model.com](../referencia/bibliografia.md#brown-c4-model)).

!!! tip "Aplique agora"
    Escolha um dos contêineres do diagrama e escreva, em uma frase, o que aconteceria com o tratamento das reclamações se ele parasse. Repita para a Fila de Respostas e compare as duas frases: a diferença mostra o efeito da comunicação assíncrona no diagrama.

**Próxima página:** [Oficina: contêineres no draw.io](oficina-de-ferramentas.md)
