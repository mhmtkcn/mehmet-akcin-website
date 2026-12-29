---
title: "O dia em que geramos a chave raiz do DNS"
author: Mehmet Akcin
language: pt-BR
published: 2026-12-12
updated: 2026-12-29
canonical: https://mehmet.akcin.net/pt/blog/o-dia-em-que-geramos-a-chave-raiz-do-dns/
---

# O dia em que geramos a chave raiz do DNS

Oito segundos no registro e 35 páginas de instruções. O que fiz na primeira cerimônia e o que ainda levo daquele dia para o meu trabalho como engenheiro e CEO.

By [Mehmet Akcin](https://mehmet.akcin.net/), 2026-12-12

Quero mostrar duas linhas do [registro de 16 de junho de 2010](https://data.iana.org/ksk-ceremony/1/kskgen-20100616-211906.log). Às `21:19:16 UTC`, a máquina começou a gerar um par de chaves. Às `21:19:24`, confirmou que tinha terminado.

Oito segundos. O [roteiro que seguimos](https://data.iana.org/ksk-ceremony/1/ceremony1-script.pdf) tem 35 páginas.

Naquele dia eu estava em Culpeper, na Virgínia. Na primeira página, ao lado do meu nome, aparecem as letras **CA**, de Ceremony Administrator. Coube a mim conduzir a primeira cerimônia da ICANN para gerar a chave de assinatura de chaves (KSK) que seria usada em produção na raiz do DNS.

Culpeper, Virgínia, 16 de junho de 2010. Sou eu na mesa da frente, de camisa vermelha e gravata preta.

## Como cheguei àquela sala

Quando entrei na ICANN em 2006, o L-root, um dos 13 servidores raiz do DNS, operava em um único local. Fiz parte da equipe que implantou anycast pela primeira vez no L-root. Começamos com [Los Angeles e Miami](https://archive.icann.org/en/meetings/losangeles2007/files/losangeles/presentation-ccnso-iana-updates-davies-30oct07.pdf#page=13). Duas cidades podiam responder a consultas enviadas ao mesmo endereço IP. Se uma das instalações saísse do ar, o tráfego podia seguir para a outra.

Em março de 2013, [Joe Abley registrou 273 nós em 143 locais](https://datatracker.ietf.org/doc/html/draft-jabley-dnsop-anycast-mapping-00#section-3). Saí da ICANN naquele ano.

O anycast ajudou a levar a resposta até você. O DNSSEC tratava de outra questão. Como o seu resolvedor poderia confirmar que a resposta era autêntica?

## Meu trabalho em Culpeper

Fiz parte da [equipe original que projetou o DNSSEC para a raiz](https://archive.icann.org/en/meetings/nairobi2010/bitcache/Signing%20the%20Root%20-%20Kim%20Davies%2C%20IANA-vid%3D9503%26disposition%3Dattachment%26op%3Ddownload.pdf#page=49). A ICANN e a VeriSign trabalharam juntas com o apoio da NTIA, do Departamento de Comércio dos Estados Unidos. Em 16 de junho, como administrador da cerimônia, executei as etapas que geraram a primeira KSK de produção da raiz. A ICANN ficou responsável pela custódia da chave. Os responsáveis pela criptografia, as testemunhas e os auditores acompanharam o trabalho.

A KSK assina o conjunto de chaves públicas da zona raiz. Outras chaves assinam os dados da zona. A partir de uma chave raiz confiável, o resolvedor pode seguir a cadeia de assinaturas e registros de delegação até um domínio assinado.

É por isso que os outros nomes da primeira página importam. Dá para ver quem ficou responsável por cada etapa, [assistir à cerimônia de três ângulos](https://www.iana.org/dnssec/ceremonies/1) e comparar o que fizemos com o roteiro. Dezesseis anos depois, você ainda pode conferir o meu trabalho.

Três dias depois, [dei uma entrevista em turco ao Webrazzi](https://webrazzi.com/2010/06/19/icann-turk-muhendis-ile-dnssec-ve-web-guvenligi-hakkinda-konustuk/). Em 12 de julho, conduzi a [segunda cerimônia em El Segundo](https://www.iana.org/dnssec/ceremonies/2), na Califórnia. No dia 15 de julho, [a âncora de confiança da raiz foi publicada](https://www.iana.org/archive/root-dnssec-launch/launch-status-updates).

## Do DNS à distribuição de conteúdo

Na Microsoft, ajudei a equipe de DNS a adequar o servidor aos padrões da IETF. Depois quis trabalhar no que acontece quando o DNS já deu a resposta. Como entregar um arquivo grande a alguém a milhares de quilômetros de distância? Foi assim que cheguei às redes de distribuição de conteúdo e, mais tarde, à rede global do Yahoo.

## Por que ainda escrevo código

Hoje sou CEO da EdgeUno. Cheguei até aqui como engenheiro. Ainda programo à noite e nos fins de semana.

Posso ver a nova chave DNSSEC no meu servidor, mas o seu resolvedor talvez ainda tenha o conjunto antigo em cache. O que acontece se eu começar a assinar só com a chave nova?

Queria que [o verificador do Ferman](https://github.com/mhmtkcn/ferman-dns#automated-rollover-checks) ajudasse a responder a essa pergunta antes da publicação. Ele compara a zona proposta com a atual e com os registros DS da zona superior. Pede ao operador informações sobre [quanto tempo as chaves antigas podem permanecer em cache](https://www.rfc-editor.org/rfc/rfc7583.html). A decisão de retirar uma chave cabe a uma pessoa.

Volte ao registro e procure o número `19036`. Era a etiqueta da chave. Algumas semanas depois daqueles oito segundos em Culpeper, operadores de DNS no mundo inteiro já podiam usar esse número para reconhecer a chave que geramos.

## Fontes

1. [IANA · Root KSK Ceremony 1 · Recordings](https://www.iana.org/dnssec/ceremonies/1)
2. [ICANN · Ceremony 1 · PDF](https://data.iana.org/ksk-ceremony/1/ceremony1-script.pdf)
3. [IANA · kskgen · 2010-06-16](https://data.iana.org/ksk-ceremony/1/kskgen-20100616-211906.log)
4. [IANA · Root DNSSEC Launch Status Updates](https://www.iana.org/archive/root-dnssec-launch/launch-status-updates)
5. [IANA · Root KSK Ceremony 2](https://www.iana.org/dnssec/ceremonies/2)
6. [Webrazzi · Mehmet Akcin · 19.06.2010](https://webrazzi.com/2010/06/19/icann-turk-muhendis-ile-dnssec-ve-web-guvenligi-hakkinda-konustuk/)
7. [ICANN · Update on IANA · 2007, p. 13](https://archive.icann.org/en/meetings/losangeles2007/files/losangeles/presentation-ccnso-iana-updates-davies-30oct07.pdf#page=13)
8. [J. Abley · L-Root Anycast Node Identification · March 2013](https://datatracker.ietf.org/doc/html/draft-jabley-dnsop-anycast-mapping-00#section-3)
9. [Ferman · DNSSEC](https://github.com/mhmtkcn/ferman-dns#automated-rollover-checks)
10. [IETF · RFC 7583 · DNSSEC Key Rollover Timing Considerations](https://www.rfc-editor.org/rfc/rfc7583.html)
11. [ICANN 37 · Root DNSSEC Design Team · Nairobi, 2010, p. 49](https://archive.icann.org/en/meetings/nairobi2010/bitcache/Signing%20the%20Root%20-%20Kim%20Davies%2C%20IANA-vid%3D9503%26disposition%3Dattachment%26op%3Ddownload.pdf#page=49)
12. [RFC 7108 · L-Root Anycast Nodes](https://www.rfc-editor.org/rfc/rfc7108.html)
