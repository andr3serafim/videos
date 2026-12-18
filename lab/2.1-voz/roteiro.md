# Roteiro do teste cego de voz (2.1)

> Uso interno do laboratório: este texto não será publicado. As 6 vozes leem exatamente o mesmo texto, sem tags de emoção nem instruções de estilo. Os três fornecedores recebem só a indicação de idioma (português do Brasil). O script lê a parte entre as linhas `<!-- texto -->` e `<!-- fim -->`.

## O que cada trecho testa

| Trecho | Testa |
|---|---|
| Parte A | Tom do canal: gancho em forma de pergunta, "imagine que", frase longa com vírgulas, números lidos por extenso pela voz, pausa dramática e o "Como assim?!" |
| Parte B | Armadilhas de pronúncia: siglas, inglês, nomes difíceis, dinheiro, data, porcentagem, hora |

<!-- texto -->
Como assim a Torre Eiffel fica mais alta no verão?!

Imagine que você encolheu até o tamanho de um átomo de ferro, lá no topo da torre, num dia de 35 graus. Tudo à sua volta está tremendo. Quanto mais calor, mais os átomos se agitam, e quanto mais eles se agitam, mais espaço ocupam.

Agora multiplica isso por 18.038 peças de metal e 2,5 milhões de rebites. Resultado: a torre, inaugurada em 1889, fica alguns milímetros mais alta no verão. E tem mais: como o sol esquenta um lado de cada vez, o topo passa o dia se inclinando e desenha no ar um círculo de uns 15 centímetros.

Parece pouco? Pensa numa ponte de 1.200 metros. Sem as juntas de dilatação, aquelas emendas que fazem "tec-tec" quando o carro passa, ela simplesmente… racharia.

Então da próxima vez que alguém disser que metal é rígido, você já sabe: ele respira com o clima.

Agora, umas frases difíceis. A ONU, a NASA e o DNA: três siglas, três jeitos de falar. O feedback chegou pelo smartphone às 14h30, no dia 7/9/2025. O projeto custou R$ 3,5 milhões e economizou 12,7% de energia. De Itaquaquecetuba a Tchaikovsky, passando por Schwarzenegger e pelo YouTube.
<!-- fim -->

## Fatos da Parte A (para não ensinar errado nem no teste)

Conferidos no site oficial da Torre Eiffel em 18/12/2026:

- 18.038 peças de ferro, 2.500.000 rebites e construção para a Exposição Universal de 1889 ([key figures](https://www.toureiffel.paris/en/the-monument/key-figures)).
- Com o calor, a torre fica "alguns milímetros" mais alta. Num dia de sol, o topo descreve uma curva de cerca de 15 cm de diâmetro ([why does the Eiffel Tower change size](https://www.toureiffel.paris/en/news/history-and-culture/why-does-eiffel-tower-change-size)). A mesma página também fala em "alguns centímetros" ao longo do ano, então o roteiro usa só os milímetros e o círculo.
