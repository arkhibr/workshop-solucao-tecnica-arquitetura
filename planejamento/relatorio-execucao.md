# Relatório de execução (F5)

Execução da sessão 1 como participante, feita por `wksp-executor` em 2026-12-01 sobre o commit `e4e40e3` do ramo `wksp/ARKH-6`. A sessão 2 está como visão geral e não foi executada.

**Veredito:** aprovado com 1 falha leve e 4 riscos ou observações. A falha é de rubrica e não impede a aula.

## Ambiente

- Linux, Python 3.11.2, venv novo com `pip install -r requirements.txt` (mkdocs-material 9.7.6), seguindo o `README.md`.
- Os pré-requisitos publicados em `docs/index.md` pedem só navegador e draw.io no navegador. Não há código, Docker nem instalação local para o participante.
- Não há navegador nem draw.io neste runtime. As partes que dependem deles estão na seção [O que não pôde ser reproduzido](#o-que-nao-pode-ser-reproduzido).

## Portões

| Portão | Comando | Local | CI | Evidência |
|---|---|---|---|---|
| G1 | `python -m unittest discover -s tests` | ok | ok | 111 testes, OK |
| Anonimização | `python scripts/verificar_anonimizacao.py` | ok | ok | 1 termo vetado conferido |
| G2 | `python scripts/validate_content.py --all` | ok | ok | 11 páginas, 3 imagens, 6 níveis, sem erros |
| G3 | `mkdocs build --strict` | ok | ok | build sem avisos; `site/assets/diagramas/` publica os 3 `.drawio` e o link da oficina resolve |
| G4 | `python scripts/revisar_tom.py --estrito` | ok | ok (`--resumo`) | 0 ocorrências |
| G5 | `python scripts/verificar_links.py` | ok | ok | 16 links externos, 0 falhas |
| G6 | `python scripts/validar_diagramas.py` | ok | ok | 3 diagramas verificados |
| G7 | `python -m unittest tests.registro_revisao` | ok | ok | 1 teste, OK |
| Diagramas atualizados | `python scripts/gerar_diagramas.py --verificar` | ok | (dentro do G1) | sem diferença entre script, `.drawio`, cópia e SVG |

**CI:** `validar.yml` disparado por `workflow_dispatch` no ramo `wksp/ARKH-6`, execução [46548478624](https://github.com/arkhibr/workshop-solucao-tecnica-arquitetura/actions/runs/46548478624), conclusão `success` nos dois jobs ("Portões G1 a G5 e G7" e "G6 — diagramas draw.io e imagens exportadas"). Essa validação confere a estrutura dos arquivos e o build do site, mas não reproduz o passo a passo do participante no draw.io.

## Coerência entre cada `.drawio` e o SVG publicado

Comparei os arquivos com um script próprio, sem usar `scripts/gerar_diagramas.py`. Ele lê o XML do `.drawio` e o SVG e confere: o texto de cada vértice no SVG, cada aresta (origem, destino e rótulo) contra uma linha do SVG com ponta de seta que sai da forma de origem e chega à de destino, linhas do SVG sem aresta no `.drawio`, textos do SVG sem origem no `.drawio`, posição, tamanho e cor de cada forma, e linhas que atravessam formas ou rótulos sobrepostos.

| Diagrama | Formas | Relações | Rótulos | Geometria e cor | Cópia em `docs/assets/diagramas/` | Resultado |
|---|---|---|---|---|---|---|
| `modelo-c4-nivel-1` | 11 vértices, todos no SVG | 2 + 1 da legenda, todas no SVG | iguais | 7 formas iguais | idêntica (`cmp`) | ok |
| `reclame-aqui-contexto` | 15 vértices, todos no SVG | 8 + 1 da legenda, todas no SVG | iguais | 11 formas iguais | idêntica | ok |
| `agendamento-vistorias-contexto` | 16 vértices, todos no SVG | 9 + 1 da legenda, todas no SVG | iguais | 12 formas iguais | idêntica | ok |

Nenhuma linha do SVG ficou sem aresta correspondente e nenhum texto do SVG ficou sem origem no `.drawio`. Não há rótulos sobrepostos nem setas atravessando caixas.

Conferência com o texto das páginas:

- `reclame-aqui-contexto`: as 8 pessoas e sistemas e as 8 relações de `exemplo-arquitetural.md` batem com o diagrama, com descrição e rótulo idênticos. O consumidor não tem seta para o sistema em escopo, e as duas setas entre o portal e o sistema têm pontos de saída e entrada distintos no `.drawio` (`exitY=0.3` e `0.7`), como no SVG.
- `agendamento-vistorias-contexto`: 4 pessoas, 4 sistemas externos, título e legenda, como pede a rubrica do exercício 7. Três das quatro relações da tabela do passo 3 de `estudo-de-caso.md` são idênticas. A quarta diverge no rótulo (veja O2).
- `modelo-c4-nivel-1`: o título `[Nome do sistema]: diagrama de contexto (C4 nível 1)`, as duas setas com rótulo entre colchetes, a caixa "Antes de entregar, confira:" e a legenda estão no arquivo, como descreve a saída esperada do Experimento A.

Os `.drawio` usam a forma `mxgraph.c4.person2` da biblioteca C4 do draw.io e arestas com `source` e `target`, então o draw.io traça as setas entre as formas ao abrir o arquivo. As arestas sem ponto de saída fixo são retas entre as bordas, que é o mesmo traçado do SVG. A posição exata dos rótulos dentro do draw.io só se confirma abrindo o arquivo.

## Oficina e blocos da sessão

| # | Bloco | Tempo | Resultado | Observação |
|---|---|---|---|---|
| 1 | Abertura | 10 min | ok | Depende da dinâmica remota (enquete, chat); não reproduzido |
| 2 | Espaço do problema e da solução | 15 min | ok | Li a página e resolvi o exercício 4 pelo roteiro de três passos; bate com o gabarito |
| 3 | Modelo C4: contexto | 15 min | ok | Exercícios 1 e 6 resolvidos só com a página; batem com os gabaritos |
| 4 | Exemplo arquitetural | 20 min | ok | Tabelas e figura coerentes; o "Aplique agora" leva ao exercício 9 e encontrei os problemas pedidos |
| 5 | Estudo de caso | 8 min | ok | Passos 1 a 3 reproduzidos sobre o trecho do caso; ver O2 |
| 6 | Oficina draw.io | 12 min | ok no conteúdo, não reproduzida no app | Ver R1 e a seção seguinte |
| 7 | FURPS+ | 6 min | ok | Exercícios 2 e 5 resolvidos; as categorias batem com a tabela dos oito atributos. Ver R2 |
| 8 | QAW | 6 min | ok | Exercício 3 resolvido; bate com o gabarito |
| 9 e 10 | Exercício 8 | 12 + 6 min | ok com falha F1 | Três cenários escritos abaixo |
| 11 | Folga e síntese | 10 min | ok | Checklist e autoavaliação coerentes com a sessão |

Soma do roteiro: 120 min, igual a `duracao_min` em `workshop.toml`. A divisão segue a ementa: 10 + 15 + 15 + 20 + 20 (8 + 12) + 30 (6 + 6 + 12 + 6) + 10 de folga.

Oficina (`oficina-de-ferramentas.md`), conferida passo a passo sem o app:

- Experimento A: o link `../assets/diagramas/modelo-c4-nivel-1.drawio` existe no site construído e o arquivo é um `.drawio` válido. Os atalhos citados (`Ctrl/Cmd+O`, `Ctrl/Cmd+Shift+H`) são os da documentação do draw.io. A saída esperada descreve o que o arquivo contém.
- Experimento B: os passos levam ao diagrama esperado (4 pessoas, 1 caixa azul, 4 caixas cinza). Fiz a lista de elementos e relações como participante e ela coincide com o diagrama completo do estudo de caso.
- Experimento C: nomes de arquivo coerentes com o exercício 7.

## Exercícios resolvidos como participante

| Exercício | Nível | Resultado |
|---|---|---|
| 1. Os níveis do C4 | Recordar | Resposta igual ao gabarito |
| 2. As letras do FURPS+ | Recordar | Igual ao gabarito |
| 3. As partes de um cenário | Recordar | Igual ao gabarito |
| 4. Problema ou solução | Compreender | 6 de 6 iguais ao gabarito |
| 5. Classificação em FURPS+ | Compreender | 6 de 6 iguais ao gabarito |
| 6. Cabe no diagrama de contexto? | Compreender | 6 de 6 iguais ao gabarito |
| 7. Contexto das vistorias | Aplicar | Lista de elementos e relações atende aos cinco critérios da rubrica e bate com o diagrama completo. O desenho no draw.io não foi feito |
| 8. Cenários das vistorias | Aplicar | Três cenários escritos (abaixo); a rubrica tem um critério que a entrega não mostra (F1) |
| 9. O que está errado | Analisar | Encontrei: API de Casos e Banco PostgreSQL fora do nível; "Cliente usa" (cliente não usa o sistema direto); analista ligado à API e não ao sistema; duas setas sem rótulo; falta título e legenda. A página do exemplo dá base para todos |
| 10. Qual cenário pode ser verificado | Avaliar | B e D verificáveis, A e C não; reescrita de A e C possível com as condições do caso |
| 11. Solução do seu trabalho | Criar | Enunciado claro e executável; não aplicável sem uma solução real |

Cenários do exercício 8, como participante:

| Atributo | Fonte | Estímulo | Artefato | Ambiente | Resposta | Medida |
|---|---|---|---|---|---|---|
| Desempenho (P) | Segurados e atendentes | Pedidos de vistoria | Sistema de Agendamento | Pico de segunda de manhã, 3 mil pedidos/h | Registra o pedido e confirma o recebimento | 95% em até 3 s |
| Tolerância a falhas (R) | Sistema de Apólices | Fica indisponível | Integração com Apólices | Janela de domingo, 0h às 6h | Aceita o pedido, marca a consulta como pendente e consulta quando o sistema volta | Nenhum pedido perdido; 100% consultados em até 30 min após as 6h |
| Segurança (F) | Usuário sem perfil de gestor | Tenta ver as fotos de uma vistoria de outro segurado | Portal e painel | Operação normal | Nega o acesso e registra a tentativa | 100% das tentativas negadas e registradas em até 1 min |

## Falhas

### F1. Critério da rubrica do exercício 8 sem evidência na entrega

- **Arquivo e trecho:** `docs/sessao-01-c4-e-requisitos/exercicios.md`, exercício 8, linha "Atributos diferentes | 10% | ... e cada um está na categoria correta do FURPS+".
- **Passo:** resolver o exercício 8 e conferir pela rubrica.
- **O que acontece:** a tabela pedida tem as colunas Atributo, Fonte do estímulo, Estímulo, Artefato, Ambiente, Resposta e Medida da resposta. Não há onde o participante indique a categoria do FURPS+, então quem confere não tem como avaliar esse critério. Eu acrescentei a letra entre parênteses na coluna Atributo por conta própria.
- **Sugestão:** acrescentar a coluna "Categoria FURPS+" à tabela ou tirar a segunda parte do critério.
- **Dono:** `wksp-pedagogo`.

## Riscos e observações (não bloqueiam)

- **R1. Tempo da oficina (bloco 6, 12 min).** Arquivos: `docs/sessao-01-c4-e-requisitos/index.md` (linha 6 do roteiro) e `oficina-de-ferramentas.md`. O exercício 7 pede 9 formas com descrição, 9 setas rotuladas, título, salvar e exportar, em dupla, com compartilhamento de tela e entrada nas salas. Pela contagem de ações, alguém que já usa o draw.io leva perto de 12 min; quem nunca usou (o `docs/index.md` diz que não é pré-requisito) deve passar disso. A folga de 10 min cobre parte do atraso, mas a oficina não diz o que a dupla faz se não terminar (por exemplo, exportar o que tiver e completar depois da aula). Donos: `wksp-organizador` (roteiro) e `wksp-tecnico` (oficina).
- **R2. Bloco 7, FURPS+ em 6 min.** Arquivo: `docs/sessao-01-c4-e-requisitos/index.md`, linha 7 do roteiro. Apresentar as seis categorias, a tabela dos oito atributos da ementa e duas enquetes (exercícios 2 e 5, 6 + 6 itens) em 6 minutos é apertado. A soma de 30 min da ementa está respeitada; o risco é só de ritmo. Dono: `wksp-organizador`.
- **O2. Rótulo da relação com o Sistema de Apólices.** `estudo-de-caso.md`, tabela do passo 3: "consulta a apólice em". O diagrama completo (`exemplos/agendamento-vistorias-contexto.drawio` e o SVG) usa "consulta a apólice e envia o resultado aprovado para", porque junta a consulta e o envio do resultado. A diferença se explica pelo trecho parcial do caso, mas quem compara as duas coisas pode estranhar. Basta uma frase no estudo de caso ou alinhar o rótulo. Donos: `wksp-conteudista` ou `wksp-tecnico`.
- **O3. Abas da oficina fora do texto do padrão.** `oficina-de-ferramentas.md` usa `=== "macOS"` e `=== "Windows e Linux"`, e o padrão descreve `"macOS / Linux"` e `"Windows"`. A escolha está correta para atalhos do draw.io e o G2 foi ajustado com teste. Registro para a curadoria decidir. Dono: `wksp-tecnico`.
- **O4. Imagens da S1 não declaradas.** `workshop.toml`, `[[sessoes]]` da S1, `imagens = []`. O G2 já confere as três imagens referenciadas nas páginas, mas declará-las faz o portão cobrar a presença delas mesmo se a referência sumir. Dono: `wksp-organizador`.

<a id="o-que-nao-pode-ser-reproduzido"></a>

## O que não pôde ser reproduzido

- **Abertura dos `.drawio` em app.diagrams.net:** o runtime não tem navegador nem draw.io. A coerência entre `.drawio` e SVG foi conferida pelo XML (seção acima). Falta confirmar no app a posição dos rótulos, o traçado automático das setas e a janela de exportação PNG com "Incluir uma cópia do meu diagrama".
- **Renderização visual dos SVGs no navegador:** os SVGs são XML válido e o site os publica, mas não foram vistos renderizados.
- **Dinâmica remota:** videoconferência, enquetes, chat e compartilhamento de tela.
- **Salas em duplas:** a divisão em salas simultâneas, a visita de quem conduz e o tempo real de uma dupla no exercício 7.
- **Exercício 11:** depende de uma solução real do participante.
