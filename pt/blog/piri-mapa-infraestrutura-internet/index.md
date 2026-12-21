---
title: "piri: a Infrapedia está de volta, construída ao contrário"
author: Mehmet Akcin
language: pt-BR
published: 2026-12-12
updated: 2026-12-13
canonical: https://mehmet.akcin.net/pt/blog/piri-mapa-infraestrutura-internet/
---

# piri: a Infrapedia está de volta, construída ao contrário

Anos atrás criei a Infrapedia para mapear a camada física da internet. O piri retoma a ideia sem banco de dados e sem exigir conta, montado inteiramente com dados abertos que se atualizam sozinhos toda semana.

By [Mehmet Akcin](https://mehmet.akcin.net/), 2026-12-12

## Em resumo

- **O que é.** O piri é um mapa aberto e gratuito da camada física da internet: 715 cabos submarinos, 1.930 estações de ancoragem, 144 redes de fibra terrestre na África, 5.305 data centers e 1.167 pontos de troca de tráfego, tudo num só mapa em que dá para buscar.

- **Por que existe.** Anos atrás criei a Infrapedia para mapear a infraestrutura da internet no mundo. O piri retoma essa ideia com uma abordagem bem diferente.

- **O que muda.** Sem banco de dados, sem precisar de conta, sem editores para agradar. O piri se monta sozinho a partir de fontes abertas que o próprio setor já mantém atualizadas e publica o resultado como arquivos simples.

- **Como ele se mantém atualizado.** Os dados de infraestrutura são atualizados toda semana, e o mapa recebe os novos terremotos e tempestades duas vezes por dia, sempre conferidos antes de entrar no ar. O site inteiro são poucos arquivos estáticos que você pode copiar, fazer um fork ou hospedar por conta própria.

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

Um script curto em Python baixa as três fontes, faz a limpeza e gera alguns arquivos de mapa. Uma tarefa agendada no GitHub roda isso toda semana. O site em si é uma única página, sem código de servidor por trás. Não há onde fazer login nem banco de dados para cair, e se eu sumisse amanhã, qualquer pessoa poderia fazer um fork do repositório e seguir em frente.

Era essa a troca que eu queria: menos controle sobre os dados, muito menos manutenção e um mapa que continua atualizado sem mim.

## O que dá para fazer

- **Buscar qualquer coisa.** Digite um cabo, um ponto de troca, um data center, uma operadora ou uma cidade, e o mapa voa até lá.

- **Seguir um cabo.** Clique em um para acender a rota inteira e ver o comprimento, o ano em que entrou em operação e, quando divulgado, quem são os donos. Por enquanto, 40 cabos têm donos identificados.

- **Seguir a fibra por terra.** Na África, clique numa rota de fibra para ver quem a opera e desde quando está no ar. Rotas planejadas ou em obra aparecem tracejadas.

- **Ver o que chega aonde.** Clique numa estação de ancoragem e todos os cabos que chegam ali se acendem.

- **Olhar dentro de um ponto de troca.** Clique num ponto de troca de tráfego para ver quantas redes estão nele, com linhas traçadas até cada data center a que ele chega. O DE-CIX Frankfurt, por exemplo, mostra 1.020 redes espalhadas por 26 prédios.

- **Ver o tamanho de relance.** Data centers e pontos de troca aparecem maiores quanto mais redes têm, então os lugares que realmente importam se destacam sozinhos.

- **Girar o mundo.** O piri abre como um globo. Dá para trocar para um mapa plano, uma perspectiva inclinada, as imagens Blue Marble da NASA ou o relevo, cada um com mapa base diurno ou noturno. Em 23 cidades dá para chegar bem perto e ver os prédios em 3D.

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

- **1.1.5, 21 de dezembro de 2026.** O piri continua funcionando quando algo de que depende falha. Se o mapa base não carrega, os cabos, os locais e a busca aparecem sobre um fundo liso com um aviso. Sem WebGL, o menu explica por que o mapa não inicia. Valores de link que não servem são retirados do endereço.

- **1.1.4, 20 de dezembro de 2026.** O piri agora abre no tema Dia e no mapa plano, ajustado para o mundo inteiro caber na janela. O tema ou a vista que você escolheu antes continua valendo.

- **1.1.3, 20 de dezembro de 2026.** O piri tem um novo logo: um «p» cujo aro é o núcleo de um cabo. Os botões selecionados (Dia e Noite, as vistas do mapa e as abas da lista) agora têm a mesma aparência. No celular o botão de minimizar aponta para baixo, e as caixas de seleção e o cursor de texto usam o verde-azulado do piri.

- **1.1.2, 19 de dezembro de 2026.** Ninguém mais consegue bloquear o acesso à sua conta. Antes, oito senhas erradas para um mesmo usuário, vindas de qualquer lugar, bloqueavam o acesso por 15 minutos. Agora o navegador em que você já entrou tem um limite próprio. Quando chegam muitas tentativas ao mesmo tempo, as que excedem recebem logo um aviso de que o serviço está ocupado.

- **1.1.1, 19 de dezembro de 2026.** O perfil de uma rede continua à vista quando você a abre, mesmo com a lista do que está no mapa aberta. E, se você escolher o mapa plano assim que a página carrega, o globo inicial não desfaz mais essa escolha.

- **1.1.0, 19 de dezembro de 2026.** Abrir uma rede ou um país agora tira o local que você tinha escolhido, e Limpar deixa o link limpo. O mapa já abre como globo e continua assim ao trocar entre Dia e Noite. O painel de uma rede mostra quantos dos locais informados estão no mapa, por exemplo 274 de 287. A camada de população vai sumindo conforme você se aproxima de uma cidade, a barra de escala não aparece mais cortada e o South American Crossing passa a ter a Cirion Technologies como dona.

- **1.0.16, 19 de dezembro de 2026.** O botão Voltar funciona de novo: abrir uma rede, um país ou um cabo adiciona um passo ao histórico do navegador, então Voltar leva você ao que estava vendo antes. A busca de redes não fica mais presa a resultados antigos, encontra números AS digitados com zeros à esquerda e trata os acentos do mesmo jeito que a busca principal.

- **1.0.15, 18 de dezembro de 2026.** A busca, os contadores e os filtros ficam prontos mais cedo. Antes eles esperavam o mapa de fundo terminar de carregar, mesmo quando os dados já tinham chegado. Em uma conexão lenta, isso economiza alguns segundos.

- **1.0.14, 18 de dezembro de 2026.** O mapa aparece muito mais rápido. Os cabos, os data centers e os pontos de troca de tráfego só eram desenhados depois que o mapa de fundo terminava de carregar. Agora eles são desenhados primeiro, assim que a página fica pronta: em um teste com uma conexão de 10 Mbps, apareceram em cerca de 1,5 segundo em vez de 6. O arquivo que alimenta a busca e os filtros também ficou uns 40% menor.

- **1.0.13, 18 de dezembro de 2026.** Duas novidades. A nova opção “Population density”, em “Map views”, colore a terra de acordo com o número de habitantes por km², com a estimativa para 2025 do GHSL, da Comissão Europeia. Ela fica por baixo dos cabos e dos data centers, então dá para ver onde está a infraestrutura em relação a onde as pessoas vivem. O piri também passou a ter login opcional, pensado para recursos que vão precisar de conta mais adiante. Hoje nada no mapa exige conta. As contas são criadas com um código de convite ou por aprovação, e o piri guarda só o nome de usuário e um hash da senha, sem e-mail.

- **1.0.12, 17 de dezembro de 2026.** Uma atualização de segurança. A biblioteca do mapa, MapLibre GL JS, passou da versão 5.6.0 para a 5.24.2 para corrigir uma falha divulgada na forma como ela limpa os créditos do mapa. No piri o risco era baixo, porque a política de segurança de conteúdo do site já bloqueava o ataque. Agora uma verificação semanal audita as bibliotecas incluídas.

- **1.0.11, 16 de dezembro de 2026.** Os números de “On the map now” já aparecem certos quando o mapa abre. Às vezes a contagem era feita pouco antes de o mapa plano virar globo e ficava errada até você mover o mapa.

- **1.0.10, 16 de dezembro de 2026.** Uma rodada de correções. A lista “On the map now” deixava muitos cabos de fora na visão de globo (em uma vista da África, mostrava 58 de 351) e agora conta direito. O que você escolhe na busca aparece no mapa mesmo com a camada desligada, os filtros de cabos também valem para os cabos destacados de um país, os cartões abertos não fecham mais quando você muda um filtro que não tem nada a ver, e as janelas de satélites e terremotos somem quando você desliga os pontos.

- **1.0.9, 16 de dezembro de 2026.** Terremotos e eventos naturais mais atualizados. Agora o próprio servidor do piri busca os dados no USGS e na NASA a cada 30 minutos, em vez de esperar por uma tarefa agendada no GitHub que muitas vezes só rodava uma ou duas vezes por dia.

- **1.0.8, 16 de dezembro de 2026.** Os satélites voltaram. Eles ficavam ocultos sempre que o arquivo de posições tinha mais de três horas, e isso acontecia na maior parte do dia. Agora o arquivo traz a órbita de cada satélite e o seu navegador calcula onde ele está, atualizando mais ou menos a cada minuto. Galileo e GLONASS ganharam entradas próprias no filtro, a busca não depende mais de acentos (“dusseldorf” encontra Düsseldorf), desligar os cabos submarinos também esconde os que a visão de um país tinha destacado, e ao trocar uma cidade em 3D pelo globo o mapa volta a se afastar.

- **1.0.7, 14 de dezembro de 2026.** O rodapé do menu agora tem um link para o histórico completo de mudanças no GitHub.

- **1.0.6, 14 de dezembro de 2026.** O mapa diurno ficou mais nítido: os cabos ganharam um contorno escuro fino para que as cores claras se destaquem sobre terra e mar, e o cabo selecionado é desenhado em tinta escura em vez de branco. Os símbolos do menu agora são pequenos ícones desenhados que ficam iguais em qualquer aparelho, o cartão de detalhes mostra primeiro o nome e o texto acompanha o tamanho de fonte do seu navegador.

- **1.0.5, 14 de dezembro de 2026.** Testado num celular emulado com toque: ao selecionar algo, o cartão abre no topo do painel inferior e o mapa enquadra a seleção na área visível acima dele; o cabeçalho do menu não ocupa mais o painel, e a escala e a atribuição do mapa saem do caminho. No modo noturno, o link para pular para a busca e a atribuição do mapa ficaram fáceis de ler. As páginas de créditos dos dados e de “página não encontrada” finalmente têm a cara do piri, no claro e no escuro, e o mapa, os marcadores e a legenda usam um só conjunto de cores.

- **1.0.4, 14 de dezembro de 2026.** A lista *On the map now* conta apenas os cabos e rotas de fibra que o mapa realmente desenha na sua visão, então em Londres não aparecem mais cabos que só passam por perto, e tipos sem nada à vista ficam ocultos. As seções do menu agora são títulos entre os quais dá para pular com um leitor de tela, os símbolos dos botões não são mais lidos em voz alta e o Tab chega ao menu antes dos controles do mapa. Um endereço digitado errado agora mostra uma página de “página não encontrada” de verdade.

- **1.0.3, 14 de dezembro de 2026.** O mapa agora tem uma versão em texto: a seção *On the map now* lista os cabos, estações de ancoragem, data centers, pontos de troca e rotas de fibra que estão à vista, seguindo suas camadas e filtros. Links compartilhados de redes e países já abrem com os destaques desenhados, e os destaques mantêm o formato, então a cor nunca é a única pista. A busca, os resultados dos filtros e um novo link para pular direto para a busca funcionam com leitores de tela, e no celular a página não dá mais zoom quando você toca na caixa de busca.

- **1.0.2, 14 de dezembro de 2026.** Uma versão de acabamento. Filtros que nunca davam resultado ficam ocultos até que os dados possam respondê-los. Com o mapa afastado, data centers e pontos de troca sobrepostos saem da frente, deixando à mostra os cabos e os nomes de lugares. O texto pequeno ficou mais fácil de ler, os filtros de desastres naturais usam amostras de cor iguais às do mapa, as linhas de camadas ficaram mais fáceis de tocar no celular e agora dá para adicionar o piri à tela inicial.

- **1.0.1, 14 de dezembro de 2026.** Tudo o que você encontrar agora tem seu próprio link para compartilhar: um cabo, um data center, a presença de uma rede ou um país inteiro. Os cartões de detalhes ligam o mapa: um cabo lista suas estações de ancoragem por país, e uma estação de ancoragem mostra os data centers e pontos de troca próximos. Com o mundo inteiro na tela, o mapa fica mais limpo e os cabos se destacam.

- **1.0.0, 13 de dezembro de 2026.** A primeira versão estável. Cabos submarinos, estações de ancoragem, data centers, pontos de troca de tráfego e fibra africana num só mapa, com busca por rede, empresa ou país, posições de satélites com seus detalhes e verificações automáticas de que o site no ar funciona como deve.

- **0.15.0, 13 de dezembro de 2026.** Os países agora são associados com cuidado: cada local traz um código de país padrão tirado da sua fonte, e os países de um cabo vêm das estações de ancoragem a que ele realmente se conecta. Cabos que cruzam a linha internacional de data no Pacífico agora mostram o Pacífico ao aproximar, e não o mundo inteiro.

- **0.14.0, 13 de dezembro de 2026.** As visualizações do mapa (globo, plano, perspectiva, imagens da Terra, relevo e cidades em 3D) agora aparecem abertas no topo do menu. Se a atualização dos satélites falhar, o mapa mantém as últimas posições boas em vez de perdê-las.

- **0.13.0, 13 de dezembro de 2026.** Dados mais frescos sem reconstruir o site. Terremotos, eventos naturais e posições de satélites são verificados a cada duas horas, o catálogo de redes duas vezes por dia e os dados de infraestrutura diariamente. Cada arquivo é conferido antes de ir ao ar, e um dado mais antigo nunca substitui um mais novo.

- **0.12.0, 13 de dezembro de 2026.** Mais rápido no celular e em conexões lentas. Ao buscar uma rede, agora só um pequeno índice de nomes é baixado, e não o catálogo inteiro; a busca no mapa não trava mais enquanto você digita, e os celulares usam menos memória.

- **0.11.0, 13 de dezembro de 2026.** Cada cabo, estação de ancoragem, data center e ponto de troca agora tem um identificador permanente, que não muda mesmo se o nome ou a posição mudarem. Cada registro também guarda de onde veio a informação e quando.

- **0.10.0, 13 de dezembro de 2026.** Atualizações mais seguras: cada nova versão do site entra de uma vez só e é verificada, e se algo der errado a anterior volta sozinha. Se uma camada não carregar, as outras continuam aparecendo, e a lista de fontes embaixo do menu virou um único link para os créditos de dados.

- **0.9.0, 13 de dezembro de 2026.** Um menu mais limpo, que coloca a infraestrutura em primeiro lugar, com um botão de Atualizar no topo. As estações de ancoragem agora aparecem como âncoras turquesa. As camadas de aviões e navios saíram: o piri fica só com a internet.

- **0.8.1, 13 de dezembro de 2026.** Escolha uma rede ou uma empresa e o mapa se aproxima da sua presença, destaca cada local que ela declara e esmaece todo o resto.

- **0.8.0, 13 de dezembro de 2026.** Procure qualquer rede pelo número de AS ou pelo nome da empresa e veja todos os data centers e pontos de troca de tráfego onde ela declara presença. Abra um ponto de troca para ver quem está conectado ali, ou escolha um país para ver um perfil dos seus data centers, pontos de troca, cabos e redes.

- **0.7.1, 13 de dezembro de 2026.** No celular, o menu agora começa recolhido, então você vê o mapa primeiro. Nos bastidores, cada publicação confere se os blocos do mapa estão mesmo sendo servidos.

- **0.7.0, 13 de dezembro de 2026.** A camada de satélites agora cobre todo o catálogo ativo, não só o Starlink, e a maioria dos satélites mostra a operadora e o hardware. Nos bastidores, o piri já consegue carregar o mapa em partes, como blocos vetoriais, para o navegador baixar só a área que você está vendo. Esse modo foi ligado no mesmo dia.

- **0.6.7, 13 de dezembro de 2026.** Mais espaço para o mapa: esconda o menu e o mapa ocupa a tela toda; no celular, o menu vira uma gaveta que sobe da parte de baixo. Os controles estão agrupados em seções que dá para recolher, a busca fica no topo, / leva direto a ela e o mapa desenha mais rápido.

- **0.6.6, 13 de dezembro de 2026.** Marcadores que se distinguem de relance: quadrados azuis para data centers, losangos violeta para pontos de troca e um ícone de onda sísmica para terremotos. Uma única camada de satélites com filtros por constelação, operadora, tipo de hardware e ano de lançamento, além da densidade histórica de tráfego aéreo e marítimo.

- **0.6.5, 13 de dezembro de 2026.** Donos para 40 cabos, contra 12 antes: mais divulgações de operadoras e uma atualização semanal do Wikidata onde não há divulgação. As estimativas de posição do Starlink agora são coletadas automaticamente, mas só aparecem quando você liga a camada. Quem volta ao site sempre vê os dados mais recentes.

- **0.6.4, 13 de dezembro de 2026.** Cada camada de Terra e espaço agora diz com clareza se os dados estão faltando, desatualizados ou com falha, e há um botão para tentar de novo. Nos bastidores, cada build confere se o mapa continua dentro de um orçamento de download, e só uma lista explícita de arquivos é publicada.

- **0.6.3, 13 de dezembro de 2026.** Sobrevoe 23 cidades em 3D, com os prédios do OpenStreetMap na altura real em volta dos data centers. O piri também ficou mais fácil de ler para buscadores e assistentes de IA, com uma imagem de compartilhamento desenhada com os próprios dados e um `llms.txt`.

- **0.6.2, 13 de dezembro de 2026.** De quem é cada cabo: os detalhes agora mostram os donos informados, o tipo de evidência e a data, com uma nota quando a divulgação é parcial ou antiga. Por enquanto 12 cabos têm propriedade documentada, a partir de divulgações públicas do Google Cloud, da Meta, da Telxius, da Seaborn Networks e da Global Cloud Xchange.

- **0.6.1, 13 de dezembro de 2026.** Snapshots semanais confiáveis: se uma fonte vier vazia, quebrada ou com bem menos registros que na semana anterior, ela é descartada e a última cópia boa fica. O rodapé mostra o quão recente é cada fonte. O globo agora aparece logo ao abrir, e as visões Blue Marble e de relevo funcionam. Toda fonte agora recebe crédito no próprio mapa.

- **0.6, 13 de dezembro de 2026.** Infraestrutura em primeiro lugar: eventos da Terra, satélites e camadas de tráfego ficam desligados até você ligá-los, e só então carregam. As imagens da NASA e o relevo ficam instalados no próprio servidor do piri.

- **0.5, 13 de dezembro de 2026.** Visões de globo, plana e em perspectiva. Terremotos do USGS e eventos naturais da NASA, atualizados a cada 30 minutos. Estimativas opcionais de posição de satélites.

- **0.4, 13 de dezembro de 2026.** Mapas diurno e noturno, filtros de cabos por dono, fornecedor e status, um botão de feedback, e a versão e a data de build no rodapé.

- **13 de dezembro de 2026.** Fibra terrestre em toda a África graças ao AfTerFibre, linhas de cada ponto de troca até os seus data centers e reforço pós-quântico.

- **12 de dezembro de 2026.** Primeira versão pública: cabos submarinos, estações de ancoragem, data centers e pontos de troca de tráfego, com busca.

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
