# Oficina: a falha de uma dependência

Nesta oficina você desenha, em dupla, o diagrama dinâmico da falha do Inventário de Rede no Sistema de Contratação de Banda Larga, direto no draw.io do navegador. Depois marca as táticas de confiabilidade no diagrama de contêineres que você desenhou no exercício 1 da S2. O ponto de partida é um modelo `.drawio` com uma fronteira, três contêineres, um sistema externo, três setas normais, uma seta de falha e uma etiqueta de tática. O resultado é a entrega do [exercício 1](exercicios.md#1-falha-do-inventario-de-rede-na-contratacao).

**Objetivo Bloom:** **Aplicar** a notação do diagrama dinâmico do C4 no draw.io para mostrar, com as chamadas numeradas em ordem, o comportamento do sistema durante a falha de uma dependência.

## Ferramenta

Você usa o mesmo draw.io das sessões anteriores, no endereço <https://app.diagrams.net/>, com a opção **Dispositivo** para salvar os arquivos no próprio computador. Se a rede da empresa bloquear o endereço, a versão para computador está listada na [documentação oficial do draw.io](../referencia/bibliografia.md#drawio-docs).

Arquivos usados na oficina:

| Arquivo | Para que serve |
|---|---|
| [modelo-c4-dinamico.drawio](../assets/diagramas/modelo-c4-dinamico.drawio) | Modelo com fronteira, contêineres, fila, sistema externo, setas numeradas, seta de falha em vermelho tracejado, etiqueta de tática, legenda e a lista de conferência |
| `exemplos/modelo-c4-dinamico.drawio` | O mesmo arquivo no repositório do workshop |
| `contratacao-conteineres.drawio`, do exercício 1 da S2 | Diagrama de contêineres do mesmo sistema, que recebe as etiquetas no experimento C |
| [contratacao-banda-larga-conteineres.drawio](../assets/diagramas/contratacao-banda-larga-conteineres.drawio) | Resposta do exercício 1 da S2, para a dupla que não tem o próprio arquivo |

Tempo estimado: o bloco da prática 1 no roteiro comporta a entrega mínima descrita no experimento B e o experimento D. O experimento C e as chamadas 5 e 6 do diagrama dinâmico ficam para depois da aula. Quem terminar antes compara o resultado com a resposta do exercício 1.

**Decisão em foco:** a ordem das chamadas durante a falha. Cada seta tem um número, e a seta que falha fica em vermelho tracejado, como explica a página do [diagrama dinâmico](diagrama-dinamico.md). As táticas não criam caixas, com exceção da fila, que já existe no sistema: elas aparecem como etiquetas ao lado da API de Contratação.

## Experimento A: abrir o modelo

Uma pessoa da dupla compartilha a tela e faz os passos, e a outra acompanha as tabelas do exercício 1.

1. Baixe o [modelo](../assets/diagramas/modelo-c4-dinamico.drawio) para o computador.
2. Abra <https://app.diagrams.net/> e escolha **Dispositivo** como local de gravação.
3. Abra o arquivo pelo menu **Arquivo > Abrir de > Dispositivo** e selecione `modelo-c4-dinamico.drawio`. Pelo teclado:

=== "macOS"

    ```text
    Cmd+O    abre o arquivo
    Cmd+Shift+H    ajusta o zoom ao diagrama inteiro
    ```

=== "Windows e Linux"

    ```text
    Ctrl+O    abre o arquivo
    Ctrl+Shift+H    ajusta o zoom ao diagrama inteiro
    ```

**Saída esperada:** a página **Modelo** abre com o título `[Nome do sistema]: diagrama dinâmico de [cenário]`, uma fronteira tracejada com dois contêineres, um acima do outro, e uma fila embaixo, um sistema externo em cinza à direita, as setas `1.` e `4.` entre os contêineres, uma de ida e outra de volta, a seta `2.` em vermelho tracejado até o sistema externo, a seta `3.` até a fila, uma etiqueta verde, a caixa "Antes de entregar, confira:" e a legenda, como na figura.

![Modelo do diagrama dinâmico: fronteira do sistema com o contêiner que inicia, o contêiner que chama a dependência e a fila, o sistema externo que falha, as setas 1 e 4 entre os contêineres, de ida e de volta, a seta 2 em vermelho tracejado até o sistema externo, a seta 3 até a fila, a etiqueta de tática, a lista de conferência e a legenda.](../assets/images/modelo-c4-dinamico.svg)

## Experimento B: desenhar a falha em ordem

Abra as duas tabelas do [exercício 1](exercicios.md#1-falha-do-inventario-de-rede-na-contratacao) e salve uma cópia do modelo com o nome `contratacao-falha-inventario.drawio` pelo menu **Arquivo > Salvar como**.

1. Troque o título por `Sistema de Contratação de Banda Larga: diagrama dinâmico da falha do Inventário de Rede`.
2. Troque o nome da fronteira por `Sistema de Contratação de Banda Larga`. Troque só a primeira linha e mantenha a segunda, `[Sistema de software]`.
3. Renomeie os dois contêineres como Loja On-line e API de Contratação, e a fila como Fila de Pendências, com a tecnologia da primeira tabela. O texto de cada caixa tem três linhas: o nome, o tipo com a tecnologia e a descrição, em que você escreve em poucas palavras o que o contêiner faz, como `Recebe as propostas e coordena a venda.` Troque as linhas de baixo para cima, como explica o quadro abaixo, e escreva a linha do tipo inteira, com os colchetes, como `[Contêiner: Java e Spring Boot]`. Não use o atalho que seleciona tudo, porque ele apaga a linha da tecnologia.
4. Renomeie o sistema externo como Inventário de Rede. Troque primeiro a terceira linha por `Outra equipe.`, mantenha a segunda, `[Sistema externo]`, e troque por último a primeira.
5. Escreva nas setas os rótulos das chamadas 1 a 4 da segunda tabela. A seta 4, que volta da API para a loja, já está no modelo, ao lado da seta 1.
6. Escreva na etiqueta verde as táticas da API: tempo limite, repetição e disjuntor, com os números da primeira tabela, e leve a etiqueta para perto da API.
7. Se sobrar tempo no bloco, acrescente o Worker de Integrações e as chamadas 5 e 6.

Para trocar as linhas de uma caixa sem apagar as outras, selecione a caixa e pressione Enter. Comece pela última linha que muda e suba até o nome. Para chegar a uma linha, vá ao começo do texto e desça com a seta ↓ até ela. Vá ao começo da linha, selecione até o fim e digite o texto novo. Trocar de baixo para cima mantém a posição das linhas que faltam, mesmo quando o texto novo ocupa duas linhas na caixa, e um clique fora da caixa termina a edição.

=== "macOS"

    ```text
    Enter ou F2    edita o texto da forma ou da seta selecionada
    Cmd+↑    vai ao começo do texto
    ↓    desce uma linha
    Cmd+←    vai ao começo da linha
    Cmd+Shift+→    seleciona até o fim da linha
    Shift+Enter    quebra a linha dentro do texto
    Cmd+D    duplica a forma ou a seta selecionada
    Cmd+Z    desfaz a última ação
    ```

=== "Windows e Linux"

    ```text
    Enter ou F2    edita o texto da forma ou da seta selecionada
    Ctrl+Home    vai ao começo do texto
    ↓    desce uma linha
    Home    vai ao começo da linha
    Shift+End    seleciona até o fim da linha
    Shift+Enter    quebra a linha dentro do texto
    Ctrl+D    duplica a forma ou a seta selecionada
    Ctrl+Z    desfaz a última ação
    ```

**Saída esperada:** a fronteira com a Loja On-line, a API de Contratação e a Fila de Pendências, o Inventário de Rede fora dela, as setas 1 a 4 numeradas na ordem da tabela, a seta 2 em vermelho tracejado e a etiqueta da API com os três números. Confira que nenhuma seta ficou sem número e que os números não se repetem.

### Entrega mínima no tempo da aula

O bloco comporta a entrega mínima, e o diagrama completo fica para depois da aula. Nos minutos finais do bloco, pare de desenhar onde estiver e confira se o diagrama já tem: o título com o cenário, a Loja On-line, a API de Contratação, a Fila de Pendências e o Inventário de Rede, as chamadas 1 a 4 numeradas, a chamada 2 em vermelho tracejado e a etiqueta das táticas da API. Com isso pronto, passe direto ao experimento D e salve e exporte o que a dupla tiver.

O Worker de Integrações, as chamadas 5 e 6 e o experimento C ficam para depois da aula, nos mesmos arquivos.

!!! tip "Aplique agora"
    Conte à outra pessoa da dupla, pela ordem dos números, o que acontece com a proposta do cliente. Se ela não conseguir dizer o que o cliente vê na tela, falta a chamada 4.

## Experimento C: marcar as táticas no diagrama de contêineres

Este experimento é feito depois da aula, no diagrama de contêineres do exercício 1 da S2. Salve uma cópia com o nome `contratacao-conteineres-taticas.drawio` antes de mudar o arquivo.

1. Copie a etiqueta verde do diagrama dinâmico e cole ao lado da API de Contratação.
2. Troque a tecnologia da seta da API para o Inventário de Rede por `[JSON/HTTPS, limite de 2 s]`.
3. Troque o rótulo da seta da API para a fila pelo da terceira tabela do exercício e faça o mesmo com a seta do Worker para a fila.
4. Acrescente a seta do Worker de Integrações para o Inventário de Rede, com o rótulo da terceira tabela do exercício.
5. Cole uma segunda etiqueta ao lado da Fila de Pendências, com a tática "fila".

**Saída esperada:** o diagrama de contêineres da S2 com duas etiquetas verdes, a seta para o Inventário com o limite de 2 s e a seta nova do Worker para o Inventário.

## Experimento D: salvar e exportar

O exercício 1 pede o arquivo editável e uma imagem PNG de cada diagrama.

1. Salve o diagrama dinâmico com o nome `contratacao-falha-inventario.drawio` pelo menu **Arquivo > Salvar**.
2. Exporte a imagem pelo menu **Arquivo > Exportar...**, escolha **PNG**, deixe **Incluir uma cópia do meu diagrama** marcada e clique em **Exportar PNG**.
3. Na janela **Salvar como**, que o draw.io abre depois de **Exportar PNG**, troque o nome sugerido, `contratacao-falha-inventario.drawio.png`, por `contratacao-falha-inventario.png`. Em **Onde**, escolha **Dispositivo** e clique em **Salvar**. Se o navegador não abrir a escolha de pasta, escolha **Baixar**, e a imagem vai para a pasta de downloads.

=== "macOS"

    ```text
    Cmd+S    salva o arquivo
    ```

=== "Windows e Linux"

    ```text
    Ctrl+S    salva o arquivo
    ```

**Saída esperada:** dois arquivos na pasta escolhida, `contratacao-falha-inventario.drawio` e `contratacao-falha-inventario.png`. Abra o PNG fora do draw.io e confira se os números, os rótulos das setas e a legenda aparecem inteiros.

!!! question "Antes de continuar"
    A chamada 4 devolve "cobertura a confirmar" ao cliente. Que tática a sua dupla precisaria para que essa resposta saia mesmo quando a API inteira estiver sobrecarregada? Guarde a resposta, porque a próxima teoria trata das táticas de desempenho.

**Próxima página:** [Táticas de desempenho](taticas-de-desempenho.md)
