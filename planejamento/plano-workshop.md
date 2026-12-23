# Plano do workshop (ARKH-6)

Este plano é mantido pela `wksp-lider`. Ele registra as decisões do solicitante, as etapas, os responsáveis e a contagem de devoluções por item.

## Decisões do solicitante

- Repositório público `arkhibr/workshop-solucao-tecnica-arquitetura`, ramo `wksp/ARKH-6`, PR em rascunho. Site público no GitHub Pages.
- Stack: MkDocs Material, pt-BR, tema verde.
- Dois encontros remotos de 120 minutos (quarta e sexta), para cerca de 20 analistas de TI. Objetivo: o participante representa uma solução em C4.
- Encontro 1: agenda definida pelo solicitante (110 minutos) mais 10 minutos de folga, em linha própria do roteiro.
- Encontro 2: fora desta rodada. Fica como sessão `completa = false`, com página de visão geral. Os mecanismos técnicos e a prática serão propostos pela squad e aprovados pelo solicitante numa etapa seguinte.
- Anonimização: o nome da empresa do solicitante não aparece em nenhum material publicado. A "solução atual" é um caso fictício. Os anexos da issue são insumo e não entram no repositório.
- Requisitos: FURPS+ para classificar requisitos e atributos de qualidade do QAW com cenários (estímulo, resposta, medida).
- Ferramenta: draw.io (app.diagrams.net, no navegador). Só modelagem, sem código. O G6 valida os diagramas `.drawio`, sem Docker.

## Agenda do Encontro 1 (120 minutos)

| Bloco | Tempo |
|---|---|
| Abertura e expectativas | 10 min |
| Espaço do problema e espaço da solução | 15 min |
| Representação das soluções atuais; C4 nível 1 | 15 min |
| Exemplo Reclame Aqui | 20 min |
| Exemplo de uma solução atual (caso fictício) | 20 min |
| Organização de requisitos: FURPS+ e atributos de qualidade do QAW | 30 min |
| Folga | 10 min |

## Etapas

| Etapa | Papel | Arquivos | Situação |
|---|---|---|---|
| F0 | wksp-lider | perguntas, stack e plano na issue | concluída |
| F1 | wksp-tecnico | estrutura, `mkdocs.yml` (exceto `nav`), `requirements.txt`, `README.md`, `[portoes]`, `scripts/`, `tests/`, `.github/workflows/` | concluída (PR #1) |
| F2 | wksp-pedagogo ‖ wksp-curador | `planejamento/plano-pedagogico.md`, `docs/sessao-01-*/exercicios.md` ‖ `docs/referencia/bibliografia.md` | concluída (`0f0ff7b`, `751fb9b`) |
| F3 | wksp-organizador | `docs/index.md`, `docs/sessao-*/index.md`, `nav`, `[workshop]` e `[[sessoes]]` | concluída (`7850e9b`) |
| F4 | wksp-conteudista ‖ wksp-tecnico | teoria, exemplo arquitetural, estudo de caso, síntese ‖ oficina draw.io, diagramas e imagens | concluída (`1e55424`, `daaed16`) |
| F5 | wksp-executor | `planejamento/relatorio-execucao.md` | concluída (`dcbef0c`), com devoluções |
| F6 | wksp-curador | `planejamento/parecer-curadoria.md`, G4, G5, G7 | concluída (`c7fe46b`), parecer favorável |
| F7 | revisão humana | revisão do PR, ajustes pela líder, merge | em andamento |

## Pendências antes do merge

- Habilitar o GitHub Pages (Source = GitHub Actions) e criar a variável `PAGES_HABILITADO = true`, conforme o `README.md`.

## Devoluções

Limite de 3 devoluções por item. Na terceira devolução sem solução, a issue vai para `blocked` e o caso sobe ao solicitante.

| Item | Arquivo | Dono | Origem | Devoluções | Situação |
|---|---|---|---|---|---|
| F5-F1 rubrica do exercício 8 sem coluna FURPS+ | `docs/sessao-01-*/exercicios.md` | wksp-pedagogo | executor (F5) | 1 | resolvido (`94bdb8d`) |
| F5-R1 tempo da oficina e plano para dupla que não termina | `docs/sessao-01-*/index.md` ‖ `oficina-de-ferramentas.md` | wksp-organizador ‖ wksp-tecnico | executor (F5) | 1 | resolvido (`7d87882`, `3c025fc`) |
| F5-R2 ritmo do bloco FURPS+ | `docs/sessao-01-*/index.md` | wksp-organizador | executor (F5) | 1 | resolvido (`be53d82`) |
| F5-O2 rótulo da relação com a apólice | `estudo-de-caso.md` | wksp-conteudista | executor (F5) | 1 | resolvido (`066e65e`) |
| F5-O4 imagens não declaradas | `workshop.toml` (`[[sessoes]]`) | wksp-organizador | executor (F5) | 1 | resolvido (`be53d82`) |
| F5-O3 nomes das abas da oficina | `oficina-de-ferramentas.md` | wksp-curador (decisão em F6) | executor (F5) | 0 | decidido em F6: abas mantidas |
| F6-D1 origem do "+" do FURPS+ atribuída a Eeles | `requisitos-furps.md` | wksp-conteudista | curador (F6) | 1 | resolvido (`dba510e`) |
| F6-D2 escalabilidade "costuma aparecer em P" | `requisitos-furps.md` ‖ `exercicios.md` | wksp-conteudista ‖ wksp-pedagogo | curador (F6) | 1 | resolvido (`dba510e`, `15f8b2e`) |
| F6-D3 passo incompleto para ativar as formas C4 | `oficina-de-ferramentas.md` | wksp-tecnico | curador (F6) | 1 | resolvido (`694ed13`) |
| F7-A1 novos tempos do roteiro, sem as linhas 10 e 11 | `docs/sessao-01-*/index.md`, `docs/index.md`, `workshop.toml` | wksp-organizador | solicitante (F7) | 1 | resolvido (`4a9fc69`, `2641eb0`) |
| F7-A2 exercício 3 com um cenário QAW por categoria do FURPS+; exercício 4 removido | `exercicios.md`, `plano-pedagogico.md` | wksp-pedagogo | solicitante (F7) | 1 | resolvido (`3109364`) |
| F7-A3 referências ao exercício 4 e aos quatro pedidos do exercício 3 | páginas de teoria e síntese ‖ oficina e `s1-percurso-sessao.svg` | wksp-conteudista ‖ wksp-tecnico | solicitante (F7) | 1 | resolvido (`c747470`, `f0cabba`, `98e918f`) |
| F7-A4 revisão geral de links | site inteiro | wksp-curador | solicitante (F7) | 0 | concluído (`e2afc1a`), sem link quebrado; reexecução do executor aprovada (`5242e2d`) |

## Sessão 3 (ARKH-168)

A sessão 3 foi pedida na ARKH-168 e coordenada pela Diana Lopes. Este bloco segue o mesmo formato do plano da ARKH-6 e registra as decisões, as etapas e as devoluções da S3. O ramo é `wksp/ARKH-168`, criado a partir da `main`.

### Decisões do solicitante

- 120 min em quatro blocos de 30 min: dois de teoria alternados com dois de prática, sem folga.
- Infraestrutura híbrida, com datacenter próprio e nuvem. Sem fornecedor escolhido: os diagramas usam nós genéricos, sem serviços nem ícones de Azure ou AWS.
- Quatro temas além da notação: disponibilidade e escala, um diagrama por ambiente, Docker e Kubernetes no C4, zonas de rede e segurança. Cada tema entra pelo que muda no diagrama.
- Casos da S2 com os mesmos contêineres, nomes e tecnologias: Reclame Aqui no exemplo, Ativação de Rede no estudo de caso e Contratação de Banda Larga nos exercícios. Ambientes fictícios.
- O exercício final, com uma solução do trabalho do participante, sai da S2 e fecha a S3, com o diagrama de implantação.
- Site em Zensical. Anonimização mantida: o nome do cliente não aparece em arquivo, commit ou PR.

### Etapas e critérios de aceite

| Etapa | Responsável | Critério de aceite | Situação |
|---|---|---|---|
| Perguntas e decisões | Diana Lopes | Respostas do solicitante registradas na issue | concluída |
| Bibliografia da S3 | Beatriz Rocha | Fontes com link oficial para C4 (implantação), Docker, Kubernetes, firewall e DMZ, VPN IPsec, táticas de disponibilidade e paridade entre ambientes | concluída |
| Plano pedagógico e exercícios | Beatriz Rocha | Objetivos por Bloom, quatro degraus, cada tema em teoria e em ao menos um diagrama ou exercício | concluída |
| Roteiro, `workshop.toml` e nav | Beatriz Rocha | Quatro blocos de 30 min (2 de teoria e 2 de prática) declarados e conferidos pelo G1 | concluída |
| Teoria, exemplo, estudo de caso e síntese | Beatriz Rocha | Páginas de teoria com figura SVG; exemplo e estudo de caso montados em passos | concluída |
| Diagramas, figuras e oficinas | Beatriz Rocha | Modelo `.drawio` por oficina, entrega mínima que cabe no bloco, nó de implantação, nó de infraestrutura e instância de contêiner distintos; G6 com o nível de implantação | concluída |
| Coerência do site | Beatriz Rocha | Página inicial, agenda, critérios de sucesso, README e trechos da S2 atualizados e registrados de novo no G7 | concluída |
| Portões locais | Beatriz Rocha | G1 a G7 verdes, com `arkhi-humanizer` em todas as páginas novas e alteradas | concluída |
| Validação como participante e revisão editorial | Larissa | Parecer favorável, em até 2 rodadas de devolução | pendente |
| Revisão e merge do PR | Marco Mendes (solicitante) | Merge, que vale como aceite | pendente |

### Devoluções da S3

Limite de 2 rodadas de devolução da Larissa; depois disso a issue vai para `blocked` e o caso volta à coordenação.

| Item | Arquivo | Origem | Devoluções | Situação |
|---|---|---|---|---|
| R1-1 caminho de exportação do draw.io | oficinas da S1, S2 e S3 | Larissa (rodada 1) | 1 | corrigido nas três sessões |
| R1-2 enunciado do exercício 2 em parágrafo longo | `docs/sessao-03-*/exercicios.md`, `oficina-de-producao.md` | Larissa (rodada 1) | 1 | corrigido: tabela de elementos sem o tipo |
| R1-3 atribuição a Bass sem conferência | `disponibilidade-e-ambientes.md`, `sintese-e-referencias.md`, bibliografia | Larissa (rodada 1) | 2 | rodada 2: citação residual na ideia 5 da síntese, corrigida em seguida (convenção do workshop sem citação); rodadas esgotadas, decisão com a coordenação |
| R1-4 padrões de contraste | `docker-e-kubernetes-no-c4.md`, `zonas-de-rede-e-nuvem-hibrida.md` | Larissa (rodada 1) | 1 | corrigido |
| R1-5 *failover* sem itálico | `docs/sessao-03-*/index.md`, plano pedagógico | Larissa (rodada 1) | 1 | corrigido |
| C1 setas cobertas pelo rótulo e bordas apagadas pelo fundo dos textos | `scripts/gerar_diagramas.py` e diagramas de implantação | Diana (correção final autorizada) | 1 | corrigido: rótulos deslocados, caixas afastadas, bordas redesenhadas sobre os fundos |
| C2 G5 intermitente nos links do NIST | bibliografia, síntese da S3, `scripts/verificar_links.py` | Diana (correção final autorizada) | 1 | corrigido: DOI das SP 800-77 e 800-41, e 404 no HEAD conferido com GET |
