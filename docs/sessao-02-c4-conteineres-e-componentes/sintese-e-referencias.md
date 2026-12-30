# Síntese e referências

Esta página reúne as ideias da sessão 2, uma lista para conferir antes de encerrar o encontro e as referências usadas. A [sessão 3](../sessao-03-c4-implantacao/index.md) acrescenta o diagrama de implantação, a [sessão 4](../sessao-04-c4-taticas/index.md) acrescenta as táticas e o diagrama dinâmico, e o exercício 4 da S4 aplica o percurso do workshop a uma solução do seu trabalho.

## 6 ideias essenciais

1. **O diagrama de contêineres abre a caixa do sistema sem perder a história do contexto.** As mesmas pessoas e os mesmos sistemas externos continuam no desenho, agora ligados ao contêiner que de fato usam ou chamam ([Brown, c4model.com](../referencia/bibliografia.md#brown-c4-model)).
2. **Contêiner no C4 é uma aplicação ou um armazenamento de dados que roda ou guarda dados por conta própria.** O termo não se refere ao Docker, e servidores e clusters ficam para o diagrama de implantação ([Brown, c4model.com](../referencia/bibliografia.md#brown-c4-model)).
3. **No nível 2, cada contêiner traz a tecnologia e cada seta traz o protocolo.** Essa informação mostra se a comunicação é síncrona ou assíncrona e registra o contrato de cada integração ([Hohpe e Woolf, 2003](../referencia/bibliografia.md#hohpe-woolf-2003-eip)).
4. **O diagrama de componentes mostra um único contêiner e é opcional.** Ele vale para aplicações com estrutura interna que a equipe precisa discutir, e não para bancos de dados nem para aplicações muito simples ([Brown, 2026](../referencia/bibliografia.md#brown-2026-livro-c4)).
5. **Montar o nível 3 por fluxo mantém o diagrama legível.** Cada passo acrescenta só os componentes de um caminho, e os adaptadores deixam cada sistema externo isolado num componente próprio ([Brown, 2026](../referencia/bibliografia.md#brown-2026-livro-c4); [Cockburn, 2005](../referencia/bibliografia.md#cockburn-2005-hexagonal)).
6. **Cada cenário de qualidade leva a um mecanismo técnico com lugar marcado nos diagramas.** O percurso vai do cenário à tática, da tática ao mecanismo e do mecanismo ao contêiner ou componente onde ele está ([Bass, Clements e Kazman, 2021](../referencia/bibliografia.md#bass-2021-saip)).

## Checklist antes de encerrar a sessão

- [ ] Meu diagrama de contêineres tem a fronteira do sistema com o nome dele.
- [ ] Cada contêiner tem nome, tecnologia e uma frase de responsabilidade.
- [ ] Cada seta tem direção, rótulo com verbo e protocolo.
- [ ] Nenhuma pessoa se liga direto a uma API que tem tela ou aplicativo na frente.
- [ ] Desenhei o diagrama de componentes de um único contêiner, com a fronteira desse contêiner.
- [ ] Cada cenário de qualidade tem um mecanismo e o contêiner ou componente onde ele aparece.
- [ ] Sei qual solução do meu trabalho vou usar no exercício 4 da S4.

## Autoavaliação

1. Consigo explicar a diferença entre contêiner e componente para alguém da minha equipe, com um exemplo da nossa solução?
2. Sei dizer se cada seta do meu diagrama de contêineres é síncrona ou assíncrona, só pelo protocolo escrito nela?
3. Sei decidir em qual contêiner da minha solução vale desenhar o nível 3 e em qual não vale?
4. Para cada um dos meus cenários de qualidade, consigo apontar o mecanismo escolhido e o lugar dele no diagrama?
5. Que decisão de arquitetura da minha solução eu registraria primeiro, e quais seriam as duas alternativas comparadas?

## Referências

- [Bass, Clements e Kazman (2021), *Software Architecture in Practice*, 4ª edição](../referencia/bibliografia.md#bass-2021-saip). Táticas por atributo de qualidade. <https://www.sei.cmu.edu/library/software-architecture-in-practice-fourth-edition/>
- [Brown (2026), *The C4 Model*](../referencia/bibliografia.md#brown-2026-livro-c4). Capítulos sobre os diagramas de contêineres e de componentes. <https://www.oreilly.com/library/view/the-c4-model/9798341660113/>
- [Brown, *The C4 model for visualising software architecture*](../referencia/bibliografia.md#brown-c4-model). Site oficial, com as páginas de contêiner, componente e dos diagramas dos níveis 2 e 3. <https://c4model.com/>
- [Cockburn (2005), *Hexagonal Architecture*](../referencia/bibliografia.md#cockburn-2005-hexagonal). Padrão porta e adaptador. <https://alistair.cockburn.us/hexagonal-architecture/>
- [Fielding (2000), *Architectural Styles and the Design of Network-based Software Architectures*](../referencia/bibliografia.md#fielding-2000-rest). Estilo REST. <https://ics.uci.edu/~fielding/pubs/dissertation/top.htm>
- [Fielding, Nottingham e Reschke (2022), RFC 9111, *HTTP Caching*](../referencia/bibliografia.md#fielding-2022-rfc9111). Cache em HTTP. <https://www.rfc-editor.org/rfc/rfc9111>
- [Fowler (2002), *Patterns of Enterprise Application Architecture*](../referencia/bibliografia.md#fowler-2002-poeaa). Padrões de persistência. <https://martinfowler.com/books/eaa.html>
- [Fowler (2014), *CircuitBreaker*](../referencia/bibliografia.md#fowler-2014-circuit-breaker). Disjuntor. <https://martinfowler.com/bliki/CircuitBreaker.html>
- [Hardt (2012), RFC 6749, *The OAuth 2.0 Authorization Framework*](../referencia/bibliografia.md#hardt-2012-oauth2). Autorização. <https://www.rfc-editor.org/rfc/rfc6749>
- [Hohpe e Woolf (2003), *Enterprise Integration Patterns*](../referencia/bibliografia.md#hohpe-woolf-2003-eip). Integração por mensagens. <https://www.enterpriseintegrationpatterns.com/>
- [Microsoft, *Cache-Aside pattern*](../referencia/bibliografia.md#microsoft-cache-aside). Padrão de cache. <https://learn.microsoft.com/en-us/azure/architecture/patterns/cache-aside>
- [Nygard (2018), *Release It!*, 2ª edição](../referencia/bibliografia.md#nygard-2018-release-it). Padrões de estabilidade. <https://pragprog.com/titles/mnee2/release-it-second-edition/>
- [OpenAPI Initiative, *OpenAPI Specification*](../referencia/bibliografia.md#openapi-3-2). Contrato de APIs HTTP. <https://spec.openapis.org/oas/latest.html>
- [OpenTelemetry, *Observability primer*](../referencia/bibliografia.md#opentelemetry-observabilidade). Sinais de observabilidade. <https://opentelemetry.io/docs/concepts/observability-primer/>
- [Sakimura et al. (2014), *OpenID Connect Core 1.0*](../referencia/bibliografia.md#sakimura-2014-oidc). Autenticação sobre OAuth 2.0. <https://openid.net/specs/openid-connect-core-1_0.html>
