# Bibliografia

Esta página reúne as fontes que o workshop pode citar. Cada entrada traz autor, título, ano, o link que a confirma e as páginas que a citam. As páginas das sessões remetem à âncora da entrada, e uma fonte só entra no material depois de constar aqui. A preferência é por fonte primária: documentação oficial, especificação técnica, relatório técnico e livro ou artigo original. Os links foram conferidos em 1º de dezembro de 2026, na curadoria final de cada sessão. As fontes dos mecanismos técnicos da S2 cobrem a lista aprovada pelo solicitante no plano pedagógico. As fontes da S3 tratam do diagrama de implantação e dos quatro temas da sessão: Docker e Kubernetes, zonas de rede e ligação híbrida, disponibilidade e ambientes; os links novos foram conferidos em 23 de dezembro de 2026. As fontes da S4 tratam do diagrama dinâmico do C4 e das táticas de confiabilidade, desempenho e segurança. Como o texto do livro de Bass, Clements e Kazman não foi conferido, a S4 usa o relatório aberto de Scott e Kazman para a definição de tática e as táticas de disponibilidade, e catálogos abertos de padrões para as demais táticas. Os links da S4 foram conferidos em 30 de dezembro de 2026.

## Índice Alfabético

| Fonte | Tema | Páginas que citam |
|---|---|---|
| [Amazon, *Timeouts, retries, and backoff with jitter*](#amazon-timeouts-retries) | Tempo limite e repetição | S4: [Táticas de confiabilidade](../sessao-04-c4-taticas/taticas-de-confiabilidade.md), [Estudo de caso](../sessao-04-c4-taticas/estudo-de-caso.md), [Síntese e referências](../sessao-04-c4-taticas/sintese-e-referencias.md) |
| [Barbacci et al. (2003), *Quality Attribute Workshops (QAWs)*](#barbacci-2003-qaw) | QAW | S1: [Requisitos com FURPS+](../sessao-01-c4-e-requisitos/requisitos-furps.md), [Cenários de qualidade (QAW)](../sessao-01-c4-e-requisitos/cenarios-de-qualidade-qaw.md), [Síntese e referências](../sessao-01-c4-e-requisitos/sintese-e-referencias.md) |
| [Barker et al. (2020), NIST SP 800-77 Rev. 1 *Guide to IPsec VPNs*](#barker-2020-ipsec-vpn) | VPN entre redes | S3: [Zonas de rede e nuvem híbrida](../sessao-03-c4-implantacao/zonas-de-rede-e-nuvem-hibrida.md), [Síntese e referências](../sessao-03-c4-implantacao/sintese-e-referencias.md) |
| [Bass, Clements e Kazman (2021), *Software Architecture in Practice*](#bass-2021-saip) | Cenários de atributos de qualidade | S1: [Espaço do problema e espaço da solução](../sessao-01-c4-e-requisitos/espaco-do-problema-e-da-solucao.md), [Estudo de caso](../sessao-01-c4-e-requisitos/estudo-de-caso.md), [Cenários de qualidade (QAW)](../sessao-01-c4-e-requisitos/cenarios-de-qualidade-qaw.md), [Síntese e referências](../sessao-01-c4-e-requisitos/sintese-e-referencias.md); S2: [Mecanismos técnicos de arquitetura](../sessao-02-c4-conteineres-e-componentes/mecanismos-tecnicos.md), [Síntese e referências](../sessao-02-c4-conteineres-e-componentes/sintese-e-referencias.md) |
| [Brown (2018), *The C4 Model for Software Architecture*](#brown-2018-infoq) | Modelo C4 | S1: [Modelo C4: diagrama de contexto](../sessao-01-c4-e-requisitos/modelo-c4-contexto.md), [Exemplo arquitetural](../sessao-01-c4-e-requisitos/exemplo-arquitetural.md), [Síntese e referências](../sessao-01-c4-e-requisitos/sintese-e-referencias.md) |
| [Brown (2026), *The C4 Model*](#brown-2026-livro-c4) | Modelo C4, níveis 2 e 3 | S2: [Diagrama de contêineres](../sessao-02-c4-conteineres-e-componentes/diagrama-de-conteineres.md), [Diagrama de componentes](../sessao-02-c4-conteineres-e-componentes/diagrama-de-componentes.md), [Estudo de caso](../sessao-02-c4-conteineres-e-componentes/estudo-de-caso.md), [Síntese e referências](../sessao-02-c4-conteineres-e-componentes/sintese-e-referencias.md) |
| [Brown, *Dynamic diagram*](#brown-c4-model-dinamico) | Diagrama dinâmico do C4 | S4: [Diagrama dinâmico](../sessao-04-c4-taticas/diagrama-dinamico.md), [Síntese e referências](../sessao-04-c4-taticas/sintese-e-referencias.md) |
| [Brown, *The C4 model for visualising software architecture*](#brown-c4-model) | Modelo C4 | S1: [Espaço do problema e espaço da solução](../sessao-01-c4-e-requisitos/espaco-do-problema-e-da-solucao.md), [Modelo C4: diagrama de contexto](../sessao-01-c4-e-requisitos/modelo-c4-contexto.md), [Exemplo arquitetural](../sessao-01-c4-e-requisitos/exemplo-arquitetural.md), [Estudo de caso](../sessao-01-c4-e-requisitos/estudo-de-caso.md), [Síntese e referências](../sessao-01-c4-e-requisitos/sintese-e-referencias.md); S2: [Diagrama de contêineres](../sessao-02-c4-conteineres-e-componentes/diagrama-de-conteineres.md), [Exemplo arquitetural](../sessao-02-c4-conteineres-e-componentes/exemplo-arquitetural.md), [Oficina: contêineres no draw.io](../sessao-02-c4-conteineres-e-componentes/oficina-de-ferramentas.md), [Diagrama de componentes](../sessao-02-c4-conteineres-e-componentes/diagrama-de-componentes.md), [Oficina: componentes no draw.io](../sessao-02-c4-conteineres-e-componentes/oficina-de-componentes.md), [Síntese e referências](../sessao-02-c4-conteineres-e-componentes/sintese-e-referencias.md); S3: [Diagrama de implantação](../sessao-03-c4-implantacao/diagrama-de-implantacao.md), [Docker e Kubernetes no C4](../sessao-03-c4-implantacao/docker-e-kubernetes-no-c4.md), [Disponibilidade e ambientes](../sessao-03-c4-implantacao/disponibilidade-e-ambientes.md), [Síntese e referências](../sessao-03-c4-implantacao/sintese-e-referencias.md); S4: [Do cenário ao diagrama](../sessao-04-c4-taticas/do-cenario-ao-diagrama.md), [Síntese e referências](../sessao-04-c4-taticas/sintese-e-referencias.md) |
| [Cockburn (2005), *Hexagonal Architecture*](#cockburn-2005-hexagonal) | Isolamento de integrações (porta e adaptador) | S2: [Diagrama de componentes](../sessao-02-c4-conteineres-e-componentes/diagrama-de-componentes.md), [Estudo de caso](../sessao-02-c4-conteineres-e-componentes/estudo-de-caso.md), [Mecanismos técnicos de arquitetura](../sessao-02-c4-conteineres-e-componentes/mecanismos-tecnicos.md), [Síntese e referências](../sessao-02-c4-conteineres-e-componentes/sintese-e-referencias.md) |
| [Docker, *What is a container?*](#docker-container) | Contêiner Docker | S3: [Docker e Kubernetes no C4](../sessao-03-c4-implantacao/docker-e-kubernetes-no-c4.md), [Síntese e referências](../sessao-03-c4-implantacao/sintese-e-referencias.md) |
| [draw.io, *C4 models and diagrams*](#drawio-c4) | draw.io | S1: [Modelo C4: diagrama de contexto](../sessao-01-c4-e-requisitos/modelo-c4-contexto.md), [Oficina: C4 nível 1 no draw.io](../sessao-01-c4-e-requisitos/oficina-de-ferramentas.md), [Síntese e referências](../sessao-01-c4-e-requisitos/sintese-e-referencias.md); S2: [Oficina: contêineres no draw.io](../sessao-02-c4-conteineres-e-componentes/oficina-de-ferramentas.md); S3: [Oficina: implantação no draw.io](../sessao-03-c4-implantacao/oficina-de-ferramentas.md) |
| [draw.io, documentação oficial](#drawio-docs) | draw.io | S1: [Oficina: C4 nível 1 no draw.io](../sessao-01-c4-e-requisitos/oficina-de-ferramentas.md); S2: [Oficina: contêineres no draw.io](../sessao-02-c4-conteineres-e-componentes/oficina-de-ferramentas.md), [Oficina: componentes no draw.io](../sessao-02-c4-conteineres-e-componentes/oficina-de-componentes.md), [Oficina: mecanismos nos diagramas](../sessao-02-c4-conteineres-e-componentes/oficina-de-mecanismos.md); S3: [Oficina: implantação no draw.io](../sessao-03-c4-implantacao/oficina-de-ferramentas.md), [Oficina: o ambiente de produção](../sessao-03-c4-implantacao/oficina-de-producao.md); S4: [Oficina: a falha de uma dependência](../sessao-04-c4-taticas/oficina-de-ferramentas.md), [Oficina: carga e acesso](../sessao-04-c4-taticas/oficina-de-carga-e-acesso.md) |
| [Eeles (2005), *Capturing Architectural Requirements*](#eeles-2005-furps-plus) | FURPS+ | S1: [Exemplo arquitetural](../sessao-01-c4-e-requisitos/exemplo-arquitetural.md), [Requisitos com FURPS+](../sessao-01-c4-e-requisitos/requisitos-furps.md), [Síntese e referências](../sessao-01-c4-e-requisitos/sintese-e-referencias.md) |
| [Ferraiolo e Kuhn (1992), *Role-Based Access Controls*](#ferraiolo-kuhn-1992-rbac) | Autorização por perfil | S4: [Táticas de segurança](../sessao-04-c4-taticas/taticas-de-seguranca.md), [Síntese e referências](../sessao-04-c4-taticas/sintese-e-referencias.md) |
| [Fielding (2000), *Architectural Styles and the Design of Network-based Software Architectures*](#fielding-2000-rest) | Integração por API (REST) | S2: [Mecanismos técnicos de arquitetura](../sessao-02-c4-conteineres-e-componentes/mecanismos-tecnicos.md), [Síntese e referências](../sessao-02-c4-conteineres-e-componentes/sintese-e-referencias.md) |
| [Fielding, Nottingham e Reschke (2022), RFC 9111 *HTTP Caching*](#fielding-2022-rfc9111) | Cache | S2: [Mecanismos técnicos de arquitetura](../sessao-02-c4-conteineres-e-componentes/mecanismos-tecnicos.md), [Síntese e referências](../sessao-02-c4-conteineres-e-componentes/sintese-e-referencias.md); S4: [Táticas de desempenho](../sessao-04-c4-taticas/taticas-de-desempenho.md), [Síntese e referências](../sessao-04-c4-taticas/sintese-e-referencias.md) |
| [Fowler (2002), *Patterns of Enterprise Application Architecture*](#fowler-2002-poeaa) | Persistência e camadas | S2: [Mecanismos técnicos de arquitetura](../sessao-02-c4-conteineres-e-componentes/mecanismos-tecnicos.md), [Síntese e referências](../sessao-02-c4-conteineres-e-componentes/sintese-e-referencias.md) |
| [Fowler (2014), *CircuitBreaker*](#fowler-2014-circuit-breaker) | Tratamento de falhas | S2: [Mecanismos técnicos de arquitetura](../sessao-02-c4-conteineres-e-componentes/mecanismos-tecnicos.md), [Síntese e referências](../sessao-02-c4-conteineres-e-componentes/sintese-e-referencias.md); S4: [Táticas de confiabilidade](../sessao-04-c4-taticas/taticas-de-confiabilidade.md), [Síntese e referências](../sessao-04-c4-taticas/sintese-e-referencias.md) |
| [Grady (1992), *Practical Software Metrics*](#grady-1992-furps) | FURPS e FURPS+ | S1: [Requisitos com FURPS+](../sessao-01-c4-e-requisitos/requisitos-furps.md), [Síntese e referências](../sessao-01-c4-e-requisitos/sintese-e-referencias.md) |
| [Hardt (2012), RFC 6749 *The OAuth 2.0 Authorization Framework*](#hardt-2012-oauth2) | Autenticação e autorização | S2: [Mecanismos técnicos de arquitetura](../sessao-02-c4-conteineres-e-componentes/mecanismos-tecnicos.md), [Síntese e referências](../sessao-02-c4-conteineres-e-componentes/sintese-e-referencias.md); S4: [Táticas de segurança](../sessao-04-c4-taticas/taticas-de-seguranca.md), [Síntese e referências](../sessao-04-c4-taticas/sintese-e-referencias.md) |
| [Hohpe e Woolf (2003), *Enterprise Integration Patterns*](#hohpe-woolf-2003-eip) | Integração por mensageria | S2: [Diagrama de contêineres](../sessao-02-c4-conteineres-e-componentes/diagrama-de-conteineres.md), [Exemplo arquitetural](../sessao-02-c4-conteineres-e-componentes/exemplo-arquitetural.md), [Mecanismos técnicos de arquitetura](../sessao-02-c4-conteineres-e-componentes/mecanismos-tecnicos.md), [Síntese e referências](../sessao-02-c4-conteineres-e-componentes/sintese-e-referencias.md); S4: [Táticas de confiabilidade](../sessao-04-c4-taticas/taticas-de-confiabilidade.md), [Síntese e referências](../sessao-04-c4-taticas/sintese-e-referencias.md) |
| [ISO/IEC 25010, modelo de qualidade de produto](#iso-25010) | Atributos de qualidade | S1: [Requisitos com FURPS+](../sessao-01-c4-e-requisitos/requisitos-furps.md), [Síntese e referências](../sessao-01-c4-e-requisitos/sintese-e-referencias.md) |
| [Jackson (2001), *Problem Frames*](#jackson-2001-problem-frames) | Espaço do problema e espaço da solução | S1: [Espaço do problema e espaço da solução](../sessao-01-c4-e-requisitos/espaco-do-problema-e-da-solucao.md), [Síntese e referências](../sessao-01-c4-e-requisitos/sintese-e-referencias.md) |
| [Kubernetes, documentação oficial](#kubernetes-docs) | Pod, nó e cluster | S3: [Docker e Kubernetes no C4](../sessao-03-c4-implantacao/docker-e-kubernetes-no-c4.md), [Síntese e referências](../sessao-03-c4-implantacao/sintese-e-referencias.md) |
| [Kubernetes, *Horizontal Pod Autoscaling*](#kubernetes-hpa) | Réplicas com escala automática | S4: [Táticas de desempenho](../sessao-04-c4-taticas/taticas-de-desempenho.md), [Síntese e referências](../sessao-04-c4-taticas/sintese-e-referencias.md) |
| [Microsoft, *Cache-Aside pattern*](#microsoft-cache-aside) | Cache | S2: [Mecanismos técnicos de arquitetura](../sessao-02-c4-conteineres-e-componentes/mecanismos-tecnicos.md), [Síntese e referências](../sessao-02-c4-conteineres-e-componentes/sintese-e-referencias.md); S4: [Táticas de desempenho](../sessao-04-c4-taticas/taticas-de-desempenho.md), [Síntese e referências](../sessao-04-c4-taticas/sintese-e-referencias.md) |
| [Microsoft, *Circuit Breaker pattern*](#microsoft-circuit-breaker) | Disjuntor | S4: [Táticas de confiabilidade](../sessao-04-c4-taticas/taticas-de-confiabilidade.md), [Síntese e referências](../sessao-04-c4-taticas/sintese-e-referencias.md) |
| [Microsoft, *Federated Identity pattern*](#microsoft-federated-identity) | Autenticação | S4: [Táticas de segurança](../sessao-04-c4-taticas/taticas-de-seguranca.md), [Síntese e referências](../sessao-04-c4-taticas/sintese-e-referencias.md) |
| [Microsoft, *Gateway Offloading pattern*](#microsoft-gateway-offloading) | Gateway de API | S4: [Táticas de segurança](../sessao-04-c4-taticas/taticas-de-seguranca.md), [Síntese e referências](../sessao-04-c4-taticas/sintese-e-referencias.md) |
| [Microsoft, *Queue-Based Load Leveling pattern*](#microsoft-queue-load-leveling) | Fila e processamento assíncrono | S4: [Táticas de confiabilidade](../sessao-04-c4-taticas/taticas-de-confiabilidade.md), [Táticas de desempenho](../sessao-04-c4-taticas/taticas-de-desempenho.md), [Síntese e referências](../sessao-04-c4-taticas/sintese-e-referencias.md) |
| [Microsoft, *Rate Limiting pattern*](#microsoft-rate-limiting) | Limite de requisições | S4: [Táticas de desempenho](../sessao-04-c4-taticas/taticas-de-desempenho.md), [Síntese e referências](../sessao-04-c4-taticas/sintese-e-referencias.md) |
| [Microsoft, *Retry pattern*](#microsoft-retry) | Repetição | S4: [Táticas de confiabilidade](../sessao-04-c4-taticas/taticas-de-confiabilidade.md), [Síntese e referências](../sessao-04-c4-taticas/sintese-e-referencias.md) |
| [Microsoft, *Throttling pattern*](#microsoft-throttling) | Limite de requisições | S4: [Táticas de desempenho](../sessao-04-c4-taticas/taticas-de-desempenho.md), [Síntese e referências](../sessao-04-c4-taticas/sintese-e-referencias.md) |
| [Nygard (2018), *Release It!*, 2ª edição](#nygard-2018-release-it) | Tratamento de falhas | S2: [Mecanismos técnicos de arquitetura](../sessao-02-c4-conteineres-e-componentes/mecanismos-tecnicos.md), [Síntese e referências](../sessao-02-c4-conteineres-e-componentes/sintese-e-referencias.md) |
| [OpenAPI Initiative, *OpenAPI Specification*](#openapi-3-2) | Integração por API | S2: [Mecanismos técnicos de arquitetura](../sessao-02-c4-conteineres-e-componentes/mecanismos-tecnicos.md), [Síntese e referências](../sessao-02-c4-conteineres-e-componentes/sintese-e-referencias.md) |
| [OpenTelemetry, *Observability primer*](#opentelemetry-observabilidade) | Observabilidade | S2: [Mecanismos técnicos de arquitetura](../sessao-02-c4-conteineres-e-componentes/mecanismos-tecnicos.md), [Síntese e referências](../sessao-02-c4-conteineres-e-componentes/sintese-e-referencias.md) |
| [OWASP, *Authorization Cheat Sheet*](#owasp-authorization) | Autorização | S4: [Táticas de segurança](../sessao-04-c4-taticas/taticas-de-seguranca.md), [Síntese e referências](../sessao-04-c4-taticas/sintese-e-referencias.md) |
| [OWASP, *Logging Cheat Sheet*](#owasp-logging) | Trilha de auditoria | S4: [Táticas de segurança](../sessao-04-c4-taticas/taticas-de-seguranca.md), [Síntese e referências](../sessao-04-c4-taticas/sintese-e-referencias.md) |
| [Sakimura et al. (2014), *OpenID Connect Core 1.0*](#sakimura-2014-oidc) | Autenticação e autorização | S2: [Mecanismos técnicos de arquitetura](../sessao-02-c4-conteineres-e-componentes/mecanismos-tecnicos.md), [Síntese e referências](../sessao-02-c4-conteineres-e-componentes/sintese-e-referencias.md); S4: [Táticas de segurança](../sessao-04-c4-taticas/taticas-de-seguranca.md), [Síntese e referências](../sessao-04-c4-taticas/sintese-e-referencias.md) |
| [Scarfone e Hoffman (2009), NIST SP 800-41 Rev. 1 *Guidelines on Firewalls and Firewall Policy*](#scarfone-hoffman-2009-firewalls) | Firewall e DMZ | S3: [Zonas de rede e nuvem híbrida](../sessao-03-c4-implantacao/zonas-de-rede-e-nuvem-hibrida.md), [Síntese e referências](../sessao-03-c4-implantacao/sintese-e-referencias.md) |
| [Scott e Kazman (2009), *Realizing and Refining Architectural Tactics: Availability*](#scott-kazman-2009-disponibilidade) | Táticas e táticas de disponibilidade | S4: [Do cenário ao diagrama](../sessao-04-c4-taticas/do-cenario-ao-diagrama.md), [Táticas de confiabilidade](../sessao-04-c4-taticas/taticas-de-confiabilidade.md), [Estudo de caso](../sessao-04-c4-taticas/estudo-de-caso.md), [Síntese e referências](../sessao-04-c4-taticas/sintese-e-referencias.md) |
| [Wiggins, *The Twelve-Factor App*](#wiggins-12factor) | Paridade entre ambientes | S3: [Disponibilidade e ambientes](../sessao-03-c4-implantacao/disponibilidade-e-ambientes.md), [Síntese e referências](../sessao-03-c4-implantacao/sintese-e-referencias.md) |

<a id="amazon-timeouts-retries"></a>

### Amazon — Timeouts, retries, and backoff with jitter

- **Autor:** Amazon Web Services, na série Amazon Builders' Library.
- **Publicação:** artigo técnico da Amazon Builders' Library, consultado em 30 de dezembro de 2026.
- **Link oficial:** <https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/>
- **Uso no workshop:** recomenda tempo limite de conexão e de resposta em toda chamada remota, lembra que um tempo esgotado não prova que a operação deixou de acontecer e chama a repetição de "egoísta", porque ela aumenta a carga sobre um serviço sobrecarregado.
- **Páginas que citam:** S4: [Táticas de confiabilidade](../sessao-04-c4-taticas/taticas-de-confiabilidade.md), [Estudo de caso](../sessao-04-c4-taticas/estudo-de-caso.md), [Síntese e referências](../sessao-04-c4-taticas/sintese-e-referencias.md).

<a id="barbacci-2003-qaw"></a>

### Barbacci et al. (2003) — Quality Attribute Workshops (QAWs), Third Edition

- **Autores:** Mario R. Barbacci, Robert Ellison, Anthony J. Lattanze, Judith A. Stafford, Charles B. Weinstock e William G. Wood.
- **Publicação:** relatório técnico CMU/SEI-2003-TR-016, Software Engineering Institute, Carnegie Mellon University, 2003.
- **Link oficial:** <https://www.sei.cmu.edu/library/quality-attribute-workshops-qaws-third-edition/>
- **Uso no workshop:** descrição original do método QAW, com as etapas do encontro entre partes interessadas, o levantamento e a priorização de cenários de atributos de qualidade e o refinamento dos cenários mais votados.
- **Páginas que citam:** S1: [Requisitos com FURPS+](../sessao-01-c4-e-requisitos/requisitos-furps.md), [Cenários de qualidade (QAW)](../sessao-01-c4-e-requisitos/cenarios-de-qualidade-qaw.md), [Síntese e referências](../sessao-01-c4-e-requisitos/sintese-e-referencias.md).

<a id="barker-2020-ipsec-vpn"></a>

### Barker et al. (2020) — Guide to IPsec VPNs (NIST SP 800-77 Rev. 1)

- **Autores:** Elaine Barker, Quynh Dang, Sheila Frankel, Karen Scarfone e Paul Wouters.
- **Publicação:** National Institute of Standards and Technology (NIST), Special Publication 800-77, revisão 1, junho de 2020.
- **Link oficial:** <https://doi.org/10.6028/NIST.SP.800-77r1>
- **Uso no workshop:** guia do NIST sobre redes privadas virtuais com IPsec, usado para descrever a ligação entre o datacenter próprio e a nuvem, com um gateway em cada ponta.
- **Páginas que citam:** S3: [Zonas de rede e nuvem híbrida](../sessao-03-c4-implantacao/zonas-de-rede-e-nuvem-hibrida.md), [Síntese e referências](../sessao-03-c4-implantacao/sintese-e-referencias.md).

<a id="bass-2021-saip"></a>

### Bass, Clements e Kazman (2021) — Software Architecture in Practice, 4th Edition

- **Autores:** Len Bass, Paul Clements e Rick Kazman.
- **Publicação:** Addison-Wesley (série SEI), 4ª edição, 2021.
- **Link oficial:** <https://www.sei.cmu.edu/library/software-architecture-in-practice-fourth-edition/>
- **Uso no workshop:** definição de atributo de qualidade e formato do cenário em seis partes (fonte do estímulo, estímulo, artefato, ambiente, resposta e medida da resposta), além dos capítulos sobre disponibilidade, integrabilidade, modificabilidade, desempenho, segurança, testabilidade e usabilidade. Na S2, as táticas de cada atributo ligam os cenários da S1 aos mecanismos técnicos, como múltiplas cópias de processamento para escala horizontal e as táticas de usabilidade para a validação na interface.
- **Páginas que citam:** S1: [Espaço do problema e espaço da solução](../sessao-01-c4-e-requisitos/espaco-do-problema-e-da-solucao.md), [Estudo de caso](../sessao-01-c4-e-requisitos/estudo-de-caso.md), [Cenários de qualidade (QAW)](../sessao-01-c4-e-requisitos/cenarios-de-qualidade-qaw.md), [Síntese e referências](../sessao-01-c4-e-requisitos/sintese-e-referencias.md); S2: [Mecanismos técnicos de arquitetura](../sessao-02-c4-conteineres-e-componentes/mecanismos-tecnicos.md), [Síntese e referências](../sessao-02-c4-conteineres-e-componentes/sintese-e-referencias.md).

<a id="brown-c4-model-dinamico"></a>

### Brown — Dynamic diagram (c4model.com)

- **Autor:** Simon Brown.
- **Publicação:** página "Dynamic diagram" do site oficial do modelo C4, consultada em 30 de dezembro de 2026.
- **Link oficial:** <https://c4model.com/diagrams/dynamic>
- **Uso no workshop:** define o diagrama dinâmico como a colaboração dos elementos do modelo estático em tempo de execução, com interações numeradas, nos estilos de colaboração e de sequência, e recomenda usá-lo com parcimônia.
- **Páginas que citam:** S4: [Diagrama dinâmico](../sessao-04-c4-taticas/diagrama-dinamico.md), [Síntese e referências](../sessao-04-c4-taticas/sintese-e-referencias.md).

<a id="brown-2018-infoq"></a>

### Brown (2018) — The C4 Model for Software Architecture

- **Autor:** Simon Brown.
- **Publicação:** artigo na InfoQ, 25 de junho de 2018.
- **Link oficial:** <https://www.infoq.com/articles/C4-architecture-model/>
- **Uso no workshop:** apresentação do modelo C4 pelo próprio autor, com a motivação (diagramas de arquitetura ambíguos) e os quatro níveis de zoom: contexto, contêineres, componentes e código.
- **Páginas que citam:** S1: [Modelo C4: diagrama de contexto](../sessao-01-c4-e-requisitos/modelo-c4-contexto.md), [Exemplo arquitetural](../sessao-01-c4-e-requisitos/exemplo-arquitetural.md), [Síntese e referências](../sessao-01-c4-e-requisitos/sintese-e-referencias.md).

<a id="brown-2026-livro-c4"></a>

### Brown (2026) — The C4 Model

- **Autor:** Simon Brown.
- **Publicação:** O'Reilly Media, 2026. ISBN 9798341660113. O próprio site do modelo C4 aponta para esta página no item "Book" do menu.
- **Link oficial:** <https://www.oreilly.com/library/view/the-c4-model/9798341660113/> (página da editora)
- **Uso no workshop:** livro do criador do modelo. Os capítulos 4 (diagrama de contêineres) e 5 (diagrama de componentes) tratam de intenção, escopo, conteúdo, motivação e público de cada diagrama. O capítulo 5 é o insumo do solicitante para a S2. O material do workshop cita o livro e descreve as ideias com texto próprio, sem reproduzir trechos nem figuras.
- **Páginas que citam:** S2: [Diagrama de contêineres](../sessao-02-c4-conteineres-e-componentes/diagrama-de-conteineres.md), [Diagrama de componentes](../sessao-02-c4-conteineres-e-componentes/diagrama-de-componentes.md), [Estudo de caso](../sessao-02-c4-conteineres-e-componentes/estudo-de-caso.md), [Síntese e referências](../sessao-02-c4-conteineres-e-componentes/sintese-e-referencias.md).

<a id="brown-c4-model"></a>

### Brown — The C4 model for visualising software architecture

- **Autor:** Simon Brown.
- **Publicação:** site oficial do modelo C4, mantido pelo autor e consultado em 30 de novembro de 2026.
- **Link oficial:** <https://c4model.com/>
- **Páginas citadas:**
    - Diagrama de contexto do sistema (nível 1): <https://c4model.com/diagrams/system-context>
    - Abstrações (pessoa, sistema de software, contêiner, componente): <https://c4model.com/abstractions>
    - Notação recomendada: <https://c4model.com/diagrams/notation>
    - Lista de verificação de diagramas: <https://c4model.com/diagrams/checklist>
    - Sistema de software e fronteira da equipe: <https://c4model.com/abstractions/software-system>
    - Diagrama de código (nível 4): <https://c4model.com/diagrams/code>
    - Diagrama de contêineres (nível 2): <https://c4model.com/diagrams/container>
    - Diagrama de componentes (nível 3): <https://c4model.com/diagrams/component>
    - Contêiner: <https://c4model.com/abstractions/container>
    - Componente: <https://c4model.com/abstractions/component>
    - Diagrama dinâmico: <https://c4model.com/diagrams/dynamic>
    - Diagrama de implantação: <https://c4model.com/diagrams/deployment>
- **Uso no workshop:** referência normativa para os elementos, o escopo de cada nível e as regras de notação (título, legenda, rótulo nas relações) que os diagramas do workshop seguem. Na S2, as páginas de contêiner e componente definem o que entra nos níveis 2 e 3, e as de diagrama dinâmico e de implantação servem de apoio para mostrar o fluxo de um cenário e a infraestrutura. Na S3, a página do diagrama de implantação define o escopo (um ambiente), o público e os elementos: nó de implantação, que pode ficar dentro de outro, nó de infraestrutura e instância de contêiner. A página de contêiner esclarece que o termo não se refere ao Docker.
- **Páginas que citam:** S1: [Espaço do problema e espaço da solução](../sessao-01-c4-e-requisitos/espaco-do-problema-e-da-solucao.md), [Modelo C4: diagrama de contexto](../sessao-01-c4-e-requisitos/modelo-c4-contexto.md), [Exemplo arquitetural](../sessao-01-c4-e-requisitos/exemplo-arquitetural.md), [Estudo de caso](../sessao-01-c4-e-requisitos/estudo-de-caso.md), [Síntese e referências](../sessao-01-c4-e-requisitos/sintese-e-referencias.md); S2: [Diagrama de contêineres](../sessao-02-c4-conteineres-e-componentes/diagrama-de-conteineres.md), [Exemplo arquitetural](../sessao-02-c4-conteineres-e-componentes/exemplo-arquitetural.md), [Oficina: contêineres no draw.io](../sessao-02-c4-conteineres-e-componentes/oficina-de-ferramentas.md), [Diagrama de componentes](../sessao-02-c4-conteineres-e-componentes/diagrama-de-componentes.md), [Oficina: componentes no draw.io](../sessao-02-c4-conteineres-e-componentes/oficina-de-componentes.md), [Síntese e referências](../sessao-02-c4-conteineres-e-componentes/sintese-e-referencias.md); S3: [Diagrama de implantação](../sessao-03-c4-implantacao/diagrama-de-implantacao.md), [Docker e Kubernetes no C4](../sessao-03-c4-implantacao/docker-e-kubernetes-no-c4.md), [Disponibilidade e ambientes](../sessao-03-c4-implantacao/disponibilidade-e-ambientes.md), [Síntese e referências](../sessao-03-c4-implantacao/sintese-e-referencias.md); S4: [Do cenário ao diagrama](../sessao-04-c4-taticas/do-cenario-ao-diagrama.md), [Síntese e referências](../sessao-04-c4-taticas/sintese-e-referencias.md).

<a id="cockburn-2005-hexagonal"></a>

### Cockburn (2005) — Hexagonal Architecture

- **Autor:** Alistair Cockburn.
- **Publicação:** artigo original no site do autor, 2005.
- **Link oficial:** <https://alistair.cockburn.us/hexagonal-architecture/>
- **Uso no workshop:** padrão porta e adaptador (*ports and adapters*), em que a aplicação fala com o mundo externo por portas e cada tecnologia ou fornecedor fica num adaptador. Sustenta o mecanismo de isolamento de integrações e o componente adaptador do nível 3.
- **Páginas que citam:** S2: [Diagrama de componentes](../sessao-02-c4-conteineres-e-componentes/diagrama-de-componentes.md), [Estudo de caso](../sessao-02-c4-conteineres-e-componentes/estudo-de-caso.md), [Mecanismos técnicos de arquitetura](../sessao-02-c4-conteineres-e-componentes/mecanismos-tecnicos.md), [Síntese e referências](../sessao-02-c4-conteineres-e-componentes/sintese-e-referencias.md).

<a id="docker-container"></a>

### Docker — What is a container?

- **Autor:** Docker Inc.
- **Publicação:** documentação oficial do Docker, consultada em 23 de dezembro de 2026.
- **Link oficial:** <https://docs.docker.com/get-started/docker-concepts/the-basics/what-is-a-container/>
- **Uso no workshop:** definição de contêiner Docker como processo que roda isolado no computador, usada para separar o contêiner Docker, que é nó de implantação, do contêiner do C4, que é aplicação ou armazenamento de dados.
- **Páginas que citam:** S3: [Docker e Kubernetes no C4](../sessao-03-c4-implantacao/docker-e-kubernetes-no-c4.md), [Síntese e referências](../sessao-03-c4-implantacao/sintese-e-referencias.md).

<a id="drawio-c4"></a>

### draw.io — C4 models and diagrams

- **Autor:** JGraph Ltd., mantenedora do draw.io.
- **Publicação:** documentação oficial do draw.io, consultada em 30 de novembro de 2026.
- **Link oficial:** <https://www.drawio.com/docs/diagram-types/c4-modelling/>
- **Uso no workshop:** biblioteca de formas C4 do draw.io e passo a passo para montar diagramas de contexto, contêineres e componentes.
- **Páginas que citam:** S1: [Modelo C4: diagrama de contexto](../sessao-01-c4-e-requisitos/modelo-c4-contexto.md), [Oficina: C4 nível 1 no draw.io](../sessao-01-c4-e-requisitos/oficina-de-ferramentas.md), [Síntese e referências](../sessao-01-c4-e-requisitos/sintese-e-referencias.md); S2: [Oficina: contêineres no draw.io](../sessao-02-c4-conteineres-e-componentes/oficina-de-ferramentas.md); S3: [Oficina: implantação no draw.io](../sessao-03-c4-implantacao/oficina-de-ferramentas.md).

<a id="drawio-docs"></a>

### draw.io — documentação oficial

- **Autor:** JGraph Ltd.
- **Publicação:** documentação oficial do draw.io, consultada em 30 de novembro de 2026.
- **Link oficial:** <https://www.drawio.com/docs/>
- **Links relacionados:**
    - Aplicação no navegador, sem instalação: <https://app.diagrams.net/>
    - Versão para computador (Windows, macOS e Linux): <https://github.com/jgraph/drawio-desktop/releases>
- **Uso no workshop:** uso da ferramenta (criar, salvar e exportar diagramas em SVG ou PNG) e opções de instalação para os participantes.
- **Páginas que citam:** S1: [Oficina: C4 nível 1 no draw.io](../sessao-01-c4-e-requisitos/oficina-de-ferramentas.md); S2: [Oficina: contêineres no draw.io](../sessao-02-c4-conteineres-e-componentes/oficina-de-ferramentas.md), [Oficina: componentes no draw.io](../sessao-02-c4-conteineres-e-componentes/oficina-de-componentes.md), [Oficina: mecanismos nos diagramas](../sessao-02-c4-conteineres-e-componentes/oficina-de-mecanismos.md); S3: [Oficina: implantação no draw.io](../sessao-03-c4-implantacao/oficina-de-ferramentas.md), [Oficina: o ambiente de produção](../sessao-03-c4-implantacao/oficina-de-producao.md); S4: [Oficina: a falha de uma dependência](../sessao-04-c4-taticas/oficina-de-ferramentas.md), [Oficina: carga e acesso](../sessao-04-c4-taticas/oficina-de-carga-e-acesso.md).

<a id="eeles-2005-furps-plus"></a>

### Eeles (2005) — Capturing Architectural Requirements

- **Autor:** Peter Eeles.
- **Publicação:** artigo no IBM developerWorks (Rational), 2005. O endereço original foi desativado pela IBM; o link aponta para a cópia preservada no Internet Archive.
- **Link:** <https://web.archive.org/web/20071013125253/http://www.ibm.com:80/developerworks/rational/library/4706.html>
- **Uso no workshop:** aplicação do FURPS+ a requisitos de arquitetura. Eeles credita o acrônimo completo, com o "+", a Grady (1992) e descreve cada categoria: funcionalidade (onde lista segurança), usabilidade, confiabilidade, desempenho, suportabilidade (onde lista testabilidade, manutenibilidade e escalabilidade) e o "+" para restrições de projeto, de implementação, de interface e físicas.
- **Páginas que citam:** S1: [Exemplo arquitetural](../sessao-01-c4-e-requisitos/exemplo-arquitetural.md), [Requisitos com FURPS+](../sessao-01-c4-e-requisitos/requisitos-furps.md), [Síntese e referências](../sessao-01-c4-e-requisitos/sintese-e-referencias.md).

<a id="ferraiolo-kuhn-1992-rbac"></a>

### Ferraiolo e Kuhn (1992) — Role-Based Access Controls

- **Autores:** David Ferraiolo e Richard Kuhn (NIST).
- **Publicação:** 15th National Computer Security Conference, Baltimore, outubro de 1992, páginas 554 a 563.
- **Link oficial:** <https://csrc.nist.gov/pubs/conference/1992/10/13/rolebased-access-controls/final>
- **Uso no workshop:** artigo do NIST que descreve o controle de acesso baseado em papéis (RBAC), base da tática de autorização por perfil.
- **Páginas que citam:** S4: [Táticas de segurança](../sessao-04-c4-taticas/taticas-de-seguranca.md), [Síntese e referências](../sessao-04-c4-taticas/sintese-e-referencias.md).

<a id="fielding-2000-rest"></a>

### Fielding (2000) — Architectural Styles and the Design of Network-based Software Architectures

- **Autor:** Roy Thomas Fielding.
- **Publicação:** tese de doutorado, University of California, Irvine, 2000.
- **Link oficial:** <https://ics.uci.edu/~fielding/pubs/dissertation/top.htm>
- **Capítulo citado:** capítulo 5, o estilo arquitetural REST: <https://ics.uci.edu/~fielding/pubs/dissertation/rest_arch_style.htm>
- **Uso no workshop:** definição original do estilo REST e das suas restrições (cliente-servidor, sem estado, cache, interface uniforme, sistema em camadas), como base do mecanismo de integração por API.
- **Páginas que citam:** S2: [Mecanismos técnicos de arquitetura](../sessao-02-c4-conteineres-e-componentes/mecanismos-tecnicos.md), [Síntese e referências](../sessao-02-c4-conteineres-e-componentes/sintese-e-referencias.md).

<a id="fielding-2022-rfc9111"></a>

### Fielding, Nottingham e Reschke (2022) — RFC 9111, HTTP Caching

- **Autores:** Roy T. Fielding, Mark Nottingham e Julian Reschke.
- **Publicação:** RFC 9111, Internet Engineering Task Force (IETF), junho de 2022. Padrão da internet (STD 98).
- **Link oficial:** <https://www.rfc-editor.org/rfc/rfc9111>
- **Uso no workshop:** especificação do cache em HTTP: quando uma resposta pode ser guardada, por quanto tempo vale e como é revalidada. Serve de base para o mecanismo de cache entre contêineres.
- **Páginas que citam:** S2: [Mecanismos técnicos de arquitetura](../sessao-02-c4-conteineres-e-componentes/mecanismos-tecnicos.md), [Síntese e referências](../sessao-02-c4-conteineres-e-componentes/sintese-e-referencias.md); S4: [Táticas de desempenho](../sessao-04-c4-taticas/taticas-de-desempenho.md), [Síntese e referências](../sessao-04-c4-taticas/sintese-e-referencias.md).

<a id="fowler-2002-poeaa"></a>

### Fowler (2002) — Patterns of Enterprise Application Architecture

- **Autor:** Martin Fowler, com David Rice, Matthew Foemmel, Edward Hieatt, Robert Mee e Randy Stafford.
- **Publicação:** Addison-Wesley, 2002.
- **Link oficial:** <https://martinfowler.com/books/eaa.html> (página do autor, com o catálogo dos padrões)
- **Uso no workshop:** padrões de camadas e de persistência, como *Repository* e *Data Mapper*, para discutir como um componente de acesso a dados separa a lógica do contêiner do banco de dados.
- **Páginas que citam:** S2: [Mecanismos técnicos de arquitetura](../sessao-02-c4-conteineres-e-componentes/mecanismos-tecnicos.md), [Síntese e referências](../sessao-02-c4-conteineres-e-componentes/sintese-e-referencias.md).

<a id="fowler-2014-circuit-breaker"></a>

### Fowler (2014) — CircuitBreaker

- **Autor:** Martin Fowler.
- **Publicação:** artigo no site do autor, 6 de março de 2014.
- **Link oficial:** <https://martinfowler.com/bliki/CircuitBreaker.html>
- **Uso no workshop:** descrição curta do disjuntor (*circuit breaker*), com os estados fechado, aberto e meio aberto, como complemento a Nygard (2018) no mecanismo de tratamento de falhas.
- **Páginas que citam:** S2: [Mecanismos técnicos de arquitetura](../sessao-02-c4-conteineres-e-componentes/mecanismos-tecnicos.md), [Síntese e referências](../sessao-02-c4-conteineres-e-componentes/sintese-e-referencias.md); S4: [Táticas de confiabilidade](../sessao-04-c4-taticas/taticas-de-confiabilidade.md), [Síntese e referências](../sessao-04-c4-taticas/sintese-e-referencias.md).

<a id="grady-1992-furps"></a>

### Grady (1992) — Practical Software Metrics for Project Management and Process Improvement

- **Autor:** Robert B. Grady.
- **Publicação:** Prentice Hall, 1992. ISBN 0-13-720384-5.
- **Link:** <https://archive.org/details/practicalsoftwar00grad> (registro e exemplar digitalizado no Internet Archive, para empréstimo)
- **Uso no workshop:** origem do FURPS+, a classificação de requisitos e atributos de qualidade criada por Grady na Hewlett-Packard. É a obra que Eeles (2005) indica como fonte do acrônimo.
- **Páginas que citam:** S1: [Requisitos com FURPS+](../sessao-01-c4-e-requisitos/requisitos-furps.md), [Síntese e referências](../sessao-01-c4-e-requisitos/sintese-e-referencias.md).

<a id="hardt-2012-oauth2"></a>

### Hardt (2012) — RFC 6749, The OAuth 2.0 Authorization Framework

- **Autor:** Dick Hardt (editor).
- **Publicação:** RFC 6749, Internet Engineering Task Force (IETF), outubro de 2012.
- **Link oficial:** <https://www.rfc-editor.org/rfc/rfc6749>
- **Uso no workshop:** especificação do OAuth 2.0, com os papéis de cliente, servidor de autorização e servidor de recursos, como base do mecanismo de autorização entre contêineres e sistemas externos.
- **Páginas que citam:** S2: [Mecanismos técnicos de arquitetura](../sessao-02-c4-conteineres-e-componentes/mecanismos-tecnicos.md), [Síntese e referências](../sessao-02-c4-conteineres-e-componentes/sintese-e-referencias.md); S4: [Táticas de segurança](../sessao-04-c4-taticas/taticas-de-seguranca.md), [Síntese e referências](../sessao-04-c4-taticas/sintese-e-referencias.md).

<a id="hohpe-woolf-2003-eip"></a>

### Hohpe e Woolf (2003) — Enterprise Integration Patterns

- **Autores:** Gregor Hohpe e Bobby Woolf.
- **Publicação:** Addison-Wesley, 2003.
- **Link oficial:** <https://www.enterpriseintegrationpatterns.com/> (site dos autores, com o catálogo dos padrões)
- **Página citada:** introdução aos padrões de mensageria: <https://www.enterpriseintegrationpatterns.com/patterns/messaging/>
- **Uso no workshop:** vocabulário de integração por mensagens (canal, mensagem, fila ponto a ponto, publicação e assinatura) para comparar mensageria com chamada síncrona por API.
- **Páginas que citam:** S2: [Diagrama de contêineres](../sessao-02-c4-conteineres-e-componentes/diagrama-de-conteineres.md), [Exemplo arquitetural](../sessao-02-c4-conteineres-e-componentes/exemplo-arquitetural.md), [Mecanismos técnicos de arquitetura](../sessao-02-c4-conteineres-e-componentes/mecanismos-tecnicos.md), [Síntese e referências](../sessao-02-c4-conteineres-e-componentes/sintese-e-referencias.md); S4: [Táticas de confiabilidade](../sessao-04-c4-taticas/taticas-de-confiabilidade.md), [Síntese e referências](../sessao-04-c4-taticas/sintese-e-referencias.md).

<a id="iso-25010"></a>

### ISO/IEC 25010 — modelo de qualidade de produto

- **Autor:** International Organization for Standardization e International Electrotechnical Commission (ISO/IEC JTC 1/SC 7).
- **Publicação:** norma ISO/IEC 25010, *Systems and software engineering — Systems and software Quality Requirements and Evaluation (SQuaRE) — Product quality model*. A página da ISO recusa verificação automática de links; o link abaixo é o portal informativo da família ISO/IEC 25000, que reproduz as características e subcaracterísticas do modelo.
- **Link:** <https://iso25000.com/en/iso-25000-standards/iso-25010>
- **Uso no workshop:** vocabulário de referência para os atributos de qualidade da agenda (interoperabilidade, usabilidade, desempenho, segurança, tolerância a falhas, manutenibilidade e testabilidade), como complemento ao FURPS+ e ao QAW.
- **Páginas que citam:** S1: [Requisitos com FURPS+](../sessao-01-c4-e-requisitos/requisitos-furps.md), [Síntese e referências](../sessao-01-c4-e-requisitos/sintese-e-referencias.md).

<a id="jackson-2001-problem-frames"></a>

### Jackson (2001) — Problem Frames: Analysing and Structuring Software Development Problems

- **Autor:** Michael Jackson.
- **Publicação:** Addison-Wesley, 2001. ISBN 978-0-201-59627-4.
- **Link oficial:** <https://www.informit.com/store/problem-frames-analysing-and-structuring-software-development-9780201596274> (página da editora)
- **Uso no workshop:** base para separar o problema, que está no mundo e é descrito pelos requisitos, da máquina que o resolve, descrita pela especificação. Essa distinção sustenta o bloco sobre espaço do problema e espaço da solução.
- **Páginas que citam:** S1: [Espaço do problema e espaço da solução](../sessao-01-c4-e-requisitos/espaco-do-problema-e-da-solucao.md), [Síntese e referências](../sessao-01-c4-e-requisitos/sintese-e-referencias.md).

<a id="kubernetes-docs"></a>

### Kubernetes — documentação oficial

- **Autor:** The Kubernetes Authors, projeto da Cloud Native Computing Foundation.
- **Publicação:** documentação oficial do Kubernetes, consultada em 23 de dezembro de 2026.
- **Link oficial:** <https://kubernetes.io/docs/concepts/workloads/pods/>
- **Páginas citadas:**
    - Pods: <https://kubernetes.io/docs/concepts/workloads/pods/>
    - Arquitetura do cluster: <https://kubernetes.io/docs/concepts/architecture/>
    - Nós: <https://kubernetes.io/docs/concepts/architecture/nodes/>
- **Uso no workshop:** definições de pod (menor unidade implantável, com um ou mais contêineres que compartilham armazenamento e rede), de cluster (plano de controle e máquinas de trabalho) e de nó (máquina virtual ou física), usadas para situar cada um como nó de implantação no C4.
- **Páginas que citam:** S3: [Docker e Kubernetes no C4](../sessao-03-c4-implantacao/docker-e-kubernetes-no-c4.md), [Síntese e referências](../sessao-03-c4-implantacao/sintese-e-referencias.md).

<a id="kubernetes-hpa"></a>

### Kubernetes — Horizontal Pod Autoscaling

- **Autor:** projeto Kubernetes (Cloud Native Computing Foundation).
- **Publicação:** documentação oficial do Kubernetes, consultada em 30 de dezembro de 2026.
- **Link oficial:** <https://kubernetes.io/docs/tasks/run-application/horizontal-pod-autoscale/>
- **Uso no workshop:** escalonamento horizontal, que responde ao aumento de carga com mais pods, e o *HorizontalPodAutoscaler*, que ajusta o número de cópias automaticamente.
- **Páginas que citam:** S4: [Táticas de desempenho](../sessao-04-c4-taticas/taticas-de-desempenho.md), [Síntese e referências](../sessao-04-c4-taticas/sintese-e-referencias.md).

<a id="microsoft-cache-aside"></a>

### Microsoft — Cache-Aside pattern

- **Autor:** Microsoft, Azure Architecture Center.
- **Publicação:** catálogo de padrões de nuvem da documentação oficial da Microsoft, consultado em 1º de dezembro de 2026.
- **Link oficial:** <https://learn.microsoft.com/en-us/azure/architecture/patterns/cache-aside>
- **Uso no workshop:** descrição do padrão *cache-aside*, em que a aplicação consulta o cache primeiro e carrega o dado da fonte quando ele falta, com os cuidados de validade e consistência. O padrão vale para qualquer plataforma. O workshop não depende da Azure.
- **Páginas que citam:** S2: [Mecanismos técnicos de arquitetura](../sessao-02-c4-conteineres-e-componentes/mecanismos-tecnicos.md), [Síntese e referências](../sessao-02-c4-conteineres-e-componentes/sintese-e-referencias.md); S4: [Táticas de desempenho](../sessao-04-c4-taticas/taticas-de-desempenho.md), [Síntese e referências](../sessao-04-c4-taticas/sintese-e-referencias.md).

<a id="microsoft-circuit-breaker"></a>

### Microsoft — Circuit Breaker pattern

- **Autor:** Microsoft, Azure Architecture Center.
- **Publicação:** catálogo de padrões de projeto de nuvem, consultado em 30 de dezembro de 2026.
- **Link oficial:** <https://learn.microsoft.com/en-us/azure/architecture/patterns/circuit-breaker>
- **Uso no workshop:** estados fechado, aberto e meio-aberto do disjuntor e situações em que ele não é indicado, como recursos locais em memória.
- **Páginas que citam:** S4: [Táticas de confiabilidade](../sessao-04-c4-taticas/taticas-de-confiabilidade.md), [Síntese e referências](../sessao-04-c4-taticas/sintese-e-referencias.md).

<a id="microsoft-federated-identity"></a>

### Microsoft — Federated Identity pattern

- **Autor:** Microsoft, Azure Architecture Center.
- **Publicação:** catálogo de padrões de projeto de nuvem, consultado em 30 de dezembro de 2026.
- **Link oficial:** <https://learn.microsoft.com/en-us/azure/architecture/patterns/federated-identity>
- **Uso no workshop:** delegação da autenticação a um provedor de identidade externo.
- **Páginas que citam:** S4: [Táticas de segurança](../sessao-04-c4-taticas/taticas-de-seguranca.md), [Síntese e referências](../sessao-04-c4-taticas/sintese-e-referencias.md).

<a id="microsoft-gateway-offloading"></a>

### Microsoft — Gateway Offloading pattern

- **Autor:** Microsoft, Azure Architecture Center.
- **Publicação:** catálogo de padrões de projeto de nuvem, consultado em 30 de dezembro de 2026.
- **Link oficial:** <https://learn.microsoft.com/en-us/azure/architecture/patterns/gateway-offloading>
- **Uso no workshop:** concentração no gateway de funções transversais, como autenticação, terminação de TLS, monitoração e controle de volume.
- **Páginas que citam:** S4: [Táticas de segurança](../sessao-04-c4-taticas/taticas-de-seguranca.md), [Síntese e referências](../sessao-04-c4-taticas/sintese-e-referencias.md).

<a id="microsoft-queue-load-leveling"></a>

### Microsoft — Queue-Based Load Leveling pattern

- **Autor:** Microsoft, Azure Architecture Center.
- **Publicação:** catálogo de padrões de projeto de nuvem, consultado em 30 de dezembro de 2026.
- **Link oficial:** <https://learn.microsoft.com/en-us/azure/architecture/patterns/queue-based-load-leveling>
- **Uso no workshop:** fila entre a tarefa e o serviço que ela chama, para absorver picos de carga.
- **Páginas que citam:** S4: [Táticas de confiabilidade](../sessao-04-c4-taticas/taticas-de-confiabilidade.md), [Táticas de desempenho](../sessao-04-c4-taticas/taticas-de-desempenho.md), [Síntese e referências](../sessao-04-c4-taticas/sintese-e-referencias.md).

<a id="microsoft-rate-limiting"></a>

### Microsoft — Rate Limiting pattern

- **Autor:** Microsoft, Azure Architecture Center.
- **Publicação:** catálogo de padrões de projeto de nuvem, consultado em 30 de dezembro de 2026.
- **Link oficial:** <https://learn.microsoft.com/en-us/azure/architecture/patterns/rate-limiting-pattern>
- **Uso no workshop:** controle do ritmo com que a aplicação chama um serviço, para ficar dentro do limite dele.
- **Páginas que citam:** S4: [Táticas de desempenho](../sessao-04-c4-taticas/taticas-de-desempenho.md), [Síntese e referências](../sessao-04-c4-taticas/sintese-e-referencias.md).

<a id="microsoft-retry"></a>

### Microsoft — Retry pattern

- **Autor:** Microsoft, Azure Architecture Center.
- **Publicação:** catálogo de padrões de projeto de nuvem, consultado em 30 de dezembro de 2026.
- **Link oficial:** <https://learn.microsoft.com/en-us/azure/architecture/patterns/retry>
- **Uso no workshop:** repetição para falhas passageiras, situações em que ela não é útil e cuidado com operações que não podem ser repetidas com segurança.
- **Páginas que citam:** S4: [Táticas de confiabilidade](../sessao-04-c4-taticas/taticas-de-confiabilidade.md), [Síntese e referências](../sessao-04-c4-taticas/sintese-e-referencias.md).

<a id="microsoft-throttling"></a>

### Microsoft — Throttling pattern

- **Autor:** Microsoft, Azure Architecture Center.
- **Publicação:** catálogo de padrões de projeto de nuvem, consultado em 30 de dezembro de 2026.
- **Link oficial:** <https://learn.microsoft.com/en-us/azure/architecture/patterns/throttling>
- **Uso no workshop:** recusa, no serviço que recebe as chamadas, das requisições de quem passou da cota.
- **Páginas que citam:** S4: [Táticas de desempenho](../sessao-04-c4-taticas/taticas-de-desempenho.md), [Síntese e referências](../sessao-04-c4-taticas/sintese-e-referencias.md).

<a id="nygard-2018-release-it"></a>

### Nygard (2018) — Release It! Design and Deploy Production-Ready Software, 2nd Edition

- **Autor:** Michael T. Nygard.
- **Publicação:** Pragmatic Bookshelf, 2ª edição, 2018.
- **Link oficial:** <https://pragprog.com/titles/mnee2/release-it-second-edition/> (página da editora)
- **Uso no workshop:** padrões de estabilidade, como *timeout*, disjuntor (*circuit breaker*), anteparas (*bulkheads*) e degradação controlada, para o mecanismo de tratamento de falhas ligado aos cenários de confiabilidade da S1.
- **Páginas que citam:** S2: [Mecanismos técnicos de arquitetura](../sessao-02-c4-conteineres-e-componentes/mecanismos-tecnicos.md), [Síntese e referências](../sessao-02-c4-conteineres-e-componentes/sintese-e-referencias.md).

<a id="openapi-3-2"></a>

### OpenAPI Initiative — OpenAPI Specification

- **Autor:** OpenAPI Initiative, projeto da Linux Foundation.
- **Publicação:** especificação técnica, versão 3.2.1, de 10 de setembro de 2026. O link aponta para a versão mais recente.
- **Link oficial:** <https://spec.openapis.org/oas/latest.html>
- **Uso no workshop:** formato padrão para descrever uma API HTTP (operações, parâmetros, respostas e segurança), como forma de registrar o contrato da relação entre dois contêineres.
- **Páginas que citam:** S2: [Mecanismos técnicos de arquitetura](../sessao-02-c4-conteineres-e-componentes/mecanismos-tecnicos.md), [Síntese e referências](../sessao-02-c4-conteineres-e-componentes/sintese-e-referencias.md).

<a id="opentelemetry-observabilidade"></a>

### OpenTelemetry — Observability primer

- **Autor:** projeto OpenTelemetry, da Cloud Native Computing Foundation (CNCF).
- **Publicação:** documentação oficial do projeto, consultada em 1º de dezembro de 2026.
- **Link oficial:** <https://opentelemetry.io/docs/concepts/observability-primer/>
- **Uso no workshop:** conceitos de observabilidade e os três sinais de telemetria (rastros, métricas e registros), como base do mecanismo de observabilidade e da medida de resposta dos cenários de qualidade.
- **Páginas que citam:** S2: [Mecanismos técnicos de arquitetura](../sessao-02-c4-conteineres-e-componentes/mecanismos-tecnicos.md), [Síntese e referências](../sessao-02-c4-conteineres-e-componentes/sintese-e-referencias.md).

<a id="owasp-authorization"></a>

### OWASP — Authorization Cheat Sheet

- **Autor:** OWASP Cheat Sheet Series Team.
- **Publicação:** OWASP Cheat Sheet Series, consultado em 30 de dezembro de 2026.
- **Link oficial:** <https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html>
- **Uso no workshop:** negar por padrão, conceder o menor privilégio, conferir a permissão em toda requisição e preferir regras por atributo ou por relação quando o perfil não basta.
- **Páginas que citam:** S4: [Táticas de segurança](../sessao-04-c4-taticas/taticas-de-seguranca.md), [Síntese e referências](../sessao-04-c4-taticas/sintese-e-referencias.md).

<a id="owasp-logging"></a>

### OWASP — Logging Cheat Sheet

- **Autor:** OWASP Cheat Sheet Series Team.
- **Publicação:** OWASP Cheat Sheet Series, consultado em 30 de dezembro de 2026.
- **Link oficial:** <https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html>
- **Uso no workshop:** registro de quando, onde, quem e o quê em cada evento, proteção dos registros contra alteração, acesso indevido e exclusão e atenção aos dados pessoais nos registros.
- **Páginas que citam:** S4: [Táticas de segurança](../sessao-04-c4-taticas/taticas-de-seguranca.md), [Síntese e referências](../sessao-04-c4-taticas/sintese-e-referencias.md).

<a id="sakimura-2014-oidc"></a>

### Sakimura et al. (2014) — OpenID Connect Core 1.0

- **Autores:** Nat Sakimura, John Bradley, Michael B. Jones, Breno de Medeiros e Chuck Mortimore.
- **Publicação:** especificação final da OpenID Foundation, 2014, com a errata 2 incorporada.
- **Link oficial:** <https://openid.net/specs/openid-connect-core-1_0.html>
- **Uso no workshop:** camada de identidade sobre o OAuth 2.0, com o *ID Token*, para separar autenticação (quem é o usuário) de autorização (o que ele pode fazer) no mecanismo de autenticação e autorização.
- **Páginas que citam:** S2: [Mecanismos técnicos de arquitetura](../sessao-02-c4-conteineres-e-componentes/mecanismos-tecnicos.md), [Síntese e referências](../sessao-02-c4-conteineres-e-componentes/sintese-e-referencias.md); S4: [Táticas de segurança](../sessao-04-c4-taticas/taticas-de-seguranca.md), [Síntese e referências](../sessao-04-c4-taticas/sintese-e-referencias.md).

<a id="scarfone-hoffman-2009-firewalls"></a>

### Scarfone e Hoffman (2009) — Guidelines on Firewalls and Firewall Policy (NIST SP 800-41 Rev. 1)

- **Autores:** Karen Scarfone e Paul Hoffman.
- **Publicação:** National Institute of Standards and Technology (NIST), Special Publication 800-41, revisão 1, setembro de 2009.
- **Link oficial:** <https://doi.org/10.6028/NIST.SP.800-41r1>
- **Uso no workshop:** guia do NIST sobre firewalls, que controlam o tráfego entre redes com posturas de segurança diferentes. A seção 3 descreve arranjos de rede com firewall, entre eles a DMZ para os servidores voltados para a internet (figura 3-2).
- **Páginas que citam:** S3: [Zonas de rede e nuvem híbrida](../sessao-03-c4-implantacao/zonas-de-rede-e-nuvem-hibrida.md), [Síntese e referências](../sessao-03-c4-implantacao/sintese-e-referencias.md).

<a id="scott-kazman-2009-disponibilidade"></a>

### Scott e Kazman (2009) — Realizing and Refining Architectural Tactics: Availability

- **Autores:** James Scott e Rick Kazman.
- **Publicação:** relatório técnico CMU/SEI-2009-TR-006, Software Engineering Institute, Carnegie Mellon University, agosto de 2009.
- **Link oficial:** <https://www.sei.cmu.edu/library/realizing-and-refining-architectural-tactics-availability/> (página do relatório no SEI, com o DOI 10.1184/R1/6582884.v1). Texto integral em PDF: <https://www.sei.cmu.edu/documents/810/2009_005_001_15101.pdf>
- **Uso no workshop:** define tática como decisão de projeto que influencia o controle da resposta de um único atributo de qualidade, lembra que toda decisão de projeto tem efeitos colaterais e atualiza o catálogo de táticas de disponibilidade de Bass, Clements e Kazman, com redundância ativa, redundância passiva e reserva. A definição de tática e os efeitos colaterais estão na seção 1, página 2 do PDF numerado. As três formas de cópia pronta estão na seção 2.3, páginas 10 e 11. É a fonte aberta que o workshop usa para táticas, porque o texto do livro não foi conferido.
- **Páginas que citam:** S4: [Do cenário ao diagrama](../sessao-04-c4-taticas/do-cenario-ao-diagrama.md), [Táticas de confiabilidade](../sessao-04-c4-taticas/taticas-de-confiabilidade.md), [Estudo de caso](../sessao-04-c4-taticas/estudo-de-caso.md), [Síntese e referências](../sessao-04-c4-taticas/sintese-e-referencias.md).

<a id="wiggins-12factor"></a>

### Wiggins — The Twelve-Factor App

- **Autor:** Adam Wiggins.
- **Publicação:** site da metodologia, com a página "X. Dev/prod parity", atualizado em 2017 e consultado em 23 de dezembro de 2026.
- **Link oficial:** <https://12factor.net/dev-prod-parity>
- **Uso no workshop:** recomendação de manter desenvolvimento, homologação e produção tão parecidos quanto possível, com o mesmo tipo e a mesma versão de cada serviço de apoio em todos os ambientes. Sustenta a comparação entre os diagramas de implantação de cada ambiente.
- **Páginas que citam:** S3: [Disponibilidade e ambientes](../sessao-03-c4-implantacao/disponibilidade-e-ambientes.md), [Síntese e referências](../sessao-03-c4-implantacao/sintese-e-referencias.md).
