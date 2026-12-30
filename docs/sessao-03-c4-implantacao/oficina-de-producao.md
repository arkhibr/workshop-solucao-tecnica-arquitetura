# Oficina: o ambiente de produção

Nesta oficina você parte, em dupla, do diagrama de homologação da prática 1 e desenha o ambiente de produção do Sistema de Contratação de Banda Larga, com zonas de rede, réplicas, failover e a ligação com o datacenter. Depois compara os dois ambientes numa tabela. O resultado é a entrega do [exercício 2](exercicios.md#2-ambiente-de-producao-do-sistema-de-contratacao), e os minutos finais servem para combinar o [exercício 4 da S4](../sessao-04-c4-taticas/exercicios.md#4-uma-solucao-do-seu-trabalho-com-taticas).

**Objetivo Bloom:** **Analisar** a descrição de um ambiente de produção para decidir zonas, réplicas, balanceador e failover, e registrar no diagrama de implantação o que difere da homologação.

## Ferramenta

Você usa o draw.io no endereço <https://app.diagrams.net/> e salva os arquivos no próprio computador pela opção **Dispositivo**, como nas oficinas anteriores, e a [documentação oficial do draw.io](../referencia/bibliografia.md#drawio-docs) lista a versão para computador. A tabela de comparação pode ser preenchida num editor de texto ou numa planilha.

Arquivos usados na oficina:

| Arquivo | Para que serve |
|---|---|
| `contratacao-homologacao.drawio` | O diagrama que a dupla desenhou na prática 1 |
| [contratacao-implantacao-homologacao.drawio](../assets/diagramas/contratacao-implantacao-homologacao.drawio) | Diagrama de homologação completo, para a dupla que não terminou a prática 1 |
| `exemplos/contratacao-implantacao-homologacao.drawio` | O mesmo arquivo no repositório do workshop |

Tempo estimado: o bloco da prática 2 no roteiro comporta a entrega mínima descrita no experimento B e o experimento C. O diagrama completo fica para depois da aula.

**Decisão em foco:** o que a produção acrescenta. Os contêineres são os mesmos da homologação, e só a infraestrutura em volta deles muda. Cada zona de rede vira um nó de implantação, cada firewall ou gateway vira um nó de infraestrutura, e as réplicas aparecem como número no canto do nó, como mostram as páginas de [zonas de rede](zonas-de-rede-e-nuvem-hibrida.md) e de [disponibilidade e ambientes](disponibilidade-e-ambientes.md).

## Experimento A: classificar os elementos da tabela

Uma pessoa da dupla lê a tabela de elementos do [exercício 2](exercicios.md#2-ambiente-de-producao-do-sistema-de-contratacao), e a outra anota o tipo de cada linha.

1. Marque como nó de implantação cada lugar onde algo roda: nuvem, sub-redes, cluster, pods, máquinas virtuais, bancos gerenciados e datacenter.
2. Marque como nó de infraestrutura os recursos que apoiam a implantação sem ser aplicação do sistema: firewall de aplicação web, balanceador e gateways de VPN.
3. Marque como fora do diagrama as linhas que não descrevem onde algo roda, como as rotinas de cópia de segurança e de revisão de regras.

**Saída esperada:** uma lista com os nós de implantação, de fora para dentro, os nós de infraestrutura, o número de réplicas de cada pod e as duas linhas que ficam fora do diagrama.

## Experimento B: desenhar a produção

Abra o diagrama de homologação, salve uma cópia com o nome `contratacao-producao.drawio` pelo menu **Arquivo > Salvar como** e faça os passos abaixo nessa cópia, para manter a homologação intacta.

1. Troque o título para `ambiente de produção`.
2. Dentro da nuvem, desenhe as três sub-redes como nós de implantação: a sub-rede pública (DMZ), a de aplicações e a de dados. Arraste o cluster para a sub-rede de aplicações.
3. Coloque o firewall de aplicação web e o balanceador na DMZ e ligue a Loja On-line ao firewall, e o firewall ao balanceador.
4. Troque o `x1` de cada pod pelo número da coluna Cópias.
5. Substitua a máquina virtual de dados pelos nós da sub-rede de dados: as máquinas de mensageria com `x3`, o banco primário e o banco em espera, cada um com a sua instância. Ligue o primário ao banco em espera com a seta de replicação.
6. Acrescente os dois gateways de VPN, um na nuvem e outro no datacenter, ligados por uma seta.

Atalhos usados neste experimento:

=== "macOS"

    ```text
    Cmd+D    duplica a forma selecionada
    Cmd+Shift+S    salvar como
    Shift+Enter    quebra a linha dentro do texto
    Cmd+Z    desfaz a última ação
    ```

=== "Windows e Linux"

    ```text
    Ctrl+D    duplica a forma selecionada
    Ctrl+Shift+S    salvar como
    Shift+Enter    quebra a linha dentro do texto
    Ctrl+Z    desfaz a última ação
    ```

**Saída esperada:** a nuvem com três sub-redes, o firewall e o balanceador na DMZ, o cluster com os pods `x2`, `x4` e `x2` na sub-rede de aplicações, as instâncias de fila e de banco na sub-rede de dados, com a seta de replicação entre o primário e o banco em espera, e os dois gateways de VPN. Confira que nenhuma seta da internet chega direto à sub-rede de dados.

### Entrega mínima no tempo da aula

O bloco comporta a entrega mínima, e o diagrama completo fica para depois da aula. Nos minutos finais do bloco, pare de desenhar onde estiver e confira se o diagrama já tem a entrega mínima: as três sub-redes dentro da nuvem, o balanceador na DMZ, o pod da API com `x4` na sub-rede de aplicações e o banco primário e o banco em espera na sub-rede de dados, com a seta de replicação rotulada. Com isso pronto, passe ao experimento C.

!!! tip "Aplique agora"
    Escolha uma réplica do diagrama e pergunte à outra pessoa da dupla o que acontece se ela cair. Se a resposta não puder ser lida no desenho, falta um balanceador, um número de cópias ou uma seta de failover.

## Experimento C: comparar os dois ambientes

O exercício 2 pede, além do diagrama, uma tabela que compara a homologação e a produção.

1. Abra os dois diagramas lado a lado.
2. Preencha a tabela do exercício 2 com o que muda em cada aspecto: instâncias, zonas de rede, banco de dados e ligação com o datacenter.
3. Na última coluna, escreva se a diferença é aceitável para os testes e, quando não for, o que a equipe precisa testar em outro lugar.
4. Exporte o diagrama pelo menu **Arquivo > Exportar...**, escolha **PNG**, deixe **Incluir uma cópia do meu diagrama** marcada e clique em **Exportar PNG**.
5. Na janela **Salvar como**, que o draw.io abre depois de **Exportar PNG**, troque o nome sugerido, `contratacao-producao.drawio.png`, por `contratacao-producao.png`. Em **Onde**, escolha **Dispositivo** e clique em **Salvar**. Se o navegador não abrir a escolha de pasta, escolha **Baixar**, e a imagem vai para a pasta de downloads.

**Saída esperada:** `contratacao-producao.drawio`, `contratacao-producao.png` e a tabela com as quatro linhas preenchidas.

!!! question "Antes de continuar"
    Que diferença entre homologação e produção a sua dupla considerou aceitável e qual não? Guarde a resposta para o [exercício 3](exercicios.md#3-cenarios-de-qualidade-no-diagrama-de-implantacao), que liga pedidos do patrocinador ao diagrama.

Nos minutos finais do bloco, combine com quem conduz qual solução do seu trabalho você vai usar no exercício 4 da S4, que pede os diagramas de uma solução sua, com as táticas.

**Próxima página:** [Exercícios](exercicios.md)
