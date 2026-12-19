---
title: "Kalkan e a caixa de ferramentas que guardo há anos"
author: Mehmet Akcin
language: pt-BR
published: 2026-12-12
updated: 2026-12-12
canonical: https://mehmet.akcin.net/pt/blog/kalkan-hardening-de-servidores/
---

# Kalkan e a caixa de ferramentas que guardo há anos

Estou publicando os scripts e as ferramentas pequenas que uso há anos nos meus próprios servidores. A mais nova é o Kalkan, uma ferramenta cuidadosa que verifica o SSH e o firewall, monta um plano e não muda nada até você aprovar pelo console.

By [Mehmet Akcin](https://mehmet.akcin.net/), 2026-12-12

## Resumindo

- **Por que essas ferramentas existem.** Há anos mantenho uma pasta de scripts e programas pequenos que rodo nos meus próprios servidores. Estou organizando tudo e publicando, de graça e em open source, para que ninguém mais precise escrever do zero.

- **A mais nova é o Kalkan,** uma ferramenta cuidadosa de hardening para servidores Linux e BSD. Ele verifica a configuração de SSH e do firewall, monta um plano e não muda nada até você aprovar pelo console.

- **Já são oito,** cada uma faz um único trabalho e cada uma leva um nome da história otomana. Na minha [página inicial](https://mehmet.akcin.net/pt/) dá para ver onde cada uma fica no caminho de uma requisição.

- **O Kalkan ainda está no começo.** A versão 0.1 é experimental. Teste numa máquina de testes antes de usar em algo importante.

Todo mundo que administra servidores há algum tempo tem essa pasta: os scripts que você copia para cada máquina nova antes de confiar nela. A minha cresceu ao longo de muitos anos operando redes e servidores. Uma parte é engenhosa, quase tudo é sem graça, e cada pedaço existe porque alguma coisa quebrou um dia.

Uma pasta de scripts só ajuda quem escreveu. Nos últimos tempos venho transformando os meus em ferramentas de verdade: um programa cada, documentado, testado e com licença, para que qualquer pessoa possa usar. Ferman e Peyk cuidam do DNS, Zamantp marca a hora, Sancak anuncia as rotas, Menzil desenha o caminho, PQ Ready confere o cadeado, Hekim mantém os servidores atualizados e Bekchi vigia a rede de casa. O Kalkan é a mais nova.

## Por que esse nome

*Kalkan* quer dizer escudo em turco. Um escudo não ganha nada sozinho. Ele recebe o primeiro golpe para que a pessoa atrás dele possa continuar trabalhando. É esse o trabalho: fechar as portas fáceis de um servidor antes que alguém tente abri-las.

## O que ele faz

- **Olha.** `kalkan audit` lê as configurações que o seu servidor SSH está usando de fato, verifica se há um firewall ativo e lista o que precisa de atenção. Só lê, não muda nada.

- **Planeja.** Você escolhe um perfil: equilibrado, rigoroso ou as suas próprias configurações num arquivo JSON pequeno. O Kalkan escreve exatamente o que mudaria. Se você informar as redes de onde administra os servidores, o plano inclui uma regra de firewall que deixa só essas redes chegarem ao SSH.

- **Só muda alguma coisa quando você está no console.** Para aplicar, ele exige root, uma aprovação explícita e a sua confirmação de que existe um console que não depende de SSH. O Kalkan faz backup da configuração do SSH, valida a nova com o `sshd` antes de gravar e nunca reinicia o SSH por você. Voltar atrás é um comando só.

## Por que tanto cuidado

O jeito mais rápido de perder um servidor é endurecer o SSH de dentro de uma sessão SSH. É um erro clássico, e uma ferramenta de hardening que facilita isso é pior do que nenhuma. Por isso o Kalkan foi feito para não deixar você trancado do lado de fora. Ele não mexe no login keyboard-interactive, porque muitas vezes é assim que a autenticação multifator funciona. Guarda as configurações num único bloco bem marcado no início do arquivo, para você ver e remover. E diz com clareza o que não verifica, em vez de entregar uma nota que parece mais certa do que é.

A regra de firewall segue a mesma lógica. Fica numa tabela própria, não mexe nas suas regras atuais, vale até o próximo reboot e só o próprio recibo do Kalkan permite remover essa tabela.

## Está pronto para os computadores quânticos?

O Kalkan não faz criptografia nem abre conexões de rede, então não há nada nele para um computador quântico quebrar. O que ele ainda não faz é verificar se o seu servidor SSH oferece troca de chaves pós-quântica, como o `mlkem768x25519-sha256` das versões recentes do OpenSSH. Essa é a próxima verificação que vou adicionar.

## Experimente

```
git clone https://github.com/mhmtkcn/kalkan
cd kalkan && go build -trimpath -o kalkan ./cmd/kalkan
sudo ./kalkan audit
```

A última linha só lê. O Kalkan foi feito para Ubuntu, Debian, RHEL, Rocky Linux, AlmaLinux, FreeBSD e OpenBSD, e tem licença Apache-2.0 em [github.com/mhmtkcn/kalkan](https://github.com/mhmtkcn/kalkan). A versão 0.1 é experimental e ainda não passou por um teste completo em todos esses sistemas, então rode primeiro numa cópia de um servidor.

Essa é a ideia de publicar tudo isso. Se alguma delas poupar um fim de semana seu, já valeu. Se algo quebrar, ou se você tiver um script seu que merece virar ferramenta, abra uma issue ou me encontre no [X](https://x.com/mhmdatx) ou no [LinkedIn](https://www.linkedin.com/in/mehmet).

## Fontes

1. [Kalkan on GitHub](https://github.com/mhmtkcn/kalkan)
2. [OpenBSD manual: sshd_config, including Match blocks and authentication options](https://man.openbsd.org/sshd_config)
3. [nftables, the Linux packet filtering framework](https://netfilter.org/projects/nftables/)
4. [OpenBSD manual: pf.conf](https://man.openbsd.org/pf.conf)
5. [CIS Benchmarks, OS-specific hardening guidance](https://www.cisecurity.org/cis-benchmarks)
6. [PQ Ready, a post-quantum readiness checker](https://pq.akcin.net)
