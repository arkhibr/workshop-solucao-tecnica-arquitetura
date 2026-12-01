# Exercícios da sessão 1

Os exercícios de Recordar e Compreender trazem a resposta num bloco recolhido para conferência imediata durante a aula.

Os exercícios de Aplicar são feitos em dupla no draw.io durante a aula. Os exercícios 9 a 11 dos níveis Analisar, Avaliar e Criar ficam para depois do encontro de quarta-feira.

O exercício 11 é obrigatório antes da sessão 2.

!!! note "Caso dos exercícios 5 a 10: Sistema de Agendamento de Vistorias"
    Seguradora Aurora, empresa fictícia, seguro de automóvel.

    - **Pedido:** o segurado pede a vistoria pelo aplicativo da seguradora (outra equipe) ou pela central, onde um atendente registra o pedido.
    - **Apólice:** o sistema consulta o Sistema de Apólices, legado de outra equipe.
    - **Vistoriador:** prestador externo, escolhido por região e agenda, recebe a ordem e registra o resultado com fotos num portal web do sistema.
    - **Confirmação:** SMS ao segurado por um provedor contratado.
    - **Resultado:** o aprovado volta ao Sistema de Apólices. O gestor de operações acompanha os prazos num painel.
    - **Acesso:** atendentes, vistoriadores e gestores entram pelo provedor de identidade corporativo.

    | Condição de operação | Valor |
    |---|---|
    | Pico | 3 mil pedidos por hora, segunda-feira de manhã |
    | Manutenção do Sistema de Apólices | Domingo, das 0h às 6h |
    | Dados pessoais | Fotos e dados do segurado |
    | Prazo da vistoria | 48 horas depois do pedido |

## Recordar

### 1. Os níveis do modelo C4

Cite os quatro níveis do C4 e a pergunta de cada um.

<details>
<summary>Ver resposta</summary>

| Nível | Diagrama | Pergunta |
|---|---|---|
| 1 | Contexto | Quem usa o sistema e com quais sistemas ele conversa? |
| 2 | Contêineres | Que aplicações e bancos formam o sistema? |
| 3 | Componentes | Como um contêiner se divide por dentro? |
| 4 | Código | Como um componente é implementado? |

</details>

### 2. As letras do FURPS+

O que significa cada letra e o "+"?

<details>
<summary>Ver resposta</summary>

| Letra | Categoria |
|---|---|
| F | Funcionalidade, inclusive segurança |
| U | Usabilidade |
| R | Confiabilidade |
| P | Desempenho |
| S | Suportabilidade |
| + | Restrições de projeto, implementação, interface e físicas |

</details>

### 3. As partes de um cenário de qualidade

Quais são as seis partes de um cenário do QAW?

<details>
<summary>Ver resposta</summary>

| # | Parte |
|---|---|
| 1 | Fonte do estímulo |
| 2 | Estímulo |
| 3 | Artefato |
| 4 | Ambiente |
| 5 | Resposta |
| 6 | Medida da resposta |

Sem a medida da resposta, nenhum teste consegue dizer se o sistema atendeu ao cenário.

</details>

## Compreender

### 4. Problema ou solução?

Marque P (problema) ou S (solução).

| # | Frase | P ou S |
|---|---|---|
| 1 | "Os analistas consultam cinco sistemas para saber o estado de uma reclamação." | |
| 2 | "Vamos criar uma fila de mensagens entre o portal e o CRM." | |
| 3 | "Reclamações respondidas depois de seis dias prejudicam a reputação." | |
| 4 | "O painel do gestor vai mostrar os casos por vencimento." | |
| 5 | "O gestor não sabe em que etapa as reclamações ficam paradas." | |
| 6 | "A API de casos será escrita em Java com Spring Boot." | |

<details>
<summary>Ver resposta</summary>

| Frase | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Espaço | P | S | P | S | P | S |

As frases de problema descrevem uma dificuldade ou uma consequência de negócio. As frases de solução escolhem um mecanismo ou uma tecnologia antes de o problema estar claro.

</details>

### 5. Classificação em FURPS+

Dê a letra de cada requisito do caso.

| # | Requisito | Letra |
|---|---|---|
| 1 | Só o gestor cancela uma vistoria confirmada. | |
| 2 | Atendente novo registra pedido sozinho após 30 minutos de treino. | |
| 3 | SMS que falhou é reenviado em até 10 minutos. | |
| 4 | Consulta responde em até 2 s com 200 atendentes conectados. | |
| 5 | Regras de escolha do vistoriador testáveis sem o Sistema de Apólices. | |
| 6 | Integração usa o serviço SOAP que o Sistema de Apólices já oferece. | |

<details>
<summary>Ver resposta</summary>

| Requisito | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Letra | F | U | R | P | S | + restrição de interface |

</details>

### 6. Isso cabe no diagrama de contexto?

Diga se cada elemento aparece no diagrama de nível 1 e indique o nível do C4 dos elementos que ficam de fora.

1. Segurado
2. Banco PostgreSQL dos pedidos
3. Sistema de Apólices
4. Portal web do vistoriador
5. Provedor de SMS
6. Componente que calcula a agenda

<details>
<summary>Ver resposta</summary>

| # | Resposta |
|---|---|
| 1 | Sim, pessoa |
| 2 | Não, contêiner (nível 2) |
| 3 | Sim, sistema externo |
| 4 | Não, contêiner do próprio sistema (nível 2) |
| 5 | Sim, sistema externo |
| 6 | Não, componente (nível 3) |

</details>

## Aplicar

### 7. Diagrama de contexto do Sistema de Agendamento de Vistorias

Em dupla, desenhe no draw.io o diagrama C4 de nível 1 do caso a partir do modelo distribuído na aula.

Salve o arquivo `agendamento-vistorias-contexto.drawio` e exporte uma imagem PNG do diagrama.

**Critérios de avaliação**

| Critério | Peso | Evidência |
|---|---|---|
| Fronteira | 25% | Uma só caixa para o sistema, sem portal, painel ou banco separados |
| Pessoas | 20% | Segurado, atendente, vistoriador e gestor |
| Sistemas externos | 20% | Aplicativo, Sistema de Apólices, provedor de SMS e provedor de identidade, em cinza |
| Setas rotuladas | 25% | Toda seta com direção e verbo |
| Título e legenda | 10% | Nome do sistema, nível e legenda de cores |

**Conferência:** a outra pessoa da dupla explica o diagrama sem a legenda. Se ela perguntar o que uma seta significa, o rótulo está incompleto.

### 8. Cenários de qualidade para o Sistema de Agendamento de Vistorias

Em dupla, escreva três cenários de atributos diferentes, cada um ligado a uma condição de operação do caso.

| Atributo | FURPS+ | Fonte | Estímulo | Artefato | Ambiente | Resposta | Medida |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

**Critérios de avaliação**

| Critério | Peso | Evidência |
|---|---|---|
| Seis partes | 20% | Todas preenchidas, sem repetição entre colunas |
| Medida verificável | 35% | Número e unidade em cada medida |
| Ligação com o caso | 25% | Pico, manutenção, dados pessoais ou prazo de 48 h |
| Atributos diferentes | 10% | Três atributos e letra FURPS+ correta |
| Resposta observável | 10% | Comportamento, sem tecnologia |

**Conferência:** descreva em uma frase o teste de cada cenário. Sem teste possível, reescreva a medida.

## Analisar

### 9. O que está errado neste diagrama de contexto

Diagrama de contexto de um sistema que coordena reclamações do Reclame Aqui, sem título e sem legenda:

![Diagrama de contexto sem título e sem legenda que liga cliente e analista ao Sistema de Coordenação de Reclamações e à API de Casos, além do banco PostgreSQL e de três sistemas externos](../assets/images/s1-ex9-diagrama-com-problemas.svg)

1. Liste os problemas e a regra do C4 que cada um contraria.
2. Desenhe a versão corrigida.
3. Aponte dois atributos de qualidade que as integrações corrigidas revelam.

## Avaliar

### 10. Qual cenário pode ser verificado?

| Req. | Texto |
|---|---|
| A | "O sistema deve ser rápido." |
| B | "Com 200 atendentes consultando em operação normal, a consulta responde em até 2 s em 95% das requisições." |
| C | "Se o Sistema de Apólices cair, o sistema deve tratar o erro adequadamente." |
| D | "Trocar o provedor de SMS exige mudar só o adaptador de mensagens, em até 3 dias de um desenvolvedor." |

1. Quais podem ser testados? Que partes do QAW faltam nos outros?
2. Reescreva A e C como cenários completos.
3. Classifique os quatro requisitos como alta, média ou baixa em importância e em dificuldade. Justifique o primeiro colocado.

## Criar

### 11. Contexto e cenários de qualidade de uma solução do seu trabalho

Com uma solução que você conhece, produza o material de entrada da sessão 2:

1. O problema em até cinco linhas, sem tecnologia.
2. O C4 nível 1 no draw.io, exportado em PNG ou SVG.
3. Três cenários no formato do exercício 8, em três categorias do FURPS+.
4. Prioridade e dificuldade de cada cenário.

Os critérios dos exercícios 7 e 8 servem para revisar o material antes da sessão 2.

Na apresentação, os nomes de sistemas internos podem ser substituídos por nomes genéricos como "CRM".
