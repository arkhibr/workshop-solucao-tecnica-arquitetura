# Exercícios da sessão 4

Os quatro exercícios desta página aplicam as táticas ao Sistema de Contratação de Banda Larga da Operadora Horizonte, o mesmo dos exercícios das sessões 2 e 3. Os dois primeiros são feitos em dupla, nos blocos de prática, e trazem a resposta num bloco recolhido. O terceiro liga pedidos do patrocinador a táticas, e o último aplica o percurso das quatro sessões a uma solução do seu trabalho e fecha o workshop. As respostas mostram recortes com os elementos que mudam, e os demais elementos seguem como nas sessões anteriores.

| Exercício | Produto | Quando |
|---|---|---|
| 1 | Diagrama dinâmico da falha do Inventário de Rede e diagrama de contêineres com as táticas de confiabilidade | Na prática 1 |
| 2 | Tabela de decisões e diagramas de componentes e de implantação com as táticas de desempenho e de segurança | Na prática 2 |
| 3 | Cenários de qualidade ligados a táticas e diagramas | Depois da aula |
| 4 | Contexto, contêineres, componentes, implantação, diagrama dinâmico, três táticas e uma decisão de uma solução do seu trabalho | Depois da aula |

## Exercícios aplicados

### 1. Falha do Inventário de Rede na Contratação

Desenhe no draw.io o diagrama dinâmico da falha do Inventário de Rede com os elementos e as chamadas das duas primeiras tabelas, com a chamada 2 em vermelho tracejado, e, depois da aula, marque as táticas no diagrama de contêineres do exercício 1 da S2 com as setas da terceira tabela.

| Elemento | Tipo | Tecnologia | Tática |
|---|---|---|---|
| Loja On-line | Contêiner | Aplicação de página única no navegador | |
| API de Contratação | Contêiner | Java e Spring Boot | Tempo limite de 2 s, 1 nova tentativa e disjuntor que abre com 5 falhas seguidas e testa a cada 30 s |
| Fila de Pendências | Contêiner (fila) | RabbitMQ | Fila: guarda as consultas de cobertura pendentes |
| Worker de Integrações | Contêiner | Java e Spring Boot | |
| Inventário de Rede | Sistema externo | | |

| Nº | Origem | Destino | Rótulo da seta | Tecnologia |
|---|---|---|---|---|
| 1 | Loja On-line | API de Contratação | envia a proposta com o endereço para | JSON/HTTPS |
| 2 | API de Contratação | Inventário de Rede | consulta a cobertura, sem resposta em 2 s, em | JSON/HTTPS |
| 3 | API de Contratação | Fila de Pendências | abre o disjuntor e publica a consulta pendente em | AMQP |
| 4 | API de Contratação | Loja On-line | responde "cobertura a confirmar" para | JSON/HTTPS |
| 5 | Worker de Integrações | Fila de Pendências | lê a consulta pendente de | AMQP |
| 6 | Worker de Integrações | Inventário de Rede | refaz a consulta, com o inventário de volta, em | JSON/HTTPS |

| Origem | Destino | Rótulo da seta no diagrama de contêineres | Tecnologia |
|---|---|---|---|
| API de Contratação | Inventário de Rede | consulta a cobertura em | JSON/HTTPS, limite de 2 s |
| API de Contratação | Fila de Pendências | publica pedidos de crédito e consultas pendentes em | AMQP |
| Worker de Integrações | Fila de Pendências | consome os pedidos e as consultas de | AMQP |
| Worker de Integrações | Inventário de Rede | refaz as consultas de cobertura pendentes em | JSON/HTTPS |

??? success "Ver resposta"
    | Conferência | O que o diagrama dinâmico mostra |
    |---|---|
    | Título | Nome do sistema e o cenário, a falha do Inventário de Rede |
    | Elementos | Os quatro contêineres dentro da fronteira e o Inventário de Rede fora dela, com os nomes do diagrama de contêineres |
    | Setas | Seis setas numeradas de 1 a 6, cada uma com verbo e tecnologia, e a chamada 4 de volta para a loja |
    | Falha | A chamada 2 em vermelho tracejado |
    | Táticas | A etiqueta ao lado da API, com os três números, e a etiqueta da fila |

    ![Diagrama dinâmico da falha do Inventário de Rede no Sistema de Contratação de Banda Larga: 1, a Loja On-line envia a proposta à API de Contratação. 2, a API consulta a cobertura no Inventário de Rede, sem resposta em 2 s, em vermelho tracejado. 3, a API abre o disjuntor e publica a consulta pendente na Fila de Pendências. 4, a API responde cobertura a confirmar para a loja. 5, o Worker de Integrações lê a consulta pendente. 6, o Worker refaz a consulta com o inventário de volta, com legenda.](../assets/images/contratacao-falha-inventario-dinamico.svg)

    O arquivo editável está em [contratacao-falha-inventario-dinamico.drawio](../assets/diagramas/contratacao-falha-inventario-dinamico.drawio). A chamada 2 já inclui a nova tentativa, e as chamadas 5 e 6 acontecem depois que o disjuntor fecha.

    ![Recorte do diagrama de contêineres do Sistema de Contratação com as táticas de confiabilidade: a API de Contratação consulta a cobertura no Inventário de Rede com limite de 2 s e publica pedidos de crédito e consultas pendentes na Fila de Pendências. O Worker de Integrações consome a fila e refaz as consultas de cobertura pendentes no inventário. Etiquetas verdes marcam tempo limite, repetição e disjuntor na API e a fila, com legenda.](../assets/images/contratacao-taticas-conteineres.svg)

    O arquivo editável está em [contratacao-taticas-conteineres.drawio](../assets/diagramas/contratacao-taticas-conteineres.drawio). O Birô de Crédito, o Portal de Vendas, o Banco de Propostas e as pessoas seguem como no exercício 1 da S2.

### 2. Pico de carga e controle de acesso na Contratação

Decida a tática que atende a cada pedido da tabela abaixo, preencha a tabela de decisões e marque as táticas nos diagramas de componentes da S2 e de implantação da S3, com as setas da terceira tabela, sabendo que um dos sete pedidos não pede tática.

| Pedido | O que a área comercial e a segurança disseram |
|---|---|
| 1 | Na Black Friday, a loja espera até 20 mil contratações por hora, o triplo do normal |
| 2 | A tabela de preços muda uma vez por dia, e o Motor de Preços lê a tabela no banco a cada proposta |
| 3 | Um parceiro de vendas vai enviar propostas pela API, e o contrato com ele prevê até 100 propostas por minuto |
| 4 | Só vendedores com perfil de supervisor podem aplicar desconto |
| 5 | Cada desconto precisa ficar registrado com autor, horário e origem por 5 anos |
| 6 | Hoje a API confere a senha dos vendedores no próprio banco, e a empresa já tem um provedor de identidade corporativo |
| 7 | O portal precisa mostrar a marca da campanha da Black Friday |

| Pedido | Tática | Grupo | Diagrama e elemento |
|---|---|---|---|
| 1 | | | |
| 2 | | | |
| 3 | | | |
| 4 | | | |
| 5 | | | |
| 6 | | | |
| 7 | | | |

| Diagrama | Origem | Destino | Rótulo da seta | Tecnologia |
|---|---|---|---|---|
| Componentes | Segurança | Provedor de Identidade | busca as chaves que conferem o token em | JSON/HTTPS |
| Componentes | Serviço de Contratação | Registrador de Auditoria | registra cada desconto no | |
| Componentes | Registrador de Auditoria | Trilha de Auditoria | inclui o registro em | SQL |
| Implantação | Parceiro de vendas | Gateway de API | envia as propostas para | JSON/HTTPS |
| Implantação | Gateway de API | Balanceador de carga | repassa as chamadas autorizadas para | HTTPS |
| Implantação | API de Contratação | Trilha de Auditoria | inclui os registros de auditoria em | SQL |
| Implantação | API de Contratação | Provedor de Identidade | busca as chaves que conferem os tokens em | JSON/HTTPS |

??? success "Ver resposta"
    | Pedido | Tática | Grupo | Diagrama e elemento |
    |---|---|---|---|
    | 1 | Réplicas, com escala automática de 4 a 12 cópias | P | Implantação, Pod da API com `x4 a x12` |
    | 2 | Cache da tabela de preços do dia | P | Componentes, etiqueta no Motor de Preços |
    | 3 | Gateway de API com limite de 100 propostas por minuto por parceiro | F e P | Implantação, Gateway de API na DMZ, como nó de infraestrutura gerenciado |
    | 4 | Autorização por perfil | F | Componentes, etiqueta no componente Segurança |
    | 5 | Trilha de auditoria | F | Componentes, Registrador de Auditoria e Trilha de Auditoria. Implantação, banco de auditoria na sub-rede de dados |
    | 6 | Autenticação pelo provedor de identidade | F | Componentes, Provedor de Identidade como sistema externo ligado ao componente Segurança |
    | 7 | Nenhuma | | Fora dos diagramas: é um requisito de conteúdo da tela, sem efeito na arquitetura |

    ![Recorte do diagrama de componentes da API de Contratação com as táticas de desempenho e de segurança: o Portal de Vendas envia propostas e descontos ao Controlador de Propostas, que confere o token e o perfil com o componente Segurança, ligado ao Provedor de Identidade. O Serviço de Contratação calcula o preço com o Motor de Preços e registra cada desconto no Registrador de Auditoria, que inclui o registro na Trilha de Auditoria. Etiquetas verdes marcam autenticação e autorização por perfil, cache e trilha de auditoria, com legenda.](../assets/images/contratacao-taticas-componentes.svg)

    O arquivo editável está em [contratacao-taticas-componentes.drawio](../assets/diagramas/contratacao-taticas-componentes.drawio).

    ![Recorte do diagrama de implantação do Sistema de Contratação em produção com as táticas: o Parceiro de vendas envia propostas ao Gateway de API na DMZ, que repassa as chamadas autorizadas ao balanceador, que reparte as propostas entre as réplicas da API de Contratação, no pod marcado com x4 a x12. A API inclui os registros de auditoria na Trilha de Auditoria, no banco de auditoria da sub-rede de dados, e busca as chaves no Provedor de Identidade. Etiquetas verdes marcam gateway e limite de requisições, réplicas e trilha de auditoria, com legenda.](../assets/images/contratacao-taticas-implantacao.svg)

    O arquivo editável está em [contratacao-taticas-implantacao.drawio](../assets/diagramas/contratacao-taticas-implantacao.drawio). O firewall de aplicação web, a loja e os demais nós seguem como no exercício 2 da S3.

### 3. Pedidos do patrocinador em táticas

Reescreva cada pedido como um cenário de qualidade em seis partes e indique a categoria do FURPS+, a tática que o atende e o diagrama onde ela aparece.

| Pedido | O que o patrocinador disse |
|---|---|
| A | "Se o birô de crédito cair, a venda não pode parar." |
| B | "O site tem que abrir rápido mesmo com a campanha na TV." |
| C | "Quero saber quem mudou o preço da promoção." |
| D | "Vendedor que saiu da empresa não pode entrar no portal." |

| Pedido | Fonte | Estímulo | Artefato | Ambiente | Resposta | Medida | FURPS+ | Tática | Diagrama |
|---|---|---|---|---|---|---|---|---|---|
| A | | | | | | | | | |
| B | | | | | | | | | |
| C | | | | | | | | | |
| D | | | | | | | | | |

??? success "Ver resposta"
    | Pedido | Fonte | Estímulo | Artefato | Ambiente | Resposta | Medida | FURPS+ | Tática | Diagrama |
    |---|---|---|---|---|---|---|---|---|---|
    | A | Birô de Crédito | Deixa de responder | Integração com o birô | Operação normal | A venda segue, e a análise de crédito fica pendente até o birô voltar | Nenhuma proposta perdida, e 95% das análises concluídas em até 1 h depois da volta do birô | R | Fila, que já existe, com repetição e disjuntor no Worker | Componentes ou contêineres, etiqueta no Worker de Integrações |
    | B | Clientes | Até 20 mil contratações por hora | Loja On-line e API de Contratação | Campanha na TV | Mostra a loja e o preço | 95% das páginas em até 2 s | P | Réplicas e cache de preços | Implantação, `x4 a x12`, e componentes, Motor de Preços |
    | C | Auditoria interna | Pede o histórico de uma promoção | Regras de preço | Auditoria anual | Mostra autor, horário e valor anterior de cada mudança | 100% das mudanças registradas e guardadas por 5 anos | F | Trilha de auditoria | Componentes, Registrador de Auditoria e Trilha de Auditoria |
    | D | Ex-vendedor | Tenta entrar no portal com a senha antiga | Portal de Vendas | Dia seguinte ao desligamento | Nega o acesso | 100% das tentativas negadas a partir do desligamento no cadastro corporativo | F | Autenticação pelo provedor de identidade | Contêineres, Provedor de Identidade como sistema externo |

    O pedido A responde à pergunta da oficina 2: nem o gateway nem as réplicas protegem o Birô de Crédito. Ele fica protegido pela fila, porque o Worker consome as análises no próprio ritmo, e por um limite de requisições no Worker, se o birô tiver cota contratada.

### 4. Uma solução do seu trabalho com táticas

Escolha a solução do seu trabalho combinada na prática 2 e produza no draw.io os diagramas e os produtos da tabela abaixo.

| Produto | Conteúdo |
|---|---|
| Problema | Até cinco linhas, sem tecnologia |
| Diagrama de contexto | Pessoas, sistema em escopo e sistemas externos, com setas rotuladas |
| Diagrama de contêineres | Contêineres com tecnologia e a fronteira do sistema |
| Diagrama de componentes | Os componentes de um único contêiner, com a fronteira desse contêiner |
| Diagrama de implantação | O ambiente de produção, com os nós, as instâncias de todos os contêineres, os nós de infraestrutura e o número de réplicas |
| Cenários de qualidade | Três cenários no formato do QAW, um de confiabilidade, um de desempenho e um de segurança |
| Táticas | Uma tática para cada cenário, com a etiqueta no diagrama onde ela aparece e o recorte antes e depois |
| Diagrama dinâmico | A falha de uma dependência da solução, com as chamadas numeradas e a chamada que falha em destaque |
| Decisão arquitetural | A decisão mais importante, duas alternativas consideradas, a escolhida e a consequência dela, incluindo o efeito colateral da tática escolhida |

Os diagramas são seus e não são publicados. Se for mostrar o material a outra equipe, troque os nomes dos sistemas internos por nomes genéricos como "CRM" e retire nomes de servidores, endereços e regras reais de acesso.
