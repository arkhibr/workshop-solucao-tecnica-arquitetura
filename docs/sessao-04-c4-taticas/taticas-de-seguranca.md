# Táticas de segurança

As táticas de segurança (F, no FURPS+, em que a funcionalidade inclui a segurança e o controle de acesso) controlam quem entra na solução, o que cada pessoa ou sistema pode fazer e que registro fica de cada ação. Esta página reúne quatro fichas, todas sobre o Sistema de Ativação de Rede do estudo de caso: autenticação, autorização por perfil, gateway de API e trilha de auditoria. Na aula, a teoria 2 apresenta a autorização por perfil e a trilha de auditoria, e as demais fichas ficam para consulta.

![Mapa das táticas de segurança em quatro colunas: no diagrama de contêineres, 1 autenticação, com o provedor externo, e 2 gateway de API, como entrada única. No diagrama de componentes, 3 autorização, com o controle de acesso, e 4 auditoria, com o registrador e o banco. No diagrama de implantação, o gateway na DMZ e o banco de auditoria na sub-rede de dados. No diagrama dinâmico, a tentativa negada e registrada em ordem.](../assets/images/s4-taticas-seguranca.svg)

As fichas partem do cenário de segurança da S1: um usuário sem perfil de NOC tenta reenviar uma configuração à rede, e o sistema bloqueia a ação e registra autor e horário, com 100% das tentativas bloqueadas e o registro guardado por 1 ano ([cenários da S1](../sessao-01-c4-e-requisitos/cenarios-de-qualidade-qaw.md#seguranca)).

## Autenticação

| Campo | Conteúdo |
|---|---|
| Problema | O Painel de Ativação tem login próprio, e o orquestrador confere a senha no próprio banco. Quem sai da empresa continua com acesso até alguém lembrar de apagar o usuário |
| Cenário de qualidade | Fonte: ex-funcionário. Estímulo: tenta entrar no painel com a senha antiga. Artefato: Painel de Ativação. Ambiente: dia seguinte ao desligamento. Resposta: o acesso é negado. Medida: 100% das tentativas negadas a partir do desligamento no cadastro corporativo |
| Nível do C4 | Contêineres: o provedor de identidade entra como sistema externo, e a seta do painel passa a levar um token |
| Mecanismo comum | Login no provedor de identidade corporativo por OpenID Connect, com o orquestrador conferindo a assinatura do token |
| Efeito colateral | O sistema passa a depender do provedor: se ele cair, ninguém entra no painel |
| Quando não usar | Na chamada entre sistemas sem pessoa envolvida, que usa credencial do próprio sistema, como a concessão de credenciais de cliente do OAuth 2.0 |

No padrão *Federated Identity*, a aplicação delega a autenticação a um provedor de identidade externo ([Microsoft, *Federated Identity pattern*](../referencia/bibliografia.md#microsoft-federated-identity)). O OpenID Connect é o protocolo usado nesse login ([Sakimura et al., 2014](../referencia/bibliografia.md#sakimura-2014-oidc)), e a credencial de cliente para chamadas entre sistemas está no OAuth 2.0 ([Hardt, 2012](../referencia/bibliografia.md#hardt-2012-oauth2)).

**Antes**

![Antes da autenticação federada: o Analista do NOC entra com usuário e senha no Painel de Ativação, que envia usuário e senha ao Orquestrador de Ativação, que confere a senha no próprio banco.](../assets/images/s4-ficha-autenticacao-antes.svg)

**Depois**

![Depois da autenticação federada: o analista prova quem é no Provedor de Identidade por OpenID Connect e entra com a conta corporativa no painel, que envia o token de acesso ao orquestrador. O orquestrador busca no provedor as chaves que conferem o token. A etiqueta verde diz que a autenticação é feita pelo provedor corporativo.](../assets/images/s4-ficha-autenticacao-depois.svg)

## Autorização por perfil

| Campo | Conteúdo |
|---|---|
| Problema | Qualquer pessoa que entra no painel, inclusive o gestor de ativação, consegue reenviar uma configuração à rede |
| Cenário de qualidade | O cenário de segurança da S1: bloqueio de 100% das tentativas de reenvio feitas sem perfil de NOC |
| Nível do C4 | Componentes: um componente de controle de acesso consultado antes de cada ação |
| Mecanismo comum | Perfis com permissões por ação, conferidos no servidor a cada chamada, com tudo negado por padrão |
| Efeito colateral | A tabela de perfis e permissões precisa de dono e de revisão, e os perfis tendem a acumular permissões com o tempo |
| Quando não usar | Quando a regra depende do dado, como "só o analista responsável pela ativação pode reenviá-la". Nesse caso, a regra precisa olhar os atributos do pedido |

No controle de acesso baseado em papéis (RBAC), as permissões ficam associadas aos papéis, e cada pessoa recebe os papéis da sua função ([Ferraiolo e Kuhn, 1992](../referencia/bibliografia.md#ferraiolo-kuhn-1992-rbac)). O guia de autorização da OWASP recomenda negar por padrão, conceder o menor privilégio e conferir a permissão em toda requisição, e sugere preferir regras por atributo ou por relação quando o perfil sozinho não basta ([OWASP, *Authorization Cheat Sheet*](../referencia/bibliografia.md#owasp-authorization)).

**Antes**

![Antes da autorização por perfil: o Painel de Ativação pede o reenvio à API do Painel, que pede o reenvio da etapa ao Coordenador de Ativação sem conferir o perfil.](../assets/images/s4-ficha-autorizacao-por-perfil-antes.svg)

**Depois**

![Depois da autorização por perfil: a API do Painel confere o perfil com o componente Controle de Acesso antes de pedir o reenvio ao coordenador. A etiqueta verde diz que só o perfil NOC pede reenvio e que o que não está liberado é negado.](../assets/images/s4-ficha-autorizacao-por-perfil-depois.svg)

## Gateway de API

| Campo | Conteúdo |
|---|---|
| Problema | A Gestão de Pedidos e o Despacho de Campo chamam o orquestrador diretamente, e cada contêiner que recebe chamadas de fora repete a conferência de quem chama, o certificado e o controle de volume |
| Cenário de qualidade | Fonte: sistema não cadastrado. Estímulo: envia um pedido falso ao orquestrador. Artefato: entrada de pedidos. Ambiente: operação normal. Resposta: o pedido é recusado antes de chegar ao orquestrador. Medida: 100% das chamadas sem credencial válida recusadas e registradas |
| Nível do C4 | Contêineres, quando a equipe implanta e configura o gateway. Implantação, como nó de infraestrutura na DMZ, quando o gateway é um serviço gerenciado ou corporativo |
| Mecanismo comum | Gateway de API que autentica os sistemas, aplica o limite de chamadas e termina o TLS |
| Efeito colateral | Toda chamada passa por mais um salto, e o gateway vira ponto único de falha, que precisa de réplicas |
| Quando não usar | Quando há um único contêiner recebendo chamadas de um único sistema, e o gateway só acrescentaria um salto |

O padrão *Gateway Offloading* concentra no gateway funções transversais, como autenticação, terminação de TLS, monitoração e controle de volume, que de outro modo seriam repetidas em cada serviço ([Microsoft, *Gateway Offloading pattern*](../referencia/bibliografia.md#microsoft-gateway-offloading)).

**Antes**

![Antes do gateway de API: a Gestão de Pedidos e o Despacho de Campo enviam pedidos e confirmações direto ao Orquestrador de Ativação, que confere quem chama.](../assets/images/s4-ficha-gateway-de-api-antes.svg)

**Depois**

![Depois do gateway de API: as chamadas da Gestão de Pedidos e do Despacho de Campo entram pelo contêiner Gateway de API, que repassa as chamadas autorizadas ao orquestrador. A etiqueta verde diz que o gateway autentica os sistemas, aplica o limite e termina o TLS num só lugar.](../assets/images/s4-ficha-gateway-de-api-depois.svg)

## Trilha de auditoria

| Campo | Conteúdo |
|---|---|
| Problema | Os reenvios ficam só no log da aplicação, apagado em 30 dias e alterável por quem administra o servidor. O cenário da S1 pede o registro por 1 ano |
| Cenário de qualidade | O cenário de segurança da S1: autor e horário de cada tentativa de reenvio, guardados por 1 ano |
| Nível do C4 | Componentes, com o registrador de auditoria, e contêineres, com o banco da trilha, que só aceita inclusão |
| Mecanismo comum | Registro de quem fez, o quê, quando e de onde, gravado num banco separado e sem permissão de alteração |
| Efeito colateral | O volume de dados cresce, os registros podem conter dados pessoais e a gravação síncrona aumenta o tempo de cada ação |
| Quando não usar | Para depuração e acompanhamento da operação, que são assunto da observabilidade da S2 |

O guia de registros da OWASP pede que cada evento registre quando, onde, quem e o quê, e que os registros sejam protegidos contra alteração, acesso indevido e exclusão. O mesmo guia lembra que registros podem conter dados pessoais ([OWASP, *Logging Cheat Sheet*](../referencia/bibliografia.md#owasp-logging)). A observabilidade, que serve à operação, está na [página de mecanismos da S2](../sessao-02-c4-conteineres-e-componentes/mecanismos-tecnicos.md#os-nove-mecanismos-desta-sessao).

**Antes**

![Antes da trilha de auditoria: dentro do Orquestrador de Ativação, a API do Painel pede o reenvio da etapa ao Coordenador de Ativação, que reenvia e grava o log da aplicação.](../assets/images/s4-ficha-trilha-de-auditoria-antes.svg)

**Depois**

![Depois da trilha de auditoria: o coordenador registra cada reenvio no Registrador de Auditoria, que inclui o registro por SQL na Trilha de Auditoria, um banco PostgreSQL que só aceita inclusão e guarda por 1 ano. A etiqueta verde diz que cada reenvio e cada recusa ficam registrados com autor e horário.](../assets/images/s4-ficha-trilha-de-auditoria-depois.svg)

!!! question "Antes de continuar"
    O perfil do usuário pode ficar no cache do orquestrador para evitar uma consulta a cada ação. O que acontece se a pessoa perder o perfil de NOC enquanto a cópia está no cache? Pense antes de seguir. Ela continua reenviando até a cópia vencer. A validade do cache entra na medida do cenário de segurança, e esse é um dos conflitos do estudo de caso.

!!! tip "Aplique agora"
    Escolha uma ação sensível da sua solução, como aprovar um pagamento, e escreva em uma linha quem pode fazê-la, onde essa regra é conferida e onde fica o registro.

**Próxima página:** [Estudo de caso: táticas na campanha de vendas](estudo-de-caso.md)
