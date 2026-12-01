# Estudo de caso: os componentes da ativação de rede

Este estudo de caso continua o Sistema de Ativação de Rede da Operadora Horizonte, do [estudo de caso da sessão 1](../sessao-01-c4-e-requisitos/estudo-de-caso.md), que transforma uma venda de banda larga em serviço funcionando na casa do cliente. Aqui você vê em qual contêiner vale desenhar o nível 3 e acompanha a montagem do diagrama de componentes dele por fluxo, um caminho de cada vez.

## Os contêineres do sistema

A equipe da ativação dividiu o sistema em três contêineres, e a tabela abaixo traz cada um com a tecnologia e a responsabilidade, no mesmo formato usado no diagrama de contêineres do nível 2.

| Contêiner | Tecnologia | Responsabilidade |
|---|---|---|
| Painel de Ativação | Aplicação de página única no navegador | Tela do analista do NOC para tratar falhas e do gestor de ativação para acompanhar prazos |
| Orquestrador de Ativação | Java e Spring Boot | Recebe os pedidos, conduz cada ativação pelas etapas e integra com os seis sistemas externos |
| Banco de Ativações | PostgreSQL | Guarda os pedidos, a etapa de cada ativação, os prazos e o histórico de falhas |

![Diagrama de contêineres do Sistema de Ativação de Rede, com o Painel de Ativação, o Orquestrador de Ativação e o Banco de Ativações dentro da fronteira, as duas pessoas acima e os seis sistemas externos ligados ao orquestrador.](../assets/images/ativacao-rede-conteineres.svg)

## Decisão: em qual contêiner desenhar o nível 3

O diagrama de componentes é opcional e vale para aplicações com estrutura interna que a equipe precisa discutir ([Brown, 2026](../referencia/bibliografia.md#brown-2026-livro-c4)). Aplicado aos três contêineres, o critério da página de [diagrama de componentes](diagrama-de-componentes.md) leva a uma decisão para cada um:

| Contêiner | Desenhar o nível 3? | Motivo |
|---|---|---|
| Banco de Ativações | Não | É armazenamento de dados; um modelo de dados descreve melhor as tabelas |
| Painel de Ativação | Não, por enquanto | Tem duas telas e só chama o orquestrador; o diagrama de contêineres já diz o suficiente |
| Orquestrador de Ativação | Sim | Concentra a regra das etapas e as seis integrações, e é nele que a equipe acrescenta código a cada mudança na rede |

A decisão muda com o tempo. Se o painel crescer e ganhar regras próprias, ele passa a merecer um diagrama de componentes, sempre separado do diagrama do orquestrador.

## Os componentes do Orquestrador de Ativação

A leitura do código do orquestrador mostra nove grupos de responsabilidade. Os adaptadores seguem o estilo porta e adaptador: cada sistema externo tem um componente próprio que traduz a chamada, e o restante do código não depende do formato de nenhum fornecedor ([Cockburn, 2005](../referencia/bibliografia.md#cockburn-2005-hexagonal)).

| Componente | Tecnologia | Responsabilidade |
|---|---|---|
| Receptor de Eventos | Spring MVC | Recebe os pedidos vendidos da Gestão de Pedidos e as confirmações de instalação do Despacho de Campo |
| Coordenador de Ativação | Spring Bean | Conduz cada ativação pelas etapas de reserva, visita, configuração e liberação |
| Repositório de Ativações | Spring Data JPA | Lê e grava as ativações e o histórico no Banco de Ativações |
| Adaptador do Inventário | Spring Bean | Reserva a porta da OLT e o endereço IP no Inventário de Rede |
| Adaptador do Despacho | Spring Bean | Pede a visita técnica ao Despacho de Campo |
| Adaptador da Gerência de Rede | Spring Bean | Envia a configuração da porta e do modem à Gerência de Rede |
| Adaptador de Autenticação | Spring Bean | Cadastra as credenciais do assinante na Autenticação de Assinantes |
| Notificador Corporativo | Spring Bean | Informa o Faturamento do serviço ativo e devolve a situação à Gestão de Pedidos |
| API do Painel | Spring MVC | Atende o Painel de Ativação com a lista de ativações, as falhas e o reenvio de etapas |

Nove componentes num único desenho ficam no limite do legível, com setas que se cruzam. Por isso o diagrama é montado em quatro passos, um fluxo por passo, seguindo a recomendação de construir o nível 3 contando um caminho de cada vez ([Brown, 2026](../referencia/bibliografia.md#brown-2026-livro-c4)).

!!! question "Antes de continuar"
    O Adaptador da Gerência de Rede poderia ser um contêiner separado, com processo próprio? Pense antes de seguir. Poderia, se a equipe decidisse implantá-lo à parte, por exemplo para isolar a janela de manutenção da Gerência de Rede. Hoje ele roda dentro do orquestrador e é chamado por método, por isso é componente.

## Construção do diagrama por fluxo

Em cada figura, os componentes e as setas do fluxo novo aparecem em cor plena e os dos fluxos anteriores aparecem esmaecidos, nas mesmas posições do diagrama final. A fronteira do Orquestrador de Ativação aparece desde o primeiro passo, dentro da fronteira do sistema, com o Painel de Ativação e o Banco de Ativações ao lado.

### 1. Pedido recebido e reserva de rede

![O Receptor de Eventos, o Coordenador de Ativação, o Repositório de Ativações e o Adaptador do Inventário dentro da fronteira do orquestrador, ligados à Gestão de Pedidos, ao Banco de Ativações e ao Inventário de Rede.](../assets/images/ativacao-rede-componentes-passo-1.svg)

A Gestão de Pedidos envia o pedido ao Receptor de Eventos, que o entrega ao Coordenador de Ativação. O coordenador grava a ativação pelo Repositório de Ativações e reserva a porta e o endereço IP pelo Adaptador do Inventário. As setas que saem da fronteira mantêm o protocolo, como SQL para o banco e JSON/HTTPS para o inventário.

### 2. Visita técnica

![O Adaptador do Despacho entra ligado ao Despacho de Campo, e uma seta do Despacho de Campo volta ao Receptor de Eventos com a confirmação da instalação.](../assets/images/ativacao-rede-componentes-passo-2.svg)

O coordenador pede a visita pelo Adaptador do Despacho. Quando o técnico confirma a instalação no aplicativo do Despacho de Campo, a confirmação chega ao mesmo Receptor de Eventos do passo 1, que avisa o coordenador para seguir à próxima etapa.

### 3. Configuração e liberação do serviço

![O Adaptador da Gerência de Rede, o Adaptador de Autenticação e o Notificador Corporativo entram ligados à Gerência de Rede, à Autenticação de Assinantes, ao Faturamento e à Gestão de Pedidos.](../assets/images/ativacao-rede-componentes-passo-3.svg)

Com a instalação confirmada, o coordenador envia a configuração pelo Adaptador da Gerência de Rede, cadastra as credenciais pelo Adaptador de Autenticação e, com o serviço ativo, usa o Notificador Corporativo para avisar o Faturamento e devolver a situação à Gestão de Pedidos.

### 4. Acompanhamento pelo painel

![A API do Painel entra ligada ao Painel de Ativação, ao Coordenador de Ativação e ao Repositório de Ativações, e completa o diagrama.](../assets/images/ativacao-rede-componentes-passo-4.svg)

O Painel de Ativação chama a API do Painel, que lê as ativações e as falhas pelo Repositório de Ativações e pede ao coordenador o reenvio de uma etapa quando o analista do NOC decide tentar de novo.

## O diagrama completo

![Diagrama de componentes C4 do Orquestrador de Ativação com nove componentes dentro da fronteira do contêiner, o Painel de Ativação e o Banco de Ativações ao lado e seis sistemas externos ao redor, com legenda](../assets/images/ativacao-rede-componentes.svg)

A tabela abaixo traz as setas do diagrama em texto, para quem acompanha a aula com leitor de tela. As setas entre componentes não têm tecnologia, porque são chamadas dentro do mesmo processo.

| Origem | Destino | Rótulo | Tecnologia |
|---|---|---|---|
| Gestão de Pedidos | Receptor de Eventos | envia os pedidos vendidos para | JSON/HTTPS |
| Despacho de Campo | Receptor de Eventos | envia a confirmação da instalação para | JSON/HTTPS |
| Receptor de Eventos | Coordenador de Ativação | entrega pedidos e confirmações para | |
| Coordenador de Ativação | Repositório de Ativações | grava e lê as ativações por | |
| Repositório de Ativações | Banco de Ativações | lê e grava em | SQL |
| Coordenador de Ativação | Adaptador do Inventário | pede a reserva de rede ao | |
| Adaptador do Inventário | Inventário de Rede | reserva a porta da OLT e o endereço IP em | JSON/HTTPS |
| Coordenador de Ativação | Adaptador do Despacho | pede a visita técnica ao | |
| Adaptador do Despacho | Despacho de Campo | pede a visita em | JSON/HTTPS |
| Coordenador de Ativação | Adaptador da Gerência de Rede | pede a configuração ao | |
| Adaptador da Gerência de Rede | Gerência de Rede | envia a configuração da porta e do modem para | API do fornecedor |
| Coordenador de Ativação | Adaptador de Autenticação | pede o cadastro do assinante ao | |
| Adaptador de Autenticação | Autenticação de Assinantes | cadastra as credenciais em | JSON/HTTPS |
| Coordenador de Ativação | Notificador Corporativo | informa o serviço ativo ao | |
| Notificador Corporativo | Faturamento | informa o serviço ativo para iniciar a cobrança em | JSON/HTTPS |
| Notificador Corporativo | Gestão de Pedidos | devolve a situação da ativação para | JSON/HTTPS |
| Painel de Ativação | API do Painel | lê as ativações e pede reenvios por | JSON/HTTPS |
| API do Painel | Repositório de Ativações | lê as ativações e as falhas por | |
| API do Painel | Coordenador de Ativação | pede o reenvio de uma etapa ao | |

## Decisões apoiadas pelo diagrama

Com o diagrama completo, a equipe responde onde escrever código para cada mudança. O cenário de interoperabilidade da sessão 1, em que uma OLT de outro fabricante entra na rede, muda só o Adaptador da Gerência de Rede, e o cenário de manutenibilidade do plano de 1 Gb muda as regras do Coordenador de Ativação ([cenários de qualidade da sessão 1](../sessao-01-c4-e-requisitos/cenarios-de-qualidade-qaw.md#exemplos-por-atributo-de-qualidade)).

O cenário de tolerância a falhas da janela de manutenção da Gerência de Rede ainda não tem resposta no desenho: hoje o adaptador chama a gerência e, se ela estiver fora do ar, a ativação para. A página de [mecanismos técnicos](mecanismos-tecnicos.md) resolve esse cenário e mostra o que muda nos níveis 2 e 3.

!!! tip "Aplique agora"
    Escolha um dos cenários de qualidade do Sistema de Ativação de Rede na sessão 1 e indique qual componente do diagrama completo seria alterado para atendê-lo. Se a resposta for "vários componentes", anote quais e por quê: esse é um sinal de que a responsabilidade está espalhada.

**Próxima página:** [Oficina: componentes no draw.io](oficina-de-componentes.md)
