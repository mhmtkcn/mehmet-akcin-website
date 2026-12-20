---
title: "Minhas skills favoritas do Claude como engenheiro e CEO"
author: Mehmet Akcin
language: pt-BR
published: 2026-12-20
updated: 2026-12-20
canonical: https://mehmet.akcin.net/pt/blog/minhas-skills-favoritas-do-claude/
---

# Minhas skills favoritas do Claude como engenheiro e CEO

Da escolha de uma cidade para instalar um cluster de GPUs à revisão de um site antes do lançamento, estas são as cinco skills que eu escolheria para o Claude.

By [Mehmet Akcin](https://mehmet.akcin.net/), 2026-12-20

Como muita gente, alterno entre Claude, ChatGPT, Gemini e Grok. Às vezes várias vezes no mesmo dia. Gosto dos quatro. A cada poucas semanas aparece uma novidade que me faz repensar como uso cada um.

Parei de tentar descobrir qual é o melhor. Tenho muito mais interesse em descobrir como aproveitar melhor cada um.

No início do mês escrevi sobre [As 5 skills de IA que eu uso toda semana](https://mehmet.akcin.net/pt/blog/skills-de-ia-que-uso/). Agora quero compartilhar minhas favoritas em cada plataforma. Vou começar pelo Claude.

## 1. Skill Creator

Se for instalar uma única skill, comece por aqui.

Quando me pego explicando a mesma coisa pela terceira vez a um assistente de IA, penso em transformar aquilo em uma skill. Como avalio uma proposta comercial, o que espero de uma revisão de código ou até como gosto de escrever meus e-mails.

O [Skill Creator](https://github.com/anthropics/skills/tree/main/skills/skill-creator) me ajuda a reaproveitar essas instruções. Depois de mais de duas décadas na engenharia, acho engraçado estar escrevendo a documentação do meu próprio cérebro.

## 2. Meu conselho consultivo pessoal

Criei essa para mim. Dirigir uma empresa pode ser solitário. As pessoas à sua volta podem ter ótimos motivos para pensar diferente e nem sempre dá para ouvir todas as perspectivas antes de decidir.

Por isso criei seis conselheiros virtuais, cada um com uma tarefa.

- Benjamin Graham questiona minhas premissas financeiras.

- Mimar Sinan examina as limitações de engenharia.

- San Martín procura oportunidades de expansão.

- Inca Garcilaso se coloca no lugar do cliente.

- Juscelino Kubitschek pergunta como vamos colocar o plano em prática.

- Santander considera as pessoas, a cultura e a confiança.

Escolhi de propósito figuras de épocas, áreas e regiões diferentes. Eles discordam entre si. Às vezes todos discordam de mim. Essas costumam ser as conversas mais interessantes.

## 3. Primeiros princípios

Passo muito tempo pensando em redes, data centers e cada vez mais em inferência de IA. Quase toda conversa sobre infraestrutura traz premissas que alguém adotou anos atrás e que o resto de nós herdou.

> Onde deveríamos instalar nosso próximo cluster de GPUs na América Latina?

Antes de falar de cidades, quero saber de onde vem a demanda, quantos milissegundos realmente fazem diferença, quanta potência elétrica está disponível, quanto custa a conectividade e quem vai pagar pela capacidade.

Essa skill me obriga a separar o que sei daquilo em que acredito. Uma das minhas instruções favoritas é bem simples.

> Se não encontrar evidências de que algo aconteceu, diga que não encontrou evidências. Não conclua que nunca aconteceu.

Essa diferença importa muito para quem dirige uma empresa.

## 4. Web App Testing

Voltei a dedicar mais tempo à programação. Projetos como [Piri](https://piri.akcin.net/) e [Menzil](https://miami.akcin.net/mtr/) me lembraram do quanto gosto de construir coisas. Também me lembraram de como é frustrante descobrir que algo funciona perfeitamente no meu computador e falha no de outra pessoa.

Para quem desenvolve aplicações web, recomendo conhecer a skill [Web App Testing](https://github.com/anthropics/skills/tree/main/skills/webapp-testing) da Anthropic. Ela usa o Playwright para interagir com uma aplicação local. Antes de publicar eu pediria estes testes.

- A navegação funciona em telas pequenas?

- O que acontece se uma API leva 15 segundos para responder?

- Dá para usar a aplicação sem mouse?

- O que aparece quando não há dados?

- O botão de voltar do navegador funciona como esperado?

A IA acelerou bastante a programação. Quero que os testes acompanhem esse ritmo.

## 5. Website Security Check

Aqui sou um pouco suspeito para falar porque fui eu que criei.

Vejo gente criar e publicar sites em uma tarde. Acho fantástico. Quem tem uma ideia pode ter um produto funcionando antes do jantar. Mas quem confere a segurança antes de colocar o site no ar?

Essa pergunta me levou a criar o [Website Security Check](https://github.com/mhmtkcn/site-launch-check), uma skill gratuita e de código aberto. Ela ajuda a revisar cabeçalhos de segurança, configurações de cookies, páginas privadas e práticas de implantação.

Queria que ela explicasse como corrigir o problema, o que poderia parar de funcionar e como verificar o resultado. Avisar alguém de que existe um problema é a parte fácil.

Preparei versões para Claude e OpenAI. O verificador de cabeçalhos roda localmente e dispensa chaves de API. [Baixar a skill para Claude (ZIP)](https://github.com/mhmtkcn/site-launch-check/raw/main/website-security-check-claude.zip)

## Uma sugestão para todo mundo

Crie pelo menos uma skill por conta própria.

Pense em algo que levou dez ou vinte anos para aprender a fazer bem e que hoje faz quase por instinto. Agora tente escrever exatamente como faz.

Você provavelmente vai descobrir que sabe bem mais do que imaginava e que vale a pena rever algumas de suas premissas.

Comecei a escrever skills para ensinar a um assistente de IA como penso. No caminho, aprendi bastante sobre a minha própria maneira de pensar.

Na próxima vez vou compartilhar minhas skills favoritas do ChatGPT. Se você criou uma skill para o Claude que usa mesmo todos os dias, adoraria conhecer. Me encontre no [X](https://x.com/mhmdatx) ou no [LinkedIn](https://www.linkedin.com/in/mehmet).

## Fontes

1. [Skill Creator](https://github.com/anthropics/skills/tree/main/skills/skill-creator)
2. [Web App Testing](https://github.com/anthropics/skills/tree/main/skills/webapp-testing)
3. [Website Security Check](https://github.com/mhmtkcn/site-launch-check)
