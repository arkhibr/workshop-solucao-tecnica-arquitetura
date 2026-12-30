# Oficina: implantação no draw.io

Nesta oficina você desenha, em dupla, o ambiente de homologação do Sistema de Contratação de Banda Larga no draw.io, direto no navegador. O ponto de partida é um modelo `.drawio` com um nó de implantação, um nó dentro dele, um nó de infraestrutura, duas instâncias e um sistema externo, já com a legenda. O resultado é a entrega do [exercício 1](exercicios.md#1-ambiente-de-homologacao-do-sistema-de-contratacao).

**Objetivo Bloom:** **Aplicar** a notação do diagrama de implantação do C4 no draw.io para representar um ambiente, com cada instância dentro do nó em que roda.

## Ferramenta

Você usa o mesmo draw.io das sessões anteriores, no endereço <https://app.diagrams.net/>, com a opção **Dispositivo** para salvar os arquivos no próprio computador. Se a rede da empresa bloquear o endereço, a versão para computador está listada na [documentação oficial do draw.io](../referencia/bibliografia.md#drawio-docs).

Arquivos usados na oficina:

| Arquivo | Para que serve |
|---|---|
| [modelo-c4-implantacao.drawio](../assets/diagramas/modelo-c4-implantacao.drawio) | Modelo com nós de implantação aninhados, nó de infraestrutura, instâncias, sistema externo, setas com tecnologia, legenda e a lista de conferência |
| `exemplos/modelo-c4-implantacao.drawio` | O mesmo arquivo no repositório do workshop |
| `contratacao-conteineres.drawio`, do exercício 1 da S2 | Diagrama de contêineres do mesmo sistema, para conferir nomes e tecnologias |

Tempo estimado: o bloco da prática 1 no roteiro comporta a entrega mínima descrita no experimento B e o experimento C. O diagrama completo leva mais do que o bloco e é terminado depois da aula. Quem terminar antes compara o resultado com a resposta do exercício 1.

**Decisão em foco:** onde cada instância roda. Toda instância fica dentro de um nó de implantação, e os nós podem ficar um dentro do outro, como explica a página do [diagrama de implantação](diagrama-de-implantacao.md). O balanceador é nó de infraestrutura e não ganha caixa azul, e os sistemas de outras equipes ou empresas ficam em cinza, dentro do nó onde estão ou fora de todos, quando estão na internet.

## Experimento A: abrir o modelo

Uma pessoa da dupla compartilha a tela e faz os passos, e a outra acompanha as tabelas do exercício 1.

1. Baixe o [modelo](../assets/diagramas/modelo-c4-implantacao.drawio) para o computador.
2. Abra <https://app.diagrams.net/> e escolha **Dispositivo** como local de gravação.
3. Abra o arquivo pelo menu **Arquivo > Abrir de > Dispositivo** e selecione `modelo-c4-implantacao.drawio`. Pelo teclado:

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

**Saída esperada:** a página **Modelo** abre com o título `[Nome do sistema]: diagrama de implantação, ambiente de [nome do ambiente]`, uma caixa branca grande com um nó de infraestrutura e dois nós menores dentro, uma instância azul em cada nó menor, um sistema externo em cinza, três setas com a tecnologia entre colchetes, a caixa "Antes de entregar, confira:" e a legenda, como na figura.

![Modelo do diagrama de implantação: nó de datacenter ou nuvem com um nó de infraestrutura, um servidor com uma instância de contêiner e um servidor de banco com uma instância de banco, sistema externo fora, setas com tecnologia, lista de conferência e legenda](../assets/images/modelo-c4-implantacao.svg)

## Experimento B: desenhar o ambiente de homologação

Abra as duas tabelas do [exercício 1](exercicios.md#1-ambiente-de-homologacao-do-sistema-de-contratacao) e monte o diagrama de fora para dentro.

1. Troque o título por `Sistema de Contratação de Banda Larga: diagrama de implantação, ambiente de homologação`.
2. Desenhe primeiro os nós de implantação que não estão dentro de nenhum outro: o computador do cliente, a nuvem pública e o datacenter da operadora. Duplique a caixa branca do modelo e aumente pela alça do canto.
3. Desenhe os nós de dentro: o navegador, o cluster, os três pods e a máquina virtual de dados. Arraste cada caixa para dentro do nó que a contém e solte quando o contorno do nó ficar destacado. A partir daí, mover o nó de fora move tudo o que está dentro dele.
4. Coloque cada instância dentro do nó em que roda, duplicando a instância azul do modelo. Para a Fila de Pendências e o Banco de Propostas, duplique o cilindro.
5. Coloque o balanceador de carga, duplicando o nó de infraestrutura, e os dois sistemas externos.
6. Ligue as formas com as setas da segunda tabela. No rótulo, escreva o verbo, quebre a linha com **Shift+Enter** e escreva a tecnologia entre colchetes, como `[SQL]`.
7. Escreva `x1` no canto de cada pod e confira a lista da caixa "Antes de entregar, confira:".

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

**Saída esperada:** nove nós de implantação. O computador do cliente, a nuvem pública e o datacenter ficam por fora, o navegador fica dentro do computador, o cluster e a máquina virtual ficam dentro da nuvem e os três pods ficam dentro do cluster. O diagrama tem ainda um balanceador em cinza-azulado, seis instâncias, cada uma dentro do seu nó, dois sistemas externos e as dez setas da tabela, cada uma com verbo e tecnologia. Confira que nenhuma instância ficou fora de um nó.

### Entrega mínima no tempo da aula

O bloco comporta a entrega mínima, e o diagrama completo fica para depois da aula. Nos minutos finais do bloco, pare de desenhar onde estiver e confira se o diagrama já tem a entrega mínima: o título com o nome do ambiente, a nuvem pública com o cluster e o pod da API dentro, a instância da API de Contratação no pod, o balanceador de carga, a máquina virtual de dados com o Banco de Propostas, e as duas setas rotuladas, do balanceador para a API e da API para o banco. Com isso pronto, passe direto ao experimento C e salve e exporte o que a dupla tiver.

Os demais nós, instâncias e sistemas externos ficam para depois da aula, no mesmo arquivo `contratacao-homologacao.drawio`. A prática 2 parte desse arquivo ou da resposta publicada.

!!! tip "Aplique agora"
    Escolha uma instância do diagrama e pergunte à outra pessoa da dupla em que nó ela roda, de dentro para fora, até o nó mais externo. Se a resposta não estiver visível no desenho, corrija o aninhamento.

## Experimento C: salvar e exportar

O exercício 1 pede o arquivo editável e uma imagem PNG.

1. Salve o diagrama com o nome `contratacao-homologacao.drawio` pelo menu **Arquivo > Salvar como**.
2. Exporte a imagem pelo menu **Arquivo > Exportar...**, escolha **PNG**, deixe **Incluir uma cópia do meu diagrama** marcada e clique em **Exportar PNG**.
3. Na janela **Salvar como**, que o draw.io abre depois de **Exportar PNG**, troque o nome sugerido, `contratacao-homologacao.drawio.png`, por `contratacao-homologacao.png`. Em **Onde**, escolha **Dispositivo** e clique em **Salvar**. Se o navegador não abrir a escolha de pasta, escolha **Baixar**, e a imagem vai para a pasta de downloads.

=== "macOS"

    ```text
    Cmd+Shift+S    salvar como
    ```

=== "Windows e Linux"

    ```text
    Ctrl+Shift+S    salvar como
    ```

**Saída esperada:** dois arquivos na pasta escolhida, `contratacao-homologacao.drawio` e `contratacao-homologacao.png`. Abra o PNG fora do draw.io e confira se os nós, os rótulos das setas e a legenda aparecem inteiros.

!!! question "Antes de continuar"
    Que elemento a sua dupla quase desenhou como instância de contêiner e era nó de infraestrutura, ou o contrário? Guarde a resposta, porque a próxima teoria acrescenta firewall e gateway de VPN ao desenho.

A página [C4 models and diagrams](../referencia/bibliografia.md#drawio-c4) do draw.io apresenta as formas de pessoa, sistema de software, contêiner e componente usadas nas sessões anteriores. Para o diagrama de implantação, o modelo desta oficina traz as caixas prontas, com o rótulo entre colchetes que diz o tipo de cada elemento.

**Próxima página:** [Zonas de rede e nuvem híbrida](zonas-de-rede-e-nuvem-hibrida.md)
