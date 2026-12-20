---
title: "Do Bekchi ao DeviceHawk"
author: Mehmet Akcin
language: pt-BR
published: 2026-12-11
updated: 2026-12-20
canonical: https://mehmet.akcin.net/pt/blog/bekchi-seguranca-rede-de-casa/
---

# Do Bekchi ao DeviceHawk

Antes se chamava Bekchi. A versão original para Mac foi descontinuada. O DeviceHawk está em teste fechado para Macs com chip da Apple e macOS 13 ou posterior.

By [Mehmet Akcin](https://mehmet.akcin.net/), 2026-12-11

Será que aquele aparelho que você não reconhece é a TV, a impressora ou um celular? O DeviceHawk mostra quais aparelhos responderam na rede de casa. Dê um nome fácil de lembrar e salve o modelo e a versão do software no Mac.

[Visite devicehawk.app](https://devicehawk.app/)

[Experimente a demonstração interativa](https://devicehawk.app/#demo). Explore uma casa com 24 dispositivos e descubra quais são os três que precisam de atenção. A demonstração usa dados fictícios e não analisa sua rede Wi-Fi.

## Veja como funciona

- **Escolha um aparelho**. Abra o aparelho no painel e compare o modelo com o que aparece nas configurações da TV.
- **Dê um nome**. Quando tiver certeza de que é a sua TV, escolha Identify device e salve um nome como “TV da sala”.
- **Salve a versão**. Digite a versão exata do software que aparece na TV. Você também pode salvar o link HTTPS do fabricante.
- **Confira de novo**. Escolha Scan Now para gerar outro relatório. Se houver um aviso, confira o modelo e a versão antes de atualizar.

A lista de aparelhos e o histórico ficam no Mac. O aplicativo baixa os avisos públicos sem enviar sua lista. Você não precisa criar uma conta.

O DeviceHawk compara os dados disponíveis com os registros novos e alterados do NVD e com o catálogo da CISA de vulnerabilidades que já foram exploradas. Alguns aparelhos não informam todos os detalhes. Um relatório sem avisos não garante que tudo esteja seguro.

Arquivo do Bekchi 0.25.0 (descontinuado)

## Resumindo

- **O que é.** O Bekchi é um app gratuito para Mac que confere cada aparelho ligado à rede da sua casa, da TV e das câmeras às tomadas inteligentes, caixas de som e geladeira, e explica em palavras simples o que está inseguro e como resolver.

- **O que ele procura.** Falhas que atacantes estão usando agora, portas perigosas abertas como Telnet ou a depuração do Android, senhas de fábrica se você pedir, atualizações de firmware esperando e TVs que contam o que você assiste.

- **Como ele sabe.** Quando o aparelho deixa, ele lê o modelo e a versão exata do firmware e depois consulta os registros oficiais de vulnerabilidades para aquela versão. Isso reduz os alarmes falsos.

- **Os resultados ficam no seu Mac.** Sem conta, sem nuvem, sem cadastro.

- **Gratuito, mas não open source.** Diferente das minhas outras ferramentas, este por enquanto é de código fechado, enquanto trabalho numa versão para a App Store.

Uma casa comum hoje tem dezenas de coisas ligadas ao Wi-Fi. A maioria foi configurada uma vez e nunca mais atualizada. A câmera da garagem ainda usa a senha que veio de fábrica, a TV manda em silêncio para uma empresa de publicidade o que você assiste, e o roteador talvez tenha uma falha que já está sendo usada em ataques. Tudo isso está na mesma rede do seu notebook e dos iPads das crianças. E você não vê nada disso.

Eu queria algo que olhasse todo dia e me avisasse do jeito que eu gostaria de ouvir de um engenheiro de segurança: qual aparelho, qual é o problema, qual a gravidade e exatamente qual configuração mudar. Primeiro pesquisei. O Fing é bom para listar aparelhos, e alguns apps mais novos dão uma nota de segurança. Nenhum dos que olhei diz comparar o firmware real de cada aparelho com as falhas exploradas nesta semana, e nenhum fala de preparação pós-quântica. Então fiz o Bekchi.

## Por que o nome

*Bekçi* é a palavra turca para o vigia noturno. Nas cidades otomanas, e ainda hoje nos bairros da Turquia, o *bekçi* anda pelas ruas de madrugada para que todo mundo possa dormir. Ele não conserta a sua porta. Ele avisa que ela ficou aberta. É esse o trabalho.

## O que ele confere

- **Quem está na sua rede.** Ele varre a rede, escuta os nomes que os aparelhos anunciam sobre si mesmos e descobre o fabricante de cada um.

- **O que cada aparelho é, exatamente.** Muitos contam o modelo e o firmware se você perguntar com educação, entre eles Roku, Chromecast, Sonos, Philips Hue, TVs Samsung e Sony, Apple TV, as tomadas Shelly e Kasa, impressoras de rede e cada nó eero. O Bekchi só lê. Nunca faz login nem muda nada.

- **Falhas conhecidas naquela versão exata.** Ele consulta a base de vulnerabilidades do NIST, os registros oficiais de CVE, a base de vulnerabilidades da União Europeia e as listas dos EUA e da UE de falhas sendo exploradas agora. Se uma falha foi corrigida antes do firmware que você usa, o Bekchi esconde em vez de te assustar.

- **Portas abertas.** Telnet, depuração do Android, câmeras transmitindo sem senha, páginas de administração por HTTP sem criptografia e portas que o seu roteador abriu para a internet sem perguntar.

- **Privacidade.** Se você quiser, com quais empresas cada aparelho conversa, incluindo os serviços que as smart TVs usam para contar o que está na tela, com a configuração que desliga isso.

O painel abre no seu navegador, coloca em ordem o que precisa de atenção e mostra como resolver cada item. Vá marcando na lista de correções o que já fez, e a próxima varredura confirma se ficou resolvido mesmo. Com um clique você tem um relatório de segurança da sua casa para imprimir ou salvar em PDF. Ele também confere a configuração do seu Wi-Fi e os aparelhos de casa inteligente com Matter e Thread.

## O que ele não consegue fazer

Uma varredura de rede só enxerga o que o aparelho mostra para a rede. Muitos eletrodomésticos não publicam nenhuma informação de vulnerabilidades, então um resultado limpo quer dizer que não se conhece nada, não que não exista nada. Atualizar o firmware continua sendo a melhor defesa. Esta também é uma versão inicial. Testei na rede da minha casa e sei que vou corrigir coisas à medida que mais casas usarem.

## Está pronto para os computadores quânticos?

Para as conexões que o próprio Bekchi faz, sim, e já vem ligado. Quando consulta os modelos dos seus aparelhos, ele só aceita TLS 1.3 com a troca de chaves híbrida X25519 + ML-KEM-768, então o que ele envia não pode ser gravado hoje e decifrado depois. Se uma base não suporta isso, o Bekchi avisa e você decide. Ele também confere cada aparelho da sua rede e mostra quais ainda usam criptografia clássica.

As atualizações são assinadas com ML-DSA-65, o padrão de assinatura pós-quântica (FIPS 204). O app só instala uma versão assinada com a chave do próprio Bekchi, então, se alguém mexer no arquivo deste site, a atualização é recusada. Só falta uma coisa: o app não é assinado pela Apple até eu configurar a conta de desenvolvedor.

## Como instalar

Não precisa instalar mais nada: o Bekchi já vem com o próprio Python.

- Descompacte o download e arraste o **Bekchi** para Aplicativos.

- Na primeira vez que você abrir, o macOS vai bloquear porque ele ainda não é assinado. Vá em Ajustes do Sistema › Privacidade e Segurança e clique em **Abrir Mesmo Assim**. Se o macOS depois perguntar sobre o *python3.13*, aprove do mesmo jeito: é o Python que vem dentro do Bekchi.

- Clique em **Permitir** quando o macOS perguntar sobre os aparelhos da sua rede local, e depois em **Scan now**.

As atualizações chegam até você. Toda vez que você abre o Bekchi, depois de cada varredura e quando você faz login, ele confere neste site se há uma versão nova. Se houver, o painel mostra **Update now**: um clique baixa, confere o checksum, troca no lugar e reabre o app. Sem ir ao site, sem apagar arquivos. Se preferir que ele instale sozinho, digite `bekchi config --auto-update on`.

## O que mudou

**0.25.0** (12 de dezembro de 2026)

- **Sem Terminal.** Renomeie um aparelho, marque como verificado ou esconda uma vulnerabilidade que não se aplica, direto no painel do aparelho.

- **Configurações no app.** Ligue as varreduras diárias, os alertas de aparelho novo e as atualizações automáticas com um clique.

- **Primeiro uso mais tranquilo.** A primeira varredura mostra o que está fazendo e por que o macOS pede acesso à sua rede local. Se uma varredura falhar, aparece uma frase clara e um botão para tentar de novo.

**0.24.0** (11 de dezembro de 2026)

- **Atualizações com assinatura pós-quântica.** Cada versão é assinada com ML-DSA-65 (FIPS 204), e o Bekchi recusa qualquer atualização que não tenha a assinatura da chave dele.

- **Lista de correções.** Vá marcando o que já resolveu. A próxima varredura confirma cada item ou avisa que ele continua lá.

- **Relatório de segurança da casa.** Com um clique você tem um relatório limpo para imprimir ou salvar em PDF.

- **Mais aparelhos informam a versão.** Tomadas Kasa, TVs Sony e impressoras de rede agora contam o modelo e o firmware exatos, e o Bekchi mostra quando o eero tem uma atualização esperando em cada nó.

**0.23.1**

- Corrigido um travamento do `bekchi update` em Macs que também tinham uma cópia de desenvolvimento do código.

O Bekchi é gratuito para usar em redes que são suas ou que você tem autorização para testar. Ele é oferecido como está, sem garantia, e os termos completos estão na [licença](https://mehmet.akcin.net/bekchi/License.txt). Eu adoraria saber o que ele encontra na sua rede e onde ele erra. Me encontre no [X](https://x.com/mhmdatx) ou no [LinkedIn](https://www.linkedin.com/in/mehmet).

## Fontes

1. [CISA, Known Exploited Vulnerabilities Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog)
2. [NIST, National Vulnerability Database](https://nvd.nist.gov)
3. [CVE Program, official CVE records](https://www.cve.org)
4. [ENISA, European Vulnerability Database](https://euvd.enisa.europa.eu)
5. [FIRST, Exploit Prediction Scoring System (EPSS)](https://www.first.org/epss/)
6. [PQ Ready, a post-quantum readiness checker](https://pq.akcin.net)
