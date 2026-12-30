# Síntese e referências

Esta página reúne as ideias da sessão 4, uma lista para conferir antes de encerrar o encontro e as referências usadas. O [exercício 4](exercicios.md#4-uma-solucao-do-seu-trabalho-com-taticas) aplica o percurso das quatro sessões a uma solução do seu trabalho e fecha o workshop.

## 6 ideias essenciais

1. **Tática é a decisão de projeto que controla a resposta a um atributo de qualidade, e mecanismo é a forma concreta dela.** Toda tática tem efeito colateral, e a mesma fila pode servir a uma tática de confiabilidade e a outra de desempenho ([Scott e Kazman, 2009, seção 1, p. 2](../referencia/bibliografia.md#scott-kazman-2009-disponibilidade)).
2. **Cada tática aparece no diagrama que mostra o elemento que ela muda.** A fila e o gateway entram no diagrama de contêineres, o tempo limite e o cache na descrição dos componentes, as réplicas e o failover no diagrama de implantação, e a ordem das chamadas no diagrama dinâmico.
3. **O diagrama dinâmico mostra como os elementos do modelo estático colaboram num cenário, com as interações numeradas em ordem.** O c4model.com recomenda usá-lo com parcimônia, para cenários com interações complicadas ([Brown, c4model.com](../referencia/bibliografia.md#brown-c4-model-dinamico)).
4. **Tempo limite, repetição, disjuntor e fila agem juntos na falha de uma dependência.** A repetição atende falhas passageiras, e o disjuntor evita insistir numa dependência fora do ar ([Microsoft, *Retry pattern*](../referencia/bibliografia.md#microsoft-retry) e [Microsoft, *Circuit Breaker pattern*](../referencia/bibliografia.md#microsoft-circuit-breaker)).
5. **Táticas de desempenho e de segurança entram em conflito entre si e com as de confiabilidade.** As novas tentativas aumentam a carga sobre um serviço sobrecarregado, e o limite de requisições precisa valer para a soma das réplicas ([Amazon, *Timeouts, retries, and backoff with jitter*](../referencia/bibliografia.md#amazon-timeouts-retries) e [Microsoft, *Rate Limiting pattern*](../referencia/bibliografia.md#microsoft-rate-limiting)).
6. **A etiqueta verde de tática é convenção deste workshop.** O C4 não tem elemento para tática. A etiqueta traz o nome da tática e o número que a define, e a legenda de cada diagrama diz que ela é convenção ([Brown, c4model.com](../referencia/bibliografia.md#brown-c4-model)).

## Checklist antes de encerrar a sessão

- [ ] Sei dizer a diferença entre tática e mecanismo com um exemplo da minha solução.
- [ ] Cada etiqueta de tática que desenhei traz o número que a define.
- [ ] Meu diagrama dinâmico tem o cenário no título, as setas numeradas e a chamada que falha em destaque.
- [ ] Os elementos do diagrama dinâmico têm os mesmos nomes do diagrama de contêineres ou de componentes.
- [ ] Sei apontar o efeito colateral de cada tática que escolhi.
- [ ] Sei qual solução do meu trabalho vou usar no exercício 4.

## Autoavaliação

1. Consigo explicar para a minha equipe por que o tempo limite aparece no diagrama de componentes e a fila no de contêineres?
2. Sei desenhar, em ordem, o que acontece na minha solução quando a dependência mais instável cai?
3. Sei dizer quantas vezes a minha solução repete uma chamada e quanto tempo ela espera em cada tentativa?
4. Encontrei um conflito entre duas táticas da minha solução e sei qual decisão o resolve?
5. Que tática da minha solução hoje está só no código e merece uma etiqueta no diagrama?

## Referências

- [Amazon, *Timeouts, retries, and backoff with jitter*](../referencia/bibliografia.md#amazon-timeouts-retries). Tempo limite e repetição. <https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/>
- [Brown, *The C4 model for visualising software architecture*](../referencia/bibliografia.md#brown-c4-model). Elementos do modelo C4. <https://c4model.com/>
- [Brown, *Dynamic diagram*](../referencia/bibliografia.md#brown-c4-model-dinamico). Diagrama dinâmico do C4. <https://c4model.com/diagrams/dynamic>
- [Ferraiolo e Kuhn (1992), *Role-Based Access Controls*](../referencia/bibliografia.md#ferraiolo-kuhn-1992-rbac). Autorização por perfil. <https://csrc.nist.gov/pubs/conference/1992/10/13/rolebased-access-controls/final>
- [Fielding, Nottingham e Reschke (2022), RFC 9111](../referencia/bibliografia.md#fielding-2022-rfc9111). Validade do dado em cache. <https://www.rfc-editor.org/rfc/rfc9111>
- [Fowler (2014), *CircuitBreaker*](../referencia/bibliografia.md#fowler-2014-circuit-breaker). Disjuntor. <https://martinfowler.com/bliki/CircuitBreaker.html>
- [Hardt (2012), RFC 6749](../referencia/bibliografia.md#hardt-2012-oauth2). Credencial de cliente entre sistemas. <https://www.rfc-editor.org/rfc/rfc6749>
- [Hohpe e Woolf (2003), *Enterprise Integration Patterns*](../referencia/bibliografia.md#hohpe-woolf-2003-eip). Fila de mensagens. <https://www.enterpriseintegrationpatterns.com/>
- [Kubernetes, *Horizontal Pod Autoscaling*](../referencia/bibliografia.md#kubernetes-hpa). Réplicas com escala automática. <https://kubernetes.io/docs/tasks/run-application/horizontal-pod-autoscale/>
- [Microsoft, *Cache-Aside pattern*](../referencia/bibliografia.md#microsoft-cache-aside). Cache. <https://learn.microsoft.com/en-us/azure/architecture/patterns/cache-aside>
- [Microsoft, *Circuit Breaker pattern*](../referencia/bibliografia.md#microsoft-circuit-breaker). Disjuntor. <https://learn.microsoft.com/en-us/azure/architecture/patterns/circuit-breaker>
- [Microsoft, *Federated Identity pattern*](../referencia/bibliografia.md#microsoft-federated-identity). Autenticação pelo provedor de identidade. <https://learn.microsoft.com/en-us/azure/architecture/patterns/federated-identity>
- [Microsoft, *Gateway Offloading pattern*](../referencia/bibliografia.md#microsoft-gateway-offloading). Gateway de API. <https://learn.microsoft.com/en-us/azure/architecture/patterns/gateway-offloading>
- [Microsoft, *Queue-Based Load Leveling pattern*](../referencia/bibliografia.md#microsoft-queue-load-leveling). Fila e processamento assíncrono. <https://learn.microsoft.com/en-us/azure/architecture/patterns/queue-based-load-leveling>
- [Microsoft, *Rate Limiting pattern*](../referencia/bibliografia.md#microsoft-rate-limiting). Limite de requisições de quem chama. <https://learn.microsoft.com/en-us/azure/architecture/patterns/rate-limiting-pattern>
- [Microsoft, *Retry pattern*](../referencia/bibliografia.md#microsoft-retry). Repetição. <https://learn.microsoft.com/en-us/azure/architecture/patterns/retry>
- [Microsoft, *Throttling pattern*](../referencia/bibliografia.md#microsoft-throttling). Limite de requisições de quem recebe. <https://learn.microsoft.com/en-us/azure/architecture/patterns/throttling>
- [OWASP, *Authorization Cheat Sheet*](../referencia/bibliografia.md#owasp-authorization). Autorização. <https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html>
- [OWASP, *Logging Cheat Sheet*](../referencia/bibliografia.md#owasp-logging). Trilha de auditoria. <https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html>
- [Sakimura et al. (2014), *OpenID Connect Core 1.0*](../referencia/bibliografia.md#sakimura-2014-oidc). Login no provedor de identidade. <https://openid.net/specs/openid-connect-core-1_0.html>
- [Scott e Kazman (2009), *Realizing and Refining Architectural Tactics: Availability*](../referencia/bibliografia.md#scott-kazman-2009-disponibilidade). Tática, efeito colateral e redundância. <https://www.sei.cmu.edu/library/realizing-and-refining-architectural-tactics-availability/>
