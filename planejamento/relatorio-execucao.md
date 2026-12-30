# Relatório de execução

Este relatório registra a execução das duas sessões como participante, feita por `wksp-executor`. A seção **Sessão 3** (ARKH-168) é a execução mais recente e vem primeiro, seguida da **Sessão 2** (estágio 11, ARKH-23). A seção **Sessão 1** traz a reexecução da F7, sobre o commit `f438409`, e a primeira execução (F5, commit `e4e40e3`) fica resumida no fim, com a situação de cada item.

## Sessão 4 — ARKH-176 (oficina de carga e acesso, experimento C, passos obrigatórios, commit `b8e8adc`)

Feito no `contratacao-implantacao-producao.drawio` (diagrama de implantação de produção do exercício 2 da S3), aberto pelo endereço do ramo `wksp/ARKH-176-oficinas`, com o `modelo-c4-taticas.drawio` na outra aba. Copiar e colar entre abas funcionou.

- **Passo 1 (Gateway de API na DMZ, entre a entrada e o balanceador, com a etiqueta de gateway e limite):** executado, com duas observações.
  - Copiei o nó de infraestrutura do modelo e renomeei a primeira linha para "Gateway de API". A caixa ficou na sub-rede pública (DMZ), entre o firewall de aplicação web e o balanceador.
  - A caixa do gateway encosta na borda superior do balanceador, com uma sobreposição pequena. A etiqueta "Tática: gateway e limite", com a linha "[limite de 100 propostas por minuto]", ficou ao lado do gateway e passa um pouco da borda da DMZ.
- **Passo 3 (x4 a x12 no Pod da API e etiqueta de réplicas):** executado. O `x4` virou `x4 a x12`, e a quebra em duas linhas é só visual. A etiqueta "Tática: réplicas" com "[réplicas de 4 a 12 cópias]" foi colada ao lado do pod e cruza uma seta com o rótulo "envia as propostas para".
- **Passo 2 (Parceiro de vendas, fora da nuvem):** não executado (desejável).
- **Passo 4 (Banco de auditoria na sub-rede de dados):** não executado (desejável).
- **Experimentos B (passos 3 e 4), C (passos 2 e 4) e D:** não executados (desejáveis ou pendentes).
- **Primeira oficina, experimento C:** não executado (desejável).

Captura anexada ao comentário da issue, com o pod em `x4 a x12` e a etiqueta de réplicas. Ela não é arquivo do repositório.

## Sessão 4 — ARKH-176 (oficina de carga e acesso, experimento B, no commit `7e72041`)

Feito no draw.io com o `contratacao-api-componentes.drawio` (diagrama de componentes do exercício 2 da S2) aberto numa aba e o `modelo-c4-taticas.drawio` em outra. Copiar e colar entre as abas funciona (Ctrl+C na aba do modelo, Ctrl+V na aba do componente).

- **Passo 1 (etiqueta de cache ao lado do Motor de Preços):** executado. A etiqueta foi colada, movida ao lado do Motor de Preços e editada: "Tática: cache" e "validade de 1 h da tabela de preços". Captura no comentário.
- **Passo 2 (etiqueta de autenticação e autorização por perfil ao lado do Segurança):** executado. Colada e editada: "Tática: segurança" e "autenticação e autorização por perfil".
- **Passo 3 (Provedor de Identidade como sistema externo, ligado ao Segurança):** não executado nesta rodada. Falta copiar a caixa de sistema externo e desenhar a seta.
- **Passo 4 (Registrador de Auditoria e Trilha de Auditoria, com as setas, e a etiqueta de trilha):** não executado nesta rodada.
- **Experimento C (oficina de carga, implantação):** não executado.
- **Experimento D (oficina de carga, salvar e exportar):** não executado.
- **Primeira oficina, experimento C:** não executado.

Resultado: os passos 1 e 2 do experimento B da oficina de carga estão executados. Os passos 3 e 4, o experimento C, o D e o experimento C da primeira oficina seguem sem execução.

## Sessão 4 — ARKH-176 (rodada 2 do PR #8, commit `75f703b`)

Modelo `modelo-c4-dinamico.drawio` aberto pelo endereço do ramo, com o estado do navegador limpo antes (o draw.io guardava a sessão anterior no armazenamento local, e por isso a primeira abertura mostrou o texto antigo).

- **Experimento B, passo 1 (título):** executado. A linha do título foi trocada e a de subtítulo ficou como está.
- **Experimento B, passo 2 (fronteira):** executado. Só a primeira linha trocada, `[Sistema de software]` mantido.
- **Experimento B, passo 3 (contêineres):** executado. Loja On-line, API de Contratação e Fila de Pendências ficaram com as três linhas e a tecnologia da tabela, trocando de baixo para cima. Nenhuma caixa perdeu linha. Antes da troca, a caixa da Loja On-line tinha o nome provisório, e ele foi substituído.
- **Experimento B, passo 4 (sistema externo):** executado. Inventário de Rede, `[Sistema externo]` mantido e `Outra equipe.` na terceira linha. Três linhas, como a oficina pede.
- **Experimento B, passo 5 (rótulos das setas 1 a 4):** executado. As quatro setas têm os rótulos da segunda tabela. A seta 4 já vinha no modelo.
- **Experimento B, passo 6 (etiqueta de táticas):** executado. Título da etiqueta "Tática: tempo limite, repetição e disjuntor", com a segunda linha "2 s, 1 nova tentativa, disjuntor com 5 falhas".
- **Experimento B, passo 7:** não executado (opcional).
- **Experimento C (táticas no diagrama de contêineres da S2):** não executado nesta rodada.
- **Experimento D (salvar e exportar):** parcial. **Exportar PNG** abre **Salvar como** com o nome `modelo-c4-dinamico.drawio.png`, como a oficina descreve. O download não chegou ao navegador automatizado, então o PNG não foi gerado.
- **Oficina de carga e acesso (B, C, D):** não executada nesta rodada.

Resultado: o item 2 da rodada anterior está resolvido no B. A S4 segue sem aprovação geral, pelos experimentos C e D completo e pela oficina de carga e acesso.

## Sessão 4 — ARKH-176 (rodada de validação do PR #8, `wksp/ARKH-176-oficinas`, commit `47b87fc`)

Modelos abertos pelo endereço do ramo `wksp/ARKH-176-oficinas`. Portões locais: G1 (139 testes), G2, G5 (61 links, 0 falhas), G7 e anonimização passaram.

- **Item 1, passo Salvar como:** confere. Depois de **Exportar PNG**, o draw.io abre **Salvar como** com o nome sugerido `modelo-c4-dinamico.drawio.png`, e a oficina de ferramentas (linha 115) manda trocar para `.png`, escolher **Dispositivo** ou **Baixar**. O download não chegou ao navegador automatizado, então o PNG não foi gerado.
- **Item 2, renomear:** parcialmente confere. Editar linha a linha na própria caixa funciona para a Loja On-line, a Fila de Pendências e as linhas de tecnologia, sem apagar a linha de tecnologia. Não funciona para a API de Contratação e para o Inventário de Rede:
  - API de Contratação: a caixa original tem o nome quebrado em duas linhas visuais. Home e Shift+End selecionaram só a parte visual, e o resultado foi `API de [Contêiner: Java e Spring Boot]`, sem "Contratação", com a linha de tecnologia duplicada.
  - Inventário de Rede: depois de trocar a primeira linha e a terceira, a caixa mostrou quatro linhas (`Inventário de Rede`, `[Sistema externo]`, `Outra equipe.`, `[Quem mantém]`), e não três.
  - Resultado: o passo 3 e o passo 4 da oficina não se executam como escritos quando o texto da caixa quebra em duas linhas visuais. A oficina precisa de instrução para caixas com nome longo, ou o modelo precisa de nomes que não quebrem.
- **Item 3, modelo dinâmico:** confere. Os rótulos das setas 1 a 4 ficaram na posição esperada, a seta 2 ficou dentro da página, e a seta 4 já vem no modelo, como a oficina diz no passo 5. Os rótulos escritos foram os da segunda tabela do exercício 1.
- **Experimento B, passos 6 e 7:** não executados nesta rodada.
- **Experimento C e oficina de carga e acesso:** não executados nesta rodada.
- **Experimento D:** o diálogo confere, o download não.

Resultado: a S4 segue sem aprovação geral. Falham o passo 3 e o passo 4 do experimento B, quando a caixa tem nome longo, e continuam sem execução o C, o D completo e a oficina de carga.

## Sessão 4 — ARKH-176 (execução complementar no draw.io, pedida pela coordenação)

Feita no navegador automatizado, com o modelo aberto por URL do ramo `wksp/ARKH-176`, sem o "Dispositivo...":
`https://app.diagrams.net/?splash=0&lang=pt-br#Uhttps%3A%2F%2Fraw.githubusercontent.com%2Farkhibr%2Fworkshop-solucao-tecnica-arquitetura%2Fwksp%2FARKH-176%2Fdocs%2Fassets%2Fdiagramas%2Fmodelo-c4-dinamico.drawio`

- **Experimento A (abrir o modelo): executado.** A página abriu com título, fronteira, dois contêineres e fila, sistema externo, setas 1 e 3 e a seta 2 em vermelho tracejado, etiqueta de tática, caixa "Antes de entregar, confira:" e legenda. Confere com a saída esperada. Captura em tela, não anexada.
- **Experimento B (desenhar a falha, oficina de ferramentas): parcialmente executado.**
  - Feitos: o título, a fronteira, os contêineres API de Contratação e Fila de Pendências, o sistema externo Inventário de Rede, as setas 1 a 3 com os rótulos da segunda tabela e a etiqueta de tática da API.
  - Não feito: a seta 4 (duplicar a seta 1 e inverter as pontas) e o passo 7, que é opcional. A duplicação e o afastamento da seta não foram executados.
  - Observado: o rótulo da seta 1 ficou sobre a borda superior da Loja On-line, e o da seta 2 passou da margem da página, na área da legenda. A oficina não diz como reposicionar rótulos, e o passo 3 não diz se a linha de tecnologia do contêiner deve ser mantida. Ao renomear o contêiner com Ctrl+A, a linha de tecnologia some.
- **Experimento C (táticas no diagrama de contêineres da S2): não executado.** Fica para a próxima rodada.
- **Experimento D (salvar e exportar): parcialmente executado.** Arquivo > Exportar... abriu o diálogo esperado, com PNG já escolhido, "Incluir uma cópia do meu diagrama" marcada e botão **Exportar PNG**. Ao clicar, o draw.io abriu **Salvar como** com as opções Dispositivo, Baixar e outras nuvens, e o texto da oficina não menciona esse passo. Não consegui concluir o arquivo: o navegador automatizado não entregou o download da imagem, e por isso nenhum PNG está anexado. Falta a conferência do PNG.
- **Oficina de carga e acesso (experimentos B, C e D): não executada** nesta rodada.
- **Legibilidade:** observei na própria tela que o rótulo da seta 2 sai da página. Não inspecionei as figuras do portal (o zip anexado ao comentário não foi baixado nesta rodada).

Resultado: o experimento A está confirmado. O B está parcial, o C e a oficina de carga continuam sem execução, e o D está parcial. A S4 segue sem aprovação geral.

## Sessão 4 — ARKH-176 (rodada 2 de 2: revalidação)

Sobre o commit `dacd365`. Conferi só as três devoluções da rodada 1.

- Falha 1 (passo 3 do experimento C da oficina de ferramentas): corrigida, "terceira tabela".
- Falha 2 (rótulo da chamada 2 no exercício 1): corrigida, sem a nota "(chamada que falha)". O enunciado agora pede a chamada 2 em vermelho tracejado.
- Falha 3 (Scott e Kazman): corrigida. Conferi as citações no PDF do SEI (extração de texto local): a definição e os efeitos colaterais estão na seção 1, página 2; as três formas de redundância estão na seção 2.3, páginas 10 e 11.

Portões locais na revalidação: G1, G2, G3, G5 (61 links, 0 falhas), G7 e ocorrências de tom na S4, todos sem falha.

Continua sem execução no draw.io: experimentos B, C e D das duas oficinas. O navegador automatizado não abre arquivo local por "Dispositivo...". Ver o parecer, rodada 2.

## Sessão 4 — ARKH-176 (rodada 1 de 2)

Execução sobre o commit `3932e73` do ramo `wksp/ARKH-176`, PR #7 em rascunho, feita como participante a partir dos arquivos do repositório e do draw.io no navegador.

**Veredito:** falhas. Falham dois textos (experimento C da oficina de ferramentas e a tabela do exercício 1) e a conferência de uma atribuição a Scott e Kazman. Também não há aprovação dos experimentos B, C e D das duas oficinas, porque não foram executados nesta rodada (ver "Oficinas, como participante"). O G5 da CI falhou por um link de arquivo web que estourou o tempo na CI, embora passe localmente. Detalhes no parecer de curadoria.

### Ambiente

- Linux, Python 3.11.2, venv com `pip install -r requirements.txt` (zensical 0.1.8 e PyYAML). O runtime não tem Docker.
- draw.io em <https://app.diagrams.net/?lang=pt-br>, pelo navegador automatizado. Abrir um arquivo local por **Arquivo > Abrir de > Dispositivo...** não foi possível: o seletor de arquivo do navegador não responde à automação. Não desenhei as oficinas.
- `zensical serve` não foi usado. O site foi gerado com `zensical build --strict`, e a página não pôde ser aberta para inspeção visual, porque o navegador bloqueia o protocolo `file:`.

### Portões

| Portão | Comando | Resultado | Evidência |
|---|---|---|---|
| G1 | `python -m unittest discover -s tests` | ok | 137 testes, OK |
| Anonimização | `python scripts/verificar_anonimizacao.py` | ok | 1 termo vetado conferido |
| G2 | `python scripts/validate_content.py --all` | ok | 44 páginas, 117 imagens, 13 exercícios, sem erros |
| G3 | `zensical build --strict` | ok | build sem avisos |
| G4 | `python scripts/revisar_tom.py` | ok na S4 | nenhuma ocorrência nas páginas da S4. As 8 da S3 são pré-existentes e estão no parecer da S3 |
| G5 | `python scripts/verificar_links.py` | ok local | 60 links, 0 falhas. Na CI, 1 falha: `web.archive.org` (IBM developerWorks) com `erro de rede: timed out`, link já presente na `main` em `docs/referencia/bibliografia.md` e em `sessao-01-c4-e-requisitos/sintese-e-referencias.md` |
| G6 | CI, `validar.yml`, run `52771732362` por `workflow_dispatch` no ramo `wksp/ARKH-176` | ok no job G6 | 27 diagramas verificados, sem erros. O job de portões da mesma run falhou no G5 pelo link acima |
| G7 | `python -m unittest tests.registro_revisao` | ok | hashes conferidos; cinco páginas da S4 marcadas `curadoria: ok` |

O G6 confere o build dos diagramas e as imagens exportadas. Ele não reproduz o passo a passo do participante. Foi acompanhado com uma única chamada bloqueante, `gh run watch --exit-status`.

### Oficinas, como participante

**Oficina de ferramentas (prática 1)**

- Experimento A, abrir o modelo: no menu **Arquivo** do draw.io em português, conferi **Abrir de**, **Salvar Ctrl+S**, **Salvar como... Ctrl+Shift+S** e **Exportar...**. Conferi também o atalho **Ajustar janela (Ctrl+Shift+H)**. O conteúdo do `modelo-c4-dinamico.drawio` foi conferido por leitura do XML: título, fronteira, dois contêineres e fila, sistema externo, seta 1 entre os contêineres, seta 2 vermelha tracejada (`#B3261E`, `dashed=1`) até o sistema externo, seta 3 até a fila, etiqueta de tática, caixa "Antes de entregar, confira:" e legenda. Abrir o arquivo no navegador não foi possível. **Não aprovado.**
- Experimento B, desenhar a falha: não executado no draw.io. **Não aprovado.**
- Experimento C, marcar as táticas: passo 3 usa "segunda tabela" para o rótulo das setas no diagrama de contêineres, mas o enunciado do exercício 1 pede a terceira tabela. Ver falha 1 no parecer. Não executado. **Não aprovado.**
- Experimento D, salvar e exportar: os menus **Salvar** e **Exportar...** existem. A janela de exportação (PNG, caixa de cópia do diagrama, botão **Exportar PNG**) não foi aberta. **Não aprovado.**
- Entrega mínima no bloco: não cronometrada. A afirmação de que ela cabe no bloco fica sem aprovação.

**Oficina de carga e acesso (prática 2)**

- Experimento A, decidir as táticas: a tabela de decisões foi preenchida por leitura do exercício 2. Não executada como dupla. **Não aprovado.**
- Experimento B, táticas nos componentes, e C, táticas na implantação: não executados no draw.io. A referência do passo 3 do experimento C confere: no diagrama de produção da S3 (`contratacao-implantacao-producao.drawio`), o nó **Pod da API** traz **x4**. **Não aprovado.**
- Experimento D, salvar e exportar: não executado. **Não aprovado.**
- Entrega mínima no bloco: não cronometrada.

**Legibilidade dos diagramas à página:** o teste `tests/test_legibilidade.py` passou no G1, mas a inspeção visual não foi feita. Ver a limitação de ambiente acima.

### Exercícios

- Exercício 1: o enunciado é suficiente. O rótulo da chamada 2 na segunda tabela traz a nota "(chamada que falha)", que não é texto de rótulo. Ver falha 2 no parecer. A resposta confere com `contratacao-falha-inventario-dinamico.drawio` (seis setas, chamada 2 em vermelho tracejado) e com `contratacao-taticas-conteineres.drawio`.
- Exercício 2: a resposta confere com o enunciado e com o modelo. Não resolvi o exercício no draw.io.
- Exercício 3: a resposta de referência foi lida e é coerente com os cenários da S1. Não resolvi o exercício às cegas.
- Exercício 4: não executado. Depende de uma solução do participante.

### Conteúdo e fontes

- Diagrama dinâmico do C4 (c4model.com): conferido por texto. A página diz que o diagrama dinâmico mostra como os elementos colaboram em tempo de execução para implementar uma história, um caso de uso ou uma funcionalidade. Os estilos colaboração e sequência são equivalentes. O site recomenda usar o diagrama com parcimônia.
- Microsoft, *Retry pattern*: conferido por texto. Repetição para falhas passageiras, não para falhas que tendem a durar, e atenção a operações que não são idempotentes.
- Amazon, *Timeouts, retries, and backoff with jitter*: conferido por texto, na cópia em builder.aws.com, para onde o link de aws.amazon.com redireciona. A página chama a repetição de "selfish" e recomenda tempo limite em toda chamada remota.
- Fowler, *CircuitBreaker*: conferido por texto. Estados fechado, aberto e meio-aberto, e o disjuntor abre depois de falhas até um limite.
- **Scott e Kazman (2009): não conferido.** A página da bibliografia usa o DOI `10.1184/R1/6582884.v1`, que redireciona para o figshare, e o figshare responde 403 à automação. Não consegui chegar ao relatório. Afirmações sem conferência: a definição de tática em `do-cenario-ao-diagrama.md`, as três formas de manter cópia pronta (redundância ativa, passiva e reserva) em `taticas-de-confiabilidade.md` (ficha de failover), e a ideia 1 da síntese. Ver falha 3 no parecer.
- Demais fontes: os links respondem (G5). O texto não foi conferido nesta rodada além dos quatro itens acima.
- Informação frágil: nenhum dia, data, horário ou total de tempo por extenso. Os minutos aparecem só na coluna Tempo do roteiro.
- Marcadores proibidos: nenhum.
- Anonimização: conferida, sem termo vetado.

### Histórico

- Rodada 1 de 2: falhas 1 a 3 do parecer de curadoria, e os experimentos B a D das duas oficinas e o experimento A da oficina de carga sem execução no draw.io.

## Sessão 3 — ARKH-168 (rodada 1 de 2)

Execução sobre o commit `4d73e16` do ramo `wksp/ARKH-168`, PR #5 em rascunho, feita como participante a partir do site e dos arquivos do repositório.

**Veredito:** falhas. Os portões G1 a G3, G5 e G7 e o G6 da CI passam. Falham a exportação das duas oficinas, o enunciado do exercício 2 e as conferências de atribuição e de humanizador. Cada falha, com arquivo, trecho e correção sugerida, está no parecer de curadoria.

### Ambiente

- Linux, Python 3.11.2, venv `.venv` com `pip install -r requirements.txt` (zensical 0.1.7 e PyYAML). O runtime não tem Docker.
- draw.io em <https://app.diagrams.net/?lang=pt-br>, pelo navegador do runtime, só para conferir menus, atalhos e a janela de exportação. Não desenhei as oficinas nele.

### Portões

| Portão | Comando | Resultado | Evidência |
|---|---|---|---|
| G1 | `python -m unittest discover -s tests` | ok | 130 testes, OK |
| Anonimização | `python scripts/verificar_anonimizacao.py` | ok | 1 termo vetado conferido |
| G2 | `python scripts/validate_content.py --all` | ok | 32 páginas, 64 imagens, 10 exercícios, sem erros |
| G3 | `zensical build --strict` | ok | build sem avisos |
| G4 | `python scripts/revisar_tom.py` | 7 ocorrências, justificadas no parecer | 5 `STACCATO-MEDIA`, 2 `REMATE-SEM-DADO` |
| G5 | `python scripts/verificar_links.py` | ok | 47 links externos, 0 falhas |
| G6 | CI, `validar.yml`, run `51390943927` por `workflow_dispatch` no ramo `wksp/ARKH-168` | ok nos dois jobs | Job de portões: ok. Job G6: 18 diagramas verificados, sem erros |
| G7 | `python -m unittest tests.registro_revisao` | ok | página do `nav` com hash conferido |

O G6 confere o build dos diagramas e as imagens exportadas. Ele não reproduz o passo a passo do participante. A CI foi consultada depois de concluída, e não por um `gh run watch` bloqueante.

### Oficinas, como participante

**Oficina de ferramentas (prática 1) e oficina de produção (prática 2)**

- Experimento A, abrir o modelo: o menu **Arquivo > Abrir de > Dispositivo...** existe. O modelo `exemplos/modelo-c4-implantacao.drawio` tem a página "Modelo", a caixa branca com dois nós internos, uma instância azul em cada nó interno, o sistema externo em cinza, as três setas com tecnologia, a caixa "Antes de entregar, confira:" e a legenda. Confere com a saída esperada, por leitura do XML.
- Experimento B, desenhar: não desenhei no navegador. Conferi a saída esperada com os diagramas de referência, por leitura do XML. Homologação: 9 nós de implantação, 6 instâncias, 10 setas com verbo e tecnologia, pods `x1`. Produção: três sub-redes, pods `x2`, `x4` e `x2`, mensageria `x3`, banco primário e em espera ligados por replicação, dois gateways de VPN. Confere com o texto.
- Experimento C, exportar: **falha**. O menu do draw.io em português tem **Exportar...**, e não **Exportar como**. O diálogo já vem com PNG escolhido e com **Incluir uma cópia do meu diagrama** marcada, e o botão de confirmação é **Exportar PNG**. Ver a falha 1 no parecer.
- Atalhos conferidos no menu: Ctrl+O (Cmd+O), Ctrl+Shift+H ("Ajustar janela") e Ctrl+Shift+S ("Salvar como..."). Ctrl+D, Enter, F2 e Shift+Enter não foram exercitados.
- Tempo: não verificado. Não cronometrei uma dupla real, e a afirmação de que a entrega mínima cabe no bloco fica sem aprovação.

**Exercícios**

- Exercício 1: o enunciado com as duas tabelas é suficiente, e a resposta de referência confere com `contratacao-implantacao-homologacao.drawio`.
- Exercício 2: a resposta de referência confere com `contratacao-implantacao-producao.drawio`. O enunciado é um bloco de três parágrafos corridos, e não de uma a duas frases com os dados em tabela. Ver a falha 2.
- Exercício 3: a resposta de referência é coerente com os cenários da S1 e com os diagramas. O pedido B repete o cenário A da S2, conforme o texto. Não resolvi o exercício às cegas.
- Exercício 4: não executado. Depende de uma solução do participante, e não há resposta de referência.

### Conteúdo e fontes

- Docker, escopo de diagrama de implantação e nó de implantação com contêiner Docker: confirmados na página oficial do C4 (c4model.com).
- Pod, cluster e nó no Kubernetes: confirmados na documentação oficial. Os trechos vieram de resumo da página, e não de texto literal. Conferir a redação exata antes de citar.
- Paridade entre ambientes do *The Twelve-Factor App*: confirmada em texto literal.
- Bass, Clements e Kazman, três formas de redundância e classificação das táticas: **não verificado**. A página do SEI é só a ficha do livro, e não achei fonte secundária. Ver a falha 3.
- NIST SP 800-41 Rev. 1 e NIST SP 800-77 Rev. 1: os links respondem 200 no G5. O conteúdo não foi conferido em profundidade.
- Objetivos do `index.md` da S3: iguais aos do plano pedagógico, nos cinco itens.
- Coerência com as sessões 1 e 2: o cenário da Black Friday, os nomes de contêineres e os seis sistemas externos da Ativação conferem.
- Informação frágil: nenhum dia, data ou horário. Os minutos aparecem só na coluna Tempo do roteiro.
- Marcadores proibidos: nenhum.

### Histórico

- Rodada 3 (commit `80c2e0e`, autorizada pela coordenadora): conferi a ideia 5 da síntese, as setas de replicação e de failover e as bordas dos nós nos diagramas de implantação de produção (PNG renderizado). A CI no `80c2e0e` (execução `51395425598`) passou nos dois jobs. Não conferi os demais diagramas. O veredito atual é **aprovado para a revisão humana, com ressalvas** (tempo não cronometrado, experimentos B e C não refeitos no draw.io pelo participante, NIST só nos endereços). Os itens não executados não aparecem como aprovados.

- Rodada 1: falhas 1 a 5 devolvidas à autora de workshops pelo comentário na issue.
- Rodada 2 (commit `e35964a`): revalidei só as falhas 1 a 5 e o que elas tocam. As falhas 1, 2, 4 e 5 e a parte da falha 3 que trata da atribuição a Bass estão resolvidas. Resta uma falha residual: a ideia 5 da síntese cita o c4model.com para réplicas, número de cópias e seta de replicação, e o site não define isso. Veredito final: **falhas**, rodada 2 de 2, esgotada. Histórico para a autora levar ao solicitante.

### Rodada 2 — checagem dos itens devolvidos (`e35964a`)

| Item | Resultado | Evidência |
|---|---|---|
| 1. Exportação | ✅ | `Arquivo > Exportar...`, PNG, "Incluir uma cópia…" e "Exportar PNG" nas oficinas da S1 (1), S2 (3) e S3 (2). Conferido linha a linha |
| 2. Exercício 2 | ✅ | Enunciado de duas frases, dados em tabela. Respostas de referência e `Cópias` batem com `contratacao-implantacao-producao.drawio` |
| 3. Bass | ⚠️ parcial | Atribuição tirada de `disponibilidade-e-ambientes.md` e da bibliografia. Na ideia 5 da síntese, a citação ao c4model.com cobre também réplicas e seta de replicação, que o site não define |
| 4. Contrastes | ✅ | As duas frases foram reescritas como afirmações |
| 5. `*failover*` | ✅ | Itálico com glosa em `index.md:15` e em `plano-pedagogico.md:166`. Os objetivos de 1 a 5 continuam iguais |

Portões na rodada 2: G1 ✅ (130 testes), G2 ✅, G3 ✅, G7 ✅. G5: uma falha transitória, 404 em `csrc.nist.gov/pubs/sp/800/77/r1/final` na primeira execução. Duas execuções seguintes deram 0 falhas, e o link responde 200 em requisições diretas. O link não mudou. G6 não foi reexecutado: o commit não altera `.drawio` nem SVG.

G4 passou de 7 para 8 ocorrências. A nova é `REMATE-SEM-DADO` em `exercicios.md`, "Decida o tipo de cada elemento e quais linhas não entram no diagrama." É instrução de procedimento, como as outras justificadas no parecer.

## Sessão 2 — estágio 11 (ARKH-23)

Execução sobre o commit `4f1f8c5` do ramo `wksp/ARKH-6`, com a S2 fora de produção.

**Veredito:** aprovado. Não encontrei falhas. Ficam 2 riscos de tempo nas oficinas de contêineres e de componentes e 2 observações de texto.

### Ambiente

- Linux, Python 3.11.2, venv com `pip install -r requirements.txt`.
- Não há navegador nem draw.io no runtime. O que depende deles está em [O que não pôde ser reproduzido (S2)](#o-que-nao-pode-ser-reproduzido-s2).

### Portões

| Portão | Comando | Local | CI | Evidência |
|---|---|---|---|---|
| G1 | `python -m unittest discover -s tests` | ok | ok | 125 testes, OK |
| Anonimização | `python scripts/verificar_anonimizacao.py` | ok | ok | 1 termo vetado conferido |
| G2 | `python scripts/validate_content.py --all` | ok | ok | 21 páginas, 44 imagens, 7 exercícios, sem erros |
| G3 | `mkdocs build --strict` | ok | ok | build sem avisos |
| G4 | `python scripts/revisar_tom.py --estrito` | ok | ok (`--resumo`) | 0 ocorrências |
| G5 | `python scripts/verificar_links.py` | ok | ok | 40 links externos, 0 falhas |
| G6 | `python scripts/validar_diagramas.py` | ok | ok | 12 diagramas verificados |
| G7 | `python -m unittest tests.registro_revisao` | ok | ok | OK |

**CI:** `validar.yml` disparado por `workflow_dispatch` no ramo `wksp/ARKH-6`, execução [46714677743](https://github.com/arkhibr/workshop-solucao-tecnica-arquitetura/actions/runs/46714677743), no `4f1f8c5`, com `success` nos dois jobs. A CI confere estrutura e build. O passo a passo no draw.io ela não reproduz.

### Roteiro

- 6 blocos de 20 min, na ordem T1, P1, T2, P2, T3, P3, com soma 120 min. A soma bate com a linha de total e com `duracao_min = 120` em `workshop.toml`. O G1 confere também os três blocos de teoria e os três de prática.
- A linha de síntese está em "Depois da aula", fora da soma.

### Oficinas e exercícios

| Item | Dados na página | Resultado |
|---|---|---|
| Exercício 1, contêineres | 2 tabelas: 2 pessoas, 2 sistemas externos e 6 contêineres com tecnologia, e 10 setas com verbo e protocolo | Resolvido só com as tabelas. Os 10 elementos e as 10 setas batem com `contratacao-banda-larga-conteineres.drawio`, com rótulo e tecnologia idênticos |
| Exercício 2, componentes | Texto corrido da API de Contratação | Resolvido: 8 componentes dentro da fronteira, 4 contêineres do mesmo sistema e 2 externos fora da API. Coincide com `contratacao-api-componentes.drawio` e com a resposta |
| Exercício 3, mecanismos | 6 cenários resumidos e tabela para preencher | Resolvido: A→escala e cache, B→fila e disjuntor, C→autenticação e autorização, D→adaptador, E→integração síncrona, F→validação na tela. Cada um aponta para um elemento que existe nos diagramas |
| Oficina de contêineres (P1) | Modelo `.drawio`, tabelas do exercício 1, entrega mínima | Conteúdo conferido. Ver R1 |
| Oficina de componentes (P2) | Modelo `.drawio`, texto do exercício 2, entrega mínima | Conteúdo conferido. Ver R1 |
| Oficina de mecanismos (P3) | Tabela do exercício 3, diagramas completos das práticas 1 e 2, entrega mínima (A, B e C) | Conteúdo conferido. O tempo cabe no bloco de 20 min na entrega mínima. Ver R2 |

Estimativa de tempo, pela contagem de ações de uma dupla que usa a ferramenta pela primeira vez:

| Oficina | Entrega completa | Entrega mínima | Bloco |
|---|---|---|---|
| P1, contêineres | 25 a 30 min | 12 a 15 min | 20 min |
| P2, componentes | 25 a 30 min | 12 a 15 min | 20 min |
| P3, mecanismos (com o diagrama de referência) | 18 a 23 min | 12 a 15 min | 20 min |

Não cronometrei uma dupla real.

### Diagramas (7 novos)

Comparei cada `.drawio` com o SVG publicado, com o mesmo script da F5. Ele confere texto, relação (origem, destino, rótulo e tecnologia), geometria e cor.

| Diagrama | Formas | Relações | Divergências | Cópia em `docs/assets/diagramas/` |
|---|---|---|---|---|
| `ativacao-rede-conteineres` | 20 | 13 | 0 | idêntica |
| `ativacao-rede-componentes` | 27 | 20 | 0 | idêntica |
| `reclame-aqui-conteineres` | 20 | 12 | 0 | idêntica |
| `contratacao-banda-larga-conteineres` | 19 | 11 | 0 | idêntica |
| `contratacao-api-componentes` | 24 | 14 | 0 | idêntica |
| `modelo-c4-nivel-2` | 15 | 5 | 0 | idêntica |
| `modelo-c4-nivel-3` | 16 | 6 | 0 | idêntica |

Nos cilindros (banco e fila), o script acusava divergência de cor e de geometria. Conferi à mão: o SVG usa `#23A2D9`, a mesma cor do `.drawio` em caixa alta, e a altura e a posição batem. Não é divergência do desenho.

### Coerência entre páginas e figuras

- **Exemplo arquitetural (`reclame-aqui-conteineres`):** as 11 setas da tabela coincidem com os rótulos do diagrama, mais a seta da legenda. Os 5 contêineres, as 2 pessoas e os 4 sistemas externos batem com o texto.
- **Estudo de caso (`ativacao-rede-componentes`):** as 19 setas da tabela coincidem com o diagrama, mais a seta da legenda. Os 9 componentes, os 3 contêineres e os 6 sistemas externos batem com o texto. A decisão de desenhar o nível 3 só no orquestrador bate com a tabela de contêineres.
- **Passos:** em ambos os exemplos, todos os elementos de cada passo aparecem no diagrama final. Cada passo tem os elementos anteriores esmaecidos (opacidade 0,35). No exemplo arquitetural, a largura cresce de 1300 a 1920 px; no estudo de caso, todos os passos têm 2170 px, a largura do diagrama completo.
- **Figuras por conceito:** as três páginas de teoria (contêineres, componentes e mecanismos) têm figuras SVG. Nenhuma usa Mermaid nem `<details>` cru.
- **Informação frágil:** não há dia da semana, data nem horário no texto publicado. Os minutos aparecem só na coluna Tempo do roteiro, e as medidas que sobram são dados dos cenários e dos casos.

### Riscos e observações (não bloqueiam)

- **R1. Oficinas de contêineres e de componentes sem folga para a entrega completa.** Arquivos: `oficina-de-ferramentas.md` e `oficina-de-componentes.md`, na seção "Ferramenta", onde o texto diz que "o tempo do bloco cobre os três experimentos para quem já usou o modelo". A estimativa dá 25 a 30 min para a entrega completa. A entrega mínima e o aviso faltando 3 min cobrem o bloco, e a página já manda o resto para depois da aula. Sugestão: trocar a frase por "a entrega mínima cabe no bloco". Dono: `wksp-tecnico`.
- **R2. Oficina de mecanismos no limite.** Arquivo: `oficina-de-mecanismos.md`. Com o diagrama de referência, a entrega completa leva 18 a 23 min. A entrega mínima (A, B e C) cabe. D, E e F ficam para depois, como a página já diz. Sem mudança pedida. Dono: `wksp-tecnico`.
- **O1. Linha de total em negrito "120 min" na tabela do roteiro.** Arquivo: `docs/sessao-02-c4-conteineres-e-componentes/index.md`, última linha do roteiro. O solicitante pediu que o texto publicado não traga total por extenso, e a linha numérica é a soma que o G1 confere. A líder já decidiu mantê-la. Fica para o solicitante confirmar. Dono: `wksp-organizador`.
- **O2. Cenário de manutenibilidade da S2.** Arquivo: `estudo-de-caso.md`, seção "Decisões apoiadas pelo diagrama". O texto diz que o plano de 1 Gb muda "as regras do Coordenador de Ativação", e a S1 descreve o artefato desse cenário como "regras de configuração". As duas leituras são possíveis. Não encontrei conflito real. Dono: `wksp-conteudista`, se quiser alinhar as palavras.

<a id="o-que-nao-pode-ser-reproduzido-s2"></a>

### O que não pôde ser reproduzido (S2)

- **Abertura dos `.drawio` no app.diagrams.net:** sem navegador nem draw.io. A coerência foi conferida pelo XML. Falta confirmar o traçado das setas, a posição dos rótulos e a exportação PNG.
- **Renderização dos SVGs no navegador:** os passos e os diagramas não foram vistos renderizados. A conferência de sobreposição de texto, que o padrão pede, é do técnico. Não a refiz aqui.
- **Tempo real das oficinas:** as estimativas vêm da contagem de ações, sem cronometrar uma dupla.
- **Dinâmica remota e salas em duplas.**
- **Exercício 4:** depende de uma solução real do participante.

## Sessão 1 — reexecução da F7

**Veredito da reexecução:** aprovado. Não há falhas. Ficam 2 riscos de ritmo, já previstos no material, e 2 observações.

## Ambiente

- Linux, Python 3.11.2, venv com `pip install -r requirements.txt` (mkdocs-material 9.7.6), seguindo o `README.md`.
- Os pré-requisitos de `docs/index.md` pedem só navegador e draw.io no navegador, sem código nem instalação.
- O runtime não tem navegador nem draw.io. O que depende deles está em [O que não pôde ser reproduzido](#o-que-nao-pode-ser-reproduzido).

## Portões

| Portão | Comando | Local | CI | Evidência |
|---|---|---|---|---|
| G1 | `python -m unittest discover -s tests` | ok | ok | 113 testes, OK |
| Anonimização | `python scripts/verificar_anonimizacao.py` | ok | ok | 1 termo vetado conferido |
| G2 | `python scripts/validate_content.py --all` | ok | ok | 11 páginas, 22 imagens, 3 exercícios, sem erros |
| G3 | `mkdocs build --strict` | ok | ok | build sem avisos |
| G4 | `python scripts/revisar_tom.py --estrito` | ok | ok (`--resumo`) | 0 ocorrências |
| G5 | `python scripts/verificar_links.py` | ok | ok | 19 links externos, 0 falhas |
| G6 | `python scripts/validar_diagramas.py` | ok | ok | 5 diagramas verificados |
| G7 | `python -m unittest tests.registro_revisao` | ok | ok | OK |
| Diagramas atualizados | `python scripts/gerar_diagramas.py --verificar` | ok | (dentro do G1) | sem diferença entre script, `.drawio`, cópia e SVG |

**CI:** disparei o `validar.yml` por `workflow_dispatch` no ramo `wksp/ARKH-6`. A execução [46699896277](https://github.com/arkhibr/workshop-solucao-tecnica-arquitetura/actions/runs/46699896277), no `f438409`, terminou com `success` nos dois jobs. No mesmo commit também passaram o `validar.yml` do *pull request* e o `Publicar site no GitHub Pages`. A CI confere a estrutura dos arquivos e o build. O passo a passo do participante no draw.io ela não reproduz.

## Roteiro: 111 min, linha a linha com a tabela do solicitante

Comparei `docs/sessao-01-c4-e-requisitos/index.md` com a tabela do comentário do solicitante sobre a temporização.

| # | Bloco | Tempo do solicitante | Tempo no roteiro | Texto do resultado esperado |
|---|---|---|---|---|
| 1 | Abertura e expectativas | 5 min | 5 min | igual |
| 2 | Espaço do problema e espaço da solução | 10 min | 10 min | igual |
| 3 | Modelo C4: diagrama de contexto | 15 min | 15 min | igual |
| 4 | Exemplo Reclame Aqui | 15 min | 15 min | igual |
| 5 | Estudo de caso | 10 min | 10 min | igual |
| 6 | Oficina draw.io | 20 min | 20 min | igual |
| 7 | Requisitos com FURPS+ | 10 min | 10 min | adaptado (O1) |
| 8 | Cenários do QAW | 6 min | 6 min | igual |
| 9 | Exercícios | 20 min | 20 min | "os quatro cenários" passou a "um para cada categoria do FURPS+", como pede o exercício 3 novo |
| 10 e 11 | Discussão e folga | removidas | removidas | ok |

- A soma é 5 + 10 + 15 + 15 + 10 + 20 + 10 + 6 + 20 = **111 min**. Ela é igual à linha de total do roteiro, ao título "1h51" e a `duracao_min = 111` em `workshop.toml`.
- A síntese ficou numa linha sem número, marcada "Depois da aula" e "fora da soma".
- O G1 aceita o roteiro sem linha de intervalo, pela exceção declarada em `[portoes]`.

## Exercícios resolvidos como participante

| Exercício | Dados na página | Resultado |
|---|---|---|
| 1. Contexto da jornada de uma reclamação | 2 tabelas: 5 elementos já classificados e 5 setas já rotuladas | Resolvido só com as tabelas. A resposta (`reclamacoes-exercicio-1.svg`) tem os mesmos 5 elementos e as mesmas 5 setas, com rótulos idênticos aos da tabela |
| 2. Contexto da contratação de banda larga | Texto corrido e tabela de condições de operação | Resolvido: 3 pessoas (cliente, vendedor, analista de backoffice), 7 sistemas externos (Inventário, Despacho, CRM, Gestão de Pedidos, birô, gateway, assinatura) e, dentro da caixa, a loja on-line, as telas, o motor de preços e o banco de propostas. Coincide com o diagrama e com a tabela de decisões da resposta |
| 3. Requisitos de qualidade no formato do QAW | 6 pedidos (A a F) e a tabela de condições do exercício 2 | Seis cenários, um por categoria. A resposta está em `??? success` e é coerente: A→P, B→R, C→F, D→S, E→+, F→U. Cada medida tem número e unidade, e os ambientes usam as condições do caso (Black Friday com 20 mil/h, birô instável no pico, dados pessoais) |

Conferências da página `exercicios.md`:

- tem só três exercícios e nenhuma referência ao antigo exercício 4;
- nenhuma página do site cita exercício acima do 3;
- toda âncora `exercicios.md#N-...` citada em outras páginas aponta para 1, 2 ou 3, e o G2 conferiu essas âncoras;
- não há `<details>` cru nem rubrica.

Os dados de cada pedido do exercício 3 estão no texto e na tabela do exercício 2. O participante lê esse texto no bloco 2, quando marca as frases técnicas dele, antes de fazer o exercício 3.

## Oficina: cabe nos 20 min

O exercício 1 ficou com 5 elementos e 5 setas, e o modelo `.drawio` já traz uma pessoa, a caixa azul, uma caixa cinza e duas setas. Estimei o tempo pelas ações de uma dupla:

| Ação | Estimativa |
|---|---|
| Entrar na sala e compartilhar a tela | 1 a 2 min |
| Experimento A: baixar e abrir o modelo | 1 a 2 min |
| Título e caixa do sistema | 1 min |
| Duplicar e editar 1 pessoa e 1 sistema externo a mais | 1 a 2 min |
| 5 setas rotuladas (2 já existem no modelo) | 3 a 4 min |
| Apagar as sobras e ler "Antes de entregar, confira:" | 1 a 2 min |
| Experimento C: salvar e exportar o PNG | 1 a 2 min |
| "Aplique agora" | 1 a 2 min |
| **Total** | **10 a 17 min** |

Cabe nos 20 min, com folga para quem usa o draw.io pela primeira vez. Para quem não terminar, a oficina tem agora a seção "Entrega mínima no tempo da aula", e o "Como conduzir" manda avisar as salas faltando 3 min. Isso resolve o risco R1 da F5. Os nomes de arquivo (`reclamacoes-contexto.drawio` e `.png`) são os mesmos nos experimentos e na entrega mínima. A saída esperada do experimento B (2 pessoas, 1 caixa azul, 2 cinza e 5 setas) bate com a tabela do exercício.

## Coerência entre cada `.drawio` e o SVG publicado

Usei o mesmo script de comparação da F5, que não depende de `scripts/gerar_diagramas.py`. Ele confere o texto de cada forma, cada relação (origem, destino, rótulo e ponta de seta), linhas e textos sem origem, e posição, tamanho e cor de cada forma.

| Diagrama | Relações (com a da legenda) | Divergências de texto e relação | Divergências de geometria e cor | Cópia em `docs/assets/diagramas/` |
|---|---|---|---|---|
| `ativacao-rede-contexto` | 11 | 0 | 0 | idêntica |
| `contratacao-banda-larga-contexto` | 11 | 0 | 0 | idêntica |
| `modelo-c4-nivel-1` | 3 | 0 | 0 | idêntica |
| `reclamacoes-exercicio-1` | 6 | 0 | 0 | idêntica |
| `reclame-aqui-contexto` | 9 | 0 | 0 | idêntica |

## Riscos e observações (não bloqueiam)

- **R3. Seis cenários em 20 min (bloco 9).** Dá pouco mais de 3 min por cenário. O risco já está previsto: o `plano-pedagogico.md` manda entregar A a D em aula e completar E e F depois, o "Como conduzir" diz que a dupla completa os cenários depois da aula, e o bloco 8 começa o primeiro cenário em conjunto. Não pede mudança.
- **R4. Exercício 3 apoiado no caso do exercício 2.** O exercício 2 é feito depois da aula, mas os dados do exercício 3 vêm do texto dele. O bloco 2 já faz a turma ler esse texto, então o risco é baixo. Dono, se quiser reforçar: `wksp-organizador`, que pode lembrar no bloco 8 de abrir o texto do exercício 2.
- **O1. Texto do bloco 7 diferente da tabela do solicitante.**
  - Arquivo: `docs/sessao-01-c4-e-requisitos/index.md`, linha 7 do roteiro.
  - O solicitante escreveu "letras dos pedidos do exercício 3 como enquete". O roteiro diz "enquete rápida sobre a categoria de cada atributo".
  - A adaptação faz sentido, porque no exercício 3 novo a categoria é a resposta que a dupla precisa dar. Mesmo assim, o texto difere da tabela, e o solicitante deve confirmar.
  - Dono: `wksp-organizador`.
- **O2. Agenda com 120 min e sessão com 111.**
  - Arquivo: `docs/index.md`, linhas 7 e 13.
  - O "Formato" e a agenda dizem 120 min para o encontro 1. A S1 declara 111.
  - A líder registrou isso como decisão padrão: o encontro continua marcado para 2h, com 9 min sem bloco. Fica para o solicitante confirmar.
  - Dono: `wksp-organizador`.
- **O3. "Entrega mínima" ambígua.**
  - Arquivo: `oficina-de-ferramentas.md`, seção "Entrega mínima no tempo da aula".
  - O texto diz "o portal Reclame Aqui com as duas setas da reclamação", mas o portal tem três setas no exercício: consumidor → portal, portal → sistema e sistema → portal. Quem conduz pode precisar dizer quais são as duas.
  - Dono: `wksp-tecnico`.

<a id="o-que-nao-pode-ser-reproduzido"></a>

## O que não pôde ser reproduzido

- **Abertura dos `.drawio` em app.diagrams.net:** sem navegador nem draw.io no runtime. A coerência foi conferida pelo XML. Falta confirmar no app a posição dos rótulos, o traçado das setas e a exportação PNG.
- **Renderização dos SVGs no navegador:** os SVGs são XML válido e o site os publica, mas não os vi renderizados. O símbolo "✕" de `s1-c4-elementos-nivel-1.svg`, que a líder citou, continua sem conferência visual.
- **Tempo real da oficina e do exercício 3:** as estimativas vêm da contagem de ações. Não cronometrei uma dupla.
- **Dinâmica remota:** videoconferência, enquetes, chat e salas em duplas.
- **Links no site publicado:** essa conferência é do curador, na F7-A4.

## Histórico: primeira execução (F5, `e4e40e3`)

| Item da F5 | Situação no `f438409` |
|---|---|
| F1. Rubrica do exercício 8 sem coluna FURPS+ | Superado. Os exercícios não têm mais rubrica, e o exercício 3 tem a coluna FURPS+ |
| R1. Oficina em 12 min, sem plano para quem não termina | Resolvido. A oficina tem 20 min, entrega mínima e aviso faltando 3 min |
| R2. FURPS+ em 6 min | Resolvido. O bloco tem 10 min |
| O2. Rótulo divergente no estudo de caso das vistorias | Superado. O estudo de caso agora é a ativação de rede |
| O3. Abas "macOS" e "Windows e Linux" | Resolvido. A skill passou a aceitar o par |
| O4. Imagens da S1 não declaradas | Resolvido. `imagens` da S1 lista as figuras |
