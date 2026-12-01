# Cenários de atributos de qualidade (QAW)

Classificar um requisito como desempenho ou confiabilidade ainda não diz quanto desempenho ou quanta confiabilidade o negócio precisa. Esta página mostra o formato de cenário em seis partes, usado no *Quality Attribute Workshop* (QAW, oficina de atributos de qualidade) do SEI, que transforma um adjetivo como "rápido" ou "disponível" numa situação que pode ser testada.

## O QAW em poucas palavras

O QAW é um método do Software Engineering Institute para levantar, com as partes interessadas, os atributos de qualidade que vão guiar a arquitetura de um sistema, de preferência antes de a arquitetura estar definida ([Barbacci et al., 2003](../referencia/bibliografia.md#barbacci-2003-qaw)). O relatório técnico do SEI organiza o encontro em oito etapas, conduzidas por um facilitador:

1. Apresentação do método e dos participantes.
2. Apresentação dos objetivos de negócio ou da missão do sistema.
3. Apresentação do plano de arquitetura, no estado em que estiver.
4. Identificação dos *drivers* de arquitetura, as necessidades que mais influenciam a solução.
5. Levantamento de cenários, em que cada participante propõe situações que o sistema precisa enfrentar.
6. Consolidação dos cenários parecidos.
7. Priorização por votação entre as partes interessadas.
8. Refinamento dos cenários mais votados, com as seis partes descritas abaixo.

Nesta sessão você pratica as etapas 5 e 8, escrevendo cenários e detalhando cada um. A priorização da etapa 7 aparece no [exercício 4](exercicios.md#4-contexto-e-cenarios-de-qualidade-de-uma-solucao-do-seu-trabalho), em que você atribui prioridade para o negócio e dificuldade técnica a cada cenário.

## As seis partes de um cenário

Bass, Clements e Kazman descrevem o cenário de atributo de qualidade em seis partes, e esse é o formato usado nos exercícios ([Bass, Clements e Kazman, 2021](../referencia/bibliografia.md#bass-2021-saip)):

![As seis partes de um cenário de tolerância a falhas da integração com o portal Reclame Aqui, da fonte do estímulo à medida da resposta, com o ambiente como condição do artefato.](../assets/images/s1-cenario-qaw-seis-partes.svg)

| Parte | Pergunta que responde |
|---|---|
| Fonte do estímulo | Quem ou o que provoca o evento? Uma pessoa, outro sistema, um ataque, uma falha de infraestrutura |
| Estímulo | Que evento chega ao sistema? |
| Artefato | Que parte do sistema é afetada? No nível 1 do C4, em geral o sistema inteiro ou uma integração |
| Ambiente | Em que condição o sistema está? Operação normal, pico de carga, manutenção, falha parcial |
| Resposta | O que o sistema faz, descrito como comportamento observável |
| Medida da resposta | Que número permite dizer se a resposta foi suficiente? |

A medida da resposta decide se o cenário pode ser verificado. Sem ela, um teste consegue mostrar que o sistema respondeu, mas não consegue dizer se a resposta atendeu ao que o negócio precisava, e a discussão volta a ser sobre adjetivos.

!!! question "Antes de continuar"
    Na frase "o sistema deve tratar adequadamente a indisponibilidade de um parceiro", quais das seis partes estão presentes? Faça a lista antes de seguir. Há uma fonte do estímulo e um estímulo vagos, e faltam ambiente, resposta observável e medida.

## Um cenário escrito do início ao fim

O cenário abaixo usa o sistema do [exemplo arquitetural](exemplo-arquitetural.md), que coordena o tratamento das reclamações publicadas no portal Reclame Aqui. O ponto de partida é a frase vaga "o sistema precisa ser confiável na integração com o portal".

| Parte | Conteúdo |
|---|---|
| Fonte do estímulo | Portal Reclame Aqui |
| Estímulo | O portal fica indisponível quando o sistema tenta publicar a resposta de um analista |
| Artefato | Integração do Sistema de Coordenação de Reclamações com o portal |
| Ambiente | Operação normal, em horário comercial |
| Resposta | O sistema guarda a resposta, avisa o analista que a publicação está pendente e tenta publicar de novo até conseguir |
| Medida da resposta | Nenhuma resposta é perdida e 99% das respostas pendentes são publicadas em até 30 minutos depois que o portal volta |

O atributo é tolerância a falhas, que no FURPS+ fica na categoria R. A resposta descreve o comportamento sem nomear tecnologia: o cenário não diz se a nova tentativa usa fila, agendador ou outro mecanismo, porque essa escolha pertence ao espaço da solução e será discutida na sessão 2, quando os cenários justificarem os mecanismos técnicos.

## Exemplos por atributo de qualidade

As tabelas abaixo trazem três cenários para cada atributo de qualidade da agenda, um para cada sistema usado no workshop. O Sistema de Coordenação de Reclamações vem do [exemplo arquitetural](exemplo-arquitetural.md), o Sistema de Ativação de Rede vem do [estudo de caso](estudo-de-caso.md) e o Sistema de Contratação de Banda Larga vem do [exercício 2](exercicios.md#2-diagrama-de-contexto-da-contratacao-de-banda-larga).

### Desempenho

O desempenho entra na categoria P do FURPS+ e trata do tempo de resposta e da vazão, sempre com a carga em que foram medidos.

| Sistema | Fonte | Estímulo | Artefato | Ambiente | Resposta | Medida da resposta |
|---|---|---|---|---|---|---|
| Reclamações | Portal Reclame Aqui | 600 reclamações publicadas em uma hora | Sistema de Coordenação de Reclamações | Segunda-feira depois de feriado | Distribui cada caso a um analista | 95% dos casos distribuídos em até 2 min |
| Ativação | Gestão de Pedidos | Pedido vendido chega ao sistema | Sistema de Ativação de Rede | Operação normal, 2 mil pedidos por dia | Reserva a porta da OLT e o endereço IP | 95% das reservas em até 30 s |
| Contratação | Cliente na loja on-line | Informa o endereço de instalação | Consulta de cobertura | Operação normal, 1.500 contratações por hora | Mostra se há cobertura no endereço | 95% das consultas em até 2 s |

### Escalabilidade

A escalabilidade entra na categoria P neste workshop e trata de quanto o sistema atende quando o volume cresce.

| Sistema | Fonte | Estímulo | Artefato | Ambiente | Resposta | Medida da resposta |
|---|---|---|---|---|---|---|
| Reclamações | Consumidores | Volume de reclamações triplica depois de uma falha geral de rede | Sistema de Coordenação de Reclamações | Crise de rede | Continua distribuindo os casos sem intervenção da equipe | Até 1.800 reclamações por hora, distribuídas em até 5 min |
| Ativação | Área comercial | Campanha eleva o volume de 2 mil para 8 mil ativações por dia | Sistema de Ativação de Rede | Campanha de vendas | Ativa todos os pedidos da campanha | 95% dos serviços ativos em até 4 h depois da instalação |
| Contratação | Clientes de uma cidade nova | Lançamento da cobertura dobra os acessos em um dia | Loja on-line | Lançamento comercial | Acrescenta capacidade sem parar a loja | Capacidade dobrada em até 15 min |

### Tolerância a falhas

A tolerância a falhas entra na categoria R e trata do que o sistema faz quando uma parte dele ou um sistema vizinho falha.

| Sistema | Fonte | Estímulo | Artefato | Ambiente | Resposta | Medida da resposta |
|---|---|---|---|---|---|---|
| Reclamações | CRM | Deixa de responder às consultas | Integração com o CRM | Horário comercial | Mantém o caso em tratamento e registra o protocolo depois | 100% dos protocolos registrados em até 1 h depois da volta do CRM |
| Ativação | Gerência de Rede | Fica fora do ar | Integração com a Gerência de Rede | Manutenção de terça-feira, das 1h às 5h | Guarda as configurações e reenvia | 100% das configurações reenviadas em até 30 min depois das 5h |
| Contratação | Serviço de assinatura eletrônica | Não responde ao envio do contrato | Integração com a assinatura eletrônica | Operação normal | Guarda o contrato e reenvia ao cliente | Nenhuma contratação perdida e 95% assinadas em até 24 h |

### Segurança

A segurança entra na categoria F segundo Eeles e trata de quem pode fazer o quê e do registro das tentativas.

| Sistema | Fonte | Estímulo | Artefato | Ambiente | Resposta | Medida da resposta |
|---|---|---|---|---|---|---|
| Reclamações | Analista de outro canal | Tenta abrir um caso fora da sua fila | Tela de casos | Operação normal | Nega o acesso e registra a tentativa | 100% das tentativas negadas e registradas |
| Ativação | Usuário sem perfil de NOC | Tenta reenviar uma configuração à rede | Função de reenvio | Operação normal | Bloqueia a ação e registra autor e horário | 100% bloqueadas, com registro guardado por 1 ano |
| Contratação | Pessoa externa | Erra a senha da conta de um cliente várias vezes | Acesso à loja on-line | Operação normal | Bloqueia a conta e avisa o cliente | Bloqueio na 5ª tentativa e aviso em até 1 min |

### Usabilidade

A usabilidade entra na categoria U e trata do esforço para aprender e usar o sistema sem erro.

| Sistema | Fonte | Estímulo | Artefato | Ambiente | Resposta | Medida da resposta |
|---|---|---|---|---|---|---|
| Reclamações | Analista novo | Trata o primeiro caso | Tela do analista | Primeira semana de trabalho | Conclui o caso sem ajuda | Caso completo sozinho depois de 2 h de treinamento |
| Ativação | Analista do NOC | Procura uma ativação com falha | Painel de falhas | Turno da noite | Mostra a causa da falha na primeira tela | Causa identificada em até 1 min, sem abrir outro sistema |
| Contratação | Cliente pelo celular | Contrata a banda larga | Loja on-line | Primeiro acesso | Conclui a contratação | 85% concluem em até 10 min, sem chamar o atendimento |

### Interoperabilidade

A interoperabilidade entra no "+" como restrição de interface ou na categoria S e trata da troca de informação com outros sistemas.

| Sistema | Fonte | Estímulo | Artefato | Ambiente | Resposta | Medida da resposta |
|---|---|---|---|---|---|---|
| Reclamações | Ouvidoria | Nova área passa a tratar casos | Integração com os sistemas de tratativa | Inclusão de área | Troca casos pela mesma interface de tratativa | Nova área conectada em até 2 dias, sem mudar o sistema |
| Ativação | Fornecedor de equipamentos | OLT de outro fabricante entra na rede | Integração com a Gerência de Rede | Expansão da rede | Configura a porta pelo formato padrão de gerência | 100% das ativações na nova OLT sem código do fabricante |
| Contratação | Gestão de Pedidos | Recebe o pedido vendido | Integração com a Gestão de Pedidos | Operação normal | Envia o pedido no formato do catálogo corporativo | 100% dos pedidos aceitos sem correção manual |

### Manutenibilidade

A manutenibilidade entra na categoria S e trata do esforço para alterar o sistema sem efeito em outras partes.

| Sistema | Fonte | Estímulo | Artefato | Ambiente | Resposta | Medida da resposta |
|---|---|---|---|---|---|---|
| Reclamações | Gestor do canal | Pede prazo diferente por tipo de reclamação | Regras de prazo | Mudança de política | Aplica o novo prazo por configuração | Em até 1 dia, sem nova versão do sistema |
| Ativação | Engenharia de rede | Novo plano de 1 Gb exige outro perfil de velocidade | Regras de configuração | Lançamento de plano | Inclui o perfil novo | Até 3 dias de um desenvolvedor, sem mudar outras partes |
| Contratação | Área comercial | Cria uma promoção de preço | Motor de preços | Campanha de vendas | Cadastra a regra da promoção | Em até 4 h, sem implantação de código |

### Testabilidade

A testabilidade entra na categoria S e trata do esforço para provar que uma parte do sistema funciona.

| Sistema | Fonte | Estímulo | Artefato | Ambiente | Resposta | Medida da resposta |
|---|---|---|---|---|---|---|
| Reclamações | Testador | Testa as regras de distribuição de casos | Regras de distribuição | Ambiente de teste | Executa os testes com o portal simulado | 100% das regras testadas em até 10 min |
| Ativação | Equipe de desenvolvimento | Testa o fluxo completo de ativação | Sistema de Ativação de Rede | Ambiente de teste, sem rede real | Simula inventário, gerência e autenticação | Fluxo completo em até 15 min, sem equipamento físico |
| Contratação | Testador | Testa a análise de crédito | Regras de crédito | Homologação | Usa respostas simuladas do birô | Aprovado, recusado e pendente cobertos em até 5 min |

## Cuidados ao escrever cenários

Os problemas mais comuns em cenários escritos pela primeira vez se repetem de equipe para equipe, e vale conferir cada cenário contra a lista abaixo:

- A medida sem unidade, como "rapidamente" ou "com alta disponibilidade". Troque por segundos, minutos, percentual de requisições ou quantidade de eventos.
- O ambiente omitido. O mesmo tempo de resposta tem significados diferentes em operação normal e no pico de segunda-feira de manhã.
- A resposta escrita como tecnologia, como "usa cache". Escreva o que o usuário ou o sistema vizinho observa e deixe o mecanismo para depois.
- Vários atributos no mesmo cenário. Separe desempenho e disponibilidade em cenários diferentes, para que cada um tenha a sua medida.

!!! tip "Aplique agora"
    Comece a tabela do [exercício 3](exercicios.md#3-requisitos-de-qualidade-no-formato-do-qaw) pelo pedido B e use a instabilidade do birô de crédito em dias de pico como ambiente do primeiro cenário.

**Próxima página:** [Exercícios](exercicios.md)
