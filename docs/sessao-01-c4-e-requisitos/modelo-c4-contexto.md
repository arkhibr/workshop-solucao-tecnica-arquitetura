# Modelo C4: diagrama de contexto

Muitas soluções em produção são documentadas com caixas e setas desenhadas sem convenção, e cada leitor interpreta as formas de um jeito. O modelo C4 propõe um pequeno conjunto de abstrações e quatro níveis de diagrama para descrever um sistema de software, e esta página trata do primeiro nível, o diagrama de contexto, que é o que você vai desenhar nesta sessão.

## Quatro níveis de zoom

Simon Brown criou o C4 para que equipes desenhem arquitetura com o mesmo vocabulário e com quatro níveis de zoom, como num mapa que se aproxima de uma região ([Brown, 2018](../referencia/bibliografia.md#brown-2018-infoq)). A tabela resume a pergunta que cada nível responde e o público que costuma lê-lo, do diagrama mais amplo ao mais detalhado.

![Os quatro níveis do C4 como aproximações do mesmo sistema: contexto na sessão 1, contêineres e componentes na sessão 2 e código gerado por ferramenta.](../assets/images/s1-c4-quatro-niveis.svg)

| Nível | Diagrama | Pergunta que responde | Público principal |
|---|---|---|---|
| 1 | Contexto do sistema | Quem usa o sistema e com quais outros sistemas ele se comunica? | Todos, inclusive pessoas de negócio |
| 2 | Contêineres | Que aplicações e bancos de dados formam o sistema? | Equipe técnica, arquitetos, operação |
| 3 | Componentes | Como um contêiner se divide internamente? | Desenvolvedores e arquitetos |
| 4 | Código | Como um componente é implementado? | Desenvolvedores |

Nesta sessão o trabalho fica no nível 1. Os níveis 2 e 3 são o assunto da sessão 2, e o nível 4 costuma ser gerado por ferramentas a partir do próprio código, por isso raramente é desenhado à mão ([Brown, c4model.com](../referencia/bibliografia.md#brown-c4-model)).

## Os elementos do nível 1

O diagrama de contexto admite poucos tipos de elemento, e essa restrição é o que permite que qualquer pessoa o leia ([Brown, c4model.com](../referencia/bibliografia.md#brown-c4-model)):

- **Pessoa:** um papel humano que usa o sistema, como segurado, atendente ou gestor. O diagrama nomeia o papel e não o indivíduo.
- **Sistema em escopo:** uma única caixa para o sistema que a sua equipe constrói ou mantém, com nome e uma frase que diz o que ele faz.
- **Sistema externo:** outro sistema de software com o qual o sistema em escopo troca informação, mantido por outra equipe ou por outra organização. Ele aparece com estilo diferente, em geral cinza.
- **Relacionamento:** uma seta com direção e um rótulo com verbo que diz o que é feito ou o que trafega, como "reserva a porta da OLT em" ou "envia a configuração do modem para".

![Diagrama de contexto genérico com pessoa, sistema em escopo, dois sistemas externos e setas rotuladas, ao lado da lista do que fica fora do nível 1.](../assets/images/s1-c4-elementos-nivel-1.svg)

O banco de dados, a API, a fila e o portal web do próprio sistema ficam fora do nível 1, porque são partes da caixa do sistema em escopo e aparecem como contêineres no nível 2. Esse é o erro mais frequente de quem conhece a solução por dentro, e os exercícios [1](exercicios.md#1-diagrama-de-contexto-da-jornada-de-uma-reclamacao) e [2](exercicios.md#2-diagrama-de-contexto-da-contratacao-de-banda-larga) tratam dele.

!!! question "Antes de continuar"
    Num diagrama de contexto de um sistema que você conhece, o banco de dados desse sistema aparece? E o sistema de cobrança mantido por outra equipe? Responda antes de seguir e confira a regra acima: o que pertence à caixa do sistema não aparece separado no nível 1.

## Regras de notação

O site do modelo traz uma lista de verificação de notação que vale para os quatro níveis ([Brown, c4model.com](../referencia/bibliografia.md#brown-c4-model)). No diagrama de contexto, as regras que mais pesam na leitura de quem não conhece o sistema são as cinco abaixo:

1. O diagrama tem um título que diz o tipo de diagrama e o sistema, por exemplo "Contexto do Sistema de Ativação de Rede".
2. Uma legenda explica cada cor, forma e estilo de linha, inclusive a diferença entre sistema em escopo e sistema externo.
3. Cada elemento traz o nome, o tipo e uma frase curta de descrição.
4. Cada seta vai numa só direção e tem um rótulo que descreve a intenção da relação; uma seta sem rótulo obriga o leitor a adivinhar o que ela significa.
5. Siglas e termos que o público pode não conhecer são explicados na legenda ou na descrição do elemento.

O C4 não exige uma ferramenta nem um conjunto de formas, desde que as regras acima sejam seguidas. Nesta sessão você usa o draw.io, que tem uma biblioteca de formas do C4 pronta para os quatro níveis ([draw.io, C4 models and diagrams](../referencia/bibliografia.md#drawio-c4)).

## Representar uma solução atual

Desenhar o contexto de uma solução que já existe começa pela lista de quem a usa e de com quem ela conversa. Uma forma prática é percorrer o processo de negócio do início ao fim e anotar, em cada etapa, a pessoa que age e o sistema que entrega ou recebe informação. Depois, decida a fronteira: tudo o que a equipe constrói, implanta e opera entra na caixa do sistema em escopo, e o que outra equipe ou outra empresa mantém vira sistema externo.

Quando a lista estiver pronta, desenhe primeiro a caixa do sistema no centro, as pessoas acima e os sistemas externos ao redor, e só então trace as setas com os rótulos. O [estudo de caso](estudo-de-caso.md) mostra esse percurso aplicado ao Sistema de Ativação de Rede de uma operadora, e o [exemplo arquitetural](exemplo-arquitetural.md) mostra o resultado para a jornada de uma reclamação publicada no Reclame Aqui.

!!! tip "Aplique agora"
    Escolha uma solução do seu trabalho e liste, em duas colunas, as pessoas que a usam e os sistemas com os quais ela troca informação. Para cada item, escreva um verbo que descreva a relação. Essa lista é o rascunho do diagrama de contexto da sua solução, no mesmo formato dos exercícios [1](exercicios.md#1-diagrama-de-contexto-da-jornada-de-uma-reclamacao) e [2](exercicios.md#2-diagrama-de-contexto-da-contratacao-de-banda-larga).

**Próxima página:** [Exemplo arquitetural: a jornada de uma reclamação](exemplo-arquitetural.md)
