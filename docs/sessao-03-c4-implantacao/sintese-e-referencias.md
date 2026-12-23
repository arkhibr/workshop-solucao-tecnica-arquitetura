# Síntese e referências

Esta página reúne as ideias da sessão 3, uma lista para conferir antes de encerrar o encontro e as referências usadas. O [exercício 4](exercicios.md#4-uma-solucao-do-seu-trabalho-nos-quatro-diagramas) aplica o percurso das três sessões a uma solução do seu trabalho e fecha o workshop.

## 6 ideias essenciais

1. **O diagrama de implantação mostra onde cada contêiner roda num único ambiente.** Ele parte do diagrama de contêineres, e cada contêiner aparece como uma ou mais instâncias dentro do nó em que roda ([Brown, c4model.com](../referencia/bibliografia.md#brown-c4-model)).
2. **Nó de implantação, nó de infraestrutura e instância de contêiner são elementos diferentes.** O nó é onde algo roda e pode conter outros nós. O nó de infraestrutura apoia a implantação, como balanceador e firewall, e a instância é a cópia em execução de um contêiner ([Brown, c4model.com](../referencia/bibliografia.md#brown-c4-model)).
3. **Contêiner Docker, pod, nó do cluster e cluster são nós de implantação.** O contêiner do C4 é a aplicação ou o armazenamento de dados que roda dentro deles, e o diagrama mostra só os níveis que ajudam quem lê ([Docker](../referencia/bibliografia.md#docker-container) e [Kubernetes](../referencia/bibliografia.md#kubernetes-docs)).
4. **Zonas de rede são nós de implantação, e o firewall entre elas é nó de infraestrutura.** O desenho deixa claro que nenhuma chamada da internet chega direto aos dados, e a VPN aparece na tecnologia da seta ou como dois gateways ([Scarfone e Hoffman, 2009](../referencia/bibliografia.md#scarfone-hoffman-2009-firewalls) e [Barker et al., 2020](../referencia/bibliografia.md#barker-2020-ipsec-vpn)).
5. **Réplicas, balanceador e failover são a parte dos mecanismos de disponibilidade e desempenho que só o diagrama de implantação mostra.** O número de cópias fica no canto do nó, e a seta de replicação diz se a cópia é síncrona ([Bass, Clements e Kazman, 2021](../referencia/bibliografia.md#bass-2021-saip)).
6. **Cada ambiente tem o seu diagrama, e a comparação entre eles mostra o que os testes não cobrem.** Os contêineres são os mesmos em todos os ambientes. O que muda é a infraestrutura, e cada diferença precisa ser aceita ou testada em outro lugar ([Wiggins, *The Twelve-Factor App*](../referencia/bibliografia.md#wiggins-12factor)).

## Checklist antes de encerrar a sessão

- [ ] Meu diagrama de implantação tem no título o nome do sistema e o nome do ambiente.
- [ ] Toda instância está dentro do nó em que roda, com o nome e a tecnologia do diagrama de contêineres.
- [ ] Balanceador, firewall e gateway de VPN aparecem como nós de infraestrutura, e não como contêineres.
- [ ] Os nós que se repetem trazem o número de cópias no canto.
- [ ] Cada seta tem direção, verbo e tecnologia, e as que atravessam a VPN dizem isso.
- [ ] Sei dizer o que muda entre a homologação e a produção da minha solução.
- [ ] Sei qual solução do meu trabalho vou usar no exercício 4.

## Autoavaliação

1. Consigo explicar a diferença entre contêiner do C4 e contêiner Docker para alguém da minha equipe, com um exemplo da nossa solução?
2. Sei dizer quantas instâncias de cada contêiner da minha solução rodam em produção e o que acontece quando uma delas cai?
3. Consigo apontar no diagrama em que zona de rede ficam os dados e por onde uma chamada da internet passa até chegar a eles?
4. Para cada cenário de disponibilidade que escrevi, sei qual réplica, balanceador ou failover o atende?
5. Que diferença entre a homologação e a produção da minha solução eu levaria primeiro para a equipe discutir?

## Referências

- [Barker et al. (2020), NIST SP 800-77 Rev. 1, *Guide to IPsec VPNs*](../referencia/bibliografia.md#barker-2020-ipsec-vpn). VPN entre redes. <https://csrc.nist.gov/pubs/sp/800/77/r1/final>
- [Bass, Clements e Kazman (2021), *Software Architecture in Practice*, 4ª edição](../referencia/bibliografia.md#bass-2021-saip). Táticas de disponibilidade e de desempenho. <https://www.sei.cmu.edu/library/software-architecture-in-practice-fourth-edition/>
- [Brown, *The C4 model for visualising software architecture*](../referencia/bibliografia.md#brown-c4-model). Site oficial, com as páginas do diagrama de implantação e de contêiner. <https://c4model.com/>
- [Docker, *What is a container?*](../referencia/bibliografia.md#docker-container). Contêiner Docker. <https://docs.docker.com/get-started/docker-concepts/the-basics/what-is-a-container/>
- [Kubernetes, documentação oficial](../referencia/bibliografia.md#kubernetes-docs). Pod, nó e cluster. <https://kubernetes.io/docs/concepts/workloads/pods/>
- [Scarfone e Hoffman (2009), NIST SP 800-41 Rev. 1, *Guidelines on Firewalls and Firewall Policy*](../referencia/bibliografia.md#scarfone-hoffman-2009-firewalls). Firewall e DMZ. <https://csrc.nist.gov/pubs/sp/800/41/r1/final>
- [Wiggins, *The Twelve-Factor App*](../referencia/bibliografia.md#wiggins-12factor). Paridade entre ambientes. <https://12factor.net/dev-prod-parity>
