# Oficina: carga e acesso

Nesta oficina você lê, em dupla, os pedidos da área comercial e da segurança para a Black Friday do Sistema de Contratação de Banda Larga, decide a tática que atende a cada um e marca as táticas nos diagramas de componentes e de implantação que você desenhou nas sessões 2 e 3. O resultado é a entrega do [exercício 2](exercicios.md#2-pico-de-carga-e-controle-de-acesso-na-contratacao), e os minutos finais servem para combinar o [exercício 4](exercicios.md#4-uma-solucao-do-seu-trabalho-com-taticas).

**Objetivo Bloom:** **Analisar** pedidos de pico de carga e de controle de acesso para escolher táticas de desempenho e de segurança e marcá-las nos diagramas de componentes e de implantação.

## Ferramenta

Você usa o draw.io no endereço <https://app.diagrams.net/> e salva os arquivos no próprio computador pela opção **Dispositivo**, como nas oficinas anteriores, e a [documentação oficial do draw.io](../referencia/bibliografia.md#drawio-docs) lista a versão para computador. A tabela de decisões pode ser preenchida num editor de texto ou numa planilha.

Arquivos usados na oficina:

| Arquivo | Para que serve |
|---|---|
| [modelo-c4-taticas.drawio](../assets/diagramas/modelo-c4-taticas.drawio) | Etiquetas de tática e caixas de cada tipo prontas para copiar, com a lista de conferência |
| `contratacao-componentes.drawio`, do exercício 2 da S2 | Diagrama de componentes da API de Contratação, que recebe as etiquetas |
| `contratacao-producao.drawio`, do exercício 2 da S3 | Diagrama de implantação de produção, que recebe o gateway e as réplicas |
| [contratacao-api-componentes.drawio](../assets/diagramas/contratacao-api-componentes.drawio) e [contratacao-implantacao-producao.drawio](../assets/diagramas/contratacao-implantacao-producao.drawio) | Respostas publicadas das sessões 2 e 3, para a dupla que não tem os próprios arquivos |

Tempo estimado: o bloco da prática 2 no roteiro comporta o experimento A e a entrega mínima dos experimentos B e C. Os diagramas completos ficam para depois da aula.

**Decisão em foco:** qual tática atende a cada pedido e em que diagrama ela aparece. As fichas de [desempenho](taticas-de-desempenho.md) e de [segurança](taticas-de-seguranca.md) trazem o nível do C4 de cada tática. Um dos sete pedidos do exercício 2 não pede tática, e a dupla decide qual é e por quê.

![Modelo das etiquetas de tática e das caixas: três etiquetas verdes tracejadas, uma para cada grupo de táticas, e caixas prontas de componente, contêiner, banco, sistema externo, nó de infraestrutura e nó de implantação com uma instância de banco, todas com nomes provisórios entre colchetes, além da lista de conferência.](../assets/images/modelo-c4-taticas.svg)

## Experimento A: decidir as táticas

Uma pessoa da dupla lê a tabela de pedidos do [exercício 2](exercicios.md#2-pico-de-carga-e-controle-de-acesso-na-contratacao), e a outra preenche a tabela de decisões.

1. Para cada pedido, escreva a tática que o atende, consultando as fichas.
2. Escreva o grupo da tática: P para desempenho e F para segurança.
3. Escreva o diagrama e o elemento onde a tática aparece, como "componentes, Motor de Preços" ou "implantação, Pod da API".
4. Marque o pedido que não pede tática e escreva por quê.

**Saída esperada:** a tabela com sete linhas, seis delas com tática, grupo, diagrama e elemento, e uma marcada como fora dos diagramas.

## Experimento B: as táticas nos componentes

Abra o diagrama de componentes do exercício 2 da S2 e salve uma cópia com o nome `contratacao-componentes-taticas.drawio` pelo menu **Arquivo > Salvar como**. Abra também o [modelo de etiquetas](../assets/diagramas/modelo-c4-taticas.drawio) numa segunda aba.

1. Copie uma etiqueta do modelo e cole ao lado do Motor de Preços, com a tática de cache e a validade da tabela de preços.
2. Cole outra etiqueta ao lado do componente Segurança, com autenticação e autorização por perfil.
3. Copie do modelo a caixa de sistema externo, renomeie como Provedor de Identidade e ligue o componente Segurança a ela, com a seta da tabela do exercício.
4. Copie do modelo o componente e o banco, renomeie como Registrador de Auditoria e Trilha de Auditoria, com as setas da tabela, e cole a etiqueta da trilha de auditoria.

Cada caixa do modelo tem nomes provisórios curtos, que cabem numa linha. Troque as linhas de baixo para cima, como na [oficina da prática 1](oficina-de-ferramentas.md#experimento-b-desenhar-a-falha-em-ordem): selecione a caixa, pressione Enter, vá ao começo do texto, desça até a última linha que muda, vá ao começo dela, selecione até o fim e digite o texto novo. Depois suba para a linha de cima e repita até o nome. Escreva a linha do tipo inteira, com os colchetes, como `[Componente: Spring Bean]`, e não use o atalho que seleciona tudo, porque ele apaga a linha da tecnologia.

Se Enter abrir a janela **Editar dados** numa caixa do seu arquivo da S2 ou da S3, a caixa veio de uma versão anterior dos modelos do workshop. Nessa janela, o campo **label** mostra o texto com marcas entre `<` e `>`. Troque só as palavras que ficam entre as marcas, sem apagar `<b>`, `</b>`, `<div>` e `</div>`, e clique em **Aplicar**.

Atalhos usados neste experimento:

=== "macOS"

    ```text
    Cmd+C    copia a etiqueta selecionada
    Cmd+V    cola a etiqueta no diagrama aberto
    Cmd+D    duplica a forma selecionada
    Enter    edita o texto da forma selecionada
    Cmd+↑    vai ao começo do texto
    ↓    desce uma linha
    Cmd+←    vai ao começo da linha
    Cmd+Shift+→    seleciona até o fim da linha
    Cmd+Shift+S    salvar como
    ```

=== "Windows e Linux"

    ```text
    Ctrl+C    copia a etiqueta selecionada
    Ctrl+V    cola a etiqueta no diagrama aberto
    Ctrl+D    duplica a forma selecionada
    Enter    edita o texto da forma selecionada
    Ctrl+Home    vai ao começo do texto
    ↓    desce uma linha
    Home    vai ao começo da linha
    Shift+End    seleciona até o fim da linha
    Ctrl+Shift+S    salvar como
    ```

**Saída esperada:** o diagrama de componentes da S2 com três etiquetas verdes, o Provedor de Identidade fora da fronteira, o Registrador de Auditoria dentro dela e a Trilha de Auditoria fora da API, ligada ao registrador.

## Experimento C: as táticas na implantação

Abra o diagrama de produção do exercício 2 da S3 e salve uma cópia com o nome `contratacao-producao-taticas.drawio`. Mantenha o [modelo de etiquetas](../assets/diagramas/modelo-c4-taticas.drawio) aberto na outra aba, para copiar as caixas.

1. Na sub-rede pública (DMZ), cole o nó de infraestrutura do modelo, renomeie como Gateway de API, entre a entrada e o balanceador, e cole a etiqueta de gateway e limite de requisições com a cota do parceiro.
2. Cole a caixa de sistema externo do modelo, renomeie como Parceiro de vendas, deixe-a fora da nuvem, na internet, e ligue-a ao gateway.
3. Troque o `x4` do Pod da API por `x4 a x12` e cole a etiqueta de réplicas.
4. Na sub-rede de dados, cole o nó com banco do modelo, renomeie o nó como Banco de auditoria e a instância como Trilha de Auditoria e ligue a API a ela com a seta da tabela.

**Saída esperada:** o gateway na DMZ, o parceiro fora da nuvem, o pod da API com `x4 a x12`, o banco de auditoria na sub-rede de dados e três etiquetas verdes.

### Entrega mínima no tempo da aula

O bloco comporta a entrega mínima, e os diagramas completos ficam para depois da aula. Nos minutos finais do bloco, pare de desenhar onde estiver e confira se a dupla já tem: a tabela do experimento A preenchida, as etiquetas de cache e de autorização por perfil no diagrama de componentes e, no diagrama de implantação, o gateway na DMZ e o pod da API com `x4 a x12`. Com isso pronto, passe ao experimento D e salve e exporte os dois arquivos.

!!! tip "Aplique agora"
    Aponte no diagrama de implantação o caminho de uma proposta do parceiro, do gateway até a API. Se a outra pessoa da dupla não souber dizer onde o limite de 100 por minuto é aplicado, falta a etiqueta do gateway.

## Experimento D: salvar e exportar

1. Salve os dois arquivos pelo menu **Arquivo > Salvar**.
2. Exporte cada um pelo menu **Arquivo > Exportar...**, escolha **PNG**, deixe **Incluir uma cópia do meu diagrama** marcada e clique em **Exportar PNG**.
3. Na janela **Salvar como**, que o draw.io abre depois de **Exportar PNG**, troque o nome sugerido, que termina em `.drawio.png`, pelo nome do diagrama terminado em `.png`, como `contratacao-componentes-taticas.png`. Em **Onde**, escolha **Dispositivo** e clique em **Salvar**. Se o navegador não abrir a escolha de pasta, escolha **Baixar**, e a imagem vai para a pasta de downloads.

**Saída esperada:** `contratacao-componentes-taticas.drawio`, `contratacao-producao-taticas.drawio`, `contratacao-componentes-taticas.png`, `contratacao-producao-taticas.png` e a tabela de decisões.

!!! question "Antes de continuar"
    O gateway limita o parceiro a 100 propostas por minuto, e as réplicas da API crescem até 12 cópias. Qual das duas táticas protege o Birô de Crédito, que o Worker chama a cada proposta? Guarde a resposta para o [exercício 3](exercicios.md#3-pedidos-do-patrocinador-em-taticas).

Nos minutos finais do bloco, combine com quem conduz qual solução do seu trabalho você vai usar no exercício 4, que pede os diagramas de uma solução sua com três táticas.

**Próxima página:** [Exercícios](exercicios.md)
