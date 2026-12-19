---
title: "Derbent: um check-up de BGP que mostra as evidências"
author: Mehmet Akcin
language: pt-BR
published: 2026-12-13
updated: 2026-12-13
canonical: https://mehmet.akcin.net/pt/blog/derbent-check-up-bgp/
---

# Derbent: um check-up de BGP que mostra as evidências

Digite um ASN, um endereço IP ou um prefixo e veja como a internet o roteia: quem o anuncia, com quem se conecta, quais caminhos chegam até ele, se os registros batem e se o RPKI o autoriza. Cada resposta vem com a fonte.

By [Mehmet Akcin](https://mehmet.akcin.net/), 2026-12-13

## Em resumo

- **O Derbent é um check-up gratuito de BGP** em [bgp.akcin.net](https://bgp.akcin.net/). Digite um ASN, um endereço IP ou um prefixo e veja como a internet o roteia.

- **Ele mostra evidências, não uma nota.** Cada número vem do Routing Information Service do RIPE NCC, com a fonte e o horário em que foi consultado. Quando uma fonte não responde, ele avisa em vez de chutar.

- **Está pronto para a era pós-quântica.** Seu navegador se conecta por TLS 1.3 com a troca híbrida X25519 + ML-KEM-768, via HTTP/2 e HTTP/3, e o meu próprio [PQ Ready](https://pq.akcin.net/) o classifica como pronto.

- **Trata todas as redes do mesmo jeito,** inclusive a da EdgeUno. O código é open source, com licença BSD.

Quem opera uma rede faz as mesmas perguntas toda semana. Meu prefixo novo aparece em todo lugar ou só em alguns? O ROA que acabei de criar bate mesmo com o anúncio? Com quais redes essa rede se conecta? Os registros de roteamento dizem o mesmo que o BGP? Os dados para responder tudo isso são públicos, mas estão espalhados por várias APIs, e ler JSON cru às duas da manhã não tem graça nenhuma.

O Derbent junta essas respostas numa página só.

## Por que esse nome

No Império Otomano, um *derbent* era uma passagem vigiada numa estrada principal. As aldeias vizinhas mantinham a estrada segura e observavam quem passava, e em troca ficavam isentas de alguns impostos. Toda caravana tinha de atravessar uma. As rotas BGP são o mesmo tipo de estrada: tudo o que circula pela internet passa por elas, e alguém precisa ficar de olho em quem as usa.

## O que ele mostra

- **Para uma rede (ASN):** quem é o titular, quantos prefixos IPv4 e IPv6 o mundo enxerga, quantos dos coletores de rotas do RIPE a veem, uma amostra dos vizinhos desenhada como grafo e se os anúncios batem com o que ela registrou nos registros de roteamento (IRR).

- **Para um endereço IP ou prefixo:** se está anunciado, quais redes o originam e uma verificação RPKI para cada origem: válida, inválida ou sem ROA que a cubra.

- **Para um prefixo, os caminhos que ele percorre:** o Derbent pode carregar uma amostra dos caminhos AS que os coletores do RIPE viram até ele, agrupados e ordenados pela quantidade de vezes que cada um apareceu. Assim você vê quais redes ficam entre os coletores e a origem. A ordem é a que o BGP anunciou, não um contrato entre essas redes.

- **Uma verificação rápida de origem:** informe um ASN e um prefixo e ele diz se o RPKI autoriza esse par.

A versão 0.3 divide cada relatório em abas: visão geral, prefixos relacionados, caminhos, segurança do roteamento e as evidências brutas. Clique em qualquer rede ou prefixo de um relatório para consultá-lo em seguida. As suas buscas recentes ficam só no seu navegador, e dá para apagá-las. A página funciona em português, inglês, espanhol e turco, e tudo o que ela mostra também sai em JSON, então dá para usar a partir de um script.

## O que ele não afirma

Ferramentas de roteamento adoram dar uma única nota de saúde. O Derbent não tem uma, porque não existe um jeito honesto de calculá-la. Em vez disso, ele toma cuidado com o que os dados significam. Os dados do RIS são uma fotografia, não uma transmissão ao vivo. Duas redes serem vizinhas não diz nada sobre quem paga quem. O RPKI verifica quem pode originar um prefixo, não o caminho inteiro, por isso o Derbent nunca chama algo de sequestro ou de vazamento de rotas. E uma fonte que não respondeu aparece como indisponível, nunca como zero.

## Ele está pronto para os computadores quânticos?

Sim, onde importa. Tudo o que passa entre o seu navegador e o Derbent usa TLS 1.3 com a troca de chaves híbrida X25519 + ML-KEM-768, tanto no HTTP/2 quanto no HTTP/3. As versões antigas do TLS estão desligadas. Um cliente antigo demais para o ML-KEM ainda consegue se conectar com o X25519 clássico, mas todo navegador atual usa o híbrido. O PQ Ready dá 96 de 100.

Ainda não: duas coisas que não dependem de mim. O certificado continua assinado com um algoritmo clássico, como o de qualquer site, porque as autoridades certificadoras públicas ainda não podem emitir certificados pós-quânticos para navegadores. E a conexão do Derbent com os servidores do RIPE ainda usa troca de chaves clássica, porque eles ainda não oferecem ML-KEM. No dia em que oferecerem, o Derbent passa a usar sozinho. De qualquer forma, o que ele busca lá são dados públicos de roteamento.

## O que mudou

- **Correção, 13 de dezembro de 2026.** Redes muito grandes agora carregam mais do relatório. A primeira consulta ao RIPEstat para uma rede como a Cloudflare pode levar mais de 15 segundos e devolver mais de 5 MB, e antes o Derbent desistia. Agora ele espera mais e aceita respostas maiores. Se o RIPEstat ainda assim não responder a tempo, o relatório diz isso com clareza, e tentar de novo um minuto depois costuma ser rápido.

- **Atualização do site, 13 de dezembro de 2026.** O menu de aparência agora é um botão de dia/noite bem visível na barra superior: cada clique alterna entre Automático, Dia e Noite. O site também explica aos buscadores e assistentes de IA do que se trata, com uma imagem de compartilhamento feita a partir de um relatório real, dados estruturados, um resumo em texto simples em [bgp.akcin.net/llms.txt](https://bgp.akcin.net/llms.txt) e uma breve descrição para navegadores sem JavaScript.

- **0.4, 13 de dezembro de 2026.** Mais rápido. Os resultados agora aparecem aos poucos, conforme cada fonte responde, pelo novo endpoint de streaming `/api/v1/diagnose-stream`, em vez de esperar pela mais lenta. Consultas idênticas compartilham uma única requisição ao RIPEstat, as respostas recentes ficam cinco minutos em cache e a página ficou mais leve e é guardada pelo seu navegador. Redes muito grandes ainda podem demorar, porque a velocidade da primeira consulta depende do RIPEstat.

- **0.3.1, 13 de dezembro de 2026.** Aparência de dia, de noite ou a do sistema, lembrada pelo seu navegador. A página agora mostra a versão, o horário de compilação e a revisão do código, também disponíveis em `/api/v1/version`. Um formulário de feedback abre um e-mail pronto no seu próprio aplicativo de e-mail; o Derbent não envia nem guarda nada.

- **0.3, 12 de dezembro de 2026.** Relatórios divididos em abas, com clique para consultar qualquer rede ou prefixo. Caminhos AS observados para um prefixo, pelo novo `/api/v1/paths`. Prefixos relacionados, verificações RPKI individuais e buscas recentes guardadas só no seu navegador.

- **0.2, 12 de dezembro de 2026.** Um painel novo: números principais, barras de visibilidade no RIS, uma barra de consistência dos registros, um grafo dos vizinhos observados e uma tabela de prefixos com filtro.

- **0.1, 12 de dezembro de 2026.** Primeira versão pública em bgp.akcin.net: relatórios de redes, IPs e prefixos, a verificação de origem RPKI e a API JSON, em quatro idiomas.

## Experimente

Abra [bgp.akcin.net](https://bgp.akcin.net/) e digite o seu ASN. Pelo terminal:

```
curl 'https://bgp.akcin.net/api/v1/diagnose?resource=AS13335'
curl 'https://bgp.akcin.net/api/v1/rpki?asn=AS13335&prefix=1.1.1.0/24'
curl 'https://bgp.akcin.net/api/v1/paths?resource=1.1.1.0/24'
curl 'https://bgp.akcin.net/api/v1/version'
```

Ou rode a sua própria cópia. É um único programa pequeno em Go, sem banco de dados:

```
git clone https://github.com/mhmtkcn/derbent
cd derbent && go run .
```

O Derbent é uma versão inicial e não comercial, e os dados são do RIPE NCC, sujeitos aos termos de uso deles. O código está em [github.com/mhmtkcn/derbent](https://github.com/mhmtkcn/derbent). Se ele mostrar algo errado sobre a sua rede, ou se você quiser uma verificação que ainda não existe, abra uma issue ou me encontre no [X](https://x.com/mhmdatx) ou no [LinkedIn](https://www.linkedin.com/in/mehmet).

## Créditos dos dados

Todos os resultados de roteamento, registros e RPKI do Derbent vêm do [RIPEstat](https://stat.ripe.net/), operado pelo RIPE NCC, e os dados dos coletores de rotas por trás dele vêm do [Routing Information Service](https://www.ripe.net/analyse/internet-measurements/routing-information-service-ris/) do RIPE NCC. Esse serviço só existe porque centenas de redes no mundo todo compartilham com ele as suas sessões BGP. O Derbent usa os dados de acordo com os [termos e condições do RIPEstat](https://www.ripe.net/about-us/legal/ripestat-service-terms-and-conditions/), para uso não comercial, e cada relatório liga cada número à sua fonte e ao horário da consulta. Obrigado ao RIPE NCC e a todas as redes que compartilham suas rotas com o RIS.

## Fontes

1. [Derbent, live at bgp.akcin.net](https://bgp.akcin.net/)
2. [Derbent on GitHub](https://github.com/mhmtkcn/derbent)
3. [RIPEstat Data API, the source of Derbent’s routing data](https://stat.ripe.net/docs/data-api/ripestat-data-api)
4. [RIPE NCC Routing Information Service (RIS)](https://www.ripe.net/analyse/internet-measurements/routing-information-service-ris/)
5. [RIPEstat service terms and conditions](https://www.ripe.net/about-us/legal/ripestat-service-terms-and-conditions/)
6. [RFC 6811: BGP prefix origin validation with RPKI](https://www.rfc-editor.org/rfc/rfc6811)
7. [PQ Ready, a post-quantum readiness checker](https://pq.akcin.net)
