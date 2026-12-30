# Parecer de curadoria

Curadoria do workshop, feita pelo `wksp-curador`. A primeira parte trata da sessão 3 (ARKH-168, rodada 1 de 2), conferida sobre o commit `4d73e16` do ramo `wksp/ARKH-168`. Em seguida vem a sessão 2 (estágio 12, ARKH-24), conferida sobre o commit `0fc1c6a` do ramo `wksp/ARKH-6`. A partir de "Veredito da sessão 1" ficam os registros da sessão 1, na ordem em que foram feitos.

## Sessão 4 (ARKH-176): execução complementar no draw.io, sem nova rodada

Pedida pela coordenação, em resposta ao bloqueio do draw.io. Detalhe no relatório de execução.

- Experimento A da oficina de ferramentas: executado, confere com a saída esperada.
- Experimento B: parcial. Título, fronteira, contêineres, sistema externo, setas 1 a 3 e etiqueta de tática feitos. Seta 4 não feita.
- Experimento D: parcial. O diálogo de exportação confere com o texto, mas o passo seguinte (**Salvar como**: Dispositivo ou Baixar) não está na oficina, e o PNG não foi gerado no navegador automatizado.
- Experimento C e oficina de carga e acesso: não executados.

**Observações para a autora (não são falhas da rodada):**
1. Passo 3 do experimento B: renomear o contêiner com Ctrl+A apaga a linha de tecnologia. O texto deveria dizer que a tecnologia é mantida, ou como escrever a segunda linha (Shift+Enter).
2. Experimento D: incluir o passo "Salvar como" (Dispositivo) entre "Exportar PNG" e o arquivo.
3. Legibilidade: no modelo dinâmico, o rótulo da seta 2 sai da margem da página, e o da seta 1 cai sobre a borda da caixa de origem. Vale reposicionar os rótulos no arquivo.

**Veredito:** a S4 continua sem aprovação geral. O experimento A está confirmado, B e D estão parciais, C e a oficina de carga não foram executados. Nenhuma devolução de texto nova.

## Sessão 4 (ARKH-176, rodada 2 de 2: revalidação dos itens devolvidos)

Revalidação sobre o commit `dacd365` (devolução da autora) e o registro de `ae2d44d`. Confere só as três falhas da rodada 1 e o que elas tocam.

- **Falha 1** (`oficina-de-ferramentas.md`, passo 3 do experimento C): ✅ corrigida. Agora diz "terceira tabela".
- **Falha 2** (`exercicios.md`, chamada 2): ✅ corrigida. O rótulo ficou "consulta a cobertura, sem resposta em 2 s, em". A cor vermelha tracejada foi para o enunciado do exercício, que agora diz "com a chamada 2 em vermelho tracejado".
- **Falha 3** (Scott e Kazman): ✅ corrigida. A bibliografia aponta o relatório no site do SEI e o PDF integral, e os dois respondem no G5. Conferi o PDF localmente (extração de texto): a definição de tática ("A tactic is a design decision that is influential in the control of a single quality attribute response") e a frase "Every design decision has side effects" estão na seção 1, página 2, do relatório. As três formas (active redundancy, passive redundancy e spare) são nomeadas na seção 2.3, nas páginas 10 e 11, com a página 11 trazendo as três. As citações conferem.

**Portões na revalidação:** G1 (137 testes), G2, G3, G5 (61 links, 0 falhas), G7 e a verificação de ocorrências de tom na S4 passaram localmente.

**Registro (G7):** a autora registrou de novo as páginas corrigidas. Marquei `curadoria: ok` em `do-cenario-ao-diagrama.md`, `estudo-de-caso.md`, `sintese-e-referencias.md`, `taticas-de-confiabilidade.md` e `exercicios.md`. Continuam `pendente` `oficina-de-ferramentas.md` e `oficina-de-carga-e-acesso.md`, pelos experimentos abaixo.

**Continua sem aprovação (pendência de execução, não é devolução à autora):** os experimentos B, C e D da oficina de ferramentas e os experimentos B, C e D da oficina de carga e acesso não foram refeitos no draw.io. O navegador automatizado não abre arquivo local. Sem essa execução, a S4 não tem aprovação geral. Recomendo levar isso à coordenação junto com este parecer, para que a execução manual entre na revisão do Marco.

**Veredito da rodada 2:** as três devoluções estão aprovadas. A S4 segue sem aprovação geral pela pendência de execução acima. Não há mais devolução de texto a fazer nesta rodada.

## Sessão 4 (ARKH-176, rodada 1 de 2)

Conferida sobre o commit `3932e73` do ramo `wksp/ARKH-176`, PR #7 em rascunho, com o relatório de execução da mesma rodada. Feita por `wksp-curador` (Executora Larissa Pires).

**Veredito da sessão 4: falhas.** Três falhas, todas devolvidas à Beatriz Rocha, e pendências de execução que impedem a aprovação, listadas abaixo. A S4 não foi aprovada nesta rodada.

### Portões

| Verificação | Resultado |
|---|---|
| G1 | ✅ 137 testes |
| Anonimização | ✅ |
| G2 | ✅ 44 páginas, 117 imagens, 13 exercícios |
| G3 | ✅ `zensical build --strict` sem avisos |
| G4 | ✅ nenhuma ocorrência na S4. As 8 ocorrências da S3 estão no parecer da S3 |
| G5 | ⚠️ local, 60 links, 0 falhas. Na CI, `web.archive.org/web/20071013125253/...` (IBM developerWorks) deu `timed out`. O link é pré-existente em `main` (bibliografia e S1), não é conteúdo novo. Sugestão: reexecutar a CI ou trocar por link equivalente da bibliografia, decisão do curador da S1 e da bibliografia |
| G6 (CI, run `52771732362`) | ✅ job G6: 27 diagramas verificados. Confere build e imagens, não o passo a passo |
| G7 | ✅ hashes conferidos. Cinco páginas da S4 marcadas `curadoria: ok` |

### Falhas

**Falha 1. Rótulo das setas do diagrama de contêineres aponta para a tabela errada.**

- Arquivo e linha: `docs/sessao-04-c4-taticas/oficina-de-ferramentas.md:99`.
- Trecho: "Troque o rótulo da seta da API para a fila pelo da **segunda** tabela do exercício e faça o mesmo com a seta do Worker para a fila."
- Obtido: o enunciado do exercício 1 (`exercicios.md:16`) diz que as táticas no diagrama de contêineres saem das setas da **terceira** tabela. A segunda tabela traz as chamadas do diagrama dinâmico, com outros rótulos, como "abre o disjuntor e publica a consulta pendente em".
- Esperado: "pelo da **terceira** tabela do exercício", como o passo 4 da mesma oficina já diz.

**Falha 2. Nota de instrução dentro da tabela do exercício 1.**

- Arquivo e linha: `docs/sessao-04-c4-taticas/exercicios.md:29`.
- Trecho: linha da segunda tabela, chamada 2: "consulta a cobertura, sem resposta em 2 s, **em (chamada que falha)**".
- Obtido: o texto "(chamada que falha)" aparece como parte do rótulo. O participante tende a copiá-lo para a seta. A falha já é marcada em vermelho pela oficina, e o modelo usa o rótulo "consulta a cobertura, sem resposta em 2 s, em" com a tecnologia entre colchetes.
- Esperado: rótulo "consulta a cobertura, sem resposta em 2 s, em", sem a nota.

**Falha 3. Atribuição a Scott e Kazman não conferida.**

- Arquivos e trechos: `docs/sessao-04-c4-taticas/do-cenario-ao-diagrama.md` (definição de tática, "Scott e Kazman definem tática como..."); `docs/sessao-04-c4-taticas/taticas-de-confiabilidade.md`, ficha de failover ("Scott e Kazman descrevem três formas de manter uma cópia pronta para assumir: redundância ativa, redundância passiva e reserva"); `docs/sessao-04-c4-taticas/sintese-e-referencias.md`, ideia 1.
- Obtido: o DOI `10.1184/R1/6582884.v1` redireciona para o figshare, que responde 403 à automação. O relatório não foi acessível, e a definição e as três formas não puderam ser conferidas. O link responde (G5), mas isso não confirma o conteúdo.
- Esperado: indicar a seção ou a página do relatório em que está cada afirmação, ou uma cópia legível (por exemplo, a página da biblioteca do SEI). Se não houver cópia verificável, trocar a atribuição nominal por "conceito geral" com a fonte citada só como referência de leitura, como a própria bibliografia já faz com o livro de Bass.
- Observação: este é o mesmo tipo de pendência da falha 3 da S3 (atribuição a Bass). A bibliografia diz que a S4 não usa o livro, o que está correto.

### Pendências que impedem a aprovação

Estas não são falhas de texto. São itens que não executei ou não consegui conferir nesta rodada, e por isso não os aprovo.

- **Experimentos B, C e D da oficina de ferramentas e experimentos B, C e D da oficina de carga e acesso** não foram refeitos no draw.io. Abrir o arquivo pelo **Arquivo > Abrir de > Dispositivo...** não funcionou no navegador automatizado. Confirmei por leitura: os menus usados (Salvar, Salvar como, Exportar...), o XML do modelo dinâmico (setas 1 a 3, seta 2 vermelha tracejada) e a presença do nó **Pod da API x4** no diagrama de produção da S3. A rodada 2 precisa de um executor com acesso ao draw.io, ou de um humano.
- **Exercícios 2, 3 e 4:** não resolvidos por mim no draw.io. O exercício 4 depende de uma solução do participante.
- **Tempo das entregas mínimas:** não cronometrado. A afirmação de que a entrega mínima cabe no bloco fica sem aprovação.
- **Legibilidade dos diagramas à página:** o teste `tests/test_legibilidade.py` passa, mas não fiz inspeção visual, porque o site não pôde ser aberto no navegador.

### Conferências de conteúdo

- Diagrama dinâmico do C4 (c4model.com/diagrams/dynamic): definição, estilos e recomendação de parcimônia conferidos por texto. ✅
- Microsoft, *Retry pattern*; Amazon, *Timeouts, retries, and backoff with jitter*; Fowler, *CircuitBreaker*: afirmações específicas conferidas por texto. ✅
- Scott e Kazman (2009): não conferido (falha 3).
- Demais fontes da S4 (Microsoft, OWASP, RFC 6749, RFC 9111, OpenID Connect, Hohpe e Woolf, Kubernetes): links responderam (G5). O texto não foi conferido nesta rodada.
- Informação frágil: nenhum dia, data, horário ou total de tempo por extenso. ✅
- Marcadores proibidos: nenhum. ✅
- Tom (G4) e registro (G7): ✅ para a S4.

### Registro (G7)

Marcadas `curadoria: ok`: `diagrama-dinamico.md`, `exemplo-arquitetural.md`, `taticas-de-desempenho.md`, `taticas-de-seguranca.md` e `index.md`. Ficam `pendente`: `exercicios.md` (falha 2), `oficina-de-ferramentas.md` (falha 1), `oficina-de-carga-e-acesso.md` (pendências de execução), `do-cenario-ao-diagrama.md`, `taticas-de-confiabilidade.md`, `estudo-de-caso.md`, `sintese-e-referencias.md` (falha 3). O `estudo-de-caso.md` cita Scott e Kazman na tabela de conflitos, por isso também fica pendente.

### Devolução

Ação pedida à Beatriz Rocha: corrigir as falhas 1, 2 e 3, na própria página, e registrar de novo no G7. Na revalidação, confiro só essas páginas e o que elas afetam.

Rodada 1 de 2. Se a revalidação ainda falhar, a segunda rodada é a última; o histórico vai no veredito para a Beatriz levar ao solicitante.

## Sessão 3 (ARKH-168, rodada 1 de 2)

Conferida sobre o commit `4d73e16` do ramo `wksp/ARKH-168`, PR #5 em rascunho, com o relatório de execução da mesma rodada.

**Veredito atual da sessão 3: aprovado para a revisão humana, com ressalvas** (rodada 3, commit `80c2e0e`; ver a seção "Rodada 3" abaixo). Na rodada 1 foram cinco falhas, e na rodada 2 restou uma. As duas estão resolvidas. Os portões estão verdes (G1 a G3, G5, G7 e o G6 da CI no commit final). Os históricos das rodadas 1 e 2 seguem abaixo.

### Portões

| Verificação | Resultado |
|---|---|
| G1 | ✅ 130 testes |
| Anonimização | ✅ |
| G2 | ✅ 32 páginas, 64 imagens, 10 exercícios |
| G3 | ✅ `zensical build --strict` sem avisos |
| G4 | ⚠️ 7 ocorrências, todas justificadas abaixo |
| G5 | ✅ 47 links externos, 0 falhas |
| G6 (CI, run `51390943927`) | ✅ os dois jobs. Confere build e imagens, não o passo a passo |
| G7 | ✅ hashes conferidos. Os marcadores de curadoria estão atualizados (ver a seção de registro) |

### Falhas

**Falha 1. Caminho de exportação das oficinas não existe no draw.io em português.**

- Arquivos e linhas: `docs/sessao-03-c4-implantacao/oficina-de-ferramentas.md:97` e `docs/sessao-03-c4-implantacao/oficina-de-producao.md:80`.
- Trecho: "Exporte a imagem pelo menu **Arquivo > Exportar como > PNG**, com **Incluir uma cópia do meu diagrama** marcada, e clique em **Exportar**."
- Obtido: o menu **Arquivo** tem **Exportar...**. O diálogo abre com PNG já escolhido, a caixa **Incluir uma cópia do meu diagrama** já marcada, e o botão de confirmação **Exportar PNG**.
- Esperado: o caminho que o participante encontra na interface.
- Correção: "Arquivo > Exportar...", formato PNG, com **Incluir uma cópia do meu diagrama** marcada, e clique em **Exportar PNG**.
- Nota: a mesma frase aparece nas sessões 1 e 2 (`sessao-01-c4-e-requisitos/oficina-de-ferramentas.md:94`, `sessao-02-c4-conteineres-e-componentes/oficina-de-ferramentas.md:95` e `oficina-de-componentes.md:94`, além de `oficina-de-mecanismos.md:79` para salvar). Essas sessões já estavam curadas. A líder decide se a correção vai para elas também. Verifiquei só a interface nova, que é a padrão. A interface clássica não foi conferida.

**Falha 2. Enunciado do exercício 2 em parágrafos corridos.**

- Arquivo e linhas: `docs/sessao-03-c4-implantacao/exercicios.md:68` a `:75` (a instrução da linha 68 e a `!!! note` das linhas 70 a 75, com o texto da produção).
- Trecho: três parágrafos com os nós, as sub-redes, as réplicas, a VPN, o banco em espera e as rotinas de operação.
- Problema: o padrão diz que o enunciado tem uma ou duas frases e que os dados vêm em tabela, "nunca em parágrafo longo". O degrau 2 admite texto corrido com dois ou três elementos internos, e aqui são mais de dez.
- Correção: enunciado de uma ou duas frases, mais uma tabela de elementos com as colunas Elemento, Tipo, Dentro de e Cópias, como no exercício 1. As rotinas de cópia de segurança e de revisão de firewall, que a resposta põe fora do diagrama, podem ficar numa linha da tabela ou ser cortadas.

**Falha 3. Atribuição a Bass, Clements e Kazman não verificada.**

- Arquivos e linhas: `docs/sessao-03-c4-implantacao/disponibilidade-e-ambientes.md:7` (réplicas como tática de desempenho e de disponibilidade), `:17` (redundância ativa, passiva e reserva fria), `sintese-e-referencias.md:11` (ideia 5) e a entrada em `sintese-e-referencias.md:35`.
- Obtido: a página do SEI é só a ficha do livro, e não contém o trecho. Não achei fonte secundária confiável. Isto não prova erro, só que a atribuição não foi conferida.
- Esperado: página ou capítulo do livro que sustente as três formas e a classificação, ou uma fonte secundária verificável. Se não houver, tirar a atribuição nominal e apresentar a ideia como conceito geral.

**Falha 4. Padrões de contraste no texto.**

- `docs/sessao-03-c4-implantacao/docker-e-kubernetes-no-c4.md:36`: "Um diagrama de implantação não substitui o arquivo de configuração do cluster nem o inventário de servidores: ele mostra as decisões…". É o padrão "não é X, é Y" do humanizer. Correção: afirmar o que o diagrama mostra, sem a negação.
- `docs/sessao-03-c4-implantacao/zonas-de-rede-e-nuvem-hibrida.md:20`: "Se o desenho mostrar uma seta assim, ou a seta está errada ou a rede está." É um fecho de efeito com "ou… ou". Correção: frase afirmativa, sem o remate.

**Falha 5. Termo em inglês sem itálico na primeira aparição.**

- `docs/sessao-03-c4-implantacao/index.md:15`: "…zonas de rede, réplicas, balanceador e failover…". A regra pede o termo em itálico na primeira aparição. Correção: *failover*.

### G4, justificativas

As 7 ocorrências do relatório de tom foram lidas no contexto. Nenhuma é cacoete, metáfora ou coloquialismo. Justifico cada uma:

| Arquivo | Ocorrência | Justificativa |
|---|---|---|
| `estudo-de-caso.md` | `STACCATO-MEDIA` 13,0, "A equipe da ativação tomou quatro decisões…" | Frases de fato, curtas por necessidade. Sem efeito de ritmo |
| `estudo-de-caso.md` | `STACCATO-MEDIA` 13,7, "O orquestrador roda em dois servidores…" | Idem. Descreve a topologia |
| `estudo-de-caso.md` | `STACCATO-MEDIA` 12,5, "O arquivo editável está em…" | Linha de referência ao `.drawio`, repetida em todas as páginas com diagrama |
| `estudo-de-caso.md` | `REMATE-SEM-DADO`, "O banco primário fica num servidor próprio, na mesma zona." | É informação da topologia, e não remate retórico |
| `exemplo-arquitetural.md` | `STACCATO-MEDIA` 12,5, "O arquivo editável está em…" | Igual à linha de referência acima |
| `oficina-de-ferramentas.md` | `STACCATO-MEDIA` 13,0, "Os demais nós, instâncias e sistemas externos ficam para depois da aula…" | Instrução de procedimento |
| `oficina-de-producao.md` | `REMATE-SEM-DADO`, "Com isso pronto, passe ao experimento C." | Instrução de procedimento |
| `exercicios.md` (rodada 2) | `REMATE-SEM-DADO`, "Decida o tipo de cada elemento e quais linhas não entram no diagrama." | Instrução de procedimento do enunciado |

### Itens não executados ou não conferidos

- Entrega mínima "cabe no bloco": não cronometrei. Não aprovo.
- Desenho completo no draw.io: não refiz as oficinas B e C no navegador. Conferi o modelo e as respostas de referência por leitura do XML.
- Exercício 4: sem resposta de referência, por ser do participante.
- NIST SP 800-41 e 800-77: os links respondem, mas o conteúdo não foi conferido em profundidade. A conferência do capítulo fica para a revisão humana.
- Humanizer: a declaração de `humanizer: ok` no registro não foi reproduzida.
- Trechos da documentação do Kubernetes: conferidos por resumo. Conferir a redação literal antes de citar.

### Conferido sem falha

- Escopo do diagrama de implantação, nó de implantação e contêiner Docker, no c4model.com.
- Paridade entre ambientes, no *The Twelve-Factor App*, em texto literal.
- Objetivos do `index.md` da S3 iguais aos do plano pedagógico.
- Bibliografia: as sessões que citam cada fonte conferem com as páginas.
- Coerência com as sessões 1 e 2: cenário da Black Friday, contêineres, sistemas externos.
- Respostas de referência dos exercícios 1 e 2 conferem com os diagramas `.drawio` de referência.
- Informação frágil: nenhum dia, data ou horário. Os minutos aparecem só na coluna Tempo.
- Marcadores proibidos: nenhum.

### Registro (G7) e curadoria

- Marcados `curadoria: ok`: `diagrama-de-implantacao.md`, `exemplo-arquitetural.md` e `estudo-de-caso.md` (S3); `docs/index.md` (inicial); e, da S2, `index.md`, `exercicios.md`, `exemplo-arquitetural.md` e `sintese-e-referencias.md`. Os quatro da S2 foram alterados neste PR e as mudanças foram conferidas agora.
- Mantidos `curadoria: pendente`: `disponibilidade-e-ambientes.md`, `docker-e-kubernetes-no-c4.md`, `zonas-de-rede-e-nuvem-hibrida.md`, `sintese-e-referencias.md`, `exercicios.md`, `oficina-de-ferramentas.md`, `oficina-de-producao.md` e `index.md` (S3); `oficina-de-ferramentas.md`, `oficina-de-componentes.md` e `oficina-de-mecanismos.md` (S2); e `docs/referencia/bibliografia.md`.

### Histórico

- Rodada 1 (ARKH-168, commit `4d73e16`): cinco falhas devolvidas à autora de workshops: exportação das oficinas, enunciado do exercício 2, atribuição a Bass não conferida, dois contrastes no texto e `*failover*` sem itálico.
- Rodada 2 (ARKH-168, commit `e35964a`): as falhas 1, 2, 4 e 5 estão resolvidas, e a parte da falha 3 que trata da atribuição a Bass também. Falha residual: a ideia 5 de `sintese-e-referencias.md` cita o c4model.com para réplicas, número de cópias no canto e seta de replicação. O site define instâncias de software num ambiente, e não isso. A citação precisa sair dessa parte da frase ou ser trocada por uma fonte que sustente a afirmação.
- Correção fora de rodada, autorizada pela coordenadora (Diana Lopes), commits `5b5183f` e `80c2e0e`: a ideia 5 da síntese passou a citar o c4model.com só pelo que o site sustenta, e as duas setas e as bordas dos diagramas de implantação foram corrigidas. Os links do NIST passaram para DOI, e o `verificar_links.py` ganhou conferência por GET quando o HEAD dá 404.
- **Veredito final da sessão 3, após a conferência da rodada 3: aprovado para a revisão humana, com ressalvas** (ver a seção "Rodada 3" abaixo). A falha residual da rodada 2 está resolvida.

### Rodada 3 — conferência autorizada (commit `80c2e0e`)

Escopo fixado pela coordenadora: a ideia 5 da síntese, as setas e as bordas, a CI no último commit e este parecer.

| Item | Resultado | Evidência |
|---|---|---|
| Ideia 5 da síntese | ✅ | A citação ao c4model.com cobre só as instâncias. Número de cópias e seta de replicação aparecem como convenção deste workshop, sem citação |
| Seta de replicação em `contratacao-implantacao-producao` | ✅ | Conferida no PNG renderizado: a seta do banco primário ao banco em espera aparece com ponta, e o rótulo está acima da linha |
| Seta do firewall para a Gerência de Rede em `ativacao-rede-implantacao-producao` | ✅ | Conferida no PNG renderizado: seta visível com ponta, e o rótulo abaixo da linha |
| Bordas dos nós nesses dois diagramas | ✅ | As bordas do banco primário, do banco em espera e do Banco de Ativações aparecem inteiras |
| CI no `80c2e0e` | ✅ | Execução `51395425598` com `headSha` igual ao commit, e os dois jobs com `success` |
| Demais diagramas (homologação, modelo, outros passos) | não conferidos por mim | Fora do escopo autorizado. A autora informa ter convertido e aberto os seis diagramas e os oito passos |
| G1, G2, G3, G5, G7 e `gerar_diagramas.py --verificar` | ✅ | G5 em duas execuções seguidas: 47 links, 0 falhas. Os DOIs do NIST respondem 200 |

**Ressalvas que seguem sem execução** (a própria autora as lista para o solicitante):

- o tempo das oficinas não foi cronometrado, e a entrega mínima "cabe no bloco" não está comprovada;
- os experimentos B e C das oficinas não foram refeitos no draw.io pelo participante;
- o conteúdo das publicações do NIST não foi conferido em profundidade, só os endereços;
- a mudança em `scripts/verificar_links.py`, que faz GET quando o HEAD dá 404, foi feita pela autora. Ela não afrouxa o gate para link quebrado, porque o GET também reprova, mas merece revisão humana.

**Veredito, em uma frase:** aprovado para a revisão humana. As falhas devolvidas estão resolvidas. Os itens das ressalvas não foram executados por mim, e por isso não aparecem como aprovados.

## Sessão 2 (estágio 12)

**Veredito: pronto para revisão humana.** As 11 páginas da S2 e a página inicial foram conferidas. As citações batem com a bibliografia e com as fontes, nenhum trecho do capítulo anexado foi copiado, não há link quebrado nem informação frágil, e as 23 páginas do `nav` estão com `curadoria: ok`.

### Portões e site publicado

| Verificação | Resultado |
|---|---|
| G1 | ✅ 125 testes |
| G2 | ✅ 21 páginas, 44 imagens, 7 exercícios |
| G3 | ✅ sem avisos |
| G4 | ✅ `revisar_tom.py --estrito`, 0 ocorrências |
| G5 | ✅ 40 links externos, 0 falhas |
| G6 | ✅ |
| G7 | ✅ 23 páginas com hash conferido |
| Anonimização | ✅ |
| Links internos e âncoras no build local | ✅ 23 páginas, 1825 links, 0 erros |
| Site publicado (`0fc1c6a`, `Publicar site` com `success`, `build_type: workflow`, `mkdocs-material-9.7.6`) | ✅ 23 páginas, 1796 links e âncoras, 0 erros |
| Âncoras dos exercícios da S2 citadas em outras páginas | ✅ exercícios 1 (4 links), 2 (4), 3 (5) e 4 (4), todas existentes |

### Citações

- As páginas da S2 citam 18 das 23 fontes. Juntando as duas sessões, toda fonte da bibliografia é citada por pelo menos uma página, e toda citação aponta para uma entrada que existe.
- O campo "Páginas que citam" e a coluna do índice passaram a ser gerados a partir das citações reais e dos nomes do `nav`, para as duas sessões. A S2 deixou de aparecer como "em produção". Brown (2018) é citado só na S1, e a indicação de S2 saiu dessa entrada.
- **Afirmações atribuídas ao livro *The C4 Model* (Brown, 2026), conferidas contra o capítulo 5 anexado:**
  - o diagrama é apresentado por intenção, escopo, conteúdo, utilidade e público;
  - a tecnologia do componente é o *framework* ou a biblioteca;
  - os componentes refletem o estilo do código, seja em camadas, seja porta e adaptador;
  - o nível 3 é opcional, não serve para armazenamentos de dados nem para aplicações muito simples, e vale para aplicações maiores;
  - o exemplo do livro monta o diagrama de componentes fluxo a fluxo.

  O livro diz "Generally not" na pergunta sobre recomendação, mas também que recomenda o diagrama "to most engineering teams as an optional level of detail". A frase do workshop, "não o recomenda para toda equipe", fica entre as duas e foi aceita. Para o capítulo 4 (contêineres), conferi só a estrutura, pelo sumário publicado pela editora.
- **Cópia do PDF:** comparei todas as páginas e todos os SVGs de `docs/` com o texto do capítulo, por sequências de 6 palavras, e não houve coincidência. Os casos da S2 (Reclame Aqui, ativação de rede e contratação de banda larga) são do workshop, e o exemplo do livro não foi reproduzido. O PDF foi baixado numa pasta fora do repositório só para a conferência e apagado em seguida.
- As demais afirmações também conferem com as fontes citadas:
  - a definição de contêiner e de componente e o diagrama de implantação fora do escopo (c4model.com);
  - a definição de tática (Bass, Clements e Kazman);
  - os estados do disjuntor (Fowler, 2014);
  - a integração síncrona e a assíncrona (Hohpe e Woolf);
  - o padrão porta e adaptador (Cockburn).

### Informação frágil

A varredura cobriu as 11 páginas da S2, `docs/index.md` e os SVGs da S2. Fora da coluna Tempo e da linha de soma do roteiro, só apareceram medidas dos cenários ("até 2 minutos", "600 reclamações em uma hora", "até 30 min depois do fim da janela", "20 mil contratações por hora"), que são dados do exercício. As oficinas falam em "o bloco" e em "os minutos finais do bloco", sem número.

### Oficinas depois da R1 (`0fc1c6a`)

`oficina-de-ferramentas.md` e `oficina-de-componentes.md` agora dizem que o bloco comporta a entrega mínima e o experimento C, e que o restante fica para depois da aula. A redação bate com a estimativa do executor e com "Como conduzir". As duas foram conferidas por último, depois do commit do técnico.

### Revisão editorial

Usei o humanizer como lista de conferência no texto da S2, procurando travessões no corpo do texto, contrastes artificiais, inflação e vocabulário de chavão. Não encontrei ocorrências e não fiz correção pontual.

## Veredito da sessão 1

**Pronto para revisão humana.** A varredura final pela regra de informação frágil (revisão 4 da skill) não encontrou dia, data, horário nem total da agenda no texto publicado, e os minutos aparecem só na coluna Tempo do roteiro (veja [Varredura de informação frágil](#informacao-fragil)). As 4 páginas que voltaram a pendente foram conferidas, e as 13 páginas do `nav` estão com `curadoria: ok`. G1 a G7, a anonimização e os links do site publicado estão verdes. As seções que vêm depois da varredura registram as rodadas anteriores, e os números de exercício, tempos e casos citados nelas se referem a versões anteriores do material.

<a id="informacao-fragil"></a>

## Varredura de informação frágil (revisão 4 da skill)

A varredura foi feita sobre o commit `bc640a4`, que é também o commit publicado (execução 46701258944 de `Publicar site`, `success`).

**O que procurei:** dias da semana; datas e meses; horários (`1h51`, `das 10h`); totais por extenso (`120 minutos`, `duas horas`); minutos e horas em qualquer lugar; e palavras de agenda (semana, amanhã, próximo encontro, manhã, tarde, noite). A busca cobriu o Markdown de `docs/`, o texto e o `<desc>` dos 22 SVGs, `mkdocs.yml` e `workshop.toml`. No site publicado, conferi as páginas inicial, da S1, dos exercícios e da oficina.

| Onde apareceu | Classificação | Decisão |
|---|---|---|
| Coluna Tempo do roteiro da S1 e a linha de soma (**111 min**) | Permitido pela regra; a linha de soma é conferida pelo G1 | Fica |
| `docs/index.md`: "dois encontros remotos de cerca de duas horas cada" | Formulação indicada pela própria regra | Fica |
| Dias da semana e horários dentro dos casos e cenários: "Segunda-feira depois de feriado", "Manutenção de terça-feira, das 1h às 5h", "toda terça-feira, das 1h às 5h", "pico de segunda-feira de manhã", "Turno da noite", "Primeira semana de trabalho" | Dados do exercício | Ficam |
| Medidas dos cenários, dos exemplos do FURPS+ e das figuras ("até 2 min", "4 horas", "30 min de treinamento", "99% em 30 min") | Dados do exercício | Ficam |
| Anos nas citações (Grady, 1992; Bass et al., 2021) | Referência bibliográfica | Ficam |
| Pergunta-guia da S1 ("entender amanhã a solução") e visão geral da S2 ("conferir mais tarde") | Uso retórico, não é agenda | Ficam |

**Fora da coluna Tempo:** "Como conduzir" e a oficina falam só em "o tempo do bloco", "nos minutos finais do bloco" e "no tempo do bloco 9", sem número. O título do roteiro é `## Roteiro da sessão`, também no site publicado. Não sobrou "quarta", "sexta", "1h51", "120 min", "20 minutos" nem "fim dos 20" no Markdown nem no HTML publicado.

**Correções pontuais:** nenhuma foi necessária.

**Observação, sem devolução:** "Como conduzir" pede para distribuir o modelo `.drawio` "antes do bloco 5". No roteiro, o bloco 5 é o estudo de caso, e a oficina é o bloco 6. A instrução continua correta, porque o modelo chega antes da oficina, mas fica a dúvida se o número é intencional. Dono: organizador.

**Portões e links no `bc640a4`:** G1 ✅ (113 testes) · G2 ✅ · G3 ✅ · G4 ✅ (`--estrito`, 0 ocorrências) · G5 ✅ (19 links, 0 falhas) · G7 ✅ · anonimização ✅. Links internos e âncoras: 819 no build local e 832 no site publicado, sem erro (`build_type: workflow`, `mkdocs-material-9.7.6`).

**Curadoria:** `docs/index.md`, `sessao-01/index.md`, `exercicios.md` e `oficina-de-ferramentas.md` mudaram só para tirar informação frágil, sem citação nova. Agora estão com `curadoria: ok`.

<a id="revisao-de-links"></a>

## Revisão geral de links (F7-A4)

A revisão foi feita sobre o commit `f438409`, que é também o commit publicado.

| Verificação | Como | Resultado |
|---|---|---|
| Links locais e âncoras no Markdown | G2 (`validate_content.py --all`) | ✅ 11 páginas, 22 imagens, 3 exercícios, sem erro |
| Build sem aviso | G3 (`mkdocs build --strict`) | ✅ nenhum aviso de link ou âncora |
| Links internos e âncoras no HTML construído | Script do curador que percorre `site/` e confere cada `href` e `src` interno contra o arquivo e o `id` de destino | ✅ 13 páginas, 819 links, 0 erros |
| Âncoras de exercício citadas em outras páginas | Levantamento de todo link `exercicios.md#N-...` | ✅ `#1-...` (7 links), `#2-...` (9), `#3-requisitos-de-qualidade-no-formato-do-qaw` (8), todas existentes; nenhum link para o antigo exercício 4 |
| Links externos | G5 (`verificar_links.py`) | ✅ 19 links, 0 falhas, nenhum em `links_ignorados` |
| Site publicado | `build_type` = `workflow`; última execução de `Publicar site` (46651009185, `f438409`) com `success`; meta `generator` = `mkdocs-material-9.7.6`; o mesmo script percorreu https://arkhibr.github.io/workshop-solucao-tecnica-arquitetura/ | ✅ 13 páginas, 832 links e âncoras, 0 erros |

**Endereço antigo:** o endereço do tempo da origem "Deploy from a branch", como `.../docs/sessao-01-c4-e-requisitos/estudo-de-caso.html`, responde 404. A publicação por GitHub Actions usa endereços sem `docs/` e sem `.html` (`.../sessao-01-c4-e-requisitos/estudo-de-caso/`). Nenhuma página do site aponta para o formato antigo, mas um endereço salvo antes da troca de origem não abre mais.

**Correções de link:** nenhuma foi necessária.

## Curadoria das páginas ajustadas em F7-A1 a F7-A3

São 10 páginas: `docs/index.md`, as duas visões gerais de sessão, `exercicios.md`, `espaco-do-problema-e-da-solucao.md`, `modelo-c4-contexto.md`, `requisitos-furps.md`, `cenarios-de-qualidade-qaw.md`, `sintese-e-referencias.md` e `oficina-de-ferramentas.md`.

- As mudanças trocam as referências ao exercício 4, que foi removido, ajustam os tempos do roteiro e ampliam o exercício 3 para seis cenários. Nenhuma citação foi acrescentada ou removida, e as páginas que citam cada fonte continuam as mesmas da bibliografia.
- O roteiro da S1 soma 111 min (5, 10, 15, 15, 10, 20, 10, 6 e 20), igual a `duracao_min`.
- No exercício 3, o pedido E ("+") é tratado como restrição de interface, o que confere com a descrição do "+" em Eeles (2005). A observação sobre segurança em F segundo Eeles foi mantida.
- G4 com `--estrito` deu 0 ocorrências. Usei o humanizer como lista de conferência no texto novo e não fiz correção pontual.

<a id="revisao-apos-solicitante"></a>

## Revisão depois das alterações do solicitante

O solicitante alterou 12 páginas nos commits `2a18f08` a `f56e5aa`. Houve três tipos de mudança: o caso fictício passou a ser o Sistema de Ativação de Rede de uma operadora; os exercícios foram reduzidos a quatro, todos aplicados, com resposta em `??? success`; e entraram figuras SVG nas páginas de conceito, com os diagramas construídos em passos.

**Portões no `f56e5aa`, depois da marcação:** G1 ✅ · G2 ✅ · G3 ✅ sem avisos · G4 ✅ (`--estrito`, 0 ocorrências) · G5 ✅ (19 links, 0 falhas) · G6 ✅ · G7 ✅ · anonimização ✅. Nenhuma página tem marcador proibido.

**Citações:**

- Todas as citações apontam para uma das 10 âncoras da bibliografia, e cada fonte continua citada por pelo menos uma página.
- As páginas que citam cada fonte são as mesmas da rodada anterior, então a lista "Páginas que citam" da bibliografia não mudou. Só a data de conferência foi atualizada.
- As afirmações novas atribuídas a fontes conferem:
  - "segurança em F segundo Eeles", na página do QAW e na resposta do exercício 3;
  - "escalabilidade em P neste workshop", coerente com a observação sobre Eeles em `requisitos-furps.md`;
  - fronteira do sistema "pelo que uma equipe possui e implanta", no exemplo arquitetural e no estudo de caso, conforme a página de sistema de software do c4model.com;
  - rótulo de seta com verbo e objeto, conforme a lista de verificação do c4model.com.
- Os cenários por atributo e os números dos casos são dados ilustrativos dos sistemas do workshop e não dependem de fonte.

**Revisão editorial:** usei o humanizer como lista de conferência no texto novo, procurando travessões, contrastes artificiais, inflação e vocabulário de chavão. Não encontrei ocorrências e não fiz correção pontual.

**Observação, sem devolução:** o estudo de caso monta o diagrama em seis passos, e a seção 3.1 da skill fala em cinco passos para o diagrama de exemplo. O exemplo arquitetural segue os cinco passos. Como o estudo de caso foi aprovado pelo solicitante, deixo a decisão com a revisão humana.

## Portões

| Portão | Resultado | Observação |
|---|---|---|
| G1 | ✅ 111 testes | |
| G2 | ✅ | |
| G3 | ✅ sem avisos | |
| G4 | ✅ `revisar_tom.py --estrito`, 0 ocorrências em `docs/` | Nada a justificar |
| G5 | ✅ 19 links externos, 0 falhas | Nenhum link em `links_ignorados` |
| G6 | ✅ 3 diagramas | Conferido pelo executor na F5 |
| G7 | ✅ | Hash de todas as 13 páginas do `nav` conferido, também depois das devoluções |
| Anonimização | ✅ | |

## Bibliografia contra as citações

Todas as citações das páginas da sessão 1 apontam para uma âncora que existe em `docs/referencia/bibliografia.md`, e as 10 fontes da bibliografia são citadas por pelo menos uma página. Os links externos fora da bibliografia são só o endereço do draw.io no navegador (`docs/index.md` e a oficina), que consta da entrada `drawio-docs`.

Conferi cada afirmação atribuída a uma fonte contra o texto da fonte:

| Fonte | Afirmações conferidas | Resultado |
|---|---|---|
| Jackson (2001) | Requisitos descrevem o mundo do problema e a especificação descreve a máquina | Confere |
| Brown, c4model.com | Sistema em escopo como caixa única; nível 4 gerado por ferramenta; lista de verificação (título, legenda, rótulo com intenção); fronteira do sistema ligada à equipe que constrói, é dona e implanta | Confere com as páginas de abstrações, de código e de lista de verificação |
| Brown (2018) | Quatro níveis de zoom, analogia com mapa, tecnologia nas relações do nível 2 | Confere |
| Barbacci et al. (2003) | Oito etapas do QAW, aplicação antes de a arquitetura estar definida | Confere |
| Bass, Clements e Kazman (2021) | Cenário em seis partes | Confere |
| ISO/IEC 25010 | Interoperabilidade em compatibilidade, tolerância a falhas em confiabilidade, testabilidade em manutenibilidade, segurança como característica própria | Confere |
| draw.io | Biblioteca de formas C4 | Confere; o caminho do menu está impreciso (D3) |
| Grady (1992) e Eeles (2005) | Origem do FURPS+ e categorias | Diverge em dois pontos (D1 e D2) |

### Ajustes feitos na bibliografia

- A coluna e o campo "Sessões" viraram "Páginas que citam", com link para cada página de tema da S1. A S2 aparece como prevista nas fontes de C4, draw.io e cenários.
- A entrada do site do C4 ganhou as três páginas citadas que faltavam: lista de verificação, sistema de software e diagrama de código.
- As entradas de Grady e Eeles agora dizem que o "+" é de Grady (1992), como o próprio Eeles registra, e listam onde Eeles coloca segurança, testabilidade, manutenibilidade e escalabilidade.

## Devoluções da primeira rodada

| Item | Dono | Arquivo e trecho | Problema | Correção sugerida |
|---|---|---|---|---|
| F6-D1 | wksp-conteudista | `docs/sessao-01-c4-e-requisitos/requisitos-furps.md`, 2º parágrafo: "Peter Eeles retomou o modelo para requisitos de arquitetura e acrescentou o '+'" | O artigo de Eeles atribui o FURPS+ completo, com o "+", a Robert Grady, "as presented in Robert Grady, Practical Software Metrics…, 1992". Eeles não criou o "+". | Atribuir o FURPS+ a Grady (1992) e dizer que Eeles o aplica a requisitos de arquitetura e descreve o "+" como categorias que em geral representam restrições. Opcional, no 3º parágrafo: Eeles só diz que o "+" reúne restrições; o motivo ("vem de uma decisão já tomada, de um contrato ou de um sistema existente") é explicação do workshop, e a citação fica melhor logo depois da primeira oração. |
| F6-D2 | wksp-conteudista ‖ wksp-pedagogo | `requisitos-furps.md`, tabela dos oito atributos, linha "Escalabilidade" ‖ `docs/sessao-01-c4-e-requisitos/exercicios.md`, linha 117: "Escalabilidade costuma aparecer em P (capacidade)" | Eeles, a fonte do FURPS+ citada no material, lista escalabilidade em suportabilidade (S). A página diz que a categoria varia "conforme o autor" sem mostrar a variação, e o exercício afirma que P é o usual. | Manter P como escolha do workshop e registrar a alternativa. Na tabela, a observação pode dizer que Eeles lista escalabilidade em S e que o workshop adota P, como capacidade. No exercício, trocar "costuma aparecer em P" por uma frase que apresente P como a escolha do workshop e S como a classificação de Eeles. O gabarito do exercício 5 não muda. |
| F6-D3 | wksp-tecnico | `docs/sessao-01-c4-e-requisitos/oficina-de-ferramentas.md`, último parágrafo: "fica em **Mais formas > C4**" | Segundo a página oficial do draw.io, o caminho é *Mais formas*, depois a biblioteca C4 na seção *Software*, depois *Aplicar*. Sem o último passo a biblioteca não aparece. | Completar o caminho: **Mais formas**, marcar **C4** na seção *Software* e clicar em **Aplicar**. |

## Decisão F5-O3: abas "macOS" e "Windows e Linux"

**Decisão: as abas ficam como estão.** O padrão pede o par "macOS / Linux" e "Windows" porque, nas oficinas de terminal, os comandos de macOS e Linux são iguais. Nesta oficina não há comando de terminal. O conteúdo das abas são atalhos de teclado do draw.io no navegador, e nesse caso o par muda: o macOS usa Cmd, enquanto Windows e Linux usam Ctrl. Seguir o rótulo do padrão ao pé da letra poria o atalho errado na aba do Linux. A regra que importa no padrão é que o participante de cada plataforma encontre a sua aba, e isso se mantém. O G2 já aceita esse par e continua reprovando uma aba "macOS" sem par (teste do técnico na F4). A exceção vale para oficinas sem comandos de terminal e deve ser repetida, com o mesmo critério, se a S2 tiver oficina no draw.io.

## Revisão editorial

Usei o humanizer como lista de conferência nas 13 páginas do `nav`: contrastes artificiais, fechos de uma linha, tríades forçadas, inflação, excesso de negrito, travessões e vocabulário de chavão. Não encontrei ocorrências que peçam correção. O negrito aparece só nos rótulos exigidos pelo padrão e nos termos do exercício, e o texto mantém voz ativa e "você" nas oficinas e exercícios. Não fiz correção editorial pontual em página de outro autor.

<a id="conferencia-das-devolucoes"></a>

## Conferência das devoluções

| Item | Commit | Conferência | Resultado |
|---|---|---|---|
| F6-D1 | `dba510e` (wksp-conteudista) | O FURPS+ com o "+" agora é atribuído a Grady (1992), e Eeles aparece aplicando o modelo a requisitos de arquitetura e descrevendo o "+" como restrições, como está no artigo. O ajuste opcional também entrou: a citação de Eeles cobre só a lista das quatro restrições, e o motivo da separação aparece como explicação do workshop. | Resolvido |
| F6-D2 | `dba510e` (wksp-conteudista) e `15f8b2e` (wksp-pedagogo) | Na tabela dos oito atributos, P aparece como escolha do workshop, e a observação registra que Eeles lista escalabilidade em S, com link. No gabarito do exercício 5, a frase diz que Eeles classifica escalabilidade em S e que o workshop a coloca em P. As duas redações são coerentes, e o gabarito continua o mesmo. | Resolvido |
| F6-D3 | `694ed13` (wksp-tecnico) | O caminho agora é **Mais formas**, depois **C4** na seção *Software*, depois **Aplicar**, como indica a página oficial do draw.io. | Resolvido |

## Registro de curadoria (`revisao/registro.yml`)

As 13 páginas do `nav` estão com `curadoria: ok`. Dez foram marcadas na primeira rodada (`656c62f`). As outras três, `requisitos-furps.md`, `exercicios.md` e `oficina-de-ferramentas.md`, foram marcadas depois da conferência das devoluções.

## Riscos para a revisão humana

- **Jornada do Reclame Aqui sem citação.** O `exemplo-arquitetural.md` descreve o fluxo público do portal (reclamação, resposta, réplica e avaliação) sem fonte na bibliografia. O site do Reclame Aqui responde 403 a qualquer verificação automática, e uma citação dele reprovaria o G5 ou exigiria uma entrada em `links_ignorados`. Mantive a descrição sem fonte, porque ela registra o que qualquer visitante vê no portal e não faz afirmação técnica. Se o revisor preferir uma citação, a entrada é minha e a exceção no G5 é do técnico.
- **Links fora do site oficial.** Eeles (cópia no Internet Archive, porque a IBM desativou o endereço), Grady (registro no Internet Archive) e ISO/IEC 25010 (portal iso25000.com, porque o iso.org responde 403 à verificação automática). O motivo está escrito em cada entrada.
- **Fontes da S2.** Os mecanismos técnicos da S2 vão precisar de fontes novas depois que a proposta for aprovada.
