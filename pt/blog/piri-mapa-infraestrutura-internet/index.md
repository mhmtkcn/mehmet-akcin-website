---
title: "piri: a Infrapedia está de volta, construída ao contrário"
author: Mehmet Akcin
language: pt-BR
published: 2026-12-12
updated: 2027-01-01
canonical: https://mehmet.akcin.net/pt/blog/piri-mapa-infraestrutura-internet/
---

# piri: a Infrapedia está de volta, construída ao contrário

Anos atrás criei a Infrapedia para mapear a camada física da internet. O piri retoma a ideia sem exigir conta, montado inteiramente com dados abertos que se atualizam sozinhos toda semana.

By [Mehmet Akcin](https://mehmet.akcin.net/), 2026-12-12

## Em resumo

- **O que é.** O piri é um mapa aberto e gratuito da camada física da internet: 715 cabos submarinos, 1.930 estações de ancoragem, 144 redes de fibra terrestre na África, 5.305 data centers e 1.167 pontos de troca de tráfego, tudo num só mapa em que dá para buscar.

- **Por que existe.** Anos atrás criei a Infrapedia para mapear a infraestrutura da internet no mundo. O piri retoma essa ideia com uma abordagem bem diferente.

- **O que muda.** Sem precisar de conta, sem editores para agradar. O piri se monta sozinho a partir de fontes abertas que o próprio setor já mantém atualizadas e publica o resultado como arquivos simples.

- **Como ele se mantém atualizado.** Os dados de infraestrutura são atualizados toda semana, e o mapa recebe os novos terremotos e tempestades a cada 30 minutos, sempre conferidos antes de entrar no ar. O mapa em si são poucos arquivos estáticos que você pode copiar, fazer um fork ou hospedar por conta própria.

- **Pronto para a era pós-quântica.** Toda conexão que o seu navegador faz para carregar o mapa usa troca de chaves pós-quântica.

[Abrir o piri](https://piri.akcin.net) Grátis · sem cadastro · [código no GitHub](https://github.com/mhmtkcn/piri)

Pergunte à maioria das pessoas onde fica a internet e elas apontam para cima, para “a nuvem”. Na verdade ela está embaixo: em cabos no fundo do oceano, em prédios cheios de servidores à beira das rodovias e em salas onde centenas de redes se ligam ao mesmo switch para trocar tráfego. Onde cada coisa fica decide a velocidade com que uma página carrega, quanto custa a banda e o que quebra quando um navio arrasta a âncora.

Passei boa parte da minha carreira nesses prédios e em cima desses cabos, e sempre quis um único mapa que mostrasse tudo junto.

## De onde vem a Infrapedia

Foi por isso que criei a Infrapedia. A meta era um atlas das redes e dos data centers do mundo, a referência que o setor vivia pedindo. Apresentei o projeto no IX Fórum, em São Paulo, em 2019 e de novo em 2022, e a reação me mostrou que a necessidade era real.

Construí-la também me ensinou outra coisa: um atlas de infraestrutura que você mesmo faz a curadoria é um peso grande de carregar. Alguém precisa juntar os dados, conferir, guardar, manter logins e permissões funcionando e correr atrás de cada operador cuja rede mudou no mês passado. O mapa é a parte fácil. O trabalho de verdade é a manutenção.

## Uma abordagem bem diferente

O piri é a minha volta à mesma ideia, só que construída ao contrário. Em vez de eu mesmo coletar e fazer a curadoria dos dados, o piri se apoia em fontes que o setor já mantém atualizadas:

- **PeeringDB** para data centers e pontos de troca de tráfego. As redes cuidam dos próprios registros lá porque o peering delas depende disso, então os dados ficam mais frescos do que qualquer equipe de fora conseguiria manter.

- **O Submarine Cable Map da TeleGeography** para os cabos submarinos e as estações onde eles chegam à terra.

- **AfTerFibre** para a fibra terrestre na África. Steve Song mantém esse mapa comunitário vivo desde 2011 e o compartilha com uma licença aberta.

Um script curto em Python baixa as três fontes, faz a limpeza e gera alguns arquivos de mapa. Uma tarefa agendada no GitHub roda isso toda semana. O mapa em si é uma única página que lê esses arquivos, então não precisa de banco de dados nem de conta. Hoje há duas peças pequenas ao lado dele: uma tarefa que busca terremotos e eventos naturais a cada 30 minutos e um login opcional para recursos que vão precisar dele no futuro. Se eu sumisse amanhã, qualquer pessoa poderia fazer um fork do repositório e seguir em frente.

Era essa a troca que eu queria: menos controle sobre os dados, muito menos manutenção e um mapa que continua atualizado sem mim.

## O que dá para fazer

- **Buscar qualquer coisa.** Digite um cabo, um ponto de troca, um data center, uma operadora ou uma cidade, e o mapa voa até lá.

- **Seguir um cabo.** Clique em um para acender a rota inteira e ver o comprimento, o ano em que entrou em operação e, quando divulgado, quem são os donos. Por enquanto, 40 cabos têm donos identificados.

- **Seguir a fibra por terra.** Na África, clique numa rota de fibra para ver quem a opera e desde quando está no ar. Rotas planejadas ou em obra aparecem tracejadas.

- **Ver o que chega aonde.** Clique numa estação de ancoragem e todos os cabos que chegam ali se acendem.

- **Olhar dentro de um ponto de troca.** Clique num ponto de troca de tráfego para ver quantas redes estão nele, com linhas traçadas até cada data center a que ele chega. O DE-CIX Frankfurt, por exemplo, mostra 1.020 redes espalhadas por 26 prédios.

- **Ver o tamanho de relance.** Data centers e pontos de troca aparecem maiores quanto mais redes têm, então os lugares que realmente importam se destacam sozinhos.

- **Girar o mundo.** O piri abre como um globo. Dá para trocar para um mapa plano, uma perspectiva inclinada, as imagens Blue Marble da NASA ou o relevo, cada um com mapa base diurno ou noturno. Em 23 cidades dá para chegar bem perto e ver os prédios em 3D.

- **Ver quais cabos estão com falha.** As falhas divulgadas aparecem nos próprios cabos, com o tempo em aberto e a previsão de reparo. Ao [mostrar só as falhas](https://piri.akcin.net/?outages=1), o resto do mapa esmaece. Só entram as que vieram a público, então algumas vão faltar.

- **Ver o que a natureza está aprontando.** Ligue as camadas de Terra e espaço para ver terremotos, tempestades, queimadas, enchentes e vulcões recentes ao lado dos cabos e prédios que eles podem atingir. Elas vêm desligadas para o mapa continuar rápido.

- **Olhar para cima.** Ligue os satélites para ver onde está o catálogo ativo agora, depois restrinja a Starlink, OneWeb, Amazon Kuiper ou Iridium, ou filtre por operadora, tipo de hardware e ano de lançamento.

- **Procurar uma rede.** Digite um número de AS como AS13335, ou um nome como Cloudflare, para ver onde essa rede aparece: os data centers e pontos de troca que ela declara, destacados no mapa. Abra um ponto de troca para ver quem está conectado ali, ou escolha um país para ver um perfil rápido.

## Pós-quântico por padrão

Como tudo o que venho publicando, o piri está pronto para a era pós-quântica. O site é servido por TLS 1.3 com X25519 + ML-KEM-768, a troca de chaves híbrida que impede que o tráfego gravado hoje seja decifrado amanhã por um computador quântico. A biblioteca do mapa é servida pelo próprio piri, e não por uma CDN, e o mapa de base vem do OpenFreeMap, que usa a mesma troca de chaves. Uma política de segurança rígida impede que a página se conecte a qualquer outro lugar, então uma dependência nova não consegue enfiar, sem ninguém ver, uma conexão que não seja pós-quântica. Você pode conferir por conta própria no [PQ Ready](https://pq.akcin.net/?d=piri.akcin.net). As imagens Blue Marble, o relevo e os dados de terremotos e tempestades também são copiados para o piri com antecedência, então ligá-los não acrescenta nenhuma conexão nova.

O que ainda não é pós-quântico é a assinatura do certificado. Isso tem de esperar até que as autoridades certificadoras públicas emitam certificados pós-quânticos.

## Por que “piri”

O nome vem de Piri Reis, almirante e cartógrafo otomano. O mapa-múndi dele, de 1513, juntava cartas de muitas fontes, algumas já antigas na época, numa só imagem das costas em que os navegadores confiavam. O piri faz algo parecido com as costas da internet.

## O que ele ainda não faz

- **Fibra terrestre fora da África.** Os cabos no fundo do mar estão bem mapeados. Os que passam embaixo das estradas, na maioria, não, pelo menos em dados abertos. A África é a exceção, graças ao AfTerFibre. Vou incluir outras regiões conforme surgirem dados abertos, e mesmo assim a fibra terrestre sempre vai ser mais incompleta que a camada submarina.

- **Localização exata dos pontos de troca.** O PeeringDB lista os prédios a que um ponto de troca chega, não um ponto no mapa. O piri coloca cada um no prédio mais central. Para os que não listam prédio nenhum, usa o data center com mais redes da cidade e marca a localização como aproximada.

- **Uso comercial dos dados de cabos.** A TeleGeography compartilha o mapa de cabos com uma licença não comercial, então a camada de cabos do piri segue as mesmas condições.

## O que mudou

Aqui estão as três últimas versões. Todas as anteriores estão no [registro de mudanças no GitHub](https://github.com/mhmtkcn/piri/blob/main/CHANGELOG.md) (em inglês).

- **1.4.8, 2 de janeiro de 2027.** O botão Voltar retorna ao ponto do mapa em que você estava. Os links copiados também guardam a visualização, os fenômenos naturais e os satélites, e os links com filtros já abrem na lista de resultados. A busca reconhece mais formas de escrever o nome de um país, e “aws” encontra a Amazon. A visualização de relevo mostra as cadeias de montanhas, e cada falha informa a que distância foi registrada.

- **1.4.7, 2 de janeiro de 2027.** Clique no logo do piri para voltar ao mapa completo, sem filtros e sem nada selecionado.

- **1.4.6, 2 de janeiro de 2027.** Apenas manutenção: as ferramentas usadas para gerar e testar o piri foram atualizadas. Nada muda no mapa.

- **1.4.5, 2 de janeiro de 2027.** A busca agora reconhece os países por outros nomes, como “Brasil” ou “Turkey”. Os filtros dizem o que está sendo mostrado, e um link com filtro já abre o mapa na região certa. Terremotos e outros fenômenos naturais ganharam símbolos próprios e não se confundem mais com falhas em cabos.

- **1.4.4, 2 de janeiro de 2027.** Os filtros não se perdem mais ao recarregar a página e vão junto no link que você compartilha. Em tablets, a visão de falhas vai direto até elas, e no modo dia ficou bem mais fácil ver o cabo selecionado.

- **1.4.3, 2 de janeiro de 2027.** O menu ganhou uma seção com um feed das versões do piri, para você acompanhar as novidades no seu leitor de feeds.

- **1.4.2, 2 de janeiro de 2027.** Ficou mais fácil confiar nas informações sobre falhas: ao apontar para um marcador, aparece o cabo certo; cada ficha mostra quando o registro foi atualizado; e uma borda tracejada indica posição aproximada. Cabos sem falhas também informam isso, e o vermelho agora é só para falhas. O uso com teclado e com letras grandes também melhorou.

- **1.4.1, 2 de janeiro de 2027.** As falhas nos cabos agora são atualizadas a cada 30 minutos, assim como os terremotos e as tempestades.

- **1.4.0, 2 de janeiro de 2027.** As falhas em cabos submarinos agora aparecem no mapa. Os cabos afetados ficam vermelhos, ou em âmbar tracejado quando o reparo está previsto ou em andamento, com um marcador no local da falha. [Um único botão](https://piri.akcin.net/?outages=1) mostra só as falhas, e o cartão de cada cabo traz as datas, a previsão de reparo e as fontes. Os registros vêm do [Submarine Cable Status](https://submarinecablestatus.com) (CC BY 4.0), onde uma pessoa confere cada um.

- **1.3.1, 2 de janeiro de 2027.** Os perfis de países fora da África voltaram a ser legíveis, depois que a 1.3.0 espremeu a tabela de números. Apertar Esc numa janela não fecha mais o cartão que está atrás, e o ponto de troca de tráfego selecionado agora se destaca dos seus data centers. No celular, o primeiro botão diz "Buscar e explorar" e os links de redes mantêm o perfil à vista. Os satélites aparecem no modo dia, com uma legenda de cores, e os deslizamentos de terra ganharam cor própria.

- **1.3.0, 2 de janeiro de 2027.** Ao escolher algo fora de um país ou rede em destaque, o destaque some, em vez de apagar o que você escolheu. No celular, links compartilhados de uma rede abrem direto no perfil, e a barra do menu mostra o nome piri e um botão de busca. Buscar uma empresa como "Equinix" a coloca perto do topo. Também há atalhos de teclado (aperte ?), um link "Redefinir mapa", satélites e estações de ancoragem mais discretos, os outros cabos esmaecem quando você escolhe um, os controles do mapa acompanham o modo noturno e a página de "não encontrada" ficou mais útil.

- **1.2.1, 2 de janeiro de 2027.** Os botões e as caixas de busca agora têm contornos bem visíveis, de dia e de noite. Atualizar e Entrar foram para o rodapé: o primeiro virou "Recarregar dados", ao lado da data dos dados, e o segundo, um link que avisa que o mapa funciona sem conta. Os perfis de redes e países mostram qual lista está aberta, os cartões de cabos ficaram mais curtos e as opções de desastres naturais aparecem em ordem.

- **1.2.0, 2 de janeiro de 2027.** A busca agora encontra países: digite "Brasil" ou "BR" e aperte Enter para ver os data centers, pontos de troca de tráfego e cabos do país. Os resultados aparecem agrupados por tipo, e linhas com o mesmo nome mostram a cidade ou a rota que as diferencia. Agora há uma só caixa de busca, em vez de duas. Um link compartilhado para algo que não está mais nos dados avisa isso, em vez de simplesmente mostrar o mapa-múndi. No celular, ao escolher algo o menu desce para deixar mais mapa à vista, e uma alça no topo permite subi-lo de novo.

- **1.1.7, 1º de janeiro de 2027.** As novas versões do piri agora entram no ar poucos minutos depois de passar nos testes, sem esperar por uma das duas atualizações diárias. Se uma versão nova não funcionar no site, a anterior volta sozinha.

- **1.1.6, 1º de janeiro de 2027.** As vistas do mapa voltaram a funcionar com a densidade populacional ativada. Antes, os botões de globo, perspectiva, imagens da Terra, relevo e cidade em 3D podiam não responder, porque o mapa ficava esperando dados de população de lugares onde não mora ninguém. As camadas de terremotos, eventos naturais e satélites podiam travar pelo mesmo motivo, e isso também foi corrigido.

- **1.1.5, 21 de dezembro de 2026.** O piri continua funcionando quando algo de que depende falha. Se o mapa base não carrega, os cabos, os locais e a busca aparecem sobre um fundo liso com um aviso. Sem WebGL, o menu explica por que o mapa não inicia. Valores de link que não servem são retirados do endereço.

## Créditos dos dados

O piri só existe porque outras pessoas compartilham seus dados. Data centers, pontos de troca de tráfego e a busca de redes vêm do [PeeringDB](https://www.peeringdb.com/), conforme a sua [política de uso aceitável](https://www.peeringdb.com/aup), e são mantidos em dia pelas próprias redes. Cabos submarinos e estações de ancoragem são © [TeleGeography](https://www.submarinecablemap.com/), compartilhados sob a licença [CC BY-NC-SA 3.0](https://creativecommons.org/licenses/by-nc-sa/3.0/); é por isso que o piri não é comercial. A fibra terrestre na África é © dos colaboradores do [AfTerFibre](https://afterfibre.opentelecomdata.org/), sob [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). O mapa base é do [OpenFreeMap](https://openfreemap.org/), © OpenMapTiles e © [colaboradores do OpenStreetMap](https://www.openstreetmap.org/copyright). As imagens são o Blue Marble da NASA, via NASA Earth Observatory e NASA GIBS; o relevo vem do [Mapterhorn e seus colaboradores](https://mapterhorn.com/attribution/); os terremotos, do [USGS](https://earthquake.usgs.gov/); e os eventos naturais, do [NASA EONET](https://eonet.gsfc.nasa.gov/). A propriedade de 12 cabos vem de divulgações públicas do Google Cloud, da Meta Engineering, da Telxius, da Seaborn Networks e da Global Cloud Xchange. A propriedade dos cabos também vem dos colaboradores do [Wikidata](https://www.wikidata.org/) (CC0). As posições dos satélites são estimadas com dados do [CelesTrak](https://celestrak.org/); operadoras e hardware vêm do [GCAT](https://planet4589.org/space/gcat/) de Jonathan McDowell (CC BY 4.0). A lista completa, incluindo as fontes usadas só quando ligadas, está na [página de créditos](https://piri.akcin.net/web/credits.html) do piri. Obrigado a todos.

Se você vir algo errado no mapa, o melhor quase sempre é corrigir na fonte. Atualize o registro no PeeringDB e o piri pega a mudança na semana seguinte.

## Fontes

1. [piri, the live map](https://piri.akcin.net)
2. [piri source code on GitHub](https://github.com/mhmtkcn/piri)
3. [PeeringDB, the interconnection database](https://www.peeringdb.com)
4. [TeleGeography, Submarine Cable Map](https://www.submarinecablemap.com)
5. [AfTerFibre, African terrestrial fibre map](https://afterfibre.opentelecomdata.org)
6. [PQ Ready report for piri.akcin.net](https://pq.akcin.net/?d=piri.akcin.net)
7. [piri changelog](https://github.com/mhmtkcn/piri/blob/main/CHANGELOG.md)
8. [piri data credits](https://piri.akcin.net/web/credits.html)
9. [NASA GIBS, Blue Marble imagery](https://www.earthdata.nasa.gov/gibs)
10. [Mapterhorn terrain attribution](https://mapterhorn.com/attribution/)
11. [USGS earthquake feeds](https://earthquake.usgs.gov/)
12. [NASA EONET natural events](https://eonet.gsfc.nasa.gov/)
13. [OpenFreeMap base map](https://openfreemap.org/)
14. [IX Fórum 13 (2019), Infrapedia talk](https://forum.ix.br/2019/)
15. [IX Fórum 16 (2022), Infrapedia talk slides](https://forum.ix.br/files/apresentacao/arquivo/1545/18.pdf)
