# Diagrama de componentes

O diagrama de contêineres mostra as aplicações e os armazenamentos que formam o sistema, mas não diz como o código de cada aplicação está organizado. Esta página trata do terceiro nível do C4, o diagrama de componentes, que aproxima o zoom de um único contêiner para mostrar os grupos de código que existem dentro dele, a responsabilidade de cada grupo e a forma como eles colaboram.

## Do contêiner aos componentes

No C4, componente é um grupo de código relacionado, com uma responsabilidade clara e uma interface bem definida, que roda dentro do processo do contêiner e não é implantado separadamente ([Brown, c4model.com](../referencia/bibliografia.md#brown-c4-model)). Um controlador que recebe chamadas HTTP, um serviço que coordena uma venda, um repositório que lê e grava no banco e um adaptador que chama um sistema externo são exemplos típicos de componente numa aplicação Java com Spring.

![A caixa de um contêiner do diagrama de contêineres ampliada numa fronteira tracejada com componentes dentro dela, e os outros contêineres e sistemas externos ao redor.](../assets/images/s2-c4-zoom-conteiner-componentes.svg)

O livro do autor do C4 apresenta o diagrama de componentes com a mesma estrutura usada para o nível 2: intenção, escopo, conteúdo, utilidade e público ([Brown, 2026](../referencia/bibliografia.md#brown-2026-livro-c4)). A tabela abaixo resume os quatro aspectos com as palavras deste workshop e com exemplos de aplicações Java.

| Aspecto | No diagrama de componentes |
|---|---|
| Intenção | Mostrar como um contêiner se divide em componentes, a responsabilidade de cada um, como eles se comunicam e onde a equipe escreve código para acrescentar uma funcionalidade |
| Escopo | Um único contêiner. Um sistema com três aplicações tem três diagramas de componentes, um por aplicação |
| Conteúdo | Os componentes, a fronteira do contêiner e, para dar continuidade, as pessoas, os outros contêineres e os sistemas externos ligados a eles |
| Público | Arquitetos, desenvolvedores e quem mantém ou dá suporte ao código. Pessoas de negócio podem ler, mas não são o público principal |

## Anatomia de um componente

Cada componente traz nome, tecnologia principal de implementação e uma frase curta de responsabilidade. A tecnologia aqui é o *framework* ou a biblioteca usada para construí-lo, como Spring MVC para um controlador ou Spring Data JPA para um repositório ([Brown, 2026](../referencia/bibliografia.md#brown-2026-livro-c4)).

![Cartão de um componente com nome, tecnologia e responsabilidade, ligado por setas sem tecnologia a outros componentes dentro da fronteira e por uma seta com protocolo a um sistema externo.](../assets/images/s2-componente-anatomia.svg)

As setas seguem as regras dos outros níveis: uma direção e um rótulo com verbo. A maioria das setas entre componentes são chamadas de método dentro do mesmo processo e por isso dispensam a tecnologia. As setas que atravessam a fronteira do contêiner, para um banco, uma fila ou um sistema externo, mantêm o protocolo que aparece no diagrama de contêineres.

Os componentes devem refletir a forma como o código está organizado. Se a aplicação segue camadas, o diagrama mostra camadas; se segue o estilo porta e adaptador, o diagrama mostra os adaptadores que ligam a aplicação a cada tecnologia ou fornecedor ([Brown, 2026](../referencia/bibliografia.md#brown-2026-livro-c4); [Cockburn, 2005](../referencia/bibliografia.md#cockburn-2005-hexagonal)).

!!! question "Antes de continuar"
    Um módulo de cálculo de preços que a própria equipe escreveu, empacotado dentro da API e chamado por método, é contêiner ou componente? Decida antes de seguir. É componente, porque roda no processo da API e não é implantado separadamente. Se ele tivesse processo próprio e fosse chamado pela rede, seria um contêiner.

## Critérios para desenhar o nível 3

O autor do C4 trata o diagrama de componentes como um nível opcional e não o recomenda para toda equipe ([Brown, 2026](../referencia/bibliografia.md#brown-2026-livro-c4)). Os cinco critérios abaixo, que este workshop usa para decidir se o nível 3 vale o esforço, seguem essa orientação:

| Situação | Desenhar o nível 3? |
|---|---|
| Contêiner de armazenamento, como banco de dados ou fila | Não. Um modelo de dados ou a documentação do próprio produto descreve melhor |
| Aplicação muito simples, com uma única operação | Não. O diagrama de contêineres já diz o suficiente |
| Aplicação grande, com várias integrações e regras de negócio | Sim, quando ajuda a equipe a decidir onde acrescentar código |
| Desenho inicial de uma aplicação nova, de tamanho pequeno ou médio | Sim, como esboço da estrutura pretendida |
| Documentação de longa duração de um código que muda com frequência | Com cuidado. O diagrama envelhece rápido e precisa de manutenção ou de geração automática |

O risco mais comum do nível 3 é o excesso. Com mais do que um punhado de componentes, as setas começam a se cruzar e o diagrama perde a utilidade. Uma forma de controlar esse risco é montar o diagrama por fluxo, um caminho de cada vez, acrescentando só os componentes que aquele fluxo usa, como faz o [estudo de caso](estudo-de-caso.md) desta sessão.

## Cuidados ao desenhar componentes

- Componente com nome de classe, como `PropostaServiceImpl`. Use um nome que diga a responsabilidade, como Serviço de Contratação.
- Contêiner desenhado como componente, por exemplo um processo agendado com implantação própria colocado dentro da API.
- Fronteira ausente. Sem a linha tracejada do contêiner, o leitor não sabe o que está dentro e o que está fora da aplicação.
- Componentes de vários contêineres no mesmo desenho. Faça um diagrama por contêiner, para não obrigar o leitor a entender três aplicações ao mesmo tempo.

!!! tip "Aplique agora"
    Escolha a aplicação principal da solução que você listou na página de [diagrama de contêineres](diagrama-de-conteineres.md) e escreva o fluxo mais importante dela como uma sequência de três a cinco passos. Para cada passo, anote o grupo de código que o executa. Essa lista é o rascunho do diagrama de componentes e prepara o [exercício 2](exercicios.md#2-diagrama-de-componentes-da-api-de-contratacao).

**Próxima página:** [Estudo de caso: os componentes da ativação de rede](estudo-de-caso.md)
