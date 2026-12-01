# Estudo de caso da ativação de rede numa operadora

Este estudo de caso mostra a passagem de uma descrição em texto para o diagrama de contexto do Sistema de Ativação de Rede da Operadora Horizonte, uma operadora de telecomunicações que vende banda larga por fibra. A ativação é a etapa que transforma uma venda de banda larga em serviço funcionando na casa do cliente. As duplas repetem o mesmo raciocínio nos exercícios 1 e 2 da página de [exercícios](exercicios.md), com a jornada de uma reclamação e com a contratação de banda larga.

## O caso

| Etapa | O que acontece |
|---|---|
| Pedido | A Gestão de Pedidos, mantida por outra equipe, envia ao Sistema de Ativação de Rede cada pedido de banda larga vendido. |
| Reserva | O sistema reserva no Inventário de Rede uma porta livre na OLT do bairro e um endereço IP para o cliente. |
| Visita técnica | O sistema pede uma visita ao Despacho de Campo, que agenda o técnico. O técnico instala o modem e confirma a instalação no aplicativo do Despacho de Campo. |
| Configuração | Com a instalação confirmada, o sistema envia a configuração da porta e do modem à Gerência de Rede, software do fornecedor dos equipamentos. |
| Liberação | O sistema cadastra as credenciais do assinante na Autenticação de Assinantes e informa ao Faturamento que o serviço está ativo. |
| Acompanhamento | O analista do NOC trata as ativações que falharam, e o gestor de ativação acompanha o prazo de cada pedido num painel do próprio sistema. |

A sigla OLT vem de *optical line terminal* e designa o equipamento da operadora que liga as fibras dos clientes de uma região à rede. A sigla NOC vem de *network operations center* e designa o centro que monitora a rede da operadora.

| Condição de operação | Valor |
|---|---|
| Volume normal | 2 mil ativações por dia |
| Campanha de vendas | até 8 mil ativações por dia |
| Manutenção da Gerência de Rede | toda terça-feira, das 1h às 5h |
| Prazo prometido ao cliente | serviço ativo em até 4 horas depois da instalação física |

## Lista de pessoas e sistemas

A primeira leitura do caso procura os substantivos que nomeiam papéis humanos e sistemas de software. A segunda leitura procura os verbos que ligam esses substantivos e que servem de rótulo para as setas no passo de desenho.

| Trecho do caso | Elemento | Tipo provisório |
|---|---|---|
| "o analista do NOC trata as ativações que falharam" | Analista do NOC | Pessoa |
| "o gestor de ativação acompanha o prazo" | Gestor de ativação | Pessoa |
| "o técnico instala o modem e confirma a instalação" | Técnico de campo | Pessoa |
| "o Sistema de Ativação de Rede" | Sistema de Ativação de Rede | Sistema em escopo |
| "a Gestão de Pedidos, mantida por outra equipe" | Gestão de Pedidos | Sistema externo |
| "reserva no Inventário de Rede uma porta livre" | Inventário de Rede | Sistema externo |
| "pede uma visita ao Despacho de Campo" | Despacho de Campo | Sistema externo |
| "envia a configuração à Gerência de Rede" | Gerência de Rede | Sistema externo |
| "cadastra as credenciais na Autenticação de Assinantes" | Autenticação de Assinantes | Sistema externo |
| "informa ao Faturamento que o serviço está ativo" | Faturamento | Sistema externo |
| "num painel do próprio sistema" | Painel do gestor | Parte do sistema em escopo |

## Decisão da fronteira

O tipo de cada elemento ainda é provisório porque depende de onde passa a fronteira do sistema em escopo. Para cada elemento da lista, o critério deste workshop faz as duas perguntas abaixo, na ordem em que aparecem.

1. **A equipe do Sistema de Ativação de Rede constrói, implanta e opera este elemento?** Se sim, ele fica dentro da caixa do sistema e não aparece separado no nível 1. Se não, ele é um sistema externo.
2. **O sistema depende deste elemento para cumprir o que o caso descreve?** Se sim, o sistema externo entra no diagrama. Se não, ele fica de fora para o diagrama não perder o foco.

O critério vem da definição de sistema de software do modelo C4, que delimita a fronteira pelo que uma equipe possui e implanta ([Brown, c4model.com](../referencia/bibliografia.md#brown-c4-model)). O painel do gestor é construído pela mesma equipe do sistema e por isso fica dentro da caixa. A Gerência de Rede pertence à operadora e é operada por outra equipe com o software do fornecedor dos equipamentos. Por isso a Gerência de Rede entra no diagrama como sistema externo, ao lado do Inventário de Rede e do Faturamento.

!!! question "Antes de continuar"
    A confirmação de instalação feita pelo técnico de campo chega ao Sistema de Ativação de Rede. O técnico deve ter uma seta direta para o sistema em escopo? A resposta é não, porque o técnico usa o aplicativo do Despacho de Campo e a confirmação chega ao sistema por meio desse sistema externo.

## Construção do diagrama em seis passos

Com a lista e a fronteira decididas, o diagrama é montado em seis passos. Em cada figura, os elementos novos aparecem em cor plena e os elementos dos passos anteriores aparecem esmaecidos, nas mesmas posições do diagrama final.

### 1. O sistema em escopo

![Uma única caixa azul com o nome do Sistema de Ativação de Rede e uma frase sobre o que ele faz.](../assets/images/ativacao-rede-passo-1.svg)

O desenho começa pela caixa do Sistema de Ativação de Rede no centro da folha. O painel do gestor é construído pela mesma equipe e fica dentro dessa caixa, sem forma própria.

### 2. De onde vem o pedido

![A Gestão de Pedidos entra em cinza à esquerda do sistema, com uma seta em cada direção.](../assets/images/ativacao-rede-passo-2.svg)

Toda ativação começa com um pedido vendido que chega da Gestão de Pedidos, mantida por outra equipe. A seta de volta leva a situação da ativação, que a área de vendas consulta para informar o cliente.

### 3. Quem usa o sistema

![O analista do NOC e o gestor de ativação entram acima do sistema, cada um com uma seta rotulada.](../assets/images/ativacao-rede-passo-3.svg)

O analista do NOC e o gestor de ativação são as duas pessoas que usam o sistema diretamente. O analista trata as ativações que falharam e o gestor acompanha o prazo de 4 horas de cada pedido.

### 4. Recursos de rede

![O Inventário de Rede, a Gerência de Rede e a Autenticação de Assinantes entram em cinza abaixo do sistema.](../assets/images/ativacao-rede-passo-4.svg)

Os três sistemas de rede aparecem na ordem em que o pedido os percorre. O sistema reserva a porta da OLT e o endereço IP no inventário, envia a configuração à gerência de rede e cadastra as credenciais do assinante na autenticação.

### 5. Visita técnica

![O Despacho de Campo entra em cinza à direita do sistema e o técnico de campo entra acima dele.](../assets/images/ativacao-rede-passo-5.svg)

O Despacho de Campo agenda o técnico, que instala o modem e confirma a instalação no aplicativo desse sistema externo. Por isso a seta do técnico termina no Despacho de Campo e não no Sistema de Ativação de Rede, como discutido na pergunta da seção anterior.

### 6. Início da cobrança

![O Faturamento entra em cinza abaixo do sistema e completa o diagrama.](../assets/images/ativacao-rede-passo-6.svg)

Com o serviço ativo, o sistema informa o Faturamento para iniciar a cobrança mensal do cliente. O diagrama fica completo com três pessoas, o sistema em escopo e seis sistemas externos.

## O diagrama completo

![Diagrama de contexto C4 do Sistema de Ativação de Rede com três pessoas e seis sistemas externos ligados por setas rotuladas](../assets/images/ativacao-rede-contexto.svg)

A tabela abaixo traz as setas do diagrama em texto, para quem acompanha a aula com leitor de tela.

| Origem | Destino | Rótulo |
|---|---|---|
| Gestão de Pedidos | Sistema de Ativação de Rede | envia os pedidos vendidos para |
| Sistema de Ativação de Rede | Gestão de Pedidos | devolve a situação da ativação para |
| Analista do NOC | Sistema de Ativação de Rede | trata as ativações com falha em |
| Gestor de ativação | Sistema de Ativação de Rede | acompanha os prazos em |
| Técnico de campo | Despacho de Campo | recebe a ordem e confirma a instalação em |
| Sistema de Ativação de Rede | Despacho de Campo | pede a visita e recebe a confirmação da instalação em |
| Sistema de Ativação de Rede | Inventário de Rede | reserva a porta da OLT e o endereço IP em |
| Sistema de Ativação de Rede | Gerência de Rede | envia a configuração da porta e do modem para |
| Sistema de Ativação de Rede | Autenticação de Assinantes | cadastra as credenciais do assinante em |
| Sistema de Ativação de Rede | Faturamento | informa o serviço ativo para iniciar a cobrança em |

O arquivo editável está em [ativacao-rede-contexto.drawio](../assets/diagramas/ativacao-rede-contexto.drawio).

## Condições de operação fora do diagrama

As condições de operação do caso não aparecem no diagrama de contexto. Elas entram nos [cenários de qualidade](cenarios-de-qualidade-qaw.md) descritos por Bass, Clements e Kazman ([2021](../referencia/bibliografia.md#bass-2021-saip)). A campanha de vendas com até 8 mil ativações por dia leva a um cenário de desempenho. A janela de manutenção da Gerência de Rede às terças-feiras leva a um cenário de tolerância a falhas. O prazo de 4 horas depois da instalação física fornece a medida da resposta dos dois cenários.

!!! tip "Aplique agora"
    Escolha um dos sistemas externos do diagrama e escreva o que deve acontecer com a ativação quando esse sistema estiver fora do ar. A frase resultante é o ponto de partida de um cenário de tolerância a falhas para o Sistema de Ativação de Rede.

**Próxima página:** [Oficina: C4 nível 1 no draw.io](oficina-de-ferramentas.md)
