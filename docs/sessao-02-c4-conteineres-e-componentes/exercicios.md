# Exercícios da sessão 2

Os quatro exercícios desta página abrem a caixa do Sistema de Contratação de Banda Larga da Operadora Horizonte, o mesmo sistema do exercício 2 da sessão 1. Os três primeiros são feitos em dupla, nos blocos de prática, e trazem a resposta num bloco recolhido. O último aplica o percurso dos dois encontros a uma solução do seu trabalho.

| Exercício | Produto | Quando |
|---|---|---|
| 1 | Diagrama de contêineres do Sistema de Contratação | Na prática 1 |
| 2 | Diagrama de componentes da API de Contratação | Na prática 2 |
| 3 | Mecanismo técnico para cada cenário de qualidade da sessão 1 | Na prática 3 |
| 4 | Contexto, contêineres, componentes e uma decisão de uma solução do seu trabalho | Depois da aula |

## Exercícios aplicados

### 1. Diagrama de contêineres do Sistema de Contratação

Desenhe no draw.io o diagrama de contêineres do Sistema de Contratação de Banda Larga, com a fronteira do sistema, usando os elementos e as setas das duas tabelas abaixo. Para caber no tempo da prática, a tabela traz só dois dos sete sistemas externos do diagrama de contexto.

| Elemento | Tipo | Tecnologia |
|---|---|---|
| Cliente | Pessoa | |
| Vendedor | Pessoa | |
| Loja On-line | Contêiner | Aplicação de página única no navegador |
| Portal de Vendas | Contêiner | Aplicação web |
| API de Contratação | Contêiner | Java e Spring Boot |
| Worker de Integrações | Contêiner | Java e Spring Boot |
| Fila de Pendências | Contêiner | RabbitMQ |
| Banco de Propostas | Contêiner | PostgreSQL |
| Inventário de Rede | Sistema externo | |
| Birô de Crédito | Sistema externo | |

| Origem | Destino | Rótulo da seta | Tecnologia |
|---|---|---|---|
| Cliente | Loja On-line | contrata banda larga em | HTTPS |
| Vendedor | Portal de Vendas | contrata em nome do cliente em | HTTPS |
| Loja On-line | API de Contratação | envia as propostas para | JSON/HTTPS |
| Portal de Vendas | API de Contratação | envia as propostas para | JSON/HTTPS |
| API de Contratação | Inventário de Rede | consulta a cobertura em | JSON/HTTPS |
| API de Contratação | Banco de Propostas | lê e grava propostas em | SQL |
| API de Contratação | Fila de Pendências | publica os pedidos de análise de crédito em | AMQP |
| Worker de Integrações | Fila de Pendências | consome os pedidos de análise de crédito de | AMQP |
| Worker de Integrações | Birô de Crédito | consulta a pontuação de crédito em | JSON/HTTPS |
| Worker de Integrações | Banco de Propostas | atualiza a situação da proposta em | SQL |

??? success "Ver resposta"
    | Conferência | O que o diagrama mostra |
    |---|---|
    | Fronteira do sistema | Uma linha tracejada com o nome Sistema de Contratação de Banda Larga envolve os seis contêineres. Pessoas e sistemas externos ficam fora dela |
    | Contêineres | Cada caixa traz nome, tecnologia e uma frase de responsabilidade. Fila e banco usam a forma de armazenamento de dados |
    | Setas | As dez setas têm direção, rótulo com verbo e a tecnologia entre colchetes |
    | Pessoas | Cliente e vendedor se ligam às aplicações que usam; nenhuma pessoa se liga direto à API |
    | Legenda | A legenda diferencia pessoa, contêiner, armazenamento de dados e sistema externo |

    A fila separa a consulta ao birô da venda: a API registra o pedido de análise e devolve a resposta ao cliente, e o worker faz a consulta quando o birô responde. Esse desenho volta no exercício 3, no cenário B da sessão 1.

### 2. Diagrama de componentes da API de Contratação

Desenhe no draw.io o diagrama de componentes da API de Contratação descrita abaixo, com a fronteira do contêiner, e decida o que fica dentro dela, o que fica fora e o que não entra no diagrama.

!!! note "API de Contratação por dentro"
    As chamadas da Loja On-line e do Portal de Vendas chegam ao Controlador de Propostas, feito com Spring MVC. O controlador pede ao componente de Segurança, feito com Spring Security, que confira o perfil do usuário e depois entrega a proposta ao Serviço de Contratação, que coordena a venda.

    O Serviço de Contratação consulta a cobertura pelo Adaptador do Inventário, que chama o Inventário de Rede, e calcula o preço pelo Motor de Preços, construído pela própria equipe. Ele grava a proposta no Banco de Propostas pelo Repositório de Propostas, feito com Spring Data JPA, e publica o pedido de análise de crédito na Fila de Pendências pelo Publicador de Pendências, feito com Spring AMQP. O pagamento da taxa de instalação passa pelo Adaptador de Pagamentos, que chama o gateway de pagamentos. Quem consulta o birô de crédito é o Worker de Integrações, que lê a mesma fila.

??? success "Ver resposta"
    | Elemento do texto | Decisão |
    |---|---|
    | Controlador de Propostas, Segurança, Serviço de Contratação, Motor de Preços, Repositório de Propostas, Publicador de Pendências, Adaptador do Inventário e Adaptador de Pagamentos | Componentes, dentro da fronteira da API de Contratação |
    | Loja On-line, Portal de Vendas, Banco de Propostas e Fila de Pendências | Outros contêineres do mesmo sistema, fora da fronteira da API e dentro da fronteira do sistema |
    | Inventário de Rede e gateway de pagamentos | Sistemas externos, fora das duas fronteiras |
    | Worker de Integrações e birô de crédito | Fora do diagrama, porque nenhum componente da API se liga a eles |

    O Motor de Preços aparece como componente porque, no exercício 1, ele não tem processo próprio: é código da API. As setas entre componentes são chamadas dentro do mesmo processo e dispensam tecnologia. As setas para fora da fronteira mantêm a tecnologia do diagrama de contêineres.

### 3. Mecanismos técnicos para os cenários de qualidade

Para cada cenário de qualidade do exercício 3 da sessão 1, escolha um mecanismo técnico de arquitetura e indique em que contêiner ou componente dos exercícios 1 e 2 ele aparece.

| Pedido | FURPS+ | Cenário da sessão 1, resumido |
|---|---|---|
| A | P | Black Friday com até 20 mil contratações por hora, 95% concluídas em até 3 min |
| B | R | Birô de crédito fora do ar no pico, nenhuma venda perdida |
| C | F | Usuário sem perfil de backoffice tenta abrir proposta com CPF e cartão |
| D | S | Troca do gateway de pagamentos em até 5 dias de um desenvolvedor |
| E | + | Cobertura sempre lida do Inventário de Rede, sem cópia própria |
| F | U | Vendedor novo conclui a venda sozinho em até 10 min |

| Pedido | Mecanismo | Contêiner ou componente | O que muda no diagrama |
|---|---|---|---|
| A | | | |
| B | | | |
| C | | | |
| D | | | |
| E | | | |
| F | | | |

??? success "Ver resposta"
    | Pedido | Mecanismo | Contêiner ou componente | O que muda no diagrama |
    |---|---|---|---|
    | A | Escala horizontal da API e da loja, com várias instâncias atrás de um balanceador, e cache da tabela de planos | API de Contratação e Loja On-line; componente Motor de Preços | No nível 2, a descrição da API registra as várias instâncias. No nível 3, o Motor de Preços lê a tabela de planos de um cache |
    | B | Integração assíncrona por fila, com repetição e disjuntor na chamada ao birô | Fila de Pendências e Worker de Integrações | Já aparece no exercício 1. A descrição do worker registra a repetição e o disjuntor |
    | C | Autenticação no provedor de identidade e autorização por perfil, com registro de auditoria | Componente de Segurança | No nível 2, entra o provedor de identidade como sistema externo. No nível 3, a Segurança se liga a ele |
    | D | Isolamento da integração num adaptador, com interface própria do sistema | Componente Adaptador de Pagamentos | Nenhuma caixa nova. A troca de fornecedor muda só esse componente |
    | E | Integração síncrona por API, com tempo limite, sem réplica local | Componente Adaptador do Inventário | Nenhuma caixa nova. O banco de propostas não guarda cobertura |
    | F | Validação imediata dos dados na tela, com o endereço consultado antes da proposta | Portal de Vendas | Nenhuma caixa nova. A maior parte do cenário depende do desenho da tela |

    Em D, E e F o mecanismo não cria caixa nova. Registre-o na descrição do contêiner ou do componente que já existe, para que o leitor encontre no diagrama a resposta a cada cenário.

### 4. Uma solução do seu trabalho nos três níveis

Escolha uma solução que você mantém e produza no draw.io os diagramas de contexto, de contêineres e de componentes do contêiner principal, junto com os produtos da tabela abaixo.

| Produto | Conteúdo |
|---|---|
| Problema | Até cinco linhas, sem tecnologia |
| Diagrama de contexto | Pessoas, sistema em escopo e sistemas externos, com setas rotuladas |
| Diagrama de contêineres | Contêineres com tecnologia e a fronteira do sistema |
| Diagrama de componentes | Os componentes de um único contêiner, com a fronteira desse contêiner |
| Cenários de qualidade | Três cenários no formato do QAW, em três categorias do FURPS+, cada um com o mecanismo escolhido |
| Decisão arquitetural | A decisão mais importante, duas alternativas consideradas, a escolhida e a consequência dela |

Os diagramas são seus e não são publicados. Se for mostrar o material a outra equipe, troque os nomes dos sistemas internos por nomes genéricos como "CRM".
