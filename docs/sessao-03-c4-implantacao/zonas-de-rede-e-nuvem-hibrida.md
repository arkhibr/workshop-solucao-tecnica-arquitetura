# Zonas de rede e nuvem híbrida

O exemplo arquitetural mostrou onde cada contêiner roda, mas não mostrou por quais redes passa cada chamada. Esta página trata das zonas de rede, do firewall entre elas e da ligação entre o datacenter próprio e a nuvem, sempre pelo que muda no diagrama de implantação. Ela não ensina a configurar redes: o objetivo é que o desenho deixe claro quem pode falar com quem.

## Zonas de rede como nós de implantação

Uma zona de rede é um trecho da rede com a mesma política de segurança, como uma sub-rede da nuvem ou um segmento do datacenter. O guia de firewalls do NIST descreve o firewall como o recurso que controla o tráfego entre redes ou máquinas com posturas de segurança diferentes, e mostra o arranjo comum em que os servidores voltados para a internet ficam numa DMZ (*demilitarized zone*, ou zona desmilitarizada), separada da rede interna pelo firewall ([Scarfone e Hoffman, 2009](../referencia/bibliografia.md#scarfone-hoffman-2009-firewalls)).

No diagrama de implantação, cada zona é um nó de implantação que contém os nós e as instâncias que ficam nela. O firewall entre duas zonas é um nó de infraestrutura no caminho das setas.

![Nuvem pública com três zonas em sequência: a DMZ com o balanceador e o firewall de aplicação web, a sub-rede de aplicações com a API e a sub-rede de dados com o banco. A internet entra pelo firewall. À direita, o datacenter da operadora com o CRM, ligado à nuvem por dois gateways de VPN e um túnel IPsec. Selos numerados marcam a entrada pela DMZ, o firewall entre zonas, os dados sem acesso da internet e a ligação híbrida.](../assets/images/s3-zonas-de-rede-hibrido.svg)

| Zona | O que fica nela | O que o diagrama mostra |
|---|---|---|
| DMZ ou sub-rede pública | Balanceador, firewall de aplicação web, servidores que recebem tráfego da internet | Única zona com seta vinda de fora |
| Sub-rede de aplicações | Clusters, máquinas virtuais e pods das aplicações | Recebe chamadas só da DMZ e de outras zonas internas |
| Sub-rede de dados | Bancos e filas | Recebe chamadas só da sub-rede de aplicações |
| Rede de gerência ou rede isolada | Sistemas que exigem acesso restrito, como a gerência dos equipamentos de rede | Só um firewall liga essa zona às demais |

O mais útil para quem lê é ver que nenhuma seta da internet chega direto à sub-rede de dados. Uma seta assim no desenho pede uma conversa com a equipe de segurança, para corrigir o diagrama ou a regra de rede.

!!! question "Antes de continuar"
    Na sua solução, a aplicação que recebe chamadas da internet fica na mesma rede que o banco de dados? Responda antes de seguir. Se fica, o diagrama de implantação vai mostrar isso com clareza, e esse é um bom assunto para levar à equipe de segurança.

## Nuvem híbrida: datacenter e nuvem no mesmo diagrama

Numa infraestrutura híbrida, parte da solução roda no datacenter próprio e parte numa nuvem pública. No diagrama, o datacenter e a nuvem são dois nós de implantação de nível mais alto, lado a lado. A ligação entre eles costuma ser uma VPN, uma rede privada virtual que cria um túnel cifrado entre as duas redes. O guia do NIST sobre VPNs com IPsec descreve esse tipo de ligação entre redes, com um gateway em cada ponta ([Barker et al., 2020](../referencia/bibliografia.md#barker-2020-ipsec-vpn)).

O diagrama pode mostrar a VPN de duas formas, e as duas aparecem nos exemplos desta sessão:

| Forma | Quando usar | Exemplo |
|---|---|---|
| Na tecnologia da seta | Quando a VPN só precisa ser lembrada | `[JSON/HTTPS, pela VPN]`, no [exemplo arquitetural](exemplo-arquitetural.md) |
| Como dois nós de infraestrutura ligados por uma seta | Quando a ligação é uma decisão discutida, como na contingência | Gateway de VPN no datacenter e na nuvem, no [estudo de caso](estudo-de-caso.md) |

Os provedores de nuvem oferecem a VPN como serviço gerenciado, e o datacenter costuma ter um equipamento próprio. O diagrama mostra os dois gateways como nós de infraestrutura, com a tecnologia de cada um entre colchetes, sem citar fornecedor.

## Elementos que as zonas e a VPN acrescentam ao desenho

Os temas desta página acrescentam ao diagrama do ambiente:

- Um nó de implantação por zona de rede, dentro do datacenter ou da nuvem.
- Um nó de infraestrutura para cada firewall ou gateway de VPN que a equipe precisa discutir.
- Setas que atravessam as zonas só por onde a rede permite, com o protocolo e, quando houver, a VPN na tecnologia.

A sessão 1 trouxe cenários de segurança, como o do usuário sem perfil que tenta abrir uma proposta. O diagrama de implantação mostra a parte de rede dessa resposta: em que zona ficam os dados e por quais firewalls uma chamada precisa passar para chegar até eles.

!!! tip "Aplique agora"
    Escolha uma seta do [exemplo arquitetural](exemplo-arquitetural.md) que atravessa a VPN e escreva por quais zonas ela passaria se a nuvem tivesse sub-rede pública, de aplicações e de dados. Desenhe a sequência em uma linha, como `API (aplicações) > gateway de VPN > CRM (datacenter)`.

**Próxima página:** [Disponibilidade e ambientes](disponibilidade-e-ambientes.md)
