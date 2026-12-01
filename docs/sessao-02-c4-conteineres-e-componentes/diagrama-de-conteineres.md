# Diagrama de contêineres

O diagrama de contexto da sessão 1 mostra o sistema como uma única caixa, cercada pelas pessoas e pelos sistemas com que ele conversa. Esta página abre essa caixa no segundo nível do C4, o diagrama de contêineres, que mostra as aplicações e os armazenamentos de dados que formam o sistema, a tecnologia de cada um e a forma como eles trocam informação.

## Do contexto aos contêineres

O diagrama de contêineres é uma aproximação do diagrama de contexto: a caixa do sistema em escopo vira uma fronteira tracejada, e dentro dela aparecem as partes que precisam estar em execução para o sistema funcionar ([Brown, c4model.com](../referencia/bibliografia.md#brown-c4-model)). As pessoas e os sistemas externos continuam no desenho, agora ligados ao contêiner que de fato usam ou chamam, e o leitor reconhece a mesma história contada com mais detalhe.

![A caixa do sistema em escopo do diagrama de contexto ampliada numa fronteira tracejada com aplicações, banco de dados e fila dentro dela, e as mesmas pessoas e sistemas externos ao redor.](../assets/images/s2-c4-zoom-contexto-conteineres.svg)

O livro do autor do C4 descreve o diagrama pela intenção, pelo escopo, pelo conteúdo e pelo público, e é essa a ordem usada nesta página ([Brown, 2026](../referencia/bibliografia.md#brown-2026-livro-c4)). A intenção é responder que aplicações e bancos de dados formam o sistema, que tecnologia cada um usa e como eles se comunicam. O escopo é um único sistema de software, e o público principal são as pessoas técnicas: arquitetos, desenvolvedores, operação e suporte.

## Contêiner no sentido do C4

No C4, contêiner é uma aplicação ou um armazenamento de dados que roda ou guarda dados por conta própria e que pode ser implantado separadamente ([Brown, c4model.com](../referencia/bibliografia.md#brown-c4-model)). O termo não se refere ao Docker: uma aplicação de página única que roda no navegador, uma API num servidor, um processo agendado, um banco de dados relacional e uma fila de mensagens são todos contêineres, estejam ou não empacotados numa imagem de contêiner.

| Exemplo | Contêiner no C4? | Motivo |
|---|---|---|
| Aplicação de página única no navegador | Sim | Código que executa por conta própria, no computador do usuário |
| API em Java com Spring Boot | Sim | Processo implantado e executado separadamente |
| Processo agendado que lê uma fila | Sim | Processo próprio, mesmo sem tela nem API |
| Banco de dados PostgreSQL do sistema | Sim | Armazenamento de dados do próprio sistema |
| Fila de mensagens usada só por este sistema | Sim | Armazenamento de mensagens do próprio sistema |
| Módulo de cálculo dentro da API | Não | É código da API; aparece como componente no nível 3 |
| Servidor, máquina virtual ou cluster | Não | É infraestrutura; aparece no diagrama de implantação |
| Sistema de outra equipe que a API chama | Não | Continua sendo sistema externo, fora da fronteira |

![Cartões com exemplos de contêineres válidos à esquerda e de elementos que ficam em outro diagrama à direita, como módulo interno, servidor e sistema de outra equipe.](../assets/images/s2-conteiner-o-que-conta.svg)

!!! question "Antes de continuar"
    Na solução que você descreveu no exercício 1 ou 2 da sessão 1, o banco de dados é compartilhado com outra equipe ou pertence só ao seu sistema? Decida antes de seguir. Se a outra equipe também o mantém e o usa, ele fica fora da fronteira e aparece como sistema externo; se é só do seu sistema, ele é um contêiner.

## Elementos e notação do nível 2

O diagrama de contêineres reúne quatro tipos de elemento: as pessoas e os sistemas externos que já estavam no contexto, os contêineres e a fronteira do sistema em escopo. Cada contêiner traz três informações, e cada seta traz duas ([Brown, c4model.com](../referencia/bibliografia.md#brown-c4-model)):

| Elemento | O que o diagrama mostra | Exemplo |
|---|---|---|
| Contêiner | Nome, tecnologia principal e uma frase de responsabilidade | "API de Casos [Java e Spring Boot]: distribui os casos e controla os prazos" |
| Armazenamento de dados | A mesma informação, com a forma de cilindro | "Banco de Casos [PostgreSQL]: guarda casos, prazos e respostas" |
| Seta | Verbo que descreve a relação e a tecnologia ou o protocolo | "lê e grava casos em [SQL]" |
| Fronteira | Linha tracejada com o nome do sistema em escopo | "Sistema de Coordenação de Reclamações" |

A tecnologia aparece no nível 2 porque é nele que a equipe técnica decide e discute linguagem, banco, protocolo e forma de comunicação, informações que o nível 1 deixou de fora de propósito. Setas que saem de um contêiner para um sistema externo também levam o protocolo, porque o contrato da integração passa a ser visível nesse nível.

## Decisões que o diagrama registra

Um diagrama de contêineres bem feito registra decisões que outra equipe consegue conferir depois. A separação entre uma API e um processo que lê uma fila, por exemplo, mostra que uma integração foi tirada do caminho da resposta ao usuário, e a seta com o protocolo diz se a comunicação é síncrona, como uma chamada HTTP, ou assíncrona, como uma mensagem numa fila ([Hohpe e Woolf, 2003](../referencia/bibliografia.md#hohpe-woolf-2003-eip)).

Os cuidados mais comuns ao desenhar o nível 2 se repetem de equipe para equipe:

- Contêiner sem tecnologia, que obriga o leitor a perguntar se a caixa é uma API, um processo agendado ou uma tela.
- Infraestrutura no lugar de contêiner, como balanceador, servidor ou cluster, que pertencem ao diagrama de implantação.
- Pessoa ligada direto à API, quando ela usa uma tela ou um aplicativo que ainda não foi desenhado.
- Sistema externo desaparecido, porque no nível 2 a seta precisa sair do contêiner que de fato faz a chamada.

O [exemplo arquitetural](exemplo-arquitetural.md) aplica esses elementos ao Sistema de Coordenação de Reclamações da sessão 1, montando o diagrama em passos.

!!! tip "Aplique agora"
    Pegue o diagrama de contexto que você desenhou no exercício 1 ou 2 da sessão 1 e liste, numa tabela de três colunas, os contêineres que você imagina dentro da caixa do sistema, a tecnologia de cada um e uma frase de responsabilidade. Essa lista prepara o [exercício 1](exercicios.md#1-diagrama-de-conteineres-do-sistema-de-contratacao) desta sessão.

**Próxima página:** [Exemplo arquitetural: os contêineres do tratamento de reclamações](exemplo-arquitetural.md)
