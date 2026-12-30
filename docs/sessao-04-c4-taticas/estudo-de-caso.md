# Estudo de caso: táticas na campanha de vendas

Este estudo de caso continua o Sistema de Ativação de Rede da Operadora Horizonte, das sessões anteriores. A área comercial prepara uma campanha que eleva o volume de 2 mil para 8 mil ativações por dia, e a equipe de segurança pede que só o perfil NOC reenvie configurações à rede, com registro de cada tentativa. Você acompanha a montagem do diagrama de contêineres com as táticas escolhidas e depois os conflitos que essas táticas criam entre si, num caso em que a operadora, a campanha e os números são fictícios.

## Os cenários e as táticas escolhidas

A equipe partiu de dois cenários da S1 e de uma restrição do fornecedor da Gerência de Rede, e escolheu uma tática para cada parte do problema.

| Cenário ou restrição | Tática | Onde fica no diagrama |
|---|---|---|
| Campanha eleva as ativações de 2 mil para 8 mil por dia ([S1](../sessao-01-c4-e-requisitos/cenarios-de-qualidade-qaw.md#escalabilidade)) | Processamento assíncrono | Fila de Configurações, contêiner novo |
| O mesmo cenário | Réplicas | Etiqueta no orquestrador, e `x2` no diagrama de implantação da S3 |
| A API do fornecedor aceita até 60 configurações por minuto | Limite de requisições | Etiqueta no orquestrador e seta para a Gerência de Rede |
| Usuário sem perfil de NOC tenta reenviar uma configuração ([S1](../sessao-01-c4-e-requisitos/cenarios-de-qualidade-qaw.md#seguranca)) | Autenticação e autorização por perfil | Provedor de Identidade, sistema externo, e etiqueta no orquestrador |
| O mesmo cenário, com registro guardado por 1 ano | Trilha de auditoria | Trilha de Auditoria, contêiner novo |

A Fila de Configurações foi sugerida na [página de mecanismos da S2](../sessao-02-c4-conteineres-e-componentes/mecanismos-tecnicos.md#um-cenario-resolvido-do-inicio-ao-fim) para o cenário de tolerância a falhas. Aqui ela também atende ao cenário de escalabilidade, como mostra a ficha de [processamento assíncrono](taticas-de-desempenho.md#processamento-assincrono).

## Construção do diagrama em cinco passos

O recorte mostra os contêineres e os sistemas externos que as táticas tocam. O Banco de Ativações e os outros sistemas corporativos não mudam e ficam fora do recorte. Os elementos novos aparecem em cor plena, e os dos passos anteriores, esmaecidos, nas mesmas posições do diagrama final.

### 1. O ponto de partida da S2

![A fronteira do Sistema de Ativação de Rede com o Painel de Ativação e o Orquestrador de Ativação, ligados pela seta pede os reenvios ao.](../assets/images/ativacao-rede-taticas-conteineres-passo-1.svg)

O desenho começa pelos dois contêineres do diagrama da S2 que participam do reenvio: o painel e o orquestrador.

### 2. Quem usa e quem é chamado

![O Analista do NOC entra acima do painel, a Gestão de Pedidos entra no alto à direita e a Gerência de Rede entra à direita, abaixo, com as setas dos pedidos vendidos e das configurações.](../assets/images/ativacao-rede-taticas-conteineres-passo-2.svg)

A Gestão de Pedidos envia os pedidos vendidos, que na campanha quadruplicam, e o orquestrador envia as configurações à Gerência de Rede.

### 3. Desempenho: a fila e o ritmo da gerência

![A Fila de Configurações entra abaixo do orquestrador, dentro da fronteira, com a etiqueta de processamento assíncrono embaixo, e a etiqueta de réplicas e limite de requisições entra ao lado do orquestrador.](../assets/images/ativacao-rede-taticas-conteineres-passo-3.svg)

O orquestrador publica cada configuração na fila e a consome no ritmo aceito pela gerência, e as duas réplicas, somadas, enviam até 60 configurações por minuto.

### 4. Segurança: quem entra e quem pode reenviar

![O Provedor de Identidade entra no alto, ligado ao analista e ao orquestrador, e a etiqueta de autenticação e autorização por perfil entra ao lado do orquestrador.](../assets/images/ativacao-rede-taticas-conteineres-passo-4.svg)

O analista prova quem é no provedor corporativo, e o orquestrador confere o token e o perfil antes de cada reenvio.

### 5. Segurança: o registro de cada reenvio

![A Trilha de Auditoria entra à esquerda da fila, dentro da fronteira, ligada ao orquestrador, com a etiqueta da trilha embaixo.](../assets/images/ativacao-rede-taticas-conteineres-passo-5.svg)

Cada reenvio e cada recusa entram na Trilha de Auditoria, um banco que só aceita inclusão.

## O diagrama completo

![Diagrama de contêineres do Sistema de Ativação de Rede com as táticas de desempenho e de segurança: o Analista do NOC usa o Painel de Ativação e prova quem é no Provedor de Identidade. O painel pede os reenvios ao Orquestrador de Ativação, que recebe os pedidos da Gestão de Pedidos, busca as chaves no provedor, publica e consome as configurações na Fila de Configurações, inclui cada reenvio e cada recusa na Trilha de Auditoria e envia as configurações à Gerência de Rede. Etiquetas verdes marcam réplicas e limite de requisições, autenticação e autorização por perfil, processamento assíncrono e trilha de auditoria, com legenda.](../assets/images/ativacao-rede-taticas-conteineres.svg)

O arquivo editável está em [ativacao-rede-taticas-conteineres.drawio](../assets/diagramas/ativacao-rede-taticas-conteineres.drawio), e a tabela abaixo traz as setas em texto, para quem acompanha a aula com leitor de tela.

| Origem | Destino | Rótulo | Tecnologia |
|---|---|---|---|
| Analista do NOC | Painel de Ativação | trata as ativações com falha em | HTTPS |
| Analista do NOC | Provedor de Identidade | prova quem é em | OpenID Connect |
| Painel de Ativação | Orquestrador de Ativação | pede os reenvios ao | JSON/HTTPS |
| Orquestrador de Ativação | Provedor de Identidade | busca as chaves que conferem o token em | JSON/HTTPS |
| Gestão de Pedidos | Orquestrador de Ativação | envia os pedidos vendidos para | JSON/HTTPS |
| Orquestrador de Ativação | Fila de Configurações | publica e consome as configurações em | AMQP |
| Orquestrador de Ativação | Trilha de Auditoria | inclui cada reenvio e cada recusa em | SQL |
| Orquestrador de Ativação | Gerência de Rede | envia as configurações para | API do fornecedor |

## O pico em ordem

No último dia da campanha, 3 mil configurações se acumulam na fila. A sequência abaixo é o rascunho do diagrama dinâmico desse pico e mostra onde as táticas agem.

| Nº | O que acontece | Tática |
|---|---|---|
| 1 | A Gestão de Pedidos envia os pedidos vendidos ao orquestrador | |
| 2 | Cada réplica do orquestrador conduz as ativações e publica as configurações na fila | Réplicas e processamento assíncrono |
| 3 | O adaptador de cada réplica consome a fila, e as duas juntas enviam até 60 configurações por minuto | Limite de requisições |
| 4 | A gerência recusa uma configuração por erro de dado, e o adaptador tenta de novo | Repetição, da ficha de [confiabilidade](taticas-de-confiabilidade.md#repeticao) |
| 5 | O analista do NOC reenvia uma ativação com falha, e o orquestrador confere o perfil e registra o reenvio | Autorização por perfil e trilha de auditoria |

## Conflitos entre táticas

Cada tática melhora um atributo e cobra um preço em outro, como lembram Scott e Kazman ao tratar dos efeitos colaterais de toda decisão de projeto ([Scott e Kazman, 2009, seção 1, p. 2](../referencia/bibliografia.md#scott-kazman-2009-disponibilidade)). Neste caso, a equipe encontrou quatro conflitos e registrou a decisão de cada um.

| Conflito | O que acontece | Decisão da equipe |
|---|---|---|
| Repetição × limite de requisições | As novas tentativas do passo 4 entram na mesma cota de 60 por minuto e atrasam as configurações novas | As novas tentativas voltam para o fim da fila e contam no limite |
| Réplicas × limite de requisições | Com duas réplicas, cada uma respeitando 60 por minuto, a gerência recebe 120 | O limite fica num contador compartilhado entre as réplicas, e a etiqueta diz "somando todas as réplicas" |
| Trilha de auditoria × desempenho | Gravar a auditoria na mesma transação do reenvio aumenta o tempo de resposta do painel | A gravação continua síncrona, porque o cenário pede 100% dos registros, e o tempo extra foi medido e aceito |
| Cache × autorização por perfil | Guardar o perfil do usuário no cache faz quem perdeu o perfil continuar reenviando até a cópia vencer | O perfil não entra no cache. A consulta ao provedor a cada reenvio foi aceita, porque o reenvio é raro |

A Amazon Builders' Library descreve o primeiro conflito de forma geral: quando a falha vem de sobrecarga, as novas tentativas aumentam a carga e podem atrasar a recuperação ([Amazon, *Timeouts, retries, and backoff with jitter*](../referencia/bibliografia.md#amazon-timeouts-retries)).

!!! question "Antes de continuar"
    A equipe decidiu não guardar o perfil no cache. Em que situação essa decisão deveria ser revista? Pense antes de seguir. Se o reenvio deixasse de ser raro, a consulta ao provedor a cada ação poderia atrasar o painel. Aí a equipe trocaria o cache por uma validade curta e registraria a nova medida no cenário de segurança.

!!! tip "Aplique agora"
    Escolha duas táticas que você usaria na sua solução e escreva uma linha da tabela de conflitos para elas: o que acontece quando as duas agem juntas e que decisão resolveria o conflito.

**Próxima página:** [Oficina: carga e acesso](oficina-de-carga-e-acesso.md)
