# Exercícios da sessão 1

Os três exercícios desta página são aplicados e feitos em dupla, no draw.io ou numa tabela de cenários, e cada um traz a resposta num bloco recolhido no fim do enunciado. O diagrama do exercício 1 ou do 2 e os seis cenários do exercício 3 são o ponto de partida da sessão 2 de sexta-feira.

| Exercício | Produto | Quando |
|---|---|---|
| 1 | Diagrama de contexto da jornada de uma reclamação | Na oficina |
| 2 | Diagrama de contexto da contratação de banda larga | Depois da aula, antes da sessão 2 |
| 3 | Seis requisitos de qualidade no formato do QAW, um por categoria do FURPS+ | Na aula |

## Exercícios aplicados

### 1. Diagrama de contexto da jornada de uma reclamação

Desenhe no draw.io o diagrama de contexto do Sistema de Coordenação de Reclamações de uma operadora de telecomunicações, usando os elementos e as setas das duas tabelas abaixo.

| Elemento | Tipo |
|---|---|
| Consumidor | Pessoa |
| Analista de atendimento | Pessoa |
| Sistema de Coordenação de Reclamações | Sistema em escopo |
| Portal Reclame Aqui | Sistema externo |
| CRM | Sistema externo |

| Origem | Destino | Rótulo da seta |
|---|---|---|
| Consumidor | Portal Reclame Aqui | publica a reclamação em |
| Portal Reclame Aqui | Sistema de Coordenação de Reclamações | envia as reclamações para |
| Sistema de Coordenação de Reclamações | Portal Reclame Aqui | publica as respostas em |
| Analista de atendimento | Sistema de Coordenação de Reclamações | trata os casos em |
| Sistema de Coordenação de Reclamações | CRM | consulta o cliente em |

??? success "Ver resposta"
    ![Diagrama de contexto C4 do Sistema de Coordenação de Reclamações com consumidor e analista como pessoas e o portal Reclame Aqui e o CRM como sistemas externos](../assets/images/reclamacoes-exercicio-1.svg)

    O consumidor se liga ao portal e não ao sistema, porque ele nunca usa o sistema da operadora diretamente. O diagrama completo da jornada está no [exemplo arquitetural](exemplo-arquitetural.md).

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

Os patrocinadores do Sistema de Contratação de Banda Larga do exercício 2 escreveram os seis pedidos abaixo, um para cada categoria do FURPS+. Reescreva cada pedido como cenário de qualidade com as seis partes do QAW e indique a categoria do FURPS+ de cada um.

| Pedido | Texto do patrocinador |
|---|---|
| A | "A loja precisa aguentar a Black Friday." |
| B | "Se o birô de crédito cair, a venda não pode parar." |
| C | "Os dados dos clientes precisam estar protegidos." |
| D | "Deve ser fácil trocar o gateway de pagamentos." |
| E | "A cobertura tem que sair do Inventário de Rede da engenharia, sem cópia nossa." |
| F | "Um vendedor novo tem que conseguir vender sozinho no primeiro dia." |

| Pedido | FURPS+ | Fonte | Estímulo | Artefato | Ambiente | Resposta | Medida |
|---|---|---|---|---|---|---|---|
| A | | | | | | | |
| B | | | | | | | |
| C | | | | | | | |
| D | | | | | | | |
| E | | | | | | | |
| F | | | | | | | |

??? success "Ver resposta"
    | Pedido | FURPS+ | Fonte | Estímulo | Artefato | Ambiente | Resposta | Medida |
    |---|---|---|---|---|---|---|---|
    | A | P | Clientes na loja on-line | 20 mil contratações iniciadas em uma hora | Sistema de Contratação | Pico da Black Friday | Conclui as contratações sem recusar clientes | 95% das contratações concluídas em até 3 min |
    | B | R | Birô de crédito | Deixa de responder às consultas | Integração com o birô | Dia de pico | Aceita a proposta como pendente e avisa o backoffice | Nenhuma venda perdida e 90% das pendentes decididas em até 2 h |
    | C | F | Usuário interno sem perfil de backoffice | Tenta abrir uma proposta com CPF e cartão | Tela de propostas | Operação normal | Nega o acesso e registra a tentativa | 100% das tentativas negadas e registradas em até 1 min |
    | D | S | Equipe de desenvolvimento | Precisa trocar o gateway de pagamentos | Integração de pagamentos | Novo contrato com outro fornecedor | Troca só a integração de pagamentos | Até 5 dias de um desenvolvedor, sem mudar outras partes |
    | E | + | Equipe de engenharia | Libera uma porta no Inventário de Rede | Consulta de cobertura | Operação normal | Usa a interface atual do Inventário e não guarda cópia da cobertura | 100% das consultas feitas pela interface do Inventário; porta liberada aparece na consulta seguinte |
    | F | U | Vendedor recém-contratado | Faz a primeira contratação completa na loja física | Tela do vendedor | Primeiro dia, depois de 30 min de treinamento | Conclui a venda sem pedir ajuda | 90% dos vendedores novos concluem em até 10 min, sem erro de cadastro |

    A segurança fica em F segundo Eeles. Se a equipe preferir a ISO/IEC 25010, que trata segurança como característica própria, a escolha deve ser registrada e mantida em todo o documento. O pedido E é uma restrição de interface, por isso fica no "+": o cenário confere se a restrição é respeitada, e a medida diz como verificar isso.
