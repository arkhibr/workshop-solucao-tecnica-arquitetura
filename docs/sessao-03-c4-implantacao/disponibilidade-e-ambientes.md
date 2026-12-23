# Disponibilidade e ambientes

Os cenários de qualidade da S1 pedem que a solução aguente picos e continue no ar quando algo falha. A S2 ligou esses cenários a mecanismos e marcou o lugar deles nos diagramas de contêineres e de componentes. Esta página mostra a parte desses mecanismos que só aparece no diagrama de implantação, as réplicas, o balanceador e o failover, e explica por que cada ambiente tem o seu diagrama.

## Réplicas e balanceador

Uma réplica é uma cópia igual de uma instância, no mesmo ambiente. Bass, Clements e Kazman tratam a manutenção de várias cópias como tática de desempenho, para repartir a carga, e de disponibilidade, para que uma cópia assuma quando outra falha ([Bass, Clements e Kazman, 2021](../referencia/bibliografia.md#bass-2021-saip)). O balanceador de carga é o nó de infraestrutura que recebe as chamadas e as reparte entre as réplicas.

![À esquerda, um balanceador reparte as chamadas entre as réplicas de um pod da API marcado com x3, com três cópias iguais ao lado. À direita, um banco primário na zona A copia cada gravação para um banco em espera na zona B, e uma seta tracejada indica que o banco em espera assume no failover. Selos numerados marcam réplicas, balanceador e failover.](../assets/images/s3-replicas-balanceador-failover.svg)

No diagrama, as réplicas aparecem como um único nó com o número de cópias no canto, como `x3`, e não como três caixas repetidas. A seta do balanceador chega a esse nó com um rótulo que diz o que ele faz, como "reparte as chamadas entre as réplicas da".

O número de réplicas também diz onde a solução não tem cópia. No [exemplo arquitetural](exemplo-arquitetural.md), o Integrador do Portal tem uma única instância. A decisão tem motivo, porque duas cópias buscariam as mesmas reclamações, e o diagrama deixa visível o efeito dela: se esse pod parar, nenhuma reclamação nova entra até ele voltar.

## Failover

Failover é a troca automática ou manual de uma instância que falhou por outra que estava preparada para assumir. Bass, Clements e Kazman distinguem três formas de manter essa cópia preparada ([Bass, Clements e Kazman, 2021](../referencia/bibliografia.md#bass-2021-saip)). Na redundância ativa, a cópia recebe o trabalho ao mesmo tempo que a principal. Na redundância passiva, a cópia recebe as atualizações e assume quando a principal falha. A reserva fria fica desligada e precisa ser ligada e carregada antes de assumir o trabalho da principal.

| Forma | Como aparece no diagrama | Exemplo nesta sessão |
|---|---|---|
| Redundância ativa | Nó com `x2` ou mais, atrás de um balanceador | Servidores de aplicação `x2` do [estudo de caso](estudo-de-caso.md) |
| Redundância passiva | Dois nós, com uma seta de replicação do principal para a cópia em espera e, quando houver, uma seta que só vale no failover | Banco réplica e servidor de contingência na nuvem, no estudo de caso; banco em espera do exercício 2 |
| Reserva fria | Nó com a descrição "desligado até o failover" | Não aparece nos exemplos desta sessão |

O diagrama de implantação mostra a estrutura do failover, isto é, quem copia dados para quem e para onde as chamadas vão quando a principal cai. O tempo de troca e a perda de dados aceitável são medidas do cenário de qualidade e ficam na descrição dos nós ou na tabela de cenários, e não no desenho.

!!! question "Antes de continuar"
    Uma replicação que copia cada gravação sem esperar a resposta da réplica é mais rápida, mas o que acontece com as últimas gravações se o primário cair? Pense antes de seguir. Elas podem não ter chegado à réplica. Por isso a seta de replicação traz na tecnologia se a cópia é síncrona ou não, e o cenário de qualidade diz quanto dado a equipe aceita perder.

## Um diagrama por ambiente

O escopo do diagrama de implantação é um único ambiente, como produção, homologação ou desenvolvimento ([Brown, c4model.com](../referencia/bibliografia.md#brown-c4-model)). Os contêineres são os mesmos em todos os ambientes, porque o diagrama de contêineres não muda, e a diferença entre os ambientes está na infraestrutura em volta deles.

![Duas zonas lado a lado com os mesmos três contêineres. Na homologação, um servidor para cada contêiner, um simulador da Gerência de Rede e nenhuma réplica. Na produção, balanceador, orquestrador com duas réplicas, banco primário com réplica na nuvem e a Gerência de Rede real atrás de um firewall. Abaixo, quatro cartões com o que muda entre ambientes e uma faixa com o que não muda.](../assets/images/s3-homologacao-producao.svg)

| O que muda | Homologação, em geral | Produção, em geral |
|---|---|---|
| Número de instâncias | Uma de cada | Réplicas atrás de balanceador |
| Infraestrutura | Menos zonas e menos firewalls | Zonas separadas, firewall, VPN e contingência |
| Sistemas externos | Ambientes de teste das outras equipes ou simuladores | Sistemas reais |
| Dados | Dados de teste | Dados reais dos clientes |

Quanto mais a homologação se parece com a produção, mais os testes dizem sobre o comportamento real. A metodologia *The Twelve-Factor App* recomenda manter desenvolvimento, homologação e produção tão parecidos quanto possível e usar o mesmo tipo e a mesma versão de cada serviço de apoio, como banco e fila, em todos os ambientes ([Wiggins, *The Twelve-Factor App*](../referencia/bibliografia.md#wiggins-12factor)). Desenhar os dois diagramas lado a lado mostra cada diferença e obriga a equipe a dizer se ela é aceitável. Um banco PostgreSQL na homologação e outro produto na produção, por exemplo, é uma diferença que o teste não cobre.

!!! tip "Aplique agora"
    Escolha um cenário de disponibilidade que você escreveu no exercício 3 da S1 e responda em duas linhas: que réplica, balanceador ou failover atende o cenário, e em que ambiente ele precisa existir. Se a resposta for "só em produção", anote como a equipe vai testar o failover antes de precisar dele.

**Próxima página:** [Estudo de caso: a ativação de rede em dois ambientes](estudo-de-caso.md)
