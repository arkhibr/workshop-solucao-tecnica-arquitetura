# Workshop: Solução técnica e arquitetura com o modelo C4

Material do workshop para analistas de TI sobre representação de soluções com o modelo C4, do diagrama de contexto ao de implantação, organização de requisitos com FURPS+, cenários de atributos de qualidade e as táticas que os atendem, com o diagrama dinâmico. São quatro encontros remotos de 120 minutos, com modelagem no draw.io (<https://app.diagrams.net>), sem código. O site é publicado com Zensical em pt-BR em <https://arkhibr.github.io/workshop-solucao-tecnica-arquitetura/> depois que o GitHub Pages for habilitado (veja [Publicação](#publicacao)).

## Estrutura

| Caminho | Conteúdo |
|---|---|
| `workshop.toml` | Parâmetros lidos pelos portões: sessões, duração, imagens declaradas, diagramas e anonimização |
| `docs/` | Páginas do site |
| `docs/assets/images/` | Imagens do site, incluindo a exportação de cada diagrama |
| `exemplos/` | Diagramas `.drawio` usados nos exemplos e na oficina (portão G6) |
| `planejamento/` | Plano do workshop, plano pedagógico, relatório de execução e parecer de curadoria (fora do site) |
| `revisao/registro.yml` | Evidência de humanizer, tom e curadoria por página (G7) |
| `scripts/` e `tests/` | Portões de qualidade |
| `.github/workflows/` | `validar.yml` (pull request e disparo manual) e `publicar-site.yml` (push na `main`) |

### Insumos e anonimização

O material usa casos públicos ou fictícios. Documentos e imagens recebidos do solicitante servem só de insumo e **não são versionados**: o `.gitignore` bloqueia a pasta `insumos/` e arquivos do Office e PDF, e um teste do G1 reprova se algum for adicionado. O nome da organização real também não pode aparecer no repositório; ele está em `workshop.toml` apenas como hash, e `python scripts/verificar_anonimizacao.py` confere textos, nomes de arquivo e o conteúdo dos diagramas.

## Ambiente local

O site usa o [Zensical](https://zensical.org) com o tema Arkhi (repositório `tema-zensical`): a configuração fica em `zensical.toml`, os ajustes de tema em `overrides/` e `docs/stylesheets/arkhi.css`. O zoom das imagens vem do GLightbox, carregado por `docs/javascripts/zoom.js`.

Requer Python 3.11 ou mais recente.

```bash
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
zensical serve                       # http://127.0.0.1:8000
```

## Portões de qualidade

Rode G1, G2, G3 e G6 antes de cada push. G4, G5 e G7 bloqueiam nas etapas finais.

| Portão | Comando | O que confere |
|---|---|---|
| G1 | `python -m unittest discover -s tests` | Estrutura, `nav` × disco, roteiro × duração do `workshop.toml`, tema verde, pt-BR, workflows, anonimização e insumos fora do repositório |
| G2 | `python scripts/validate_content.py --all` | Links locais, âncoras, exercícios aplicados e numerados, rubrica opcional com pesos que somam 100%, respostas em bloco recolhível sem `<details>` cru, imagens declaradas, abas Windows, transições e marcadores proibidos |
| G3 | `zensical build --strict` | Build do site sem avisos |
| G4 | `python scripts/revisar_tom.py` | Relatório de tom em pt-BR; na curadoria, `--estrito` reprova qualquer ocorrência |
| G5 | `python scripts/verificar_links.py` | Todo link externo de `docs/` responde 2xx ou 3xx, com novas tentativas |
| G6 | `python scripts/validar_diagramas.py` | Cada `.drawio` de `exemplos/` é XML válido do draw.io, com páginas nomeadas e desenhadas, e tem a imagem exportada em `docs/assets/images/` |
| G7 | `python -m unittest tests.registro_revisao` | Toda página do `nav` registrada em `revisao/registro.yml` com o SHA-256 revisado |

A anonimização roda dentro do G1 e também sozinha: `python scripts/verificar_anonimizacao.py`.

### G6: diagramas e imagens exportadas

O workshop não tem código nem Docker. Cada diagrama fica em `exemplos/<nome>.drawio`, com duas companhias:

- a imagem exportada em `docs/assets/images/`: `<nome>.svg` (ou `.png`) quando o arquivo tem uma página; com várias páginas, uma imagem por página, `<nome>-<página>.svg`, em que `<página>` é o nome da página em minúsculas, sem acento e com hífens (a página "Contêineres" de `c4.drawio` vira `c4-conteineres.svg`);
- uma cópia idêntica em `docs/assets/diagramas/`, que o site publica para o participante baixar na oficina.

O G6 confere a estrutura do `.drawio` (XML puro ou compactado), a presença e a validade da imagem e a igualdade da cópia de download. A fidelidade do desenho é conferida pelo executor e pelo curador.

Os diagramas C4 das quatro sessões, nos níveis 1, 2 e 3, de implantação e dinâmicos, e os passos de construção dos exemplos são descritos em `scripts/gerar_diagramas.py`, que grava o `.drawio`, a cópia de download e o SVG a partir dos mesmos dados. Os passos e as figuras antes e depois das fichas de táticas da S4 (`s4-ficha-*`) só têm o SVG. As figuras de conceito (`s1-*`, `s2-*`, `s3-*` e `s4-*` sem `ficha`) são descritas em `scripts/gerar_figuras.py`, e o G1 reprova se alguma figura publicada divergir do script:

```bash
python scripts/gerar_diagramas.py              # grava os arquivos
python scripts/gerar_diagramas.py --verificar  # G1: confere se estão atualizados
cd scripts && python gerar_figuras.py           # grava as figuras de conceito
```

Para mudar um desses diagramas, altere o script e rode de novo. Se preferir editar no draw.io, exporte o SVG pelo próprio draw.io (*Arquivo* → *Exportar como* → *SVG*), copie o `.drawio` para `docs/assets/diagramas/` e retire o diagrama de `DIAGRAMAS` no script, para o `--verificar` não reprovar a edição manual.

### Sessão em produção, forma do roteiro e oficinas

A seção `[portoes]` do `workshop.toml` ajusta os portões a cada sessão:

- `sessoes_em_producao`: sessão já marcada como `completa = true` cujas páginas ainda estão sendo escritas. Enquanto estiver na lista, os portões não exigem as páginas de papel fixo, o roteiro, a transição nem que cada página já esteja no `nav`, mas validam por inteiro tudo o que já existe (links, exercícios, oficinas, abas, imagens declaradas). A sessão sai da lista quando a última página dela for entregue; aí todas as exigências voltam a valer.
- `sessoes_sem_intervalo`: sessões cujo roteiro não tem linha de intervalo, por decisão do solicitante.
- `[portoes.roteiros.<slug>]`: forma do roteiro, conferida assim que ele existir: `blocos` (linhas com tempo), `minutos_por_bloco` e `tipos`, que conta as linhas cuja coluna Bloco contém a palavra. A S2 declara 6 blocos de 20 min, 3 com "Teoria" e 3 com "Prática", e a S3 e a S4 declaram 4 blocos de 30 min, 2 de cada tipo.

Toda página `oficina-*.md` é prática guiada, e uma sessão pode ter mais de uma. O G2 exige em cada oficina `**Objetivo Bloom:**`, `## Ferramenta`, `**Decisão em foco:**`, ao menos um `## Experimento A` e uma seção de entrega mínima.

No G6, `[[portoes.diagramas.niveis]]` liga o nome do arquivo ao nível C4: um `.drawio` com `conteineres` no nome precisa ter, em cada página, um elemento com `[Contêiner` no texto; com `componentes`, um elemento com `[Componente`; com `implantacao`, um elemento com `[Nó de implantação`. Nos diagramas de implantação, cada instância e cada nó interno é filho, no draw.io, do nó que o contém, e mover o nó move o conteúdo.

O diagrama dinâmico da S4 tem regra própria em `[portoes.diagramas.dinamico]`: um `.drawio` com `dinamico` no nome precisa ter, em cada página, setas numeradas em sequência a partir de 1 (`1. ...`, `2. ...`), no mínimo duas.

Os diagramas da S4 usam as letras grandes da S3 também nos níveis 2 e 3 e no diagrama dinâmico. O teste `tests/test_legibilidade.py`, parte do G1, reprova texto que não cabe na caixa, rótulo de seta sobre caixa ou sobre outro rótulo, seta quase escondida e borda que corta rótulo, e confere que cada uma das 13 táticas tem ficha com diagrama antes e depois.

### Registro de revisão (G7)

Depois de revisar uma página (humanizer e `revisar_tom.py`), registre-a:

```bash
python scripts/registrar_revisao.py docs/<caminho>.md --autor <agente>
```

O registro grava o SHA-256 do arquivo. Se a página mudar depois, o G7 reprova até ela ser revisada e registrada de novo.

<a id="publicacao"></a>

## Publicação

O workflow `publicar-site.yml` roda a cada push na `main`: executa os portões e constrói o site. Antes de publicar, o próprio workflow consulta a API do Pages (`gh api repos/<repo>/pages`, com o token da execução) e só publica se o Pages estiver ligado com Source = GitHub Actions (`build_type: workflow`). Com a origem *Deploy from a branch* (`legacy`), o Pages mostra o README do ramo, e não o site do Zensical. Com o Pages desligado, o workflow termina verde com um aviso e não publica nada, de modo que o merge não depende do Pages. Até 1º/12/2026 essa condição era a variável de repositório `PAGES_HABILITADO`; ela saiu porque o token dos agentes não pode criar variáveis, e a consulta ao Pages dispensa o passo manual. Os workflows usam GitHub Actions.

### Revisão antes do merge

Nenhum ramo de revisão publica no Pages: um push fora da `main` sobrescreveria o site de produção. Para revisar um PR, rode `zensical serve` localmente ou use as capturas de tela anexadas ao PR. Os portões G1 a G7 rodam a cada pull request em `validar.yml`, sem publicar.

Para publicar o site:

1. **Habilitar o Pages:** *Settings* → *Pages* → em *Build and deployment*, *Source* = **GitHub Actions**. Não é preciso criar variável.
2. **Publicar:** *Actions* → *Publicar site no GitHub Pages* → *Run workflow* na `main` (ou faça um push na `main`).
3. **Conferir:** ao fim do job `deploy`, o endereço aparece no resumo da execução e em *Settings* → *Pages*.
