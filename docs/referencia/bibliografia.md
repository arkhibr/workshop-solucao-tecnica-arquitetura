# Bibliografia

Esta página reúne as fontes que o workshop pode citar. Cada entrada traz autor, título, ano, o link que a confirma e as sessões que a usam. As páginas das sessões remetem à âncora da entrada, e uma fonte só entra no material depois de constar aqui. A preferência é por fonte primária: documentação oficial, especificação técnica, relatório técnico e livro ou artigo original. Os links foram conferidos em 30 de novembro de 2026.

## Índice Alfabético

| Fonte | Tema | Sessões |
|---|---|---|
| [Barbacci et al. (2003), *Quality Attribute Workshops (QAWs)*](#barbacci-2003-qaw) | QAW | [S1](../sessao-01-c4-e-requisitos/index.md) |
| [Bass, Clements e Kazman (2021), *Software Architecture in Practice*](#bass-2021-saip) | Cenários de atributos de qualidade | [S1](../sessao-01-c4-e-requisitos/index.md), [S2](../sessao-02-c4-conteineres-e-componentes/index.md) |
| [Brown (2018), *The C4 Model for Software Architecture*](#brown-2018-infoq) | Modelo C4 | [S1](../sessao-01-c4-e-requisitos/index.md), [S2](../sessao-02-c4-conteineres-e-componentes/index.md) |
| [Brown, *The C4 model for visualising software architecture*](#brown-c4-model) | Modelo C4 | [S1](../sessao-01-c4-e-requisitos/index.md), [S2](../sessao-02-c4-conteineres-e-componentes/index.md) |
| [draw.io, *C4 models and diagrams*](#drawio-c4) | draw.io | [S1](../sessao-01-c4-e-requisitos/index.md), [S2](../sessao-02-c4-conteineres-e-componentes/index.md) |
| [draw.io, documentação oficial](#drawio-docs) | draw.io | [S1](../sessao-01-c4-e-requisitos/index.md), [S2](../sessao-02-c4-conteineres-e-componentes/index.md) |
| [Eeles (2005), *Capturing Architectural Requirements*](#eeles-2005-furps-plus) | FURPS+ | [S1](../sessao-01-c4-e-requisitos/index.md) |
| [Grady (1992), *Practical Software Metrics*](#grady-1992-furps) | FURPS | [S1](../sessao-01-c4-e-requisitos/index.md) |
| [ISO/IEC 25010, modelo de qualidade de produto](#iso-25010) | Atributos de qualidade | [S1](../sessao-01-c4-e-requisitos/index.md) |
| [Jackson (2001), *Problem Frames*](#jackson-2001-problem-frames) | Espaço do problema e espaço da solução | [S1](../sessao-01-c4-e-requisitos/index.md) |

<a id="barbacci-2003-qaw"></a>

### Barbacci et al. (2003) — Quality Attribute Workshops (QAWs), Third Edition

- **Autores:** Mario R. Barbacci, Robert Ellison, Anthony J. Lattanze, Judith A. Stafford, Charles B. Weinstock e William G. Wood.
- **Publicação:** relatório técnico CMU/SEI-2003-TR-016, Software Engineering Institute, Carnegie Mellon University, 2003.
- **Link oficial:** <https://www.sei.cmu.edu/library/quality-attribute-workshops-qaws-third-edition/>
- **Uso no workshop:** descrição original do método QAW, com as etapas do encontro entre partes interessadas, o levantamento e a priorização de cenários de atributos de qualidade e o refinamento dos cenários mais votados.
- **Sessões:** [S1](../sessao-01-c4-e-requisitos/index.md), no bloco de organização de requisitos.

<a id="bass-2021-saip"></a>

### Bass, Clements e Kazman (2021) — Software Architecture in Practice, 4th Edition

- **Autores:** Len Bass, Paul Clements e Rick Kazman.
- **Publicação:** Addison-Wesley (série SEI), 4ª edição, 2021.
- **Link oficial:** <https://www.sei.cmu.edu/library/software-architecture-in-practice-fourth-edition/>
- **Uso no workshop:** definição de atributo de qualidade e formato do cenário em seis partes (fonte do estímulo, estímulo, artefato, ambiente, resposta e medida da resposta), além dos capítulos sobre disponibilidade, integrabilidade, modificabilidade, desempenho, segurança, testabilidade e usabilidade.
- **Sessões:** [S1](../sessao-01-c4-e-requisitos/index.md), nos cenários de qualidade; [S2](../sessao-02-c4-conteineres-e-componentes/index.md), nas táticas que ligam os atributos aos mecanismos técnicos.

<a id="brown-2018-infoq"></a>

### Brown (2018) — The C4 Model for Software Architecture

- **Autor:** Simon Brown.
- **Publicação:** artigo na InfoQ, 25 de junho de 2018.
- **Link oficial:** <https://www.infoq.com/articles/C4-architecture-model/>
- **Uso no workshop:** apresentação do modelo C4 pelo próprio autor, com a motivação (diagramas de arquitetura ambíguos) e os quatro níveis de zoom: contexto, contêineres, componentes e código.
- **Sessões:** [S1](../sessao-01-c4-e-requisitos/index.md) e [S2](../sessao-02-c4-conteineres-e-componentes/index.md).

<a id="brown-c4-model"></a>

### Brown — The C4 model for visualising software architecture

- **Autor:** Simon Brown.
- **Publicação:** site oficial do modelo C4, mantido pelo autor e consultado em 30 de novembro de 2026.
- **Link oficial:** <https://c4model.com/>
- **Páginas citadas:**
    - Diagrama de contexto do sistema (nível 1): <https://c4model.com/diagrams/system-context>
    - Abstrações (pessoa, sistema de software, contêiner, componente): <https://c4model.com/abstractions>
    - Notação recomendada: <https://c4model.com/diagrams/notation>
- **Uso no workshop:** referência normativa para os elementos, o escopo de cada nível e as regras de notação (título, legenda, rótulo nas relações) que os diagramas do workshop seguem.
- **Sessões:** [S1](../sessao-01-c4-e-requisitos/index.md), no nível 1; [S2](../sessao-02-c4-conteineres-e-componentes/index.md), nos níveis 2 e 3.

<a id="drawio-c4"></a>

### draw.io — C4 models and diagrams

- **Autor:** JGraph Ltd., mantenedora do draw.io.
- **Publicação:** documentação oficial do draw.io, consultada em 30 de novembro de 2026.
- **Link oficial:** <https://www.drawio.com/docs/diagram-types/c4-modelling/>
- **Uso no workshop:** biblioteca de formas C4 do draw.io e passo a passo para montar diagramas de contexto, contêineres e componentes.
- **Sessões:** [S1](../sessao-01-c4-e-requisitos/index.md), na oficina e no exercício de Criar; [S2](../sessao-02-c4-conteineres-e-componentes/index.md).

<a id="drawio-docs"></a>

### draw.io — documentação oficial

- **Autor:** JGraph Ltd.
- **Publicação:** documentação oficial do draw.io, consultada em 30 de novembro de 2026.
- **Link oficial:** <https://www.drawio.com/docs/>
- **Links relacionados:**
    - Aplicação no navegador, sem instalação: <https://app.diagrams.net/>
    - Versão para computador (Windows, macOS e Linux): <https://github.com/jgraph/drawio-desktop/releases>
- **Uso no workshop:** uso da ferramenta (criar, salvar e exportar diagramas em SVG ou PNG) e opções de instalação para os participantes.
- **Sessões:** [S1](../sessao-01-c4-e-requisitos/index.md) e [S2](../sessao-02-c4-conteineres-e-componentes/index.md).

<a id="eeles-2005-furps-plus"></a>

### Eeles (2005) — Capturing Architectural Requirements

- **Autor:** Peter Eeles.
- **Publicação:** artigo no IBM developerWorks (Rational), 2005. O endereço original foi desativado pela IBM; o link aponta para a cópia preservada no Internet Archive.
- **Link:** <https://web.archive.org/web/20071013125253/http://www.ibm.com:80/developerworks/rational/library/4706.html>
- **Uso no workshop:** descrição do FURPS+, com as categorias de Grady (funcionalidade, usabilidade, confiabilidade, desempenho e suportabilidade) e o "+" para restrições de projeto, implementação, interface e requisitos físicos, aplicadas a requisitos de arquitetura.
- **Sessões:** [S1](../sessao-01-c4-e-requisitos/index.md), no bloco de organização de requisitos.

<a id="grady-1992-furps"></a>

### Grady (1992) — Practical Software Metrics for Project Management and Process Improvement

- **Autor:** Robert B. Grady.
- **Publicação:** Prentice Hall, 1992. ISBN 0-13-720384-5.
- **Link:** <https://archive.org/details/practicalsoftwar00grad> (registro e exemplar digitalizado no Internet Archive, para empréstimo)
- **Uso no workshop:** origem do FURPS, a classificação de requisitos e atributos de qualidade criada por Grady na Hewlett-Packard.
- **Sessões:** [S1](../sessao-01-c4-e-requisitos/index.md), no bloco de organização de requisitos.

<a id="iso-25010"></a>

### ISO/IEC 25010 — modelo de qualidade de produto

- **Autor:** International Organization for Standardization e International Electrotechnical Commission (ISO/IEC JTC 1/SC 7).
- **Publicação:** norma ISO/IEC 25010, *Systems and software engineering — Systems and software Quality Requirements and Evaluation (SQuaRE) — Product quality model*. A página da ISO recusa verificação automática de links; o link abaixo é o portal informativo da família ISO/IEC 25000, que reproduz as características e subcaracterísticas do modelo.
- **Link:** <https://iso25000.com/en/iso-25000-standards/iso-25010>
- **Uso no workshop:** vocabulário de referência para os atributos de qualidade da agenda (interoperabilidade, usabilidade, desempenho, segurança, tolerância a falhas, manutenibilidade e testabilidade), como complemento ao FURPS+ e ao QAW.
- **Sessões:** [S1](../sessao-01-c4-e-requisitos/index.md), no bloco de organização de requisitos.

<a id="jackson-2001-problem-frames"></a>

### Jackson (2001) — Problem Frames: Analysing and Structuring Software Development Problems

- **Autor:** Michael Jackson.
- **Publicação:** Addison-Wesley, 2001. ISBN 978-0-201-59627-4.
- **Link oficial:** <https://www.informit.com/store/problem-frames-analysing-and-structuring-software-development-9780201596274> (página da editora)
- **Uso no workshop:** base para separar o problema, que está no mundo e é descrito pelos requisitos, da máquina que o resolve, descrita pela especificação. Essa distinção sustenta o bloco sobre espaço do problema e espaço da solução.
- **Sessões:** [S1](../sessao-01-c4-e-requisitos/index.md), no bloco de espaço do problema e espaço da solução.
