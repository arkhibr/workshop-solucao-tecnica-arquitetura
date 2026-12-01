# Requisitos com FURPS+

O diagrama de contexto mostra com quem o sistema conversa, mas não diz que qualidades ele precisa ter enquanto conversa. Esta página apresenta o FURPS+, uma classificação de requisitos que ajuda a organizar o que o sistema faz e as qualidades que ele precisa garantir, e mostra em que categoria entram os oito atributos da agenda desta sessão.

## As categorias do FURPS e o "+"

Robert Grady propôs o FURPS na Hewlett-Packard como um modelo para classificar requisitos e atributos de qualidade de software, já com o "+", que reúne restrições que limitam a solução sem serem qualidades do sistema em si ([Grady, 1992](../referencia/bibliografia.md#grady-1992-furps)). Peter Eeles aplica o FURPS+ de Grady a requisitos de arquitetura e descreve as categorias do "+" como as que em geral representam restrições ([Eeles, 2005](../referencia/bibliografia.md#eeles-2005-furps-plus)).

![O FURPS+ separa a funcionalidade, os atributos de qualidade U, R, P e S e as restrições do sinal de mais, com um exemplo do Sistema de Ativação de Rede em cada categoria.](../assets/images/s1-furps-categorias.svg)

| Letra | Categoria | O que cobre | Exemplo no Sistema de Ativação de Rede |
|---|---|---|---|
| F | Funcionalidade (*functionality*) | O que o sistema faz, incluindo segurança e controle de acesso | Só o gestor de ativação cancela uma ativação em andamento |
| U | Usabilidade (*usability*) | Facilidade de uso e de aprendizado, acessibilidade, consistência da interface | Um analista novo do NOC trata uma ativação com falha sozinho depois de 1 hora de treinamento |
| R | Confiabilidade (*reliability*) | Disponibilidade, tolerância a falhas, recuperação, precisão | A configuração que falhou na Gerência de Rede é reenviada em até 10 minutos |
| P | Desempenho (*performance*) | Tempo de resposta, vazão, capacidade, uso de recursos | Com 8 mil ativações por dia em campanha, cada serviço fica ativo em até 4 horas depois da instalação |
| S | Suportabilidade (*supportability*) | Manutenibilidade, testabilidade, adaptabilidade, configurabilidade | As regras de reserva de porta são testadas sem o Inventário de Rede no ar |
| + | Restrições | Restrições de projeto, de implementação, de interface e físicas | A integração usa a interface que o fornecedor da Gerência de Rede já oferece |

A primeira letra cobre os requisitos funcionais, e as letras U, R, P e S cobrem os atributos de qualidade, que em muitas equipes recebem o nome de requisitos não funcionais. O "+" separa as restrições de projeto, de implementação, de interface e físicas ([Eeles, 2005](../referencia/bibliografia.md#eeles-2005-furps-plus)). Neste workshop, essa separação ajuda porque uma restrição não se negocia com o mesmo critério de um atributo de qualidade: ela vem de uma decisão anterior, de um contrato ou de um sistema existente.

!!! question "Antes de continuar"
    A frase "o sistema deve usar o banco de dados corporativo" é um requisito de desempenho, de suportabilidade ou uma restrição? Decida antes de seguir. Ela limita a solução por uma decisão já tomada, por isso entra no "+", como restrição de projeto.

## Os oito atributos da agenda

A agenda desta sessão traz oito atributos de qualidade. Alguns deles têm categoria evidente no FURPS+ e outros aparecem em categorias diferentes conforme o autor, por isso a tabela abaixo registra a escolha adotada neste workshop. Quando um atributo admite duas categorias, escolha uma, registre a escolha no documento da solução e use a mesma categoria em todos os requisitos.

| Atributo | Categoria no FURPS+ | Observação |
|---|---|---|
| Interoperabilidade | "+" (restrição de interface) ou S | Na norma ISO/IEC 25010, interoperabilidade é parte da compatibilidade ([ISO/IEC 25010](../referencia/bibliografia.md#iso-25010)) |
| Usabilidade | U | Inclui o tempo para aprender a usar e a taxa de erros de quem opera o sistema |
| Performance (desempenho) | P | Tempo de resposta e vazão, sempre com a carga em que foram medidos |
| Segurança | F | Eeles trata a segurança dentro de funcionalidade; a ISO/IEC 25010 trata como característica própria |
| Escalabilidade | P | Escolha deste workshop, que trata escalabilidade como capacidade: quanto o sistema atende quando o volume cresce. Eeles lista escalabilidade em S, suportabilidade ([Eeles, 2005](../referencia/bibliografia.md#eeles-2005-furps-plus)) |
| Tolerância a falhas | R | Na ISO/IEC 25010 é uma subcaracterística da confiabilidade |
| Manutenibilidade | S | Esforço para alterar o sistema sem efeito em outras partes |
| Testabilidade | S | Na ISO/IEC 25010 é uma subcaracterística da manutenibilidade |

A norma ISO/IEC 25010 entra aqui como vocabulário de apoio, porque ela define cada característica de qualidade de produto com mais detalhe que o FURPS+ ([ISO/IEC 25010](../referencia/bibliografia.md#iso-25010)). A classificação usada nos exercícios continua sendo a do FURPS+.

## Do requisito vago ao requisito classificado

Documentos de solução costumam registrar atributos de qualidade como adjetivos: o sistema deve ser rápido, seguro, escalável e fácil de manter. Classificar a frase numa categoria do FURPS+ é o primeiro passo, e o segundo é transformar o adjetivo numa situação concreta com medida, o que a página seguinte faz com os cenários de qualidade do QAW ([Barbacci et al., 2003](../referencia/bibliografia.md#barbacci-2003-qaw)).

Uma frase como "o sistema deve ser escalável" vira, depois dos dois passos, algo como "em campanha de vendas, com até 8 mil ativações por dia, cada serviço fica ativo em até 4 horas depois da instalação física". A categoria continua sendo P, e agora existe um número que permite testar se o sistema atende ao requisito.

!!! tip "Aplique agora"
    Leia os pedidos do [exercício 3](exercicios.md#3-requisitos-de-qualidade-no-formato-do-qaw), que cobrem as seis categorias do FURPS+, e indique a letra de cada um antes de escrever os cenários. Depois, pegue um requisito de qualidade de uma solução do seu trabalho e diga em que categoria do FURPS+ ele entra e se ele tem um número que permita testá-lo.

**Próxima página:** [Cenários de atributos de qualidade (QAW)](cenarios-de-qualidade-qaw.md)
