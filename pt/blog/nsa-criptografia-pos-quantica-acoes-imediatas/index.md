---
title: "A NSA diz que é hora de migrar para a criptografia pós-quântica. Veja o que eu faria primeiro."
author: Mehmet Akcin
language: pt-BR
published: 2026-12-03
updated: 2026-12-12
canonical: https://mehmet.akcin.net/pt/blog/nsa-criptografia-pos-quantica-acoes-imediatas/
---

# A NSA diz que é hora de migrar para a criptografia pós-quântica. Veja o que eu faria primeiro.

As seis ações imediatas em linguagem simples, o que realmente mudou nesta semana e um plano de 30 dias para equipes de redes, nuvem e segurança.

By [Mehmet Akcin](https://mehmet.akcin.net/), 2026-12-03

## Resumo executivo

- **O que aconteceu.** Em 2 de dezembro a NSA pediu aos responsáveis por sistemas de segurança nacional que acelerem a migração para a criptografia pós-quântica, e oito das maiores empresas de tecnologia disseram que todos os outros também deveriam.

- **O que significa.** Não há evidência pública de uma quebra prática. O risco são os dados gravados hoje e decifrados depois, e o hardware comprado agora que não possa ser atualizado.

- **Minha recomendação.** Não espere mais detalhes. Comece neste mês: nomeie um responsável, faça o inventário do que está exposto à internet, ative TLS 1.3 com troca de chaves híbrida onde o seu software já suporta e exija requisitos pós-quânticos em cada novo pedido de compra.

- **O que vou fazer na EdgeUno.** Nesta semana nomeio um responsável pela migração, com orçamento e o meu apoio. Em 30 dias essa equipe me traz um plano com datas feito por ela. A partir de janeiro não compramos equipamentos de rede nem de segurança sem um roteiro pós-quântico por escrito do fornecedor. E compartilharemos nosso plano com os clientes que pedirem.

Quando a NSA publicou *Immediate Actions to Push Toward Post-Quantum*, meu feed no X se dividiu em dois. Metade dizia que a criptografia foi quebrada. A outra metade dizia que não há nada de novo. Nenhuma das duas está totalmente certa, e o trabalho de verdade está no meio.

## Por que eu presto atenção nisso

Trabalhei na ICANN de 2006 a 2013. Fiz parte da equipe que operava o L-root, um dos 13 servidores raiz da internet, e em janeiro de 2010 ele foi o primeiro servidor raiz a servir dados DNSSEC. Também estive na equipe de projeto original que assinou a zona raiz do DNS, com a ICANN como detentora da chave de assinatura de chaves da raiz (KSK). Também fui o Administrador de Cerimônia da ICANN para as operações da KSK. É a pessoa que conduz a cerimônia de chaves: cada passo com a chave raiz acontece sob a direção do Administrador de Cerimônia, diante dos Oficiais Criptográficos da comunidade e dos auditores. A ICANN descreveu a assinatura da raiz como a maior melhoria estrutural do DNS em vinte anos. Esse projeto me ensinou uma lição que não esqueci. Mudar a criptografia da internet quase nunca é um problema de matemática. A matemática estava pronta muito antes de nós. O que leva anos é encontrar cada lugar onde a criptografia antiga vive, fazer os fabricantes entregarem e decidir o que fazer com os equipamentos que ninguém consegue atualizar. A troca da chave raiz provou isso de novo: foi planejada para outubro de 2017, adiada e concluída em outubro de 2018.

É exatamente disso que o alerta trata. É um documento curto, e a maior parte fala de inventário, fornecedores e sistemas travados.

## O que realmente aconteceu, sem drama

- **22 de junho.** A Ordem Executiva 14412 definiu prazos para os sistemas federais dos Estados Unidos: estabelecimento de chaves pós-quântico nos sistemas mais sensíveis até o fim de 2030 e assinaturas digitais pós-quânticas até o fim de 2031.

- **Agosto.** O IETF publicou a RFC 10024, o padrão para acordo de chaves híbrido pós-quântico no TLS 1.3.

- **30 de novembro.** Uma equipe de pesquisa em IA publicou quatro artigos de pesquisa sobre criptografia de reticulados, a matemática por trás do ML-KEM e do ML-DSA. O resultado principal é um novo algoritmo quântico para certos problemas de reticulados. A empresa e criptógrafos externos disseram que ele não tem efeito prático nos sistemas de hoje. Um especialista estimou que o ataque exigiria um computador do tamanho de uma galáxia. Os dois algoritmos continuam sendo a recomendação.

- **2 de dezembro.** A NSA pediu aos responsáveis por sistemas de segurança nacional que acelerem, citando descobertas recentes de empresas de IA de fronteira que afetam alguns sistemas criptográficos em uso. Não publicou os detalhes. A declaração conjunta do governo disse que os avanços recentes não representam uma ameaça imediata e generalizada, e alertou que isso pode mudar à medida que a IA avança.

- **Também em 2 de dezembro.** Amazon, Apple, Google, Microsoft e Oracle apoiaram publicamente a orientação.

Ou seja: não há algoritmo novo, não há prazo novo e não há evidência pública de uma quebra prática. O que mudou foi o tom. A mensagem passou de "planejem" para "façam". Ninguém fora dessas reuniões sabe exatamente o que foi informado. O engenheiro de criptografia Filippo Valsorda lê o alerta como um sinal de que as curvas elípticas comuns de 256 bits (P-256, X25519, Ed25519) podem ser muito mais fracas do que se pensava, possivelmente até sem um computador quântico. A NSA não confirmou isso, e outros criptógrafos discordam: a NSA exige P-384 em seus próprios sistemas há cerca de uma década, então deixar de fora as curvas de 256 bits não é novidade. Eu não vou adivinhar. Não é preciso saber para agir.

## Por que agir agora

- **Colher agora, decifrar depois.** Qualquer um pode gravar hoje o seu tráfego criptografado e esperar. Se os seus dados precisam continuar privados daqui a dez anos, o relógio já começou a correr.

- **Hardware dura muito tempo.** Um roteador, firewall ou HSM comprado em 2027 ainda estará no rack em 2034. Se ele não suporta criptografia pós-quântica, você comprou um problema.

- **A IA está acelerando a pesquisa em criptoanálise.** Os artigos sobre reticulados desta semana foram feitos com ajuda de IA. Novos ataques podem surgir mais rápido do que qualquer um previa.

## As seis ações, em linguagem simples

- **Inventariar onde a criptografia é usada.** TLS, IPsec, SSH, certificados, assinatura de código, Wi-Fi, identidade. Para cada sistema, anote produto, nível de patch, responsável e algoritmo. Não dá para corrigir o que não dá para listar.

- **Levar o TLS para a versão 1.3.** Ative as opções pós-quânticas onde o produto as tiver. Se precisar de híbrido, siga a RFC 10024. Remova curvas fracas e grupos Diffie-Hellman antigos. Se um servidor não suporta 1.3, reforce o TLS 1.2 e registre.

- **Ter autoridades certificadoras e raízes de confiança pós-quânticas.** Se outra empresa opera a sua PKI, peça a data dela.

- **Substituir certificados e assinar o software de novo.** Reemita o que depende de algoritmos obsoletos, assine novamente firmware e pacotes de atualização, e anote qual equipe é dona de cada certificado.

- **Atualizar software e firmware.** Muito suporte pós-quântico já vem nas versões dos fabricantes, desligado. Teste, atualize e depois remova os padrões antigos. Onde não houver atualização, pergunte ao fornecedor por escrito.

- **Fazer a triagem do que não pode ser atualizado.** Isole, segmente, monitore o tráfego em tempo real para detectar criptografia fraca e defina uma data de substituição.

## O que eu faria primeiro

**Troca de chaves antes de assinaturas.** Tráfego gravado pode ser decifrado mais tarde. Uma assinatura não pode ser falsificada no passado. Por isso, corrija primeiro a troca de chaves em tudo que está exposto à internet e deixe assinaturas e certificados para a segunda fase. Os prazos federais seguem essa mesma ordem. Uma exceção: no hardware que você comprar agora, verifique primeiro as assinaturas e as raízes de confiança, porque isso não dá para corrigir depois da entrega.

**Use híbrido onde puder.** O modo híbrido combina uma troca clássica de curva elíptica com ML-KEM e continua seguro enquanto um dos dois resistir. Depois da pesquisa sobre reticulados desta semana, essa proteção me parece sensata. Isso importa ainda mais se as curvas de 256 bits se mostrarem fracas: o ML-KEM continua protegendo a conexão. Evite trocas de chaves que dependam apenas de uma curva de 256 bits. A RFC 10024 define três opções, e X25519MLKEM768 é a mais implantada. Um cuidado: os sistemas de segurança nacional dos Estados Unidos seguem o CNSA 2.0, que tem regras próprias e mais rígidas. Se você vende para esse mercado, leia as perguntas frequentes da NSA antes de escolher.

**Corrija o pedido de compra.** Peça a cada fornecedor um roteiro pós-quântico por escrito antes de assinar. O ACSC da Austrália, a CISA e a NSA publicaram uma lista de perguntas para fornecedores. Use.

**Sejamos honestos sobre a infraestrutura da internet.** O RPKI ainda depende de assinaturas RSA, e o DNSSEC de assinaturas RSA e de curva elíptica. Assinaturas pós-quânticas são muito maiores, o que é um problema real para o DNS, e os padrões ainda estão em desenvolvimento. Hoje ninguém deveria vender "roteamento seguro contra o quântico". Acompanhe. Não finja que está resolvido.

**Projete para a agilidade.** Esta semana mostrou que os algoritmos recomendados podem mudar de novo. O projeto vencedor é aquele em que trocar um algoritmo é uma mudança de configuração, e não uma troca completa de equipamentos.

## O que isso significa para a América Latina

O alerta foi escrito para os sistemas de segurança nacional dos Estados Unidos. Se você opera um banco em São Paulo, um provedor em Bogotá ou uma nuvem na Cidade do México, ele não obriga você a nada. Use mesmo assim. É a melhor lista de verificação gratuita que existe, e os clientes que vendem para os Estados Unidos vão começar a mandar questionários.

As grandes nuvens e CDNs estão na frente. A lacuna na nossa região está no meio: VPNs site a site, firewalls antigos, balanceadores de carga e interfaces de gerência em que ninguém mexe há anos. É ali que eu olharia primeiro.

## Um plano de 30 dias

- **Semana 1.** Nomeie um responsável pela migração. Uma pessoa, não um comitê.

- **Semanas 1 e 2.** Faça o inventário de tudo que está exposto à internet. Os sistemas internos vêm depois.

- **Semanas 2 e 3.** Ative TLS 1.3 e troca de chaves híbrida onde o seu software atual já suporta.

- **Semana 3.** Envie as perguntas aos seus dez principais fornecedores e inclua requisitos pós-quânticos nos novos pedidos de compra.

- **Semana 4.** Publique a lista de sistemas que não podem ser atualizados, com medidas de isolamento e datas de substituição. Revise todo mês com a liderança.

## Perguntas frequentes

**O que é criptografia pós-quântica?** Algoritmos de cifragem e assinatura projetados para resistir a ataques de computadores quânticos. Os principais padrões do NIST são o ML-KEM para troca de chaves e o ML-DSA para assinaturas.

**O que é o CNSA 2.0?** A lista de algoritmos aprovados pela NSA para os sistemas de segurança nacional dos Estados Unidos. As novas compras para esses sistemas devem suportá-la a partir de 2027.

**Isso vale fora dos Estados Unidos?** Legalmente, não. Na prática, os mesmos passos protegem qualquer organização, e o NCSC do Reino Unido disse que o alerta reforça a necessidade de acelerar a migração, em ritmo medido.

*Se você também está nessa migração, me conte o que está travando. Eu leio as respostas.*

## Fontes

1. [NSA, Immediate Actions to Push Toward Post-Quantum (PP-26-4956)](https://media.defense.gov/2026/Dec/01/2004039413/-1/-1/0/CSA_Immediate_Actions_Push_Toward_PQC.PDF)
2. [ONCD, NSA, CISA joint statement, December 2, 2026](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662453/joint-statement-from-oncd-nsa-and-cisa-on-recent-advances-in-cryptographic-and/)
3. [NSA press release, December 2, 2026](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/)
4. [ICANN, DNSSEC deployment in the root zone begins, January 27, 2010](https://www.icann.org/en/announcements/details/dnssec-deployment-in-root-zone-of-dns-begins-at-icann-27-1-2010-en)
5. [VentureBeat, December 3, 2026 (Valsorda reading of the advisory)](https://venturebeat.com/security/nsa-cites-ai-discoveries-in-encryption-warning-as-a-cryptographer-says-the-threat-may-not-require-quantum-computers)
6. [CSO Online, December 3, 2026 (Valsorda on P-256, X25519, Ed25519)](https://www.csoonline.com/article/4256210/nsa-urges-immediate-post-quantum-shift-after-ai-labs-report-cryptography-breakthroughs.html)
7. [IETF RFC 10024, hybrid key agreement for TLS 1.3](https://www.rfc-editor.org/rfc/rfc10024)
8. [Executive Order 14412](https://www.presidency.ucsb.edu/documents/executive-order-14412-securing-the-nation-against-advanced-cryptographic-attacks)
9. [ASD ACSC, CISA, NSA: Post-quantum questions to ask your vendors](https://www.cyber.gov.au/publication/post-quantum-questions-to-ask-your-vendors)
