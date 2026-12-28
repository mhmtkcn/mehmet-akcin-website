---
title: "A IA pode escrever código. Não pode assumir as consequências."
author: Mehmet Akcin
language: pt-BR
published: 2026-12-28
updated: 2026-12-28
canonical: https://mehmet.akcin.net/pt/blog/ia-responsabilidade-engenharia/
---

# A IA pode escrever código. Não pode assumir as consequências.

O que um teste real de interoperabilidade de roteamento me ensinou sobre discernimento de engenharia, evidências e responsabilidade.

By [Mehmet Akcin](https://mehmet.akcin.net/), 2026-12-28

Nas últimas semanas, tenho usado inteligência artificial para acelerar meu trabalho com software de código aberto. A principal lição não foi quanto código a IA consegue escrever. Foi perceber o quanto o discernimento de engenharia se torna importante quando escrever código deixa de ser o gargalo.

Comecei minha carreira como engenheiro e, com o tempo, me tornei CEO. Voltar a dedicar mais tempo ao desenvolvimento de software me lembrou de algo que aprendi há muitos anos: a internet não se importa com o quanto sua implementação parece impressionante. Ela se importa com o fato de funcionar quando algo dá errado.

## Quinze pull requests e um teste mais interessante

Em uma revisão recente de manutenção assistida por IA, fizemos um inventário de 44 repositórios da minha conta do GitHub, incluindo forks. Quinze pull requests de segurança e fortalecimento foram integrados. Esse é o número de mudanças, não de vulnerabilidades distintas nem uma afirmação de que todos os repositórios agora estão seguros.

Um dos trabalhos mais interessantes foi um teste separado de interoperabilidade para o [Sancak](https://github.com/mhmtkcn/sancak), meu software de roteamento de código aberto. Eu queria mais do que um teste unitário indicando que uma função retornava o valor esperado. Queria saber se um roteador BIRD real conseguia estabelecer uma sessão BGP IPv6 autenticada, aprender o prefixo anunciado e o next hop, e detectar uma falha via BFD antes que o hold timer do BGP expirasse. Depois, queria ver a sessão se recuperar.

O primeiro teste de laboratório falhou. O registro esperado da detecção da falha apareceu exatamente no limite do tempo de verificação. Ajustamos esse intervalo, mantendo-o bem abaixo do hold timer, e repetimos todo o teste de falha e recuperação. O laboratório isolado com BIRD, os testes de Go, a detecção de condições de corrida, o vet e a auditoria de dependências passaram antes de [integrarmos o pull request](https://github.com/mhmtkcn/sancak/pull/12). Foi um ambiente descartável de CI, não uma validação de roteamento em produção.

Considero esse exemplo mais valioso do que cem testes unitários bem-sucedidos se nenhum deles verifica o comportamento que realmente importa.

## O que espero da engenharia assistida por IA

Há quatro perguntas que faço cada vez mais antes de aceitar uma mudança:

- **O que estamos corrigindo?** Descreva um problema real e o comportamento esperado antes de escrever a solução.

- **O que pode parar de funcionar?** Entenda as dependências, os modos de falha e o escopo da mudança. Faça a menor correção que resolva o problema.

- **Como sabemos que funciona?** Examine as evidências dos testes da revisão exata que será integrada. Sempre que possível, teste componentes reais e cenários de falha, não apenas as condições ideais.

- **Quem assume as consequências?** Respeite as regras de contribuição do projeto, declare a assistência quando exigido e esteja preparado para manter, reverter ou reparar a mudança.

Às vezes, a decisão correta é não integrar uma mudança. Se uma dependência ainda não tem uma correção publicada ou um teste essencial de plataforma não terminou, prefiro manter o pull request aberto a fingir que o trabalho está concluído. Um CI bem-sucedido, por si só, não certifica que algo está pronto para produção.

## Da engenharia à liderança

Acredito que isso também se aplica à forma como administramos empresas. A IA reduz o custo de produzir uma proposta, uma análise, uma mudança em um sistema ou um documento de decisão. Ela não elimina a necessidade de entender as premissas, questionar as evidências ou definir claramente quem é responsável.

Em uma empresa de infraestrutura, o custo de uma decisão errada costuma aparecer em outro lugar: um cliente que não consegue se conectar, um engenheiro de plantão às três da manhã ou uma rede que demora mais do que deveria para se recuperar.

Quero que usemos a IA com intensidade onde ela nos torna melhores. Mas também quero que as pessoas responsáveis pelos sistemas tenham mais tempo para pensar, não menos.

Minha meta para 2027 não é produzir a maior quantidade de código. É construir coisas úteis, torná-las mais confiáveis e conquistar a confiança de quem depende delas.

A IA pode escrever código. A responsabilidade pelo que entregamos continua sendo nossa.

## Fontes

1. [Sancak](https://github.com/mhmtkcn/sancak)
2. [BIRD interoperability lab and CI evidence](https://github.com/mhmtkcn/sancak/pull/12)
