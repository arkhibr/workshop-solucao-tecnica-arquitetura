# Oficina: C4 nível 1 no draw.io

Nesta oficina você desenha, em dupla, o diagrama de contexto do Sistema de Coordenação de Reclamações no draw.io, direto no navegador. O ponto de partida é um modelo `.drawio` que já traz as formas do C4 nível 1 nas cores da biblioteca C4 do draw.io ([draw.io, C4 models and diagrams](../referencia/bibliografia.md#drawio-c4)). Com as formas prontas, o tempo do bloco fica para as decisões do diagrama. O resultado é a entrega do [exercício 1](exercicios.md#1-diagrama-de-contexto-da-jornada-de-uma-reclamacao).

**Objetivo Bloom:** **Aplicar** a notação do C4 nível 1 no draw.io para representar uma solução descrita em texto.

## Ferramenta

Você precisa de um navegador atualizado (Chrome, Edge, Firefox ou Safari) e do endereço <https://app.diagrams.net/>, sem instalação nem cadastro. Na primeira vez, o draw.io pergunta onde guardar os diagramas, e a opção **Dispositivo** salva os arquivos no próprio computador. Se a rede da empresa bloquear o endereço, use a versão para computador, que funciona igual e está listada na [documentação oficial do draw.io](../referencia/bibliografia.md#drawio-docs).

Arquivos usados na oficina:

| Arquivo | Para que serve |
|---|---|
| [modelo-c4-nivel-1.drawio](../assets/diagramas/modelo-c4-nivel-1.drawio) | Modelo com pessoa, sistema em escopo, sistema externo, relacionamentos, legenda e a lista de conferência |
| `exemplos/modelo-c4-nivel-1.drawio` | O mesmo arquivo no repositório do workshop |

Tempo estimado: o tempo do bloco da oficina no roteiro, nos três experimentos abaixo. Quem terminar antes compara o resultado com a resposta do exercício 1.

**Decisão em foco:** cada tipo de elemento tem a sua forma. O sistema em escopo é a única caixa azul, as pessoas usam a forma de pessoa e os sistemas de outra equipe ou de outra empresa, como o portal Reclame Aqui e o CRM, ficam em cinza.

## Experimento A: abrir o modelo

Uma pessoa da dupla compartilha a tela e faz os passos; a outra acompanha o enunciado do exercício 1.

1. Baixe o [modelo](../assets/diagramas/modelo-c4-nivel-1.drawio) para o computador.
2. Abra <https://app.diagrams.net/> e escolha **Dispositivo** como local de gravação.
3. Abra o arquivo pelo menu **Arquivo > Abrir de > Dispositivo** e selecione `modelo-c4-nivel-1.drawio`. Pelo teclado:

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

**Saída esperada:** a página **Modelo** abre com o título `[Nome do sistema]: diagrama de contexto (C4 nível 1)`, uma pessoa, uma caixa azul, uma caixa cinza, duas setas com rótulo entre colchetes, a caixa "Antes de entregar, confira:" e a legenda no rodapé, como na figura.

![Modelo do diagrama de contexto: pessoa, sistema em escopo, sistema externo, relacionamentos rotulados, lista de conferência e legenda](../assets/images/modelo-c4-nivel-1.svg)

## Experimento B: desenhar o contexto do caso

Abra as tabelas do [exercício 1](exercicios.md#1-diagrama-de-contexto-da-jornada-de-uma-reclamacao) e monte o diagrama a partir das formas do modelo.

1. Troque o título: dê dois cliques no texto `[Nome do sistema]` e escreva o nome do Sistema de Coordenação de Reclamações.
2. Edite a caixa azul com o nome e uma frase sobre o que o sistema faz.
3. Para cada pessoa da tabela, selecione a forma de pessoa, duplique e edite o texto. Faça o mesmo com a caixa cinza para cada sistema externo.
4. Para ligar duas formas, passe o mouse sobre a forma de origem, arraste uma das setas azuis que aparecem nas bordas e solte sobre a forma de destino. Dê dois cliques na seta para escrever o rótulo com verbo.
5. Apague as formas de exemplo que sobrarem e confira a lista da caixa "Antes de entregar, confira:".

Atalhos usados neste experimento:

=== "macOS"

    ```text
    Cmd+D    duplica a forma selecionada
    Enter ou F2    edita o texto da forma ou da seta selecionada
    Cmd+Z    desfaz a última ação
    Delete    apaga a forma selecionada
    ```

=== "Windows e Linux"

    ```text
    Ctrl+D    duplica a forma selecionada
    Enter ou F2    edita o texto da forma ou da seta selecionada
    Ctrl+Z    desfaz a última ação
    Delete    apaga a forma selecionada
    ```

**Saída esperada:** duas pessoas, uma caixa azul, duas caixas cinza e as cinco setas da tabela, cada uma com o seu rótulo. Confira que o consumidor se liga ao portal e não à caixa azul.

### Entrega mínima no tempo da aula

O tempo do bloco cobre os três experimentos para quem já conhece o draw.io, e quem usa a ferramenta pela primeira vez pode precisar de mais. Nos minutos finais do bloco, pare de desenhar onde estiver e confira se o diagrama já tem a entrega mínima, que são o título, a caixa azul do sistema, o analista com a seta rotulada para o sistema e o portal Reclame Aqui com as duas setas da reclamação. Com isso pronto, passe direto ao experimento C e salve e exporte o que a dupla tiver, para não perder o trabalho ao sair da sala.

Os sistemas externos e as setas que faltarem ficam para depois da aula, no mesmo arquivo `reclamacoes-contexto.drawio`. Termine o exercício 1 antes do [exercício 2](exercicios.md#2-diagrama-de-contexto-da-contratacao-de-banda-larga), porque os dois usam o mesmo modelo e as mesmas regras de conferência.

!!! tip "Aplique agora"
    Cubra a legenda e peça à outra pessoa da dupla que explique o diagrama só pelo desenho. Toda seta que gerar uma pergunta precisa de um rótulo mais completo.

## Experimento C: salvar e exportar

O exercício 1 pede o arquivo editável e uma imagem PNG.

1. Salve o diagrama com o nome `reclamacoes-contexto.drawio` pelo menu **Arquivo > Salvar como**.
2. Exporte a imagem pelo menu **Arquivo > Exportar...** e escolha **PNG**. Na janela de exportação, mantenha **Incluir uma cópia do meu diagrama** marcada, para que a imagem também possa ser aberta e editada no draw.io, e clique em **Exportar PNG**.
3. Na janela **Salvar como**, que o draw.io abre depois de **Exportar PNG**, troque o nome sugerido, `reclamacoes-contexto.drawio.png`, por `reclamacoes-contexto.png`. Em **Onde**, escolha **Dispositivo** e clique em **Salvar**. Se o navegador não abrir a escolha de pasta, escolha **Baixar**, e a imagem vai para a pasta de downloads.

=== "macOS"

    ```text
    Cmd+Shift+S    salvar como
    ```

=== "Windows e Linux"

    ```text
    Ctrl+Shift+S    salvar como
    ```

**Saída esperada:** dois arquivos na pasta escolhida, `reclamacoes-contexto.drawio` e `reclamacoes-contexto.png`. Abra o PNG fora do draw.io e confira se o título, as setas e a legenda aparecem inteiros.

!!! question "Antes de continuar"
    Que elemento do diagrama da sua dupla mais mudou depois de ler a lista "Antes de entregar, confira:"? Guarde a resposta para a discussão do exercício 1 com a turma.

Depois da aula, use o mesmo modelo no [exercício 2](exercicios.md#2-diagrama-de-contexto-da-contratacao-de-banda-larga) e em qualquer solução do seu trabalho que você queira representar. Para usar a biblioteca completa de formas C4 do draw.io, clique em **Mais formas** no pé do painel de formas, marque **C4** na seção *Software* e clique em **Aplicar**. A biblioteca passa a aparecer no painel da esquerda, como mostra a página [C4 models and diagrams](../referencia/bibliografia.md#drawio-c4).

**Próxima página:** [Requisitos com FURPS+](requisitos-furps.md)
