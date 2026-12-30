# S4 — Táticas de confiabilidade, desempenho e segurança nos diagramas do C4

> **Pergunta-guia:** Quando uma dependência cai ou a carga triplica, que desenho mostra à sua equipe o que a solução faz e onde fica cada decisão que a protege?

## Problema

Os cenários de qualidade da S1 dizem o que a solução precisa garantir, e a S2 ligou cada cenário a um mecanismo registrado na descrição das caixas. Na revisão de arquitetura, porém, as perguntas vão além do nome do mecanismo. Quanto tempo a chamada espera antes de desistir, quantas vezes ela tenta de novo, o que acontece com o pedido enquanto o sistema externo está fora do ar e quem pode reenviar uma configuração à rede são perguntas que ficam sem resposta no desenho. A equipe que opera a solução descobre essas respostas no código ou durante o incidente, e as decisões que dependem delas, como o número de réplicas ou o limite de chamadas a um fornecedor, ficam espalhadas entre pessoas e documentos.

## Objetivos de aprendizagem

Ao final desta sessão, o participante deve ser capaz de:

1. **Distinguir** tática e mecanismo e indicar em que diagrama do C4, de contêineres, de componentes, de implantação ou dinâmico, cada uma das 13 táticas da sessão aparece.
2. **Aplicar** a notação do diagrama dinâmico do C4 no draw.io para mostrar, com as chamadas numeradas em ordem, o comportamento de um sistema durante a falha de uma dependência.
3. **Analisar** um pedido de pico de carga e de controle de acesso para escolher táticas de desempenho e de segurança e marcá-las nos diagramas de componentes e de implantação.
4. **Avaliar** o conflito entre duas táticas, como repetição e limite de requisições, e registrar o efeito colateral de cada escolha.
5. **Criar** os diagramas de contexto, de contêineres, de componentes, de implantação e um diagrama dinâmico de uma solução do próprio trabalho, com três táticas e o registro de uma decisão arquitetural.

## Roteiro da sessão

A sessão alterna teoria e prática em quatro blocos iguais. Cada prática resolve o exercício de mesmo número com o modelo `.drawio` da oficina correspondente, e as fichas de táticas ficam no site para consulta depois da aula.

| # | Página | Bloco | Tempo | Resultado esperado |
|---|---|---|---|---|
| 1 | [Do cenário ao diagrama](do-cenario-ao-diagrama.md), [Diagrama dinâmico](diagrama-dinamico.md), [Táticas de confiabilidade](taticas-de-confiabilidade.md) e [Exemplo arquitetural](exemplo-arquitetural.md) | Teoria: confiabilidade e diagrama dinâmico | 30 min | Participante distingue tática e mecanismo, lê um diagrama dinâmico e acompanha a falha do CRM no exemplo montado em passos |
| 2 | [Oficina: a falha de uma dependência](oficina-de-ferramentas.md) | Prática: diagrama dinâmico de uma falha | 30 min | Duplas resolvem o [exercício 1](exercicios.md#1-falha-do-inventario-de-rede-na-contratacao) a partir do modelo `.drawio` distribuído |
| 3 | [Táticas de desempenho](taticas-de-desempenho.md), [Táticas de segurança](taticas-de-seguranca.md) e [Estudo de caso](estudo-de-caso.md) | Teoria: desempenho, segurança e conflitos | 30 min | Participante lê as fichas dos dois grupos e discute, no estudo de caso, os conflitos entre táticas na campanha de vendas |
| 4 | [Oficina: carga e acesso](oficina-de-carga-e-acesso.md) | Prática: táticas nos componentes e na implantação | 30 min | Duplas resolvem o [exercício 2](exercicios.md#2-pico-de-carga-e-controle-de-acesso-na-contratacao) e combinam a solução do [exercício 4](exercicios.md#4-uma-solucao-do-seu-trabalho-com-taticas) |
| | [Exercícios](exercicios.md) e [Síntese e referências](sintese-e-referencias.md) | Depois da aula | fora da soma | O exercício 3 liga pedidos do patrocinador a táticas, o exercício 4 fecha o workshop, e a síntese reúne as ideias essenciais da sessão |
| | | | **120 min** | |

## Como conduzir

- Abra a teoria 1 pela pergunta "o que acontece quando o CRM cai?". O grupo já registrou o mecanismo na descrição do contêiner na S2, e esta sessão mostra em que diagrama cada decisão aparece e com que número.
- As 13 fichas são material de consulta. Na aula, apresente tempo limite, disjuntor e fila na teoria 1, e cache, limite de requisições, autorização por perfil e trilha de auditoria na teoria 2. As demais ficam para leitura depois da aula.
- O diagrama dinâmico é notação nova. Mostre a figura da página [Diagrama dinâmico](diagrama-dinamico.md) antes do exemplo e insista que os elementos são os mesmos do modelo estático, com os mesmos nomes.
- A etiqueta verde de tática é convenção deste workshop. Se alguém perguntar pela notação oficial, explique que o C4 não tem marca para tática e que a etiqueta substitui a anotação solta na descrição.
- Nas práticas, a dupla tem uma pessoa no draw.io e outra lendo o enunciado. Visite as salas, aponte a seta sem número ou a tática sem o valor que a define e deixe a dupla corrigir.
- A sessão não tem folga. Se uma prática atrasar, a dupla segue a entrega mínima da oficina e completa o exercício depois da aula. Não tire tempo do bloco seguinte.
- Na prática 2, combine com cada participante a solução do trabalho dele usada no exercício 4, que agora inclui as táticas e o diagrama dinâmico.
- Diagramas de sistemas reais dos participantes não são publicados. Nomes de servidores, endereços e regras reais de acesso ficam fora do material da aula.

**Próxima página:** [Do cenário ao diagrama](do-cenario-ao-diagrama.md)
