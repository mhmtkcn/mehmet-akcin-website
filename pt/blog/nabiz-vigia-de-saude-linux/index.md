---
title: "Nabız: medindo o pulso de um servidor"
author: Mehmet Akcin
language: pt-BR
published: 2026-12-13
updated: 2026-12-13
canonical: https://mehmet.akcin.net/pt/blog/nabiz-vigia-de-saude-linux/
---

# Nabız: medindo o pulso de um servidor

O Hekim mantém meus servidores atualizados. O Nabız é a mão que mede o pulso: um vigia pequeno que acompanha CPU, memória, discos, banda e serviços, e avisa no Slack quando algo dá errado, e quando volta ao normal.

By [Mehmet Akcin](https://mehmet.akcin.net/), 2026-12-13

## Em resumo

- **O que é.** O Nabız é um vigia pequeno e open source para servidores Linux. Um único binário em Go, só com a biblioteca padrão, sem servidor central e sem telemetria.

- **O que ele acompanha.** CPU, memória, swap, espaço em disco e inodes, banda, serviços do systemd, pressão de recursos, montagens ausentes e erros de rede. Verificações opcionais de SMART/NVMe, GPU NVIDIA, temperatura e ECC.

- **Como ele avisa.** Slack, webhooks JSON, e-mail e informs SNMPv3 na versão 0.3; filas independentes, Teams e traps SNMPv3 opcionais no ramo 0.4. Um receptor externo de heartbeat HTTPS permite detectar a ausência do servidor.

- **Calmo de propósito.** Alertas de utilização aguardam três leituras seguidas por padrão; situações críticas são notificadas na hora. A recuperação exige um valor mais baixo.

- **Alertas pós-quânticos.** HTTPS e SMTP com TLS implícito oferecem ML-KEM híbrido sobre TLS 1.3. O modo estrito exige essa troca; SNMPv3 clássico exige autorização explícita e é recusado no modo estrito.

Toda queda de que me lembro começou em silêncio. Um disco que encheu no fim de semana, um log que cresceu um pouco mais rápido que o normal, um serviço que morreu às 3 da manhã e ninguém percebeu até os clientes perceberem. A máquina sabia. Só não tinha como contar para ninguém.

Os grandes sistemas de monitoramento resolvem isso bem, e se você já usa Zabbix, Nagios ou Prometheus, continue usando. Mas todos precisam de um servidor central, e as máquinas pequenas, os servidores de laboratório e as VMs avulsas muitas vezes nunca entram. Eu queria algo que desse para instalar em qualquer servidor Linux em um minuto, que acompanhasse os próprios sinais vitais e falasse em um canal que eu já leio. Nada para hospedar, nada mandando dados para fora. Então escrevi o Nabız.

## Por que o nome

*Nabız* quer dizer pulso em turco. É a primeira coisa que o médico confere, antes de qualquer exame, porque em poucos segundos mostra se algo está muito errado. O Hekim, o médico, já mantém meus servidores atualizados. O Nabız é a mão no pulso. Ele se junta ao resto da família: Ferman, Peyk, Zamantp, Sancak, Hekim e Kalkan.

Uma hora ruim em um disco. Um pico isolado não acorda ninguém: são precisas três leituras seguidas acima de 80% para gerar um alerta. Passar de 95% é crítico na hora. O aviso de recuperação espera a leitura cair abaixo de 75%, então um valor que fica oscilando perto da linha não inunda o canal.

## Como ele decide que algo está errado

A parte difícil do monitoramento não é medir. É decidir quando incomodar uma pessoa. Avise demais e o pessoal silencia o canal; avise tarde e não adianta mais. O Nabız usa três números, todos na configuração:

- **Alerta em 80%**, mas só depois de três leituras seguidas. Um backup que ocupa a CPU por um minuto não é notícia.

- **Crítico em 95%**, na hora. Um disco a 96% não precisa de segunda opinião.

- **Recuperado abaixo de 75%.** O espaço entre 75 e 80 é proposital. Sem ele, um valor rondando os 80% mandaria “alerta, recuperado, alerta, recuperado” a tarde inteira.

Enquanto algo continuar errado, chega um lembrete por hora, não um por minuto. Se uma medição falhar, por exemplo um disco que não dá para ler, isso conta como falha, nunca como saudável. Silêncio tem que significar “está tudo bem”, não “não consegui verificar”.

# ops-alerts

**ALERTA · disco / em edge-mia-01**`disco / 86% usado (3 leituras ≥ 80%)`10:07

**CRÍTICO · disco / em edge-mia-01**`disco / 96% usado`10:09

**LEMBRETE · ainda crítico**`disco / 95% usado, 1 h desde o primeiro alerta`11:09

**RECUPERADO · disco / em edge-mia-01**`disco / 73% usado`11:24

Como o canal fica (exemplo ilustrativo). Uma mensagem quando começa, outra se piorar, um lembrete por hora enquanto durar e uma quando acabar.

## Dois jeitos de usar

`nabiz check` faz duas leituras com cerca de um segundo de intervalo, mostra o que encontrou e sai. Não envia nada nem muda nada, então é seguro testar em qualquer máquina. `nabiz watch` é a versão que fica rodando: funciona como um serviço do systemd sem privilégios, registra cada mudança de estado no journal e envia os alertas.

Você diz o que importa naquela máquina: quais discos, quais links de rede e qual a velocidade deles, quais serviços. Por padrão ele só acompanha o sistema de arquivos raiz. Por exemplo, `"interfaces_mbps": {"eth0": 10000}` acompanha as duas direções de um link de 10 Gbps, e `"services": ["nginx.service"]` acompanha o nginx.

## A única coisa que ele consegue consertar, e por que vem desligada

O vigia contínuo roda sem privilégios e nunca apaga arquivos. Um timer separado e opcional do systemd, executado como root, pode limpar arquivos arquivados do journal com mais de 14 dias, no máximo uma vez por hora, se confirmar que o sistema de arquivos do journal está crítico. Ele mede de novo e informa o resultado. Não apaga arquivos arbitrários nem reinicia serviços ou máquinas.

O auxiliar vem desativado e em modo de simulação. Confira as regras de retenção de auditoria e teste em uma VM descartável antes de ativar a limpeza real.

## Está pronto para os computadores quânticos?

Para HTTPS e SMTP com TLS implícito, a troca de chaves foi projetada para o pós-quântico, mas isso não vale para toda a autenticação. O Nabız oferece três grupos híbridos: X25519MLKEM768, SecP256r1MLKEM768 e SecP384r1MLKEM1024. TLS 1.3 e verificação do certificado são obrigatórios. SNMPv3 clássico exige autorização explícita e é recusado no modo estrito.

`preferred`padrão

Oferece ML-KEM híbrido primeiro. Se o webhook não suportar, volta para o TLS 1.3 clássico e avisa você localmente.

Híbrido quando possívelNunca abaixo do TLS 1.3

`strict`mais seguro

Oferece só os três grupos híbridos. Se o handshake não for híbrido, para antes de um único byte do alerta sair.

Híbrido ou nadaO alerta fica na fila e tenta de novo

`compatible`mais silencioso

Continua oferecendo híbridos, mas aceita TLS 1.3 clássico sem avisar. Para endpoints que você não consegue mudar.

Híbrido quando possívelSem aviso ao voltar para o clássico

As três opções de `pq_mode`. Todas exigem TLS 1.3, verificam o certificado e o nome do host e recusam redirecionamentos e proxies.

Você pode verificar o seu próprio endpoint com `nabiz pq`. Ele faz um handshake de verdade, não envia nada e informa a troca de chaves que realmente conseguiu, separada dos algoritmos do certificado. Duas coisas ainda não são pós-quânticas: as assinaturas dos certificados, até as autoridades certificadoras emitirem certificados pós-quânticos, e o que acontece depois que o seu provedor de webhook decifra a mensagem. A troca híbrida protege o caminho, não o destino.

## O que ainda não tem

A versão de desenvolvimento 0.3 no ramo principal inclui previsão de esgotamento de disco e inodes, pressão de recursos no Linux, erros e perdas de rede, verificações de hardware, medições limitadas de crescimento de diretórios, saída textfile para Prometheus, SMTP e informs SNMPv3. Um receptor independente de heartbeat HTTPS deve alertar sobre pings ausentes. As verificações dependem do sistema, das permissões e das ferramentas opcionais.

A atualização 0.4 de notificações passou no CI e está disponível no [pull request #2](https://github.com/mhmtkcn/nabiz/pull/2): filas persistentes independentes, roteamento por severidade, Adaptive Cards do Teams, traps SNMPv3 opcionais, MIB configurável e `nabiz notify test` / `nabiz notify status`. Uma falha no Slack não deveria atrasar um alerta SNMP para o NOC.

As duas versões são experimentais. Hardware real, destinos de notificação ativos, interoperabilidade do MIB e limpeza destrutiva ainda precisam de testes em ambientes próximos à produção. Verificações de serviços HTTP continuam planejadas. Mantenha o monitoramento externo para falhas do servidor.

## Experimente

```
git clone https://github.com/mhmtkcn/nabiz
cd nabiz && CGO_ENABLED=0 go build -trimpath -o nabiz ./cmd/nabiz
./nabiz check
```

Precisa do Go 1.27.5 ou mais novo para compilar. Tem licença Apache e está em [github.com/mhmtkcn/nabiz](https://github.com/mhmtkcn/nabiz). Se você usar nos seus servidores, quero saber o que ele pegou. Abra uma issue ou me encontre no [X](https://x.com/mhmdatx) ou no [LinkedIn](https://www.linkedin.com/in/mehmet).

## Fontes

1. [Nabız on GitHub](https://github.com/mhmtkcn/nabiz)
2. [FIPS 203: Module-Lattice-Based Key-Encapsulation Mechanism (ML-KEM)](https://csrc.nist.gov/pubs/fips/203/final)
3. [IETF draft: hybrid ECDHE and ML-KEM key agreement for TLS 1.3](https://datatracker.ietf.org/doc/draft-ietf-tls-ecdhe-mlkem/)
4. [systemd journalctl manual, including --vacuum-time](https://www.freedesktop.org/software/systemd/man/latest/journalctl.html)
5. [Hekim, the patching tool Nabız sits next to](https://github.com/mhmtkcn/hekim)
6. [PQ Ready, a post-quantum readiness checker](https://pq.akcin.net)
