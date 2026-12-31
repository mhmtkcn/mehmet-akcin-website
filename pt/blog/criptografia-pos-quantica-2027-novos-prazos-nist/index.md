---
title: "O prazo da criptografia pós-quântica foi antecipado. O que a internet precisa fazer em 2027."
author: Mehmet Akcin
language: pt-BR
published: 2026-12-31
updated: 2026-12-31
canonical: https://mehmet.akcin.net/pt/blog/criptografia-pos-quantica-2027-novos-prazos-nist/
---

# O prazo da criptografia pós-quântica foi antecipado. O que a internet precisa fazer em 2027.

Os novos prazos do NIST, o impacto nas redes e um plano prático de 30 dias.

By [Mehmet Akcin](https://mehmet.akcin.net/), 2026-12-31

Ontem, cinco órgãos do governo dos Estados Unidos mudaram a conversa sobre segurança da internet. O cronograma foi antecipado. E o mais importante: o alerta não se resume à chegada de um computador quântico.

Em 30 de dezembro de 2026, ODNI, ONCD, NSA, CISA e NIST divulgaram uma [declaração conjunta](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4687735/usg-follow-up-joint-statement-on-post-quantum-cryptography/) identificando algoritmos tradicionais de chave pública cuja substituição precisa ser acelerada. No mesmo dia, o NIST publicou um [cronograma revisado](https://csrc.nist.gov/projects/crypto-transitions/timelines). Quem opera redes, nuvem, serviços financeiros ou infraestrutura crítica deve prestar atenção.

## O que mudou na prática?

O governo informa que resultados matemáticos de laboratórios avançados de inteligência artificial dos EUA revelaram riscos em alguns algoritmos clássicos. O documento não divulga os resultados criptoanalíticos nem comprova que hoje seja possível decifrar toda conexão HTTPS. É fundamental separar fatos de especulação.

- **Agora:** mitigar DSA, grupos obsoletos de Diffie–Hellman (incluindo IKE 22, 23 e 24) e criptografia baseada em emparelhamentos. Curvas elípticas menores, como P-256 e Ed25519, já são desaconselhadas pelo NIST.
- **1º de janeiro de 2028:** o novo uso isolado dessas curvas para proteção passa a ser vedado no cronograma do NIST, com exceções limitadas para verificar assinaturas antigas e recalcular chaves anteriores.
- **1º de janeiro de 2029:** outros algoritmos clássicos abrangidos, como RSA e P-384/P-521, passam a ser desaconselhados.
- **1º de janeiro de 2033:** está prevista a proibição geral dos algoritmos de chave pública vulneráveis a ataques quânticos abrangidos pelo cronograma.

As datas substituem as anteriores do NIST IR 8547. Não são prazos legais universais para todas as empresas, nem previsões de quando a criptografia será quebrada. Um esquema híbrido aprovado com ML-KEM pode incluir um componente clássico nas condições estabelecidas pelo NIST: não confunda isso com uma troca de chaves exclusivamente clássica.

## E o meu navegador, e-mail e dados?

Imagine duas pessoas que querem conversar em particular. Primeiro, elas precisam estabelecer um segredo para cifrar as mensagens. Depois, precisam confirmar com quem estão falando. São tarefas distintas: estabelecimento de chaves e autenticação. Uma conexão HTTPS pode usar estabelecimento de chaves pós-quântico e ainda depender de certificados assinados com RSA ou curvas elípticas.

Algoritmos clássicos de chave pública são vulneráveis a computadores quânticos suficientemente poderosos. Além disso, um adversário pode guardar tráfego cifrado agora para tentar decifrá-lo no futuro. É relevante para prontuários médicos, informações financeiras, documentos governamentais e propriedade intelectual. O comunicado não comprova que isso já esteja acontecendo. Também não torna o AES obsoleto: o NIST continua a considerá-lo aceitável.

## Quais são as alternativas?

O NIST padronizou ML-KEM (FIPS 203) para estabelecer chaves e ML-DSA (FIPS 204) e SLH-DSA (FIPS 205) para assinaturas digitais. Um primeiro passo para muitos serviços HTTPS é o TLS 1.3 com uma troca híbrida compatível, como X25519MLKEM768. Devemos usar implementações padronizadas e mantidas, não inventar nossa própria criptografia. Um algoritmo clássico ainda aprovado pode reduzir riscos imediatos temporariamente, mas não encerra a migração pós-quântica.

## Por que os operadores de redes precisam agir?

É uma migração da infraestrutura de confiança, não uma substituição completa da internet. Avalie SSH de gerenciamento, VPNs, APIs HTTPS, PKI interna, gateways de e-mail, DNSSEC, assinaturas de segurança de roteamento e atualizações assinadas de firmware e software. Diferencie as sessões cifradas pelos próprios clientes daquelas terminadas ou autenticadas pelo operador.

Alguns desses sistemas dependem de fabricantes, autoridades certificadoras e de outros participantes do ecossistema. Alterações indiscriminadas podem interromper serviços. Teste clientes reais, monitore falhas de negociação, CPU e latência, e tenha um plano de reversão. Antes de comprar hardware com um rótulo quântico, verifique o que seus protocolos e softwares já suportam.

## Um plano de 30 dias, sem laboratório quântico

- **Inventariar:** serviços, bibliotecas, certificados, chaves, algoritmos, responsáveis e dependências, incluindo ativos internos. Identificar por quanto tempo os dados devem permanecer confidenciais.
- **Priorizar:** mitigar os algoritmos mais urgentes; depois, revisar curvas menores desaconselhadas, âncoras de confiança e sistemas expostos. Confirmar achados com a configuração real.
- **Cobrar fornecedores:** solicitar versões específicas com suporte a PQC, compatibilidade de certificados, custos de atualização e prazos.
- **Testar:** realizar pilotos de troca híbrida interoperável e avaliar assinaturas e certificados separadamente, incluindo clientes antigos, dispositivos móveis, entrega de e-mail e reversão.
- **Medir:** atribuir um responsável e um prazo por achado, repetir verificações e registrar o que não pôde ser testado.

## Uma ferramenta gratuita para começar: PQ Ready

Criei o [PQ Ready](https://pq.akcin.net/?lang=pt), um projeto de código aberto, para tornar essa conversa mensurável. Digite um domínio e ele verifica o comportamento público observável de web, DNS e e-mail, com testes opcionais de outros serviços. Mostra troca de chaves, observações de certificados, ações recomendadas e um inventário criptográfico. O [código-fonte](https://github.com/mhmtkcn/pq) está aberto.

O cronograma revisado orienta a próxima atualização dos prazos e alertas do projeto. Uma boa nota não é certificação: a ferramenta não vê configurações internas de VPNs, todos os servidores atrás de balanceadores, todas as negociações nem toda a infraestrutura de confiança. Uma falha de teste pode representar ausência de evidência.

## Minha mensagem para 2027

A agilidade criptográfica deve ser um requisito de produto e de compras. Podemos trocar algoritmos sem substituir equipamentos, quebrar aplicações dos clientes ou levar anos em um redesenho? Quem lidera uma empresa deve cobrar evidências e responsáveis, não apenas apresentações sobre computação quântica.

Inventarie agora, mitigue o mais urgente, teste padrões interoperáveis e avance por etapas. A internet já mudou seus fundamentos antes. A melhor resposta não é pânico, mas engenharia disciplinada.

**Comece pelo seu próprio domínio:** [pq.akcin.net](https://pq.akcin.net/?lang=pt).

## Fontes

1. [NSA · USG follow-up joint statement · 30 December 2026](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4687735/usg-follow-up-joint-statement-on-post-quantum-cryptography/)
2. [NIST · Accelerating cryptographic algorithm transition timelines](https://csrc.nist.gov/News/2026/accelerating-cryptographic-algorithm-transition)
3. [NIST · Cryptographic algorithm transition schedule](https://csrc.nist.gov/projects/crypto-transitions/timelines)
4. [NIST · PQC standards](https://csrc.nist.gov/News/2024/postquantum-cryptography-fips-approved)
5. [PQ Ready · Open source](https://github.com/mhmtkcn/pq)
