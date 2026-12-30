# Oficina: componentes no draw.io

Nesta oficina você abre, em dupla, um contêiner do Sistema de Contratação de Banda Larga, a API de Contratação, e desenha o diagrama de componentes dela no draw.io. O ponto de partida é um modelo `.drawio` com a fronteira do contêiner, três componentes, um contêiner que chama, um banco e um sistema externo. O resultado é a entrega do [exercício 2](exercicios.md#2-diagrama-de-componentes-da-api-de-contratacao).

**Objetivo Bloom:** **Aplicar** a notação do C4 nível 3 no draw.io para separar, a partir de um texto, os componentes de um contêiner, os outros contêineres e os sistemas externos.

## Ferramenta

Você usa o draw.io no endereço <https://app.diagrams.net/>, com os arquivos salvos no próprio computador pela opção **Dispositivo**, como nas oficinas anteriores. A [documentação oficial do draw.io](../referencia/bibliografia.md#drawio-docs) lista a versão para computador, caso a rede da empresa bloqueie o endereço.

Arquivos usados na oficina:

| Arquivo | Para que serve |
|---|---|
| [modelo-c4-nivel-3.drawio](../assets/diagramas/modelo-c4-nivel-3.drawio) | Modelo com fronteira do contêiner, componentes, contêiner que chama, banco, sistema externo, legenda e a lista de conferência |
| `exemplos/modelo-c4-nivel-3.drawio` | O mesmo arquivo no repositório do workshop |
| `contratacao-conteineres.drawio` | O diagrama de contêineres que a dupla desenhou na prática 1 |

Tempo estimado: o bloco da prática 2 no roteiro comporta a entrega mínima descrita no experimento B e o experimento C; os outros dois fluxos levam mais do que o bloco e são terminados depois da aula. Quem terminar antes compara o resultado com a resposta do exercício 2.

**Decisão em foco:** o que fica dentro do contêiner. Um componente é um agrupamento de código que roda no mesmo processo do contêiner, como define a página de componente do [modelo C4](../referencia/bibliografia.md#brown-c4-model). O Motor de Preços é código da API e entra como componente; o Worker de Integrações roda em processo próprio, já é um contêiner no diagrama da prática 1 e, como nenhum componente da API o chama, fica fora deste diagrama.

## Experimento A: abrir o modelo

Uma pessoa da dupla compartilha a tela e faz os passos; a outra lê o texto do exercício 2 em voz baixa para a dupla e marca cada elemento citado.

1. Baixe o [modelo](../assets/diagramas/modelo-c4-nivel-3.drawio) para o computador.
2. Abra o arquivo no draw.io pelo menu **Arquivo > Abrir de > Dispositivo**. Pelo teclado:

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

**Saída esperada:** a página **Modelo** abre com o título `[Nome do contêiner]: diagrama de componentes (C4 nível 3)`, a fronteira tracejada com três componentes dentro, um contêiner acima dela, um cilindro abaixo, uma caixa cinza à direita, a caixa "Antes de entregar, confira:" e a legenda, como na figura.

![Modelo do diagrama de componentes: fronteira tracejada do contêiner com componente de entrada, de serviço e adaptador, contêiner que chama, banco e sistema externo fora dela, lista de conferência e legenda](../assets/images/modelo-c4-nivel-3.svg)

## Experimento B: desenhar a API por dentro, um fluxo de cada vez

Leia o texto do [exercício 2](exercicios.md#2-diagrama-de-componentes-da-api-de-contratacao) e classifique cada elemento antes de desenhar: componente da API, outro contêiner, sistema externo ou fora do diagrama.

1. Troque o título e o nome da fronteira por API de Contratação, com a tecnologia do contêiner entre colchetes.
2. Desenhe o primeiro fluxo, o da gravação da proposta: quem chama a API, o controlador, a segurança, o serviço, o repositório e o banco, com as setas entre eles.
3. Desenhe o segundo fluxo, o da análise de crédito, e depois o terceiro, o das consultas e da cobrança. Reaproveite os componentes que já estão no diagrama.
4. Nas setas entre componentes, escreva só o verbo. Nas setas que cruzam a fronteira, mantenha a tecnologia do diagrama de contêineres entre colchetes.
5. Confira a lista da caixa "Antes de entregar, confira:" e apague as formas de exemplo que sobrarem.

Atalhos usados neste experimento:

=== "macOS"

    ```text
    Cmd+D    duplica a forma selecionada
    Enter ou F2    edita o texto da forma ou da seta selecionada
    Cmd+Shift+F    traz a forma selecionada para a frente da fronteira
    Cmd+Z    desfaz a última ação
    ```

=== "Windows e Linux"

    ```text
    Ctrl+D    duplica a forma selecionada
    Enter ou F2    edita o texto da forma ou da seta selecionada
    Ctrl+Shift+F    traz a forma selecionada para a frente da fronteira
    Ctrl+Z    desfaz a última ação
    ```

**Saída esperada:** oito componentes dentro da fronteira da API, quatro contêineres do mesmo sistema e dois sistemas externos fora dela, e nenhum elemento que nenhum componente use. Se a dupla desenhou o Worker de Integrações ou o birô de crédito, volte à decisão em foco.

### Entrega mínima no tempo da aula

O bloco comporta a entrega mínima, e os outros dois fluxos ficam para depois da aula. Nos minutos finais do bloco, pare onde estiver e confira se o diagrama já tem a entrega mínima, que é o primeiro fluxo completo, do contêiner que chama até o banco, com a fronteira da API e os rótulos das setas. Com isso pronto, passe ao experimento C e salve e exporte o que a dupla tiver.

Os outros dois fluxos ficam para depois da aula, no mesmo arquivo `contratacao-componentes.drawio`. Termine o exercício 2 antes de desenhar os componentes do contêiner principal da sua solução no exercício 4 da S4.

!!! tip "Aplique agora"
    Para cada componente do diagrama, diga em uma frase que pergunta de quem lê o diagrama ele ajuda a responder. Componente sem pergunta pode sair do desenho.

## Experimento C: salvar e exportar

O exercício 2 pede o arquivo editável e uma imagem PNG.

1. Salve o diagrama com o nome `contratacao-componentes.drawio` pelo menu **Arquivo > Salvar como**.
2. Exporte a imagem pelo menu **Arquivo > Exportar...**, escolha **PNG**, deixe **Incluir uma cópia do meu diagrama** marcada e clique em **Exportar PNG**.
3. Na janela **Salvar como**, que o draw.io abre depois de **Exportar PNG**, troque o nome sugerido, `contratacao-componentes.drawio.png`, por `contratacao-componentes.png`. Em **Onde**, escolha **Dispositivo** e clique em **Salvar**. Se o navegador não abrir a escolha de pasta, escolha **Baixar**, e a imagem vai para a pasta de downloads.

=== "macOS"

    ```text
    Cmd+Shift+S    salvar como
    ```

=== "Windows e Linux"

    ```text
    Ctrl+Shift+S    salvar como
    ```

**Saída esperada:** dois arquivos na pasta escolhida, `contratacao-componentes.drawio` e `contratacao-componentes.png`, com as duas fronteiras, a do sistema e a da API, visíveis na imagem quando a dupla tiver desenhado as duas.

!!! question "Antes de continuar"
    Que componente da API vai mudar se a Operadora Horizonte trocar o fornecedor do gateway de pagamentos? Guarde a resposta para a teoria de mecanismos técnicos.

**Próxima página:** [Mecanismos técnicos de arquitetura](mecanismos-tecnicos.md)
