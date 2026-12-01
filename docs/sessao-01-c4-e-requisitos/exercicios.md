# Exercícios da sessão 1

Os quatro exercícios desta página são aplicados e feitos em dupla no draw.io ou numa tabela de cenários. Os exercícios 1 a 3 trazem a resposta num bloco recolhido no fim do enunciado. O exercício 4 é obrigatório antes da sessão 2 de sexta-feira.

| Exercício | Produto | Quando |
|---|---|---|
| 1 | Diagrama de contexto da jornada de uma reclamação | Na oficina |
| 2 | Diagrama de contexto da contratação de banda larga | Depois da aula |
| 3 | Quatro requisitos de qualidade no formato do QAW | Na aula |
| 4 | Contexto e cenários de uma solução do seu trabalho | Antes da sessão 2 |

## Exercícios aplicados

### 1. Diagrama de contexto da jornada de uma reclamação

A Operadora Horizonte vai construir o Sistema de Coordenação de Reclamações para tratar as reclamações publicadas no Reclame Aqui. Desenhe o diagrama de contexto com os dez blocos e as cinco interações abaixo, decidindo quais blocos ficam dentro da caixa do sistema.

| Bloco | Descrição |
|---|---|
| Consumidor | Publica a reclamação no portal, replica a resposta e avalia o atendimento |
| Analista de atendimento | Trata cada caso e redige a resposta pública |
| Gestor do canal | Acompanha prazos, volume de casos e avaliações |
| Sistema de Coordenação de Reclamações | Recebe as reclamações, distribui os casos, controla prazos e publica as respostas |
| Portal Reclame Aqui | Portal público de reclamações, de outra empresa |
| CRM | Cadastro de clientes e protocolos, de outra equipe da operadora |
| Sistemas de tratativa | Sistemas de cobrança e instalação, de outras equipes |
| Plataforma de mensagens | Serviço contratado para falar com o consumidor por aplicativo de mensagens |
| Fila de casos | Lista de casos à espera de um analista, construída pela equipe do sistema |
| Banco de dados de casos | Base onde o sistema guarda os casos e os prazos |

| Interação |
|---|
| O portal envia as reclamações publicadas e as réplicas |
| O sistema publica as respostas no portal |
| O sistema consulta o cliente e registra o protocolo no CRM |
| O sistema abre a tratativa nas áreas responsáveis |
| O sistema contata o consumidor por aplicativo de mensagens |

**Critérios de avaliação**

| Critério | Peso | Evidência |
|---|---|---|
| Fronteira | 30% | Fila e banco de dados ficam dentro da caixa do sistema |
| Tipos | 20% | Três pessoas e quatro sistemas externos em cinza |
| Setas rotuladas | 30% | Toda seta com direção e verbo |
| Consumidor | 10% | O consumidor se liga ao portal e não ao sistema |
| Título e legenda | 10% | Nome do sistema, nível e legenda de cores |

??? success "Ver resposta"
    ![Diagrama de contexto C4 do Sistema de Coordenação de Reclamações com consumidor, analista e gestor como pessoas e quatro sistemas externos](../assets/images/reclame-aqui-contexto.svg)

    A fila de casos e o banco de dados são construídos pela equipe do sistema e ficam dentro da caixa azul. Os dois aparecem como contêineres no nível 2, na sessão 2.

### 2. Diagrama de contexto da contratação de banda larga

Desenhe no draw.io o diagrama de contexto do sistema descrito abaixo.

!!! note "Sistema de Contratação de Banda Larga da Operadora Horizonte"
    A Operadora Horizonte quer um sistema único para vender banda larga na loja on-line e nas lojas físicas. O cliente escolhe o plano na loja on-line e informa o endereço. O sistema consulta o Inventário de Rede da equipe de engenharia para saber se há cobertura e porta livre naquele endereço. Na loja física, o vendedor faz a mesma contratação em nome do cliente, numa tela do próprio sistema.

    Com a cobertura confirmada, o sistema consulta a pontuação de crédito num birô de crédito contratado. Quando o birô não aprova a proposta sozinho, ela fica pendente para um analista de backoffice, que aprova ou recusa numa tela do sistema. O preço final é calculado por um motor de preços que a própria equipe do sistema construiu.

    O cliente paga a taxa de instalação com cartão validado por um gateway de pagamentos contratado. Ele assina o contrato por um serviço de assinatura eletrônica também contratado. As propostas ficam guardadas num banco de dados do próprio sistema. Por fim, o sistema reserva o horário de instalação no Despacho de Campo e cadastra o cliente no CRM, ambos mantidos por outras equipes da operadora. O pedido vendido segue para a Gestão de Pedidos, que também pertence a outra equipe e dispara a ativação do serviço.

    | Condição de operação | Valor |
    |---|---|
    | Volume normal | 1.500 contratações por hora |
    | Black Friday | até 20 mil contratações por hora |
    | Birô de crédito | fica instável em dias de pico |
    | Dados do cliente | CPF, endereço e cartão são dados pessoais |

**Critérios de avaliação**

| Critério | Peso | Evidência |
|---|---|---|
| Fronteira | 30% | Loja on-line, motor de preços e banco de propostas ficam dentro da caixa |
| Pessoas | 15% | Cliente, vendedor e analista de backoffice |
| Sistemas externos | 25% | Os sete sistemas de outras equipes ou empresas, em cinza |
| Setas rotuladas | 20% | Toda seta com direção e verbo |
| Título e legenda | 10% | Nome do sistema, nível e legenda de cores |

??? success "Ver resposta"
    ![Diagrama de contexto C4 do Sistema de Contratação de Banda Larga com cliente, vendedor e analista de backoffice como pessoas e sete sistemas externos](../assets/images/contratacao-banda-larga-contexto.svg)

    | Elemento do texto | Decisão |
    |---|---|
    | Loja on-line, tela do vendedor e tela do backoffice | Dentro da caixa do sistema |
    | Motor de preços | Dentro da caixa, construído pela mesma equipe |
    | Banco de dados de propostas | Dentro da caixa, aparece no nível 2 |
    | Birô, gateway e assinatura eletrônica | Sistemas externos de empresas contratadas |
    | Inventário, Despacho, CRM e Gestão de Pedidos | Sistemas externos de outras equipes |

    O arquivo editável está em [contratacao-banda-larga-contexto.drawio](../assets/diagramas/contratacao-banda-larga-contexto.drawio).

### 3. Requisitos de qualidade no formato do QAW

Os patrocinadores do Sistema de Contratação de Banda Larga do exercício 2 escreveram os quatro pedidos abaixo. Reescreva cada pedido como cenário de qualidade com as seis partes do QAW e indique a categoria do FURPS+.

| Pedido | Texto do patrocinador |
|---|---|
| A | "A loja precisa aguentar a Black Friday." |
| B | "Se o birô de crédito cair, a venda não pode parar." |
| C | "Os dados dos clientes precisam estar protegidos." |
| D | "Deve ser fácil trocar o gateway de pagamentos." |

| Pedido | FURPS+ | Fonte | Estímulo | Artefato | Ambiente | Resposta | Medida |
|---|---|---|---|---|---|---|---|
| A | | | | | | | |
| B | | | | | | | |
| C | | | | | | | |
| D | | | | | | | |

**Critérios de avaliação**

| Critério | Peso | Evidência |
|---|---|---|
| Categoria FURPS+ | 20% | Letra correta para cada pedido |
| Seis partes | 20% | Todas preenchidas, sem repetição entre colunas |
| Medida verificável | 35% | Número e unidade em cada medida |
| Ligação com o caso | 15% | Ambiente ou estímulo usa uma condição de operação do exercício 2 |
| Resposta observável | 10% | Comportamento, sem tecnologia |

??? success "Ver resposta"
    | Pedido | FURPS+ | Fonte | Estímulo | Artefato | Ambiente | Resposta | Medida |
    |---|---|---|---|---|---|---|---|
    | A | P | Clientes na loja on-line | 20 mil contratações iniciadas em uma hora | Sistema de Contratação | Pico da Black Friday | Conclui as contratações sem recusar clientes | 95% das contratações concluídas em até 3 min |
    | B | R | Birô de crédito | Deixa de responder às consultas | Integração com o birô | Dia de pico | Aceita a proposta como pendente e avisa o backoffice | Nenhuma venda perdida e 90% das pendentes decididas em até 2 h |
    | C | F | Usuário interno sem perfil de backoffice | Tenta abrir uma proposta com CPF e cartão | Tela de propostas | Operação normal | Nega o acesso e registra a tentativa | 100% das tentativas negadas e registradas em até 1 min |
    | D | S | Equipe de desenvolvimento | Precisa trocar o gateway de pagamentos | Integração de pagamentos | Novo contrato com outro fornecedor | Troca só a integração de pagamentos | Até 5 dias de um desenvolvedor, sem mudar outras partes |

    A segurança fica em F segundo Eeles. Se a equipe preferir a ISO/IEC 25010, que trata segurança como característica própria, a escolha deve ser registrada e mantida em todo o documento.

### 4. Contexto e cenários de qualidade de uma solução do seu trabalho

Escolha uma solução que você conhece e produza o material de entrada da sessão 2.

1. O problema em até cinco linhas, sem tecnologia.
2. O diagrama de contexto no draw.io, exportado em PNG ou SVG.
3. Três cenários no formato do exercício 3, em três categorias do FURPS+.
4. Prioridade para o negócio e dificuldade técnica de cada cenário.

**Critérios de avaliação**

| Critério | Peso | Evidência |
|---|---|---|
| Problema | 15% | Parágrafo sem tecnologia nem funcionalidade |
| Diagrama de contexto | 35% | Critérios do exercício 2 atendidos |
| Cenários | 35% | Critérios do exercício 3 atendidos |
| Priorização | 15% | Prioridade e dificuldade em cada cenário |

Nomes de sistemas internos podem ser trocados por nomes genéricos como "CRM" na apresentação da sessão 2.
