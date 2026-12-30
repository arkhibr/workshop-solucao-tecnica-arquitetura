# Oficina: mecanismos nos diagramas

Nesta oficina você liga, em dupla, os seis cenários de qualidade da sessão 1 aos diagramas de contêineres e de componentes do Sistema de Contratação de Banda Larga. Para cada cenário, a dupla escolhe um mecanismo técnico da [página de mecanismos](mecanismos-tecnicos.md) e registra no draw.io onde ele aparece. O resultado é a entrega do [exercício 3](exercicios.md#3-mecanismos-tecnicos-para-os-cenarios-de-qualidade), e os minutos finais servem para combinar o [exercício 4 da S4](../sessao-04-c4-taticas/exercicios.md#4-uma-solucao-do-seu-trabalho-com-taticas).

**Objetivo Bloom:** **Aplicar** mecanismos técnicos de arquitetura a cenários de qualidade e registrar no diagrama de contêineres e no de componentes o lugar de cada um.

## Ferramenta

Você usa o draw.io no endereço <https://app.diagrams.net/> e salva os arquivos no próprio computador pela opção **Dispositivo**, como nas oficinas anteriores; a [documentação oficial do draw.io](../referencia/bibliografia.md#drawio-docs) lista a versão para computador. A tabela do exercício 3 pode ser preenchida num editor de texto ou numa planilha.

Arquivos usados na oficina:

| Arquivo | Para que serve |
|---|---|
| `contratacao-conteineres.drawio` e `contratacao-componentes.drawio` | Os diagramas que a dupla desenhou nas práticas 1 e 2 |
| [contratacao-banda-larga-conteineres.drawio](../assets/diagramas/contratacao-banda-larga-conteineres.drawio) | Diagrama de contêineres completo do caso, para a dupla que não terminou a prática 1 |
| [contratacao-api-componentes.drawio](../assets/diagramas/contratacao-api-componentes.drawio) | Diagrama de componentes completo da API de Contratação, para a dupla que não terminou a prática 2 |
| `exemplos/contratacao-*.drawio` | Os mesmos dois arquivos no repositório do workshop |

Tempo estimado: o tempo do bloco da prática 3 no roteiro, nos três experimentos abaixo.

**Decisão em foco:** onde o mecanismo fica visível. Alguns mecanismos criam uma caixa nova, como um sistema externo que ainda não estava no diagrama. A maioria muda só a descrição de um contêiner ou de um componente que já existe, e a página de [mecanismos técnicos](mecanismos-tecnicos.md) mostra o lugar de cada um no C4. A dupla registra a escolha onde quem lê o diagrama vai procurar a resposta ao cenário.

## Experimento A: escolher o mecanismo de cada cenário

Uma pessoa da dupla abre a tabela do exercício 3; a outra abre a página de mecanismos técnicos.

1. Leia os seis cenários resumidos do [exercício 3](exercicios.md#3-mecanismos-tecnicos-para-os-cenarios-de-qualidade), de A a F, e a categoria do FURPS+ de cada um.
2. Para cada cenário, escolha na tabela da página de mecanismos o mecanismo que atende a medida do cenário, e escreva na coluna "Mecanismo".
3. Na coluna "Contêiner ou componente", escreva o nome exato da caixa dos diagramas das práticas 1 e 2 em que o mecanismo vai aparecer.

**Saída esperada:** a tabela do exercício 3 com as seis linhas preenchidas nas colunas "Mecanismo" e "Contêiner ou componente", cada uma com o nome de uma caixa que existe nos diagramas ou de um sistema externo novo.

## Experimento B: registrar os mecanismos nos diagramas

Abra no draw.io os diagramas das práticas 1 e 2. A figura abaixo mostra o diagrama de contêineres completo, para a dupla que partir do arquivo de referência.

![Diagrama de contêineres do Sistema de Contratação de Banda Larga com Loja On-line, Portal de Vendas, API de Contratação, Worker de Integrações, Fila de Pendências e Banco de Propostas dentro da fronteira, cliente e vendedor acima e Inventário de Rede e Birô de Crédito fora dela](../assets/images/contratacao-banda-larga-conteineres.svg)

1. Para cada linha da tabela, abra o texto da caixa que a dupla escreveu na coluna "Contêiner ou componente" e acrescente ao fim da descrição o mecanismo, numa frase curta, como "Repete a chamada e abre o disjuntor quando o serviço não responde".
2. Se o mecanismo pedir um sistema externo que ainda não está no diagrama, duplique uma caixa cinza, escreva o nome e a frase de responsabilidade e ligue a ela o contêiner ou o componente que faz a chamada, com verbo e tecnologia na seta.
3. Repita no diagrama de componentes os mecanismos que ficam dentro da API de Contratação. A figura abaixo mostra esse diagrama completo.

![Diagrama de componentes da API de Contratação com Controlador de Propostas, Segurança, Serviço de Contratação, Motor de Preços, Adaptador do Inventário, Repositório de Propostas, Publicador de Pendências e Adaptador de Pagamentos dentro da fronteira da API, os outros contêineres do sistema e dois sistemas externos](../assets/images/contratacao-api-componentes.svg)

Atalhos usados neste experimento:

=== "macOS"

    ```text
    Enter ou F2    edita o texto da forma selecionada
    Shift+Enter    quebra a linha dentro do texto
    Cmd+D    duplica a forma selecionada
    Cmd+F    procura uma palavra no diagrama
    ```

=== "Windows e Linux"

    ```text
    Enter ou F2    edita o texto da forma selecionada
    Shift+Enter    quebra a linha dentro do texto
    Ctrl+D    duplica a forma selecionada
    Ctrl+F    procura uma palavra no diagrama
    ```

**Saída esperada:** os seis mecanismos registrados nos dois diagramas, cada um na descrição de uma caixa ou numa caixa nova ligada por seta, e a coluna "O que muda no diagrama" da tabela preenchida com o que a dupla fez.

### Entrega mínima no tempo da aula

O tempo do bloco cobre os três experimentos para a dupla que escolhe o mecanismo de cada cenário sem voltar à teoria, e quem precisar reler a página de mecanismos pode precisar de mais. Nos minutos finais do bloco, pare onde estiver e confira se já tem a entrega mínima, que são os cenários A, B e C com mecanismo, caixa e mudança registrados na tabela e nos diagramas. Com isso pronto, passe ao experimento C, que inclui a combinação do exercício 4 da S4.

Os cenários D, E e F que faltarem ficam para depois da aula, nos mesmos arquivos, e devem estar prontos antes de começar o exercício 4 da S4.

!!! tip "Aplique agora"
    Escolha um cenário e peça à outra pessoa da dupla que encontre no diagrama, sem olhar a tabela, onde o mecanismo dele está registrado. Se ela não encontrar em poucos segundos, o registro precisa ficar mais visível.

## Experimento C: salvar e combinar o exercício final

1. Salve os dois diagramas pelo menu **Arquivo > Salvar como**, com os nomes `contratacao-conteineres-mecanismos.drawio` e `contratacao-componentes-mecanismos.drawio`, e exporte cada um em PNG pelo menu **Arquivo > Exportar...**, com **Incluir uma cópia do meu diagrama** marcada, clicando em **Exportar PNG**. Na janela **Salvar como**, que o draw.io abre em seguida, troque o nome sugerido, que termina em `.drawio.png`, pelo nome do diagrama terminado em `.png`, como `contratacao-conteineres-mecanismos.png`. Em **Onde**, escolha **Dispositivo** e clique em **Salvar**, ou escolha **Baixar** se o navegador não abrir a escolha de pasta.
2. Combine com o facilitador qual solução do seu trabalho você vai usar no [exercício 4 da S4](../sessao-04-c4-taticas/exercicios.md#4-uma-solucao-do-seu-trabalho-com-taticas), e anote três cenários de qualidade dessa solução que você já conhece.

=== "macOS"

    ```text
    Cmd+Shift+S    salvar como
    ```

=== "Windows e Linux"

    ```text
    Ctrl+Shift+S    salvar como
    ```

**Saída esperada:** quatro arquivos na pasta escolhida, os dois `.drawio` com os mecanismos e os dois PNG, e a anotação da solução escolhida para o exercício 4 da S4 com três cenários de qualidade.

!!! question "Antes de continuar"
    Que cenário da tabela não mudou nenhuma caixa do diagrama? Explique à outra pessoa da dupla como quem lê o diagrama encontra a resposta a esse cenário.

**Próxima página:** [Exercícios](exercicios.md)
