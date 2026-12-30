# Do cenário ao diagrama

A S2 ligou cada cenário de qualidade a um mecanismo técnico e registrou esse mecanismo na descrição de um contêiner ou de um componente. Esta página retoma a diferença entre tática e mecanismo e mostra em qual dos quatro diagramas desta sessão cada tática aparece, com que marca e com qual número que a define.

## Tática e mecanismo

Scott e Kazman definem tática como uma decisão de projeto que influencia o controle da resposta de um único atributo de qualidade, e lembram que toda decisão de projeto tem efeitos colaterais, como custo e impacto no desempenho ([Scott e Kazman, 2009, seção 1, p. 2](../referencia/bibliografia.md#scott-kazman-2009-disponibilidade)). Neste workshop, como na [página de mecanismos da S2](../sessao-02-c4-conteineres-e-componentes/mecanismos-tecnicos.md), o mecanismo é a forma concreta que a tática assume na solução, como uma biblioteca de resiliência, uma fila de mensagens ou um gateway de API.

![Quatro cartões numerados ligados por setas: cenário de qualidade da S1, tática como decisão de projeto, mecanismo como forma concreta da S2 e diagrama onde a tática aparece, na S4. Abaixo, uma faixa com os quatro diagramas da sessão e o que cada um mostra: contêineres, componentes, implantação e dinâmico.](../assets/images/s4-cenario-tatica-diagrama.svg)

Na leitura das fichas, um mesmo mecanismo pode servir a duas táticas: a fila guarda o pedido enquanto o CRM está fora do ar, que é uma tática de confiabilidade, e também deixa o coordenador seguir sem esperar a gerência de rede, que é uma tática de desempenho. O diagrama é o mesmo nos dois casos, e a etiqueta diz qual decisão a fila representa.

## Em que diagrama a tática aparece

Cada tática aparece no diagrama que mostra o elemento que ela muda, e a tabela abaixo resume os quatro diagramas usados nesta sessão, com exemplos tirados das fichas.

| Diagrama | O que a tática muda | Exemplos nas fichas |
|---|---|---|
| Contêineres (nível 2) | Entra um contêiner novo, ou um sistema externo passa a participar | Fila, gateway de API, provedor de identidade, trilha de auditoria |
| Componentes (nível 3) | Muda a descrição de um componente, ou entra um componente novo | Tempo limite, repetição, cache, limite de requisições, autorização por perfil |
| Implantação | Mudam os nós, o número de cópias ou a ligação entre zonas | Réplicas, failover, gateway na DMZ |
| Dinâmico | Muda a ordem das chamadas num cenário de falha ou de pico | Disjuntor aberto, consulta pendente refeita depois |

Os diagramas desta sessão são recortes: mostram só os elementos que a tática toca, com os mesmos nomes e tecnologias dos diagramas completos das sessões anteriores. O recorte deixa a letra legível e a mudança visível, e o diagrama completo continua sendo a referência da solução.

!!! question "Antes de continuar"
    O tempo limite de 2 s da chamada ao CRM cria uma caixa nova no diagrama de contêineres? Decida antes de seguir. Ele não cria caixa, porque fica no componente que faz a chamada. Por isso aparece no diagrama de componentes, na descrição do adaptador e na tecnologia da seta, como `[JSON/HTTPS, limite de 2 s]`.

## A etiqueta de tática

Os elementos do modelo C4 são pessoa, sistema de software, contêiner e componente, além dos nós do diagrama de implantação ([Brown, c4model.com](../referencia/bibliografia.md#brown-c4-model)), e nenhum deles representa uma tática. Para que o leitor encontre cada decisão sem ler todas as descrições, os diagramas desta sessão usam uma etiqueta verde de borda tracejada, ao lado do elemento onde a tática fica. A etiqueta é convenção deste workshop, e a legenda de cada diagrama completo diz isso.

A etiqueta segue três regras:

- Traz o nome da tática e o número que a define, como "desiste depois de 2 s" ou "até 60 configurações por minuto".
- Fica ao lado do componente, do contêiner ou do nó que executa a tática, fora das setas.
- Acompanha o elemento novo que a tática cria. Se a tática cria uma fila, a fila entra como contêiner, e a etiqueta explica por que ela existe.

A seta vermelha tracejada do diagrama dinâmico, que marca a chamada que falha no cenário, também é convenção do workshop e aparece na legenda de cada diagrama dinâmico da S4.

## Campos de cada ficha

As 13 fichas das páginas de [confiabilidade](taticas-de-confiabilidade.md), [desempenho](taticas-de-desempenho.md) e [segurança](taticas-de-seguranca.md) seguem o mesmo formato, para servir de consulta depois da aula:

| Campo | O que responde |
|---|---|
| Problema | Que dor a tática resolve, num dos três casos do workshop |
| Cenário de qualidade | As seis partes do QAW, como na S1 |
| Nível do C4 | Em que diagrama a tática aparece e com que marca |
| Mecanismo comum | A forma concreta mais usada, sem produto obrigatório |
| Efeito colateral | O que piora quando a tática entra |
| Quando não usar | A situação em que a tática atrapalha mais do que ajuda |
| Diagrama antes e depois | O recorte do caso sem a tática e com ela |

Suportabilidade, usabilidade e restrições ficam fora desta sessão. Os mecanismos desses grupos, como porta e adaptador, observabilidade e validação na interface, estão na [página de mecanismos da S2](../sessao-02-c4-conteineres-e-componentes/mecanismos-tecnicos.md#os-nove-mecanismos-desta-sessao).

!!! tip "Aplique agora"
    Escolha um cenário de qualidade que você escreveu no exercício 3 da S1 e preencha uma linha da tabela "Em que diagrama a tática aparece" para ele: a tática, o diagrama e o elemento que muda.

**Próxima página:** [Diagrama dinâmico](diagrama-dinamico.md)
