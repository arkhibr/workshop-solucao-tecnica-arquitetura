# Exemplo arquitetural: a jornada de uma reclamação

Esta página aplica o diagrama de contexto a uma situação que todos os participantes conhecem como consumidores: uma reclamação publicada no portal Reclame Aqui e tratada pela empresa reclamada. A empresa do exemplo é uma operadora de telecomunicações fictícia, e o desenho parte só do que qualquer visitante observa no portal, sem informação interna de nenhuma organização.

## A jornada vista de fora

No Reclame Aqui, o consumidor registra a reclamação contra uma empresa, e o texto fica público no portal. A empresa reclamada responde pelo próprio portal, também em público, e o consumidor pode replicar a resposta. Quando considera o caso encerrado, o consumidor avalia o atendimento, e essas avaliações aparecem na página da empresa no portal, onde outros consumidores as consultam antes de comprar.

Na operadora fictícia, a reclamação precisa virar trabalho interno. Um analista de atendimento dedicado ao canal lê a reclamação, localiza o cliente, registra um protocolo no CRM, consulta os sistemas das áreas que vão resolver o caso, como cobrança ou instalação, e responde no portal dentro do prazo que a empresa definiu. Às vezes o analista também contata o consumidor por telefone ou por aplicativo de mensagens antes de publicar a resposta.

A operadora decidiu construir o Sistema de Coordenação de Reclamações para acompanhar essa jornada num lugar só. Ele recebe as reclamações publicadas, distribui os casos entre os analistas, controla o prazo de cada um e publica as respostas no portal.

## O diagrama de contexto

![Diagrama de contexto C4 do Sistema de Coordenação de Reclamações, com o consumidor, o analista de atendimento, o gestor do canal, o portal Reclame Aqui, o CRM, os sistemas de tratativa e a plataforma de mensagens](../assets/images/reclame-aqui-contexto.svg)

O diagrama tem três pessoas, o sistema em escopo e quatro sistemas externos. As tabelas abaixo trazem o mesmo conteúdo em texto, para quem acompanha a aula com leitor de tela ou quer conferir o desenho elemento por elemento.

| Elemento | Tipo | Descrição |
|---|---|---|
| Consumidor | Pessoa | Cliente da operadora que publica a reclamação no portal, replica a resposta e avalia o atendimento |
| Analista de atendimento | Pessoa | Analista da operadora dedicado ao canal, que trata cada caso e redige a resposta pública |
| Gestor do canal | Pessoa | Acompanha prazos, volume de casos e avaliações recebidas |
| Sistema de Coordenação de Reclamações | Sistema em escopo | Recebe as reclamações publicadas, distribui os casos, controla prazos e publica as respostas |
| Portal Reclame Aqui | Sistema externo | Portal público onde consumidores publicam reclamações e empresas respondem |
| CRM | Sistema externo | Cadastro de clientes e protocolos de atendimento da operadora, mantido por outra equipe |
| Sistemas de tratativa | Sistema externo | Sistemas das áreas que resolvem o caso, como cobrança e instalação |
| Plataforma de mensagens | Sistema externo | Serviço contratado para contatar o consumidor por aplicativo de mensagens |

| Origem | Destino | Rótulo |
|---|---|---|
| Consumidor | Portal Reclame Aqui | publica a reclamação, replica e avalia o atendimento em |
| Portal Reclame Aqui | Sistema de Coordenação de Reclamações | envia as reclamações publicadas e as réplicas para |
| Analista de atendimento | Sistema de Coordenação de Reclamações | trata os casos e redige as respostas em |
| Gestor do canal | Sistema de Coordenação de Reclamações | acompanha prazos e avaliações em |
| Sistema de Coordenação de Reclamações | CRM | consulta o cliente e registra o protocolo em |
| Sistema de Coordenação de Reclamações | Sistemas de tratativa | consulta a situação do caso e abre a tratativa em |
| Sistema de Coordenação de Reclamações | Plataforma de mensagens | envia contato ao consumidor por |
| Sistema de Coordenação de Reclamações | Portal Reclame Aqui | publica as respostas da empresa em |

!!! question "Antes de continuar"
    O consumidor aparece no diagrama, mas não tem seta para o Sistema de Coordenação de Reclamações. Isso está correto? Pense antes de seguir. Está, porque ele nunca usa o sistema da operadora diretamente: o contato passa pelo portal e pela plataforma de mensagens, e o diagrama mostra esse caminho.

## Leitura guiada

Na aula, a leitura segue quatro perguntas, na ordem em que um leitor novo olha o diagrama:

1. **Qual é o sistema em escopo?** Uma única caixa, com o nome e a descrição do que ele faz. A fila de casos, o banco de dados e a tela do analista estão dentro dessa caixa e só aparecem no nível 2, na sessão 2.
2. **Quem usa o sistema?** Analista e gestor usam o sistema diretamente. O consumidor usa o portal, que é de outra empresa.
3. **Com quem o sistema troca informação?** Com quatro sistemas externos. O CRM e os sistemas de tratativa são da própria operadora, mas mantidos por outras equipes, por isso ficam fora da fronteira.
4. **O que cada seta diz?** Cada rótulo tem verbo e objeto. Uma seta como "integra com" seria trocada por um rótulo que diga o que é enviado ou consultado ([Brown, c4model.com](../referencia/bibliografia.md#brown-c4-model)).

## Limites do diagrama de contexto

O diagrama de contexto não mostra a sequência das etapas da jornada, quanto tempo cada etapa leva nem como os dados trafegam. A sequência pertence a um diagrama de processo, e o meio técnico de cada integração aparece no nível 2, como tecnologia escrita no rótulo da relação entre contêineres ([Brown, 2018](../referencia/bibliografia.md#brown-2018-infoq)).

As integrações do diagrama apontam para atributos de qualidade que valem um cenário cada. A dependência do portal externo leva a um cenário de tolerância a falhas, como o da página de [cenários de qualidade](cenarios-de-qualidade-qaw.md), e o prazo de resposta pública leva a um cenário de desempenho medido em horas. A troca de informação com quatro sistemas mantidos por outras equipes leva a cenários de interoperabilidade, que no FURPS+ entram como restrição de interface ([Eeles, 2005](../referencia/bibliografia.md#eeles-2005-furps-plus)).

!!! tip "Aplique agora"
    Abra as tabelas do [exercício 9](exercicios.md#9-o-que-esta-errado-neste-diagrama-de-contexto), que descrevem outra versão deste mesmo diagrama, e compare com as tabelas acima. Aponte um problema da outra versão e diga qual regra do C4 ele contraria; o diagnóstico completo fica para depois da aula.

**Próxima página:** [Estudo de caso: uma solução atual](estudo-de-caso.md)
