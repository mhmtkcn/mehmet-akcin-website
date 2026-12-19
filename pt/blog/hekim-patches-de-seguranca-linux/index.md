---
title: "Hekim: uma visita médica diária para cada servidor Linux"
author: Mehmet Akcin
language: pt-BR
published: 2026-12-10
updated: 2026-12-12
canonical: https://mehmet.akcin.net/pt/blog/hekim-patches-de-seguranca-linux/
---

# Hekim: uma visita médica diária para cada servidor Linux

Uma ferramenta pequena e open source que lê os feeds de CVEs críticas duas vezes por dia, aplica os patches ou só avisa o que está pendente, e chama uma pessoa quando precisa. Pós-quântica por padrão.

By [Mehmet Akcin](https://mehmet.akcin.net/), 2026-12-10

## Resumindo

- **O que é.** O Hekim é um programa pequeno e open source que mantém servidores Linux em dia contra vulnerabilidades críticas. Um único binário, sem dependências, de graça.

- **O que ele faz.** Duas vezes por dia ele lê os feeds de CVEs críticas, instala as atualizações de segurança da sua distribuição e depois confere o próprio trabalho.

- **Você escolhe em cada servidor.** Ele pode aplicar os patches sozinho, ou só avisar o que está pendente para você instalar com um único comando. Recém-instalado, ele só avisa.

- **Quando precisa de uma pessoa,** você fica sabendo de três jeitos: um aviso no login, um e-mail e um trap SNMP para o seu sistema de monitoramento.

- **Pós-quântica por padrão.** Toda conexão que ele abre usa ML-KEM ou criptografia simétrica forte, e recusa qualquer coisa mais fraca.

A maioria das invasões não precisa de um ataque novo e engenhoso. Ela usa um bug corrigido semanas atrás, num servidor que ninguém teve tempo de atualizar. Aplicar patch é o trabalho menos empolgante da operação, e é justamente ele que decide, em silêncio, o quanto o seu ano vai ser ruim.

Eu queria algo que fizesse essa parte chata todo dia sem ninguém pedir, e que avisasse com clareza quando não conseguisse. Antes procurei, porque prefiro usar uma boa ferramenta a escrever uma nova. As peças existem: o unattended-upgrades e o dnf-automatic instalam atualizações, cada um numa família de distribuições; o Vuls encontra vulnerabilidades, mas não corrige; e o Foreman ou o Uyuni aplicam patches em frotas inteiras, se você topar operar mais um servidor e mais um banco de dados. Não encontrei um programa pequeno que fizesse o ciclo inteiro em cada máquina. Então escrevi o Hekim.

## Por que esse nome

*Hekim* quer dizer médico em turco. O palácio otomano tinha um *hekimbaşı*, um médico-chefe cuja função era cuidar da saúde da casa todos os dias, e não esperar alguém adoecer. É esse o trabalho aqui. O Hekim faz companhia às minhas outras ferramentas pequenas, batizadas com a mesma lógica: Ferman, Peyk, Zamantp e Sancak.

## O que acontece em cada visita

- **Ele lê as notícias.** O Hekim puxa as entradas críticas do [cve.now](https://cve.now), que junta a lista CVE, o NVD, o GitHub, o OSV, o catálogo de vulnerabilidades exploradas da CISA e o EPSS. Ele também lê o catálogo da CISA direto, como segunda fonte. Depois verifica quais dessas entradas afetam o software instalado naquele servidor.

- **Ele trata, ou avisa.** Num servidor configurado para aplicar patches, ele instala as atualizações de segurança que a sua distribuição já publicou, com o que o servidor já tem: apt, dnf, yum, zypper, apk ou pacman. As correções só vêm dos seus próprios repositórios. Num servidor configurado para avisar, ele não instala nada.

- **Ele confere o trabalho.** Tudo que continua pendente, todo pacote que você mandou não mexer, todo bug crítico que a sua distribuição ainda não corrigiu e todo reboot necessário vira um item em aberto.

- **Ele te avisa.** Os itens em aberto aparecem no aviso de login, num e-mail (só quando a lista muda, para duas checagens por dia não virarem spam) e num trap que a sua ferramenta de monitoramento pode transformar em alerta. Quando tudo se resolve, o aviso some e chega um único e-mail de “tudo certo”.

## Aplica o patch, ou só me avisa

Patch automático tem seus riscos. Uma atualização pode reiniciar um banco de dados na pior hora. Por isso a escolha é uma linha por servidor: `action = patch` ou `action = notify`. O instalador pergunta na hora da configuração. Num servidor que só avisa, quem lê o aviso roda `sudo hekim apply` e pronto.

Minha regra: deixe ele aplicar sozinho nas máquinas que você recria em minutos, e mantenha uma pessoa no circuito em tudo que guarda dados ou carrega tráfego. Os padrões também são cuidadosos: só atualizações de segurança, nunca reinicia a não ser que você permita dentro de uma janela que você escolhe, e mantém os seus arquivos de configuração.

## Atualização: seguro por padrão (versão 1.3)

Algumas horas depois de publicar este texto, mudei os padrões. **Recém-instalado, o Hekim agora não muda nada.** Ele lê os feeds e conta o que encontrou. Patch automático, reboot automático e as novas mitigações ficam desligados até você ligar, e o instalador pede para você digitar “yes” antes de aplicar patches por conta própria.

**Mitigações, para o intervalo antes de existir correção.** Quando uma falha está sendo explorada e a sua distribuição ainda não tem correção, o Hekim pode mudar uma configuração, fechar uma porta para todo mundo fora das suas redes, parar um serviço ou rodar um comando que você escreveu. Ele só usa regras escritas por um usuário root naquele servidor, nunca o que um feed diz. Nunca para SSH, bancos de dados, DNS, roteamento ou servidores web, nunca bloqueia a porta 22 e nunca sobrescreve um arquivo que não criou. Cada mudança é desfeita sozinha quando a distribuição publica a correção. Há [regras de exemplo](https://github.com/mhmtkcn/hekim/tree/main/packaging/mitigations.d.example) para começar.

**Correções que já existem no projeto original, mas ainda não na sua distribuição.** O Hekim mostra o boletim ou o patch do fabricante e a ação que a CISA recomenda, mas continua sem baixar código de fora do seu gerenciador de pacotes. Se você adicionar o repositório oficial do fabricante, o Hekim usa como qualquer outro.

O Hekim é software gratuito, fornecido como está, sem garantia de nenhum tipo. Se você ligar algo automático, é por sua conta e risco. Leia antes o [aviso de isenção de responsabilidade](https://github.com/mhmtkcn/hekim/blob/main/DISCLAIMER.md).

## Está pronto para os computadores quânticos?

Sim, em tudo que depende do Hekim, e já vem ligado. Ele só conversa com os feeds de CVE e com o seu servidor de e-mail por TLS 1.3 com a troca de chaves híbrida X25519 + ML-KEM-768, então o tráfego gravado hoje não vai poder ser decifrado depois. Se um servidor não suporta isso, o Hekim recusa a conexão e avisa, em vez de voltar em silêncio para o clássico. Antes conferi os dois feeds com o [PQ Ready](https://pq.akcin.net), e os dois suportam. Os traps SNMP saem por SNMPv3, assinados com SHA-512 e criptografados com AES-256. São algoritmos simétricos, que computadores quânticos não quebram.

Duas coisas ainda faltam, e nenhuma está nas mãos do Hekim. Os servidores continuam provando quem são com certificados clássicos até as autoridades certificadoras emitirem certificados pós-quânticos. E a sua distribuição ainda assina os pacotes com chaves clássicas.

## Experimente

```
git clone https://github.com/mhmtkcn/hekim
cd hekim && make && sudo make install
sudo hekim -dry-run run
```

A última linha mostra tudo que ele faria, sem mudar nada. Tem licença BSD e fica em [github.com/mhmtkcn/hekim](https://github.com/mhmtkcn/hekim). Testei de ponta a ponta no Ubuntu. Se você rodar no RHEL, SUSE, Alpine ou Arch, quero muito saber como foi. Abra uma issue ou me chame no [X](https://x.com/mhmdatx) ou no [LinkedIn](https://www.linkedin.com/in/mehmet).

## Fontes

1. [Hekim on GitHub](https://github.com/mhmtkcn/hekim)
2. [cve.now, a merged feed of CVE, NVD, GitHub, OSV, CISA KEV and EPSS data](https://cve.now)
3. [PQ Ready, a post-quantum readiness checker](https://pq.akcin.net)
4. [CISA, Known Exploited Vulnerabilities Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog)
5. [Vuls, an agentless vulnerability scanner](https://github.com/future-architect/vuls)
