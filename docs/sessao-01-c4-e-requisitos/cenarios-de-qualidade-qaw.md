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

Nesta sessão você pratica as etapas 5 e 8, escrevendo cenários e detalhando cada um. A priorização da etapa 7 aparece no [exercício 10](exercicios.md#10-qual-cenario-pode-ser-verificado) e no [exercício 11](exercicios.md#11-contexto-e-cenarios-de-qualidade-de-uma-solucao-do-seu-trabalho), em que você atribui prioridade para o negócio e dificuldade técnica a cada cenário.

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

## Cuidados ao escrever cenários

Os problemas mais comuns em cenários escritos pela primeira vez se repetem de equipe para equipe, e vale conferir cada cenário contra a lista abaixo:

- A medida sem unidade, como "rapidamente" ou "com alta disponibilidade". Troque por segundos, minutos, percentual de requisições ou quantidade de eventos.
- O ambiente omitido. O mesmo tempo de resposta tem significados diferentes em operação normal e no pico de segunda-feira de manhã.
- A resposta escrita como tecnologia, como "usa cache". Escreva o que o usuário ou o sistema vizinho observa e deixe o mecanismo para depois.
- Vários atributos no mesmo cenário. Separe desempenho e disponibilidade em cenários diferentes, para que cada um tenha a sua medida.

!!! tip "Aplique agora"
    Leia as seis partes do [exercício 3](exercicios.md#3-as-partes-de-um-cenario-de-qualidade) e, em seguida, comece a tabela do [exercício 8](exercicios.md#8-cenarios-de-qualidade-para-o-sistema-de-agendamento-de-vistorias) escolhendo uma condição de operação do caso, como a janela de manutenção de domingo, para servir de ambiente do primeiro cenário.

**Próxima página:** [Exercícios](exercicios.md)
