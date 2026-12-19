---
title: "Se a IA avançar dez vezes mais rápido, o que acontece com a internet?"
author: Mehmet Akcin
language: pt-BR
published: 2026-12-19
updated: 2026-12-19
canonical: https://mehmet.akcin.net/pt/blog/ia-10x-internet/
---

# Se a IA avançar dez vezes mais rápido, o que acontece com a internet?

O que muda para as redes e os data centers quando o próximo cliente é um agente de IA? Dez reflexões de quem trabalha há mais de duas décadas com a infraestrutura da internet.

By [Mehmet Akcin](https://mehmet.akcin.net/), 2026-12-19

Mostre a planta de um futuro data center e me diga que ele tem dois fornecedores de fibra. Minha primeira pergunta costuma ser “Os dois passam pela mesma ponte?”.

Pensei nessa ponte ao ler [AI 10X acceleration in 2027](https://x.com/eladgil/status/2133665154470683001), de Elad Gil. Um modelo pode melhorar em poucas semanas. Abrir uma segunda rota de fibra pode levar anos. Se Elad estiver perto de acertar o ritmo de avanço da IA, com que frequência vamos esbarrar nessa diferença de prazos?

Trabalho há mais de duas décadas com DNS, anycast, distribuição de conteúdo e redes globais. São dez as questões em que venho pensando para 2027.

## 1. O que acontece com o horário de pico quando os clientes nunca dormem?

Durante boa parte da minha carreira, dava para aprender muito sobre uma cidade olhando o gráfico de tráfego. As pessoas chegavam em casa, assistiam a uma partida, jogavam um pouco e iam dormir.

Agora imagine milhões de agentes pesquisando, programando, chamando APIs e conferindo o trabalho uns dos outros de madrugada. Algumas tarefas poderiam aproveitar as horas mais baratas. Outras talvez começassem todas juntas porque alguém deixou meia-noite como horário padrão.

Quero saber o que acontece com o horário de pico. É para ele que precisamos dimensionar a rede.

## 2. Onde executar a inferência?

Podemos treinar um modelo a milhares de quilômetros de quem vai usá-lo. Mas experimente conversar com um assistente de voz que demora um pouco além da conta após cada frase. De repente, faz muita diferença onde o processamento acontece.

Na distribuição de conteúdo, resolvemos um problema parecido aproximando o conteúdo popular dos usuários. Um vídeo em cache pode ficar no disco até alguém pedir. Já uma solicitação de inferência precisa de capacidade computacional na hora em que chega.

Espero ver grandes instalações ao lado de estruturas regionais menores. Antes de aproximar uma GPU do usuário, eu mediria quanto da espera vem da rede, quanto vem da fila e quanto vem do próprio modelo.

## 3. Duas operadoras podem ter um único ponto de falha

Voltando à ponte. Duas operadoras podem vender circuitos diferentes que passam pelo mesmo duto. Um único rompimento derruba os dois. Até prédios a centenas de quilômetros um do outro podem depender do mesmo trecho de fibra.

Antes de comprar o terreno, quero ver as rotas reais, os pontos de chegada dos cabos submarinos, os pontos de troca de tráfego, as redes com as quais posso fazer peering e a capacidade disponível se uma rota cair.

## 4. Os próximos mercados de data centers podem nos surpreender

A disponibilidade de energia, a refrigeração, o terreno e o prazo para energizar a instalação mudam a escolha do local. Vejo oportunidades na América Latina, no Oriente Médio, na África e na Ásia Central.

Energia barata chama minha atenção. Depois pergunto quando a concessionária pode entregá-la, quem pode operar a instalação, qual é a previsibilidade das regras e quais redes chegam até lá.

Cada país precisa pensar em qual parte da economia global da IA tem condições de atender especialmente bem.

## 5. Seu próximo cliente talvez nunca visite seu site

Imagine um desenvolvedor fazendo o seguinte pedido a um agente.

> Coloque meu aplicativo no ar em cinco países. Mantenha a latência baixa, garanta a continuidade se uma unidade cair e gaste menos de US$ 10 mil por mês.

O agente consegue consultar o estoque, comparar a latência, calcular os custos de banda e ativar um servidor dentro do orçamento aprovado? Consegue desativá-lo e verificar se a cobrança parou?

Passamos décadas facilitando a navegação para as pessoas e a indexação para os buscadores. Hoje eu entregaria a documentação a um agente e observaria onde ele trava.

## 6. Eu começaria pelos primeiros minutos de uma interrupção

Um rompimento de fibra pode gerar centenas de alarmes, mudanças de rota e chamados. Um assistente útil poderia ordenar os eventos por horário, comparar as rotas afetadas com incidentes anteriores e mostrar ao engenheiro as evidências que sustentam sua hipótese.

Eu testaria o assistente com incidentes já resolvidos. Esconderia o relatório final e daria a ele apenas o que o engenheiro sabia nos primeiros minutos. Com que frequência ele acerta a causa? E, principalmente, até que ponto ele convence quando está errado?

Gostaria de ter essas respostas antes de permitir mudanças em uma rede em produção.

## 7. Quem deu permissão ao agente?

Está cada vez mais fácil produzir software em um ritmo maior do que conseguimos revisar e manter. Os agentes trazem novas perguntas para quem atende o telefone às três da manhã.

Se uma rota mudou, quero saber qual identidade fez a mudança, quem autorizou, quais informações embasaram a decisão e como revogar o acesso. Também preciso de registros que me permitam reconstituir o incidente.

## 8. A experiência muda as perguntas

Tenho passado mais tempo programando, testando modelos e contribuindo com projetos de código aberto. Tinha me esquecido do quanto gosto de engenharia.

A IA consegue gerar muito código em uma tarde. Um engenheiro que já passou por um incidente de roteamento sabe qual falha simular. Quem opera um data center sabe qual data questionar em um estudo de viabilidade. Um empreendedor sabe que um produto tecnicamente impressionante pode ser um péssimo negócio.

Alguns dos fundadores de empresas de IA mais interessantes da próxima década talvez já tenham 20 ou 30 anos de experiência em outro setor.

## 9. Estou me acostumando a ser iniciante de novo

Uma observação do Elad ficou comigo. Quem usa IA todo dia pode ter uma ideia muito diferente do que é possível em relação a quem só experimenta de vez em quando.

Quando um modelo falha numa tarefa, quero guardar o teste para repeti-lo alguns meses depois.

Meu plano para 2027 é simples. Criar algo toda semana, testar com usuários reais, contribuir com código aberto, dedicar mais tempo a entender o problema e encerrar mais cedo as experiências que não estão dando resultado.

## 10. Software e construção seguem ritmos diferentes

Uma equipe pode lançar um modelo novo enquanto o responsável por um data center ainda espera um transformador. Instalar um cabo submarino, construir uma linha de transmissão ou energizar um grande campus pode levar anos.

Acho que dessa diferença de prazos virão alguns dos desafios de engenharia mais interessantes. Quais cargas podemos mover? Onde temos capacidade ociosa hoje? Qual limitação física vale a pena resolver primeiro?

## O que ainda desperta minha curiosidade

Da expansão do sistema raiz do DNS com anycast à distribuição de conteúdo e à computação em nuvem, vi cada geração criar demanda por uma infraestrutura que poucos anos antes seria difícil justificar.

Parte do que construirmos para a IA ficará ociosa. Alguns dos lugares que hoje passam despercebidos serão justamente aqueles em que mais precisávamos de capacidade.

Depois de mais de duas décadas no setor, acordo cedo para escrever código e testar coisas que não conseguia fazer há poucos meses. Só isso já me diz que algo importante está acontecendo.

**A internet tornou a informação acessível no mundo inteiro. A IA tem o potencial de fazer o mesmo pela inteligência.**

E em algum lugar alguém ainda precisa encontrar uma segunda maneira de atravessar o rio.

*Obrigado a Elad Gil por escrever [AI 10X acceleration in 2027](https://x.com/eladgil/status/2133665154470683001) e inspirar estas reflexões.*

## Fontes

1. [Elad Gil, “AI 10X acceleration in 2027”](https://x.com/eladgil/status/2133665154470683001)
