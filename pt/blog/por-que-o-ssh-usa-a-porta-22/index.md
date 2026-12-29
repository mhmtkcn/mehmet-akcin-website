---
title: "Por que o SSH usa a porta 22? As histórias por trás das portas da internet"
author: Mehmet Akcin
language: pt-BR
published: 2026-12-29
updated: 2026-12-29
canonical: https://mehmet.akcin.net/pt/blog/por-que-o-ssh-usa-a-porta-22/
---

# Por que o SSH usa a porta 22? As histórias por trás das portas da internet

O SSH pediu a 22 por e-mail. A web começou com o telefone dos pais de alguém. O BGP nasceu em guardanapos. Foi assim que as portas mais conhecidas da internet ganharam seus números.

By [Mehmet Akcin](https://mehmet.akcin.net/), 2026-12-29

Em julho de 1995, um programador finlandês chamado Tatu Ylonen precisava de um número. Ele tinha escrito um programa para substituir o Telnet e o FTP e estava prestes a lançá-lo. O Telnet usava a porta 23. O FTP, a 21. Ele [mandou um e-mail para a IANA](https://ssh.com/ssh/port) e pediu a 22.

Pelo horário das mensagens, a resposta veio em menos de 14 horas. Não teve comitê nem taxa. Joyce Reynolds respondeu que a 22 era dele.

O endereço IP leva o pacote até a máquina certa. A porta diz a essa máquina qual programa deve recebê-lo. A gente digita esses números em firewalls toda semana e quase nunca pergunta quem escolheu. Voltei às listas antigas para descobrir. Alguns têm uma história ótima. De outros, ninguém deixou o motivo por escrito, e vou dizer quando for o caso.

## No começo, havia um czar

Em maio de 1972, Jon Postel, então na UCLA, [propôs](https://www.rfc-editor.org/rfc/rfc349.txt) que alguém mantivesse uma lista oficial de números de socket, os antepassados das portas de hoje. Chamou o cargo de "czar" e se ofereceu com duas palavras: "me ?", ou seja, "eu?".

Em dezembro, a lista já o apresentava como ["o czar dos números de socket"](https://datatracker.ietf.org/doc/rfc433/). O Telnet era 1, a transferência de arquivos era 3, o envio remoto de tarefas era 5, echo era 7 e discard, 9.

Repare que são todos ímpares. Na primeira ARPANET, cada conexão ia em um sentido só, e uma conversa precisava de [dois números vizinhos](https://computer.rip/2020-05-20-file-transfer-pseudoprotocol.html). O TCP funciona nos dois sentidos, então o segundo número sobrou. Os buracos ficaram.

## 21: FTP

O FTP começou na 3. Quando o protocolo foi redesenhado, as duas versões precisaram conviver, e a nova ganhou um número próprio. Uma [lista de 1977](https://www.rfc-editor.org/rfc/rfc739.txt) traz a transferência de arquivos "antiga" na 3 e a "nova" na 21. A antiga sumiu e ninguém levou a nova de volta.

## 23: Telnet

Com o Telnet foi igual. O "antigo" era 1, o primeiro número da lista. O "novo" ficou na 23. Se você já se perguntou por que o protocolo de login mais velho da internet não tem o menor número, ele já teve.

## 25: E-mail

O e-mail teve outra porta antes. Em 1980, o Mail Transfer Protocol [recebeu a 57](https://www.rfc-editor.org/rfc/rfc772.txt). Um ano depois, Postel publicou um substituto mais simples, o SMTP, [na porta 25](https://www.rfc-editor.org/rfc/rfc788.txt). Esse número também era de segunda mão. Em 1977, pertencia a algo chamado Distributed Programming System.

Em 1983, a 57 já aparecia para [acesso privado de terminais](https://www.rfc-editor.org/rfc/rfc870.txt), e o e-mail está na 25 desde então.

## 53: DNS

Esta é a porta com que mais convivi. A [lista de outubro de 1983](https://www.rfc-editor.org/rfc/rfc870.txt) já mostra a 53 como Domain Name Server. A [especificação do DNS](https://www.rfc-editor.org/rfc/rfc883.txt), de Paul Mockapetris, é de novembro de 1983. A porta foi publicada um mês antes do protocolo.

Na 42 havia um serviço de nomes mais antigo. Não encontrei nenhuma anotação que explique por que o DNS ficou com a 53.

## 123: A hora

Em 1983, tudo de 109 a 123 estava livre, e um serviço de hora mais simples usava a 37. Dois anos depois, David Mills publicou o [NTP na 123](https://www.rfc-editor.org/rfc/rfc958.txt).

No Reino Unido, você disca 123 para ouvir a hora certa. Eu adoraria que o motivo fosse esse, mas não achei nada do Mills dizendo isso.

## 110 e 143: Para ler o e-mail

O POP2 tinha a 109. Quando Marshall Rose escreveu o [POP3](https://www.rfc-editor.org/rfc/rfc1081.html), em 1988, ele foi para a porta ao lado, a 110. O IMAP já estava na 143 na [lista de 1990](https://www.rfc-editor.org/rfc/rfc1060.txt). Quem configurou programa de e-mail nos anos 90 provavelmente ainda sabe as duas de cor.

## 179: BGP

Em 1989, Kirk Lougheed e Len Bosack, da Cisco, sentaram com Yakov Rekhter, da IBM, na cafeteria de uma reunião do IETF. Em uma tarde, rabiscaram um novo protocolo de roteamento [em guardanapos](https://weare.cisco.com/c/r/weare/amazing-stories/amazing-things/two-napkin.html). Os guardanapos foram parar no lixo, mas a Cisco guardou as fotocópias.

A [especificação saiu em junho daquele ano](https://datatracker.ietf.org/doc/html/rfc1105/) com a porta TCP 179. Sabemos o que eles usaram como papel, mas não por que receberam a 179. É por ela que as redes que formam a internet ainda contam umas às outras aonde conseguem chegar.

## 80: A web

A primeira porta da web foi a 2784. [Segundo Jeremy Keith](https://adactio.medium.com/2f2e2224eace), eram os quatro últimos dígitos do telefone dos pais de Tim Berners-Lee. O código antigo do CERN ainda tinha uma linha para tentar a porta velha se ninguém respondesse na 80.

E por que 80? Na [lista de março de 1990](https://www.rfc-editor.org/rfc/rfc1060.txt), a 79 é do Finger, a 81 é de um servidor de nomes e a 80 nem aparece. Estava livre, e é mais fácil de lembrar do que o telefone dos pais de outra pessoa.

## 443: A web segura

O HTTPS aparece na [lista de outubro de 1994](https://www.rfc-editor.org/rfc/rfc1700.txt) ao lado do nome de Kipp Hickman e de um endereço da mcom.com. Era a Mosaic Communications, empresa que depois conhecemos como Netscape. Hickman trabalhava no SSL.

O palpite mais comum é que 443 era só o próximo número livre. Não consegui confirmar. Hoje, é provável que seu navegador tenha usado essa porta para abrir esta página.

## 22: SSH

Voltando ao Tatu. Ele já usava a 22 na versão beta. Estava vazia, ficava bem entre os dois protocolos que ele queria substituir, e ele achou que um número assim daria alguma credibilidade ao programa.

Ele também contou que tinha medo de escrever para o Postel, o homem por trás dos RFCs fundamentais da internet. Mandou o e-mail mesmo assim, e dois dias depois o SSH 1.0 estava no ar.

## 465 e 587: A porta que voltou

A 465 foi registrada nos anos 90 para e-mail criptografado. Depois o registro foi revogado, e o número passou para um protocolo da Cisco sem nenhuma relação. A ideia era que todo mundo enviasse e-mail pela 587 e ativasse a criptografia depois de conectar.

Muitos programas de e-mail ignoraram isso e continuaram na 465. Em 2018, o IETF cedeu. O [RFC 8314](https://www.rfc-editor.org/rfc/rfc8314.html) tornou a 465 oficial de novo e chamou o registro duplo de "verruga".

## 666: Doom

Procure 666 no [registro oficial da IANA](https://www.iana.org/assignments/service-names-port-numbers/service-names-port-numbers.xhtml?search=666) e você vai achar "doom Id Software". O número é dividido com um serviço mais antigo chamado mdqs. O registro não explica o motivo. Acho que nem precisa.

## 8080: A reserva

No Unix, as portas abaixo de 1024 eram do administrador. Para testar um servidor web sem ser root, era preciso um número maior. O [manual do servidor do CERN](https://www.w3.org/Daemon/User/Installation/PrivilegedPorts) sugeria alguns, entre eles a 8080 e a velha 2784. A 8080 parece um 80 escrito duas vezes, e foi ela que pegou.

## 5353: O DNS da sua casa

Quando o notebook acha a impressora sem ninguém configurar nada, muitas vezes ele está usando multicast DNS na 5353, que é 53 duas vezes. Os autores, os dois da Apple, [explicaram por que não usaram a 53](https://www.rfc-editor.org/rfc/rfc6762.txt). Algumas VPNs mandam todo o tráfego dessa porta para um servidor remoto, e a sua impressora não está lá.

## 6379: Redis

No teclado do telefone, 6379 forma MERZ, de Alessia Merz, uma personalidade da TV italiana. Salvatore Sanfilippo, criador do Redis, [contou](https://news.ycombinator.com/item?id=35893871) que muita gente entendeu como deboche, e não era. Ele e um amigo gostavam do jeito leve com que ela respondia na TV. Aquilo lembrava a eles a graça de programar por diversão.

## Veja você mesmo

Anos depois trabalhei na ICANN, que opera a IANA, então tenho um carinho por essas listas. Durante anos, esta ficou nas mãos de duas pessoas, Jon Postel e Joyce Reynolds, que respondiam aos e-mails.

Se você usa Mac ou Linux, abra um terminal e digite `less /etc/services`. Quase todos esses números estão lá. Se você sabe por que o BGP ficou com a 179 ou o DNS com a 53, e pode me mostrar onde isso está escrito, me conte. Eu acrescento aqui.

## Fontes

1. [RFC 349 · Proposed Standard Socket Numbers · 1972](https://www.rfc-editor.org/rfc/rfc349.txt)
2. [RFC 433 · Socket Number List · 1972](https://datatracker.ietf.org/doc/rfc433/)
3. [RFC 739 · Assigned Numbers · 1977](https://www.rfc-editor.org/rfc/rfc739.txt)
4. [J. B. Crawford · NCP, FTP](https://computer.rip/2020-05-20-file-transfer-pseudoprotocol.html)
5. [RFC 772 · Mail Transfer Protocol · 1980](https://www.rfc-editor.org/rfc/rfc772.txt)
6. [RFC 788 · SMTP · 1981](https://www.rfc-editor.org/rfc/rfc788.txt)
7. [RFC 870 · Assigned Numbers · 1983](https://www.rfc-editor.org/rfc/rfc870.txt)
8. [RFC 883 · Domain Names · 1983](https://www.rfc-editor.org/rfc/rfc883.txt)
9. [RFC 958 · NTP · 1985](https://www.rfc-editor.org/rfc/rfc958.txt)
10. [RFC 1081 · POP3 · 1988](https://www.rfc-editor.org/rfc/rfc1081.html)
11. [RFC 1060 · Assigned Numbers · 1990](https://www.rfc-editor.org/rfc/rfc1060.txt)
12. [Cisco · The Two-Napkin Protocol](https://weare.cisco.com/c/r/weare/amazing-stories/amazing-things/two-napkin.html)
13. [RFC 1105 · BGP · 1989](https://datatracker.ietf.org/doc/html/rfc1105/)
14. [Jeremy Keith · 2784](https://adactio.medium.com/2f2e2224eace)
15. [RFC 1700 · Assigned Numbers · 1994](https://www.rfc-editor.org/rfc/rfc1700.txt)
16. [Tatu Ylonen · SSH Port](https://ssh.com/ssh/port)
17. [RFC 8314 · 465, 587 · 2018](https://www.rfc-editor.org/rfc/rfc8314.html)
18. [IANA · 666](https://www.iana.org/assignments/service-names-port-numbers/service-names-port-numbers.xhtml?search=666)
19. [W3C · CERN httpd · Privileged Ports](https://www.w3.org/Daemon/User/Installation/PrivilegedPorts)
20. [RFC 6762 · Multicast DNS · 2013](https://www.rfc-editor.org/rfc/rfc6762.txt)
21. [Salvatore Sanfilippo (antirez) · Hacker News · MERZ](https://news.ycombinator.com/item?id=35893871)
