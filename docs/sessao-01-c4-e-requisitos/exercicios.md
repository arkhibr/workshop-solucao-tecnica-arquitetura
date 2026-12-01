# Exercícios da sessão 1

Os exercícios seguem os seis níveis da Taxonomia de Bloom. Recordar e Compreender conferem os conceitos e trazem a resposta ao lado; parte deles aparece como enquete durante a aula. Aplicar é feito em duplas no draw.io e tem critérios de avaliação para você conferir o resultado. Analisar, Avaliar e Criar ficam para depois da aula. O exercício 11 é obrigatório antes da sessão 2, porque o diagrama e os cenários que você produzir nele são o ponto de partida do próximo encontro.

Os exercícios 7 e 8 usam o caso descrito logo abaixo.

!!! note "Caso dos exercícios: Sistema de Agendamento de Vistorias"
    A Seguradora Aurora, uma empresa fictícia, quer um Sistema de Agendamento de Vistorias para os seguros de automóvel. O segurado pede a vistoria do veículo pelo aplicativo da seguradora, que já existe e é mantido por outra equipe, ou liga para a central de atendimento, onde um atendente registra o pedido no novo sistema.

    O sistema consulta a apólice no Sistema de Apólices, um sistema legado de outra equipe, e escolhe um vistoriador credenciado pela região e pela agenda disponível. A confirmação vai para o segurado por SMS, enviada por um provedor de mensagens contratado. O vistoriador, que é um prestador externo, recebe a ordem de vistoria e registra o resultado com fotos num portal web do próprio sistema. O resultado aprovado volta para o Sistema de Apólices. O gestor de operações acompanha os prazos num painel. Atendentes, vistoriadores e gestores entram com a conta do provedor de identidade corporativo.

    Algumas condições de operação: às segundas-feiras de manhã chegam até 3 mil pedidos por hora; o Sistema de Apólices fica fora do ar na janela de manutenção de domingo, das 0h às 6h; as fotos e os dados do segurado são dados pessoais; a vistoria precisa acontecer em até 48 horas depois do pedido.

## Recordar

### 1. Os níveis do modelo C4

Cite os quatro níveis de diagrama do modelo C4 e a pergunta que cada um responde. Depois, liste os elementos que podem aparecer num diagrama de nível 1.

<details>
<summary>Ver resposta</summary>

| Nível | Diagrama | Pergunta |
|---|---|---|
| 1 | Contexto | Quem usa o sistema e com quais outros sistemas ele se comunica? |
| 2 | Contêineres | Que aplicações e bancos de dados formam o sistema e como se comunicam? |
| 3 | Componentes | Como um contêiner se divide internamente? |
| 4 | Código | Como um componente é implementado (classes, tabelas)? |

No nível 1 aparecem pessoas (usuários ou papéis), o sistema em escopo, os sistemas externos e os relacionamentos entre eles, cada um com um rótulo que diz o que trafega ou o que é feito. Uma legenda e um título completam o diagrama.

</details>

### 2. As letras do FURPS+

O que significa cada letra de FURPS e o que o sinal "+" acrescenta?

<details>
<summary>Ver resposta</summary>

- **F**, *Functionality* (funcionalidade): o que o sistema faz, incluindo segurança.
- **U**, *Usability* (usabilidade): facilidade de uso, aprendizado, acessibilidade, consistência da interface.
- **R**, *Reliability* (confiabilidade): disponibilidade, tolerância a falhas, recuperação, precisão.
- **P**, *Performance* (desempenho): tempo de resposta, vazão, uso de recursos, capacidade.
- **S**, *Supportability* (suportabilidade): manutenibilidade, testabilidade, adaptabilidade, configurabilidade.

O "+" reúne restrições que não são qualidades do sistema em si: restrições de projeto (por exemplo, "usar banco relacional"), de implementação (linguagem, padrões), de interface (integração com sistemas existentes) e físicas (hardware, localização).

</details>

### 3. As partes de um cenário de qualidade

Quais são as seis partes de um cenário de atributo de qualidade usado no QAW, e quais delas precisam estar presentes para que um teste consiga dizer se o sistema atende ao cenário?

<details>
<summary>Ver resposta</summary>

1. Fonte do estímulo: quem ou o que provoca o evento.
2. Estímulo: o evento que chega ao sistema.
3. Artefato: a parte do sistema afetada.
4. Ambiente: a condição em que o sistema está (operação normal, pico, falha, manutenção).
5. Resposta: o que o sistema faz.
6. Medida da resposta: o número que permite dizer se a resposta foi suficiente.

O cenário pode ser verificado quando tem pelo menos estímulo, resposta e medida; sem a medida, nenhum teste consegue dizer se o sistema atendeu ao requisito.

</details>

## Compreender

### 4. Problema ou solução?

Classifique cada frase como espaço do problema ou espaço da solução e justifique em uma linha.

1. "Os analistas perdem tempo consultando cinco sistemas para saber o estado de uma reclamação."
2. "Vamos criar uma fila de mensagens entre o portal e o CRM."
3. "Reclamações respondidas depois do prazo de seis dias prejudicam a reputação da empresa."
4. "O painel do gestor vai mostrar os casos ordenados pelo vencimento do prazo."
5. "O gestor não sabe em que etapa as reclamações ficam mais tempo paradas."
6. "A API de casos será escrita em Java com Spring Boot."

<details>
<summary>Ver resposta</summary>

1. Problema: descreve uma dificuldade de quem trabalha, sem dizer como resolvê-la.
2. Solução: escolhe um mecanismo técnico.
3. Problema: descreve uma consequência de negócio.
4. Solução: descreve uma funcionalidade proposta.
5. Problema: descreve uma falta de informação.
6. Solução: escolhe tecnologia.

Uma boa descrição de demanda começa pelas frases do tipo 1, 3 e 5. Frases do tipo 2, 4 e 6 que aparecem cedo demais limitam as alternativas antes que o problema esteja claro.

</details>

### 5. Classificação em FURPS+

Classifique cada requisito do Sistema de Agendamento de Vistorias numa categoria do FURPS+.

1. "Só o gestor de operações pode cancelar uma vistoria já confirmada."
2. "Um atendente novo registra um pedido sem ajuda depois de um treinamento de 30 minutos."
3. "Se o provedor de SMS falhar, a confirmação é reenviada em até 10 minutos."
4. "A consulta de pedidos responde em até 2 segundos com 200 atendentes conectados."
5. "As regras de escolha do vistoriador podem ser testadas sem o Sistema de Apólices no ar."
6. "A integração com o Sistema de Apólices usa o serviço SOAP que ele já oferece."

<details>
<summary>Ver resposta</summary>

1. F, funcionalidade (segurança, controle de acesso).
2. U, usabilidade (facilidade de aprendizado).
3. R, confiabilidade (recuperação de falha).
4. P, desempenho (tempo de resposta sob carga).
5. S, suportabilidade (testabilidade).
6. "+", restrição de interface: o sistema precisa usar uma integração existente.

Alguns atributos da lista da aula ficam em mais de uma categoria, conforme o autor. Eeles classifica escalabilidade em S, e este workshop a coloca em P, como capacidade. Interoperabilidade aparece como restrição de interface ou como suportabilidade; registre a categoria escolhida e use a mesma em todo o documento.

</details>

### 6. Isso cabe no diagrama de contexto?

Num diagrama de contexto do Sistema de Agendamento de Vistorias, quais destes elementos devem aparecer? Para os que não devem, diga em que nível do C4 eles entram.

1. Segurado.
2. Banco de dados PostgreSQL dos pedidos.
3. Sistema de Apólices.
4. Portal web do vistoriador.
5. Provedor de SMS.
6. Componente que calcula a agenda dos vistoriadores.

<details>
<summary>Ver resposta</summary>

1. Sim: pessoa que usa o sistema (aqui, por meio do aplicativo, que também aparece como sistema externo).
2. Não: é um contêiner do sistema em escopo, nível 2.
3. Sim: sistema externo.
4. Não: o portal faz parte do sistema em escopo. Ele aparece no nível 2 como contêiner. No nível 1, o vistoriador se relaciona com o sistema como um todo.
5. Sim: sistema externo.
6. Não: é um componente, nível 3.

</details>

## Aplicar

### 7. Diagrama de contexto do Sistema de Agendamento de Vistorias

Em dupla, desenhe no draw.io o diagrama de contexto (C4 nível 1) do Sistema de Agendamento de Vistorias, a partir do caso do início da página. Use o modelo com as formas do C4 distribuído na aula. Represente as pessoas, o sistema em escopo, os sistemas externos e os relacionamentos, e inclua título e legenda. Salve o arquivo como `agendamento-vistorias-contexto.drawio` e exporte uma imagem PNG.

**Critérios de avaliação**

| Critério | Peso | O que evidencia atendimento adequado |
|---|---|---|
| Fronteira do sistema | 25% | Uma única caixa para o Sistema de Agendamento de Vistorias, sem portal, painel ou banco desenhados como caixas separadas |
| Pessoas | 20% | Segurado, atendente, vistoriador e gestor de operações aparecem como pessoas, com uma frase que descreve o papel de cada uma |
| Sistemas externos | 20% | Aplicativo da seguradora, Sistema de Apólices, provedor de SMS e provedor de identidade aparecem como sistemas externos, com estilo diferente do sistema em escopo |
| Relacionamentos rotulados | 25% | Toda seta tem direção e um rótulo com verbo que diz o que é feito ou o que trafega (por exemplo, "consulta a apólice em", "envia confirmação por") |
| Título e legenda | 10% | O diagrama tem título com o nome do sistema e o nível, e uma legenda explica as cores e as formas |

**Como verificar antes de entregar:** releia o caso frase por frase e confira se cada pessoa e cada sistema citado está no diagrama. Depois, cubra a legenda e peça à outra pessoa da dupla que explique o diagrama só pelo desenho. Se ela precisar perguntar o que uma seta significa, o rótulo dessa seta está incompleto.

### 8. Cenários de qualidade para o Sistema de Agendamento de Vistorias

Em dupla, escreva três cenários de atributos de qualidade para o Sistema de Agendamento de Vistorias, usando as condições de operação do caso. Cada cenário deve tratar de um atributo diferente: escolha três entre desempenho, disponibilidade, segurança, tolerância a falhas e manutenibilidade, e preencha uma linha da tabela abaixo para cada cenário.

| Atributo | Categoria FURPS+ | Fonte do estímulo | Estímulo | Artefato | Ambiente | Resposta | Medida da resposta |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

**Critérios de avaliação**

| Critério | Peso | O que evidencia atendimento adequado |
|---|---|---|
| Seis partes preenchidas | 20% | Cada cenário tem as seis partes do QAW preenchidas, sem repetir o mesmo texto em colunas diferentes |
| Medida verificável | 35% | Cada medida tem número e unidade (segundos, minutos, percentual, quantidade) que permitem um teste dizer se o sistema passou |
| Ligação com o caso | 25% | O estímulo ou o ambiente usa uma condição descrita no caso (pico de segunda-feira, janela de manutenção, dados pessoais, prazo de 48 horas) |
| Atributos diferentes | 10% | Os três cenários tratam de três atributos distintos e a coluna Categoria FURPS+ traz a letra correta de cada um (F, U, R, P, S ou "+") |
| Resposta observável | 10% | A resposta descreve o comportamento do sistema, sem nomear a tecnologia |

**Como verificar antes de entregar:** para cada cenário, descreva em uma frase o teste que provaria que o sistema atende à medida. Se você não conseguir descrever o teste, reescreva a medida.

## Analisar

### 9. O que está errado neste diagrama de contexto

Uma equipe desenhou o diagrama de contexto de um sistema que coordena o tratamento das reclamações recebidas pelo portal Reclame Aqui. O diagrama tem os elementos e as setas abaixo, sem título e sem legenda.

| Elemento | Forma usada |
|---|---|
| Cliente | Pessoa |
| Analista de atendimento | Pessoa |
| Sistema de Coordenação de Reclamações | Caixa azul |
| API de Casos (Java, Spring Boot) | Caixa azul |
| Banco PostgreSQL | Cilindro azul |
| Portal Reclame Aqui | Caixa cinza |
| CRM | Caixa cinza |
| Sistemas de tratativa | Caixa cinza |

| Origem | Destino | Rótulo |
|---|---|---|
| Cliente | Sistema de Coordenação de Reclamações | "usa" |
| Analista de atendimento | API de Casos | "chama" |
| Portal Reclame Aqui | Sistema de Coordenação de Reclamações | "envia reclamações publicadas" |
| Sistema de Coordenação de Reclamações | CRM | (sem rótulo) |
| Sistema de Coordenação de Reclamações | Sistemas de tratativa | (sem rótulo) |
| API de Casos | Banco PostgreSQL | "grava" |

Faça o diagnóstico:

1. Liste cada problema que você encontrar e a regra do C4 que ele contraria.
2. Para cada problema, diga que dúvida ele cria em quem lê o diagrama sem conhecer o sistema.
3. Proponha a versão corrigida, como duas tabelas no mesmo formato.
4. Indique dois atributos de qualidade que o diagrama corrigido deixa evidentes pelas integrações que mostra e justifique a escolha.

## Avaliar

### 10. Qual cenário pode ser verificado?

Uma equipe registrou os quatro requisitos abaixo para o Sistema de Agendamento de Vistorias.

- **A.** "O sistema deve ser rápido."
- **B.** "Quando 200 atendentes consultam pedidos ao mesmo tempo, em operação normal, a tela de consulta responde em até 2 segundos em 95% das requisições."
- **C.** "Se o Sistema de Apólices ficar indisponível, o sistema deve tratar o erro adequadamente."
- **D.** "Quando a equipe precisa trocar o provedor de SMS, a troca é feita alterando só o adaptador de mensagens, em até 3 dias de trabalho de um desenvolvedor, sem mudanças em outras partes do sistema."

Faça o julgamento:

1. Para cada requisito, diga se ele pode ser verificado por um teste ou por uma medição, apontando as partes do cenário do QAW que estão presentes e as que faltam.
2. Reescreva A e C como cenários completos, usando as condições do caso.
3. Ordene os quatro cenários, já reescritos, pela importância para o negócio da seguradora e pela dificuldade técnica (alta, média ou baixa em cada eixo), como no QAW. Justifique a posição do primeiro e do último colocado.

## Criar

### 11. Contexto e cenários de qualidade de uma solução do seu trabalho

Escolha uma solução que você mantém ou conhece bem e produza o material que será usado na sessão 2.

1. Escreva um parágrafo de até cinco linhas que descreva o problema que a solução resolve, sem citar tecnologia nem funcionalidades.
2. Desenhe no draw.io o diagrama de contexto (C4 nível 1) da solução, com título, legenda, pessoas, sistemas externos e relacionamentos rotulados. Salve o arquivo `.drawio` e exporte uma imagem PNG ou SVG.
3. Escreva pelo menos três cenários de qualidade no formato do exercício 8, em pelo menos três categorias diferentes do FURPS+.
4. Atribua a cada cenário uma prioridade (alta, média ou baixa) para o negócio e uma dificuldade técnica, e explique em uma frase o cenário de prioridade mais alta.

Os critérios dos exercícios 7 e 8 servem para você revisar o seu material. O arquivo é seu e não é publicado. Se você for apresentá-lo na sessão 2, pode trocar os nomes dos sistemas internos por nomes genéricos, como "sistema de faturamento" ou "CRM".
