# Oficina: contêineres no draw.io

Nesta oficina você abre, em dupla, a caixa do Sistema de Contratação de Banda Larga e desenha o diagrama de contêineres dele no draw.io, direto no navegador. O ponto de partida é um modelo `.drawio` com a fronteira do sistema, dois contêineres de aplicação, um armazenamento de dados, uma pessoa e um sistema externo, nas cores da biblioteca C4 do draw.io ([draw.io, C4 models and diagrams](../referencia/bibliografia.md#drawio-c4)). O resultado é a entrega do [exercício 1](exercicios.md#1-diagrama-de-conteineres-do-sistema-de-contratacao).

**Objetivo Bloom:** **Aplicar** a notação do C4 nível 2 no draw.io para representar os contêineres de uma solução, com a tecnologia de cada caixa e o protocolo de cada seta.

## Ferramenta

Você usa o mesmo draw.io da sessão 1, no endereço <https://app.diagrams.net/>, com a opção **Dispositivo** para salvar os arquivos no próprio computador. Se a rede da empresa bloquear o endereço, a versão para computador está listada na [documentação oficial do draw.io](../referencia/bibliografia.md#drawio-docs).

Arquivos usados na oficina:

| Arquivo | Para que serve |
|---|---|
| [modelo-c4-nivel-2.drawio](../assets/diagramas/modelo-c4-nivel-2.drawio) | Modelo com fronteira do sistema, contêineres, banco, pessoa, sistema externo, setas com tecnologia, legenda e a lista de conferência |
| `exemplos/modelo-c4-nivel-2.drawio` | O mesmo arquivo no repositório do workshop |
| O `.drawio` do exercício 2 da sessão 1 | Diagrama de contexto do mesmo sistema, para conferir as pessoas e os sistemas externos |

Tempo estimado: o bloco da prática 1 no roteiro comporta a entrega mínima descrita no experimento B e o experimento C; o diagrama completo leva mais do que o bloco e é terminado depois da aula. Quem terminar antes compara o resultado com a resposta do exercício 1.

**Decisão em foco:** o que vira contêiner. Uma caixa de contêiner é uma aplicação que roda por conta própria ou um lugar que guarda dados, como explica a página de contêiner do [modelo C4](../referencia/bibliografia.md#brown-c4-model). A Loja On-line, a API e o Worker rodam cada um no seu processo; o Banco de Propostas e a Fila de Pendências guardam dados e usam a forma de cilindro; e pessoas e sistemas de outras equipes ou empresas, como o Inventário de Rede e o Birô de Crédito, ficam fora da fronteira tracejada.

## Experimento A: abrir o modelo

Uma pessoa da dupla compartilha a tela e faz os passos; a outra acompanha as tabelas do exercício 1.

1. Baixe o [modelo](../assets/diagramas/modelo-c4-nivel-2.drawio) para o computador.
2. Abra <https://app.diagrams.net/> e escolha **Dispositivo** como local de gravação.
3. Abra o arquivo pelo menu **Arquivo > Abrir de > Dispositivo** e selecione `modelo-c4-nivel-2.drawio`. Pelo teclado:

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

**Saída esperada:** a página **Modelo** abre com o título `[Nome do sistema]: diagrama de contêineres (C4 nível 2)`, a fronteira tracejada com dois contêineres e um cilindro dentro, uma pessoa e uma caixa cinza fora dela, quatro setas com a tecnologia entre colchetes, a caixa "Antes de entregar, confira:" e a legenda, como na figura.

![Modelo do diagrama de contêineres: fronteira tracejada do sistema com aplicação, API e banco dentro, pessoa e sistema externo fora, setas com tecnologia, lista de conferência e legenda](../assets/images/modelo-c4-nivel-2.svg)

## Experimento B: desenhar os contêineres do caso

Abra as duas tabelas do [exercício 1](exercicios.md#1-diagrama-de-conteineres-do-sistema-de-contratacao) e monte o diagrama a partir das formas do modelo.

1. Troque o título e o nome da fronteira por Sistema de Contratação de Banda Larga.
2. Para cada contêiner da tabela, duplique um contêiner do modelo e troque o nome, a tecnologia entre colchetes e a frase de responsabilidade. Para a Fila de Pendências e o Banco de Propostas, duplique o cilindro.
3. Arraste a fronteira pela alça do canto para que ela envolva os seis contêineres e deixe de fora o cliente, o vendedor e os dois sistemas externos.
4. Ligue as formas com as setas da segunda tabela. No rótulo, escreva o verbo, quebre a linha com **Shift+Enter** e escreva a tecnologia entre colchetes, como `[JSON/HTTPS]`.
5. Apague as formas de exemplo que sobrarem e confira a lista da caixa "Antes de entregar, confira:".

Atalhos usados neste experimento:

=== "macOS"

    ```text
    Cmd+D    duplica a forma selecionada
    Enter ou F2    edita o texto da forma ou da seta selecionada
    Shift+Enter    quebra a linha dentro do texto
    Cmd+Z    desfaz a última ação
    ```

=== "Windows e Linux"

    ```text
    Ctrl+D    duplica a forma selecionada
    Enter ou F2    edita o texto da forma ou da seta selecionada
    Shift+Enter    quebra a linha dentro do texto
    Ctrl+Z    desfaz a última ação
    ```

**Saída esperada:** duas pessoas e dois sistemas externos fora da fronteira, seis contêineres dentro dela, dois deles em forma de cilindro, e as dez setas da tabela, cada uma com verbo e tecnologia. Confira que nenhuma pessoa se liga direto à API, ao banco ou à fila.

### Entrega mínima no tempo da aula

O bloco comporta a entrega mínima, e o diagrama completo, com as dez setas da tabela, fica para depois da aula. Nos minutos finais do bloco, pare de desenhar onde estiver e confira se o diagrama já tem a entrega mínima, que são o título, a fronteira com o nome do sistema e a API de Contratação ligada ao Banco de Propostas e à Fila de Pendências, com as duas setas rotuladas e a tecnologia de cada uma. Com isso pronto, passe direto ao experimento C e salve e exporte o que a dupla tiver.

As aplicações, o worker e os sistemas externos que faltarem ficam para depois da aula, no mesmo arquivo `contratacao-conteineres.drawio`. Termine o exercício 1 antes do exercício 4 da S4, que pede o diagrama de contêineres de uma solução do seu trabalho com as mesmas regras.

!!! tip "Aplique agora"
    Escolha uma seta do diagrama e pergunte à outra pessoa da dupla o que trafega por ela e com que protocolo. Se a resposta não estiver escrita no rótulo, complete o rótulo.

## Experimento C: salvar e exportar

O exercício 1 pede o arquivo editável e uma imagem PNG.

1. Salve o diagrama com o nome `contratacao-conteineres.drawio` pelo menu **Arquivo > Salvar como**.
2. Exporte a imagem pelo menu **Arquivo > Exportar...**, escolha **PNG**, deixe **Incluir uma cópia do meu diagrama** marcada e clique em **Exportar PNG**.
3. Na janela **Salvar como**, que o draw.io abre depois de **Exportar PNG**, troque o nome sugerido, `contratacao-conteineres.drawio.png`, por `contratacao-conteineres.png`. Em **Onde**, escolha **Dispositivo** e clique em **Salvar**. Se o navegador não abrir a escolha de pasta, escolha **Baixar**, e a imagem vai para a pasta de downloads.

=== "macOS"

    ```text
    Cmd+Shift+S    salvar como
    ```

=== "Windows e Linux"

    ```text
    Ctrl+Shift+S    salvar como
    ```

**Saída esperada:** dois arquivos na pasta escolhida, `contratacao-conteineres.drawio` e `contratacao-conteineres.png`. Abra o PNG fora do draw.io e confira se a fronteira, os rótulos das setas e a legenda aparecem inteiros.

!!! question "Antes de continuar"
    Que contêiner do caso a sua dupla quase desenhou como componente, ou o contrário? Guarde a resposta, porque a próxima teoria trata exatamente dessa fronteira.

Na biblioteca completa de formas C4 do draw.io, que você liga em **Mais formas**, marcando **C4** na seção *Software* e clicando em **Aplicar**, as formas de contêiner e de banco de dados também estão disponíveis, como mostra a página [C4 models and diagrams](../referencia/bibliografia.md#drawio-c4).

**Próxima página:** [Diagrama de componentes](diagrama-de-componentes.md)
