# Estudo de caso: uma solução atual

Este estudo de caso mostra a passagem de uma descrição em texto para o diagrama de contexto, usando o Sistema de Agendamento de Vistorias da Seguradora Aurora, uma empresa fictícia. É o mesmo caso dos exercícios: a demonstração percorre o primeiro parágrafo do caso, e as duplas completam o diagrama no [exercício 7](exercicios.md#7-diagrama-de-contexto-do-sistema-de-agendamento-de-vistorias), logo depois da [oficina](oficina-de-ferramentas.md).

## O caso

A descrição completa está no início da página de [exercícios](exercicios.md). Para a demonstração, basta o primeiro trecho: o segurado pede a vistoria do veículo pelo aplicativo da seguradora, que já existe e é mantido por outra equipe, ou liga para a central de atendimento, onde um atendente registra o pedido no novo sistema. O sistema consulta a apólice no Sistema de Apólices, um sistema legado de outra equipe.

## Passo 1: listar pessoas e sistemas

A primeira leitura procura substantivos que nomeiam papéis humanos e sistemas de software, e a segunda procura os verbos que ligam esses substantivos. No trecho acima aparecem duas pessoas, o segurado e o atendente, e três sistemas: o aplicativo da seguradora, o Sistema de Apólices e o próprio Sistema de Agendamento de Vistorias.

| Trecho do caso | Elemento | Tipo provisório |
|---|---|---|
| "o segurado pede a vistoria" | Segurado | Pessoa |
| "pelo aplicativo da seguradora, que já existe e é mantido por outra equipe" | Aplicativo da seguradora | Sistema externo |
| "um atendente registra o pedido no novo sistema" | Atendente da central | Pessoa |
| "o novo sistema" | Sistema de Agendamento de Vistorias | Sistema em escopo |
| "consulta a apólice no Sistema de Apólices, um sistema legado de outra equipe" | Sistema de Apólices | Sistema externo |

## Passo 2: decidir a fronteira

O tipo de cada elemento ainda é provisório porque depende de onde passa a fronteira do sistema em escopo. O critério usado neste workshop tem duas perguntas, e a resposta à primeira decide a maior parte dos casos:

1. **A equipe que constrói o Sistema de Agendamento de Vistorias também constrói, implanta e opera este elemento?** Se sim, ele está dentro da caixa do sistema e não aparece separado no nível 1. Se não, ele é um sistema externo.
2. **O sistema depende deste elemento para cumprir o que o caso descreve?** Se sim, o sistema externo entra no diagrama, mesmo que a troca de informação seja pequena. Se não, ele fica de fora, para o diagrama não perder o foco.

O critério vem da definição de sistema de software do modelo C4, que trata a fronteira como a do que uma equipe é dona e implanta ([Brown, c4model.com](../referencia/bibliografia.md#brown-c4-model)). Aplicado ao trecho, ele confirma a tabela: o aplicativo é mantido por outra equipe e vira sistema externo, mesmo pertencendo à mesma seguradora, e o Sistema de Apólices também.

!!! question "Antes de continuar"
    O segurado usa o aplicativo e o aplicativo envia o pedido ao Sistema de Agendamento de Vistorias. O segurado deve ter uma seta direta para o sistema em escopo? Decida antes de seguir. Não deve, porque ele não usa o sistema diretamente: a seta vai do segurado para o aplicativo, e do aplicativo para o sistema.

## Passo 3: desenhar e rotular

Com a lista e a fronteira decididas, o desenho segue a ordem da página sobre o [modelo C4](modelo-c4-contexto.md): a caixa do sistema no centro, as pessoas acima, os sistemas externos ao redor e as setas por último. No trecho da demonstração, as quatro relações e os rótulos de cada uma ficam como na tabela abaixo:

| Origem | Destino | Rótulo |
|---|---|---|
| Segurado | Aplicativo da seguradora | pede a vistoria do veículo pelo |
| Aplicativo da seguradora | Sistema de Agendamento de Vistorias | envia os pedidos de vistoria para |
| Atendente da central | Sistema de Agendamento de Vistorias | registra os pedidos recebidos por telefone em |
| Sistema de Agendamento de Vistorias | Sistema de Apólices | consulta a apólice e envia o resultado aprovado para |

O rótulo da relação com o Sistema de Apólices já inclui o envio do resultado aprovado, descrito mais adiante no caso, porque o diagrama de contexto usa uma única seta para cada par de sistemas e o rótulo dela resume tudo o que trafega nessa direção.

## Decisões que o restante do caso exige

O restante do caso traz mais pessoas e sistemas e três decisões de fronteira que as duplas tomam no exercício 7, usando o mesmo critério. O portal web em que o vistoriador registra o resultado é do próprio sistema, construído pela mesma equipe, por isso fica dentro da caixa, e o vistoriador aparece como pessoa que usa o sistema. O provedor de SMS e o provedor de identidade corporativo são mantidos por terceiros e o sistema depende deles para confirmar o agendamento e autenticar os usuários, por isso entram como sistemas externos. O painel do gestor também é parte do sistema e não vira caixa separada.

As condições de operação do caso, como o pico de segunda-feira e a janela de manutenção do Sistema de Apólices, não aparecem no diagrama de contexto. Elas entram nos cenários de qualidade do [exercício 8](exercicios.md#8-cenarios-de-qualidade-para-o-sistema-de-agendamento-de-vistorias), em que a dependência do Sistema de Apólices vira um cenário de tolerância a falhas com ambiente e medida ([Bass, Clements e Kazman, 2021](../referencia/bibliografia.md#bass-2021-saip)).

??? success "Diagrama completo (abra depois do exercício 7)"
    ![Diagrama de contexto C4 do Sistema de Agendamento de Vistorias, com segurado, atendente, vistoriador e gestor de operações como pessoas, e aplicativo da seguradora, Sistema de Apólices, provedor de SMS e provedor de identidade como sistemas externos](../assets/images/agendamento-vistorias-contexto.svg)

    Compare o diagrama da sua dupla com este usando os critérios de avaliação do exercício 7. Diferenças no posicionamento das caixas e nas cores não importam, desde que a legenda as explique.

!!! tip "Aplique agora"
    Antes de abrir o draw.io, leia o restante do caso e acrescente à tabela do passo 1 as pessoas e os sistemas que faltam, com o tipo de cada um. Use as duas perguntas do passo 2 para cada item que gerar dúvida.

**Próxima página:** [Oficina: C4 nível 1 no draw.io](oficina-de-ferramentas.md)
