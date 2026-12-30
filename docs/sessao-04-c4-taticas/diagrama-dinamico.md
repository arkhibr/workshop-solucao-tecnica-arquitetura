# Diagrama dinâmico

Os diagramas de contêineres, de componentes e de implantação mostram a estrutura da solução, que vale para qualquer cenário. Algumas táticas, como o disjuntor e a repetição, só fazem sentido quando o leitor vê a ordem das chamadas durante uma falha. Esta página apresenta o diagrama dinâmico do C4, que mostra essa ordem.

## Definição e escopo

Segundo o site do modelo C4, o diagrama dinâmico mostra como os elementos do modelo estático colaboram em tempo de execução para realizar uma história de usuário, um caso de uso ou uma funcionalidade ([Brown, c4model.com](../referencia/bibliografia.md#brown-c4-model-dinamico)). A notação vem do diagrama de comunicação da UML: os elementos ficam livres na página, e as interações são numeradas para indicar a ordem.

![Duas zonas com os mesmos três elementos, Serviço, Adaptador e Sistema externo. À esquerda, o diagrama estático, com setas sem número. À direita, o diagrama dinâmico da falha do sistema externo, com a seta 1 do Serviço ao Adaptador, a seta 2 do Adaptador ao Sistema externo em vermelho tracejado e a seta 3 de volta ao Serviço. Abaixo, três notas: mesmos elementos e nomes, número na seta diz a ordem e um diagrama por cenário.](../assets/images/s4-estatico-e-dinamico.svg)

O site do C4 define o escopo, os elementos e o público do diagrama ([Brown, c4model.com](../referencia/bibliografia.md#brown-c4-model-dinamico)):

| Aspecto | O que o c4model.com diz |
|---|---|
| Escopo | Uma funcionalidade, história ou caso de uso específico |
| Elementos | À escolha da equipe: sistemas de software, contêineres ou componentes em interação |
| Público | Pessoas técnicas e não técnicas, de dentro e de fora da equipe |
| Uso | Com parcimônia, para padrões interessantes ou recorrentes e para funcionalidades com interações complicadas |
| Estilos | Colaboração, com elementos livres e setas numeradas, ou sequência, que mostra a mesma informação de outra forma |

Neste workshop, os diagramas dinâmicos usam o estilo de colaboração, porque ele mantém as caixas nas posições do diagrama de contêineres ou de componentes e o participante desenha com as mesmas formas do draw.io.

## Regras de desenho

Como o diagrama dinâmico reaproveita os elementos do modelo estático, as regras de desenho dos exemplos e das duas oficinas desta sessão partem do diagrama de contêineres ou de componentes:

1. O título diz o sistema e o cenário, como "diagrama dinâmico da falha do CRM".
2. Cada caixa existe no diagrama de contêineres ou de componentes, com o mesmo nome e a mesma tecnologia.
3. Cada seta leva o número da ordem, o verbo e, entre colchetes, a tecnologia, como `3. pede o protocolo ao`.
4. A mesma dupla de elementos pode ter duas setas, uma de ida e outra de volta, com números diferentes.
5. A chamada que falha fica em vermelho tracejado. Essa marca é convenção do workshop e aparece na legenda.
6. A etiqueta de tática pode aparecer no elemento que a executa, como no diagrama estático.

!!! question "Antes de continuar"
    O diagrama dinâmico da falha do CRM substitui o diagrama de componentes da API de Casos? Pense antes de seguir. Ele não substitui, porque mostra um único cenário. O diagrama de componentes continua dizendo do que a API é feita, e o dinâmico explica uma sequência que o estático não mostra.

## Cenários que pedem o diagrama dinâmico

Como o próprio c4model.com recomenda parcimônia, a equipe desenha o diagrama dinâmico só para os cenários em que a ordem das chamadas muda a decisão. Nesta sessão, a ordem das chamadas muda a decisão na falha de uma dependência, no trabalho adiado e no pico de carga, como resume a tabela abaixo.

| Situação | O que o dinâmico mostra | Onde aparece |
|---|---|---|
| Falha de uma dependência | Tentativas, tempo limite, disjuntor que abre e pedido guardado na fila | [Exemplo arquitetural](exemplo-arquitetural.md) e [exercício 1](exercicios.md#1-falha-do-inventario-de-rede-na-contratacao) |
| Trabalho adiado | O pedido respondido na hora e concluído depois, quando a dependência volta | Ficha do [disjuntor](taticas-de-confiabilidade.md#disjuntor) |
| Pico de carga | A fila que acumula e o adaptador que respeita o limite do fornecedor | [Estudo de caso](estudo-de-caso.md) |

!!! tip "Aplique agora"
    Escolha uma integração da sua solução que já falhou em produção e escreva, em linhas numeradas, as chamadas que acontecem do pedido do usuário até a resposta que ele recebe. Essa lista é o rascunho do diagrama dinâmico do exercício 4.

**Próxima página:** [Táticas de confiabilidade](taticas-de-confiabilidade.md)
