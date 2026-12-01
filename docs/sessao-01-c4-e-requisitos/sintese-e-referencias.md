# Síntese e referências

Esta página reúne as ideias da sessão 1, uma lista para conferir antes de encerrar o encontro e as referências usadas. Os seis cenários do [exercício 3](exercicios.md#3-requisitos-de-qualidade-no-formato-do-qaw) e o diagrama de contexto do [exercício 1](exercicios.md#1-diagrama-de-contexto-da-jornada-de-uma-reclamacao) ou do [exercício 2](exercicios.md#2-diagrama-de-contexto-da-contratacao-de-banda-larga) são o ponto de partida da sessão 2.

## 6 ideias essenciais

1. **A descrição do problema vem antes da solução.** Requisitos falam do mundo onde o problema está, e a especificação descreve a máquina que vai atuar nesse mundo; misturar os dois fecha alternativas antes de o problema estar claro ([Jackson, 2001](../referencia/bibliografia.md#jackson-2001-problem-frames)).
2. **O diagrama de contexto mostra o sistema como uma única caixa.** Ele traz pessoas, o sistema em escopo, sistemas externos e relacionamentos rotulados, e deixa banco de dados, API e fila para o nível 2 ([Brown, c4model.com](../referencia/bibliografia.md#brown-c4-model)).
3. **Título, legenda e rótulos tornam o diagrama legível para quem não o desenhou.** Toda seta tem direção e um rótulo com verbo, e a legenda explica cores e formas ([Brown, c4model.com](../referencia/bibliografia.md#brown-c4-model)).
4. **A fronteira do sistema segue o que a equipe constrói, implanta e opera.** Sistemas da mesma empresa mantidos por outras equipes aparecem como sistemas externos ([Brown, c4model.com](../referencia/bibliografia.md#brown-c4-model)).
5. **O FURPS+ separa funcionalidade, atributos de qualidade e restrições.** Atributos que admitem mais de uma categoria, como escalabilidade e interoperabilidade, recebem uma categoria escolhida e registrada no documento ([Eeles, 2005](../referencia/bibliografia.md#eeles-2005-furps-plus)).
6. **Um atributo de qualidade só pode ser verificado quando vira cenário com medida.** As seis partes do cenário (fonte do estímulo, estímulo, artefato, ambiente, resposta e medida da resposta) transformam adjetivos em testes ([Bass, Clements e Kazman, 2021](../referencia/bibliografia.md#bass-2021-saip); [Barbacci et al., 2003](../referencia/bibliografia.md#barbacci-2003-qaw)).

## Checklist antes de encerrar a sessão

- [ ] Consigo reescrever uma frase de solução como a dificuldade de negócio que ela tenta resolver.
- [ ] Meu diagrama de contexto tem uma única caixa para o sistema em escopo.
- [ ] Toda seta do diagrama tem direção e rótulo com verbo.
- [ ] O diagrama tem título e legenda.
- [ ] Cada cenário de qualidade tem as seis partes e uma medida com número e unidade.
- [ ] Sei o que preciso trazer para a sessão 2: o `.drawio` do exercício 1 ou 2 com a imagem exportada e os seis cenários do exercício 3, um por categoria do FURPS+.

## Autoavaliação

1. Consigo explicar a alguém de negócio, só com o meu diagrama de contexto, quem usa a solução que mantenho e com quais sistemas ela conversa?
2. Quando aparece um banco de dados ou uma fila no meu diagrama de contexto, sei em que nível do C4 esse elemento deve ficar?
3. Sei em que categoria do FURPS+ coloco segurança, escalabilidade e testabilidade, e por quê?
4. Consigo descrever o teste que provaria que a minha solução atende a cada um dos meus cenários de qualidade?
5. Que cenário da minha solução tem a maior prioridade para o negócio, e que dificuldade técnica ele traz?

## Referências

- [Barbacci et al. (2003), *Quality Attribute Workshops (QAWs), Third Edition*](../referencia/bibliografia.md#barbacci-2003-qaw). Relatório técnico do SEI com o método QAW. <https://www.sei.cmu.edu/library/quality-attribute-workshops-qaws-third-edition/>
- [Bass, Clements e Kazman (2021), *Software Architecture in Practice*, 4ª edição](../referencia/bibliografia.md#bass-2021-saip). Formato do cenário em seis partes. <https://www.sei.cmu.edu/library/software-architecture-in-practice-fourth-edition/>
- [Brown (2018), *The C4 Model for Software Architecture*](../referencia/bibliografia.md#brown-2018-infoq). Apresentação do modelo pelo autor. <https://www.infoq.com/articles/C4-architecture-model/>
- [Brown, *The C4 model for visualising software architecture*](../referencia/bibliografia.md#brown-c4-model). Site oficial, com as páginas de contexto, abstrações e notação. <https://c4model.com/>
- [draw.io, *C4 models and diagrams*](../referencia/bibliografia.md#drawio-c4). Biblioteca de formas C4 no draw.io. <https://www.drawio.com/docs/diagram-types/c4-modelling/>
- [Eeles (2005), *Capturing Architectural Requirements*](../referencia/bibliografia.md#eeles-2005-furps-plus). FURPS+ aplicado a requisitos de arquitetura. <https://web.archive.org/web/20071013125253/http://www.ibm.com:80/developerworks/rational/library/4706.html>
- [Grady (1992), *Practical Software Metrics*](../referencia/bibliografia.md#grady-1992-furps). Origem do FURPS. <https://archive.org/details/practicalsoftwar00grad>
- [ISO/IEC 25010, modelo de qualidade de produto](../referencia/bibliografia.md#iso-25010). Vocabulário de atributos de qualidade. <https://iso25000.com/en/iso-25000-standards/iso-25010>
- [Jackson (2001), *Problem Frames*](../referencia/bibliografia.md#jackson-2001-problem-frames). Separação entre problema e solução. <https://www.informit.com/store/problem-frames-analysing-and-structuring-software-development-9780201596274>
