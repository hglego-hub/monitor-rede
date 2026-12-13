\# Monitor de Disponibilidade de Rede (Python)



Script desenvolvido em Python para automatizar a verificação de conectividade (ICMP/Ping) de ativos críticos de rede, servidores e dispositivos de infraestrutura (como câmeras IP e gateways), gerando logs históricos de disponibilidade.



\## Problema Resolvido

Em ambientes com múltiplos equipamentos em rede, verificar manualmente a conectividade ponto a ponto consome tempo. Este utilitário realiza testes automatizados em lote, exibe o status imediato no terminal e registra um histórico em arquivo `.log` para auditoria de quedas.



\## Tecnologias Utilizadas

\* \*\*Python 3\*\* (bibliotecas nativas: `subprocess`, `platform`, `datetime`)

\* Compatível com \*\*Windows\*\* e \*\*Linux\*\*



\## Como Executar

1\. Clone este repositório:

&#x20;  ```bash

&#x20;  git clone \[https://github.com/SEU-USUARIO/monitor-rede-python.git](https://github.com/SEU-USUARIO/monitor-rede-python.git)

