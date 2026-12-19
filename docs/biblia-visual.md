# Bíblia visual: "Mundo de nanquim", nível 2 (item 2.2 do roadmap) — ✅ aprovado (D37, 18/12/2026), com itens a validar

> Base: D19 (sem fotorrealismo), D33 (assinaturas visuais), D34 (Mundo de nanquim), D35 (imagens + Remotion) e D36 (nível 2 de realismo), em [decisoes.md](decisoes.md).
> O texto foi aprovado pelo usuário (D37), com as três propostas. O que está marcado **(a validar)** espera a rodada de validação.

## Para que serve

Toda imagem do canal sai deste documento. A esteira nunca escreve um prompt livre: ela preenche só a **cena** dentro do modelo travado abaixo (D33, item 4). Se uma imagem precisar de ajuste manual para parecer do canal, o problema está na bíblia, e é ela que se corrige.

## O estilo em uma frase

Um mundo inteiro desenhado a nanquim, com luz e materiais de verdade por baixo do traço: parece um quadro de filme ilustrado, nunca uma foto.

## O que fica desenhado e o que fica real

| Fica desenhado (a assinatura) | Fica crível (a profundidade) |
|---|---|
| Contorno preto a nanquim em todo objeto | Luz volumétrica, feixes, sombras coerentes |
| Hachura cruzada nas sombras | Perspectiva atmosférica: névoa que cria distância |
| Textura de papel visível nas áreas claras | Foco raso: fundo levemente desfocado |
| A figura neutra e o pino | Materiais com volume: água, gelo, metal, pedra |

Se o traço some em tamanho grande, a imagem passou do nível 2 e vira o nível 3 (rejeitado na D36).

## Paleta

- **Base:** preto nanquim `#1c1f26`, branco papel `#f2ece0`, azuis e cinzas frios.
- **Destaque:** amarelo `#FFD400` **só no elemento que responde à pergunta** (D33), uma única vez por imagem.
- **Sol, céu e luz:** sempre em tom neutro (branco ou cinza claro). Nunca amarelo nem laranja (desvio da rodada 4, corrigido na rodada 5).
- Cores locais de um tema (o verde de uma folha, o vermelho da lava) entram só dessaturadas, para não competir com o amarelo. **(a validar)**

## A figura e o pino

- Figura humana pequena, simples e neutra: sem rosto, sem cabelo, sem gênero, sem roupa detalhada, corpo cinza claro.
- Sempre com o pino "você está aqui" flutuando acima da cabeça (D33).
- Serve de escala na Viagem Impossível. Não é mascote (D6) e não fala.
- Tamanho: grande o bastante para ser vista no vídeo em 1080p. Nas cenas amplas, não deixar a figura menor que cerca de 3% da altura do quadro. **(a validar)**

## Modelo de prompt travado

O gerador é o Nano Banana 3 em 2K (16:9 para vídeo longo, 9:16 para Short). Toda chamada leva como `reference_images` só as imagens marcadas "envia" na tabela de referências. A esteira troca só o trecho `[CENA]` e o trecho `[RESPOSTA]`. O `[CENA]` sempre diz onde a figura está (por exemplo, "on a small ice floe in the foreground"), porque sem isso ela sai em tamanho e lugar aleatórios.

```text
[CENA]
A tiny simple neutral human figure (faceless, no hair, no clothing details, plain light-grey body) is in the scene for scale, with a small map-pin 'you are here' marker floating above its head.
[RESPOSTA], drawn in electric-yellow (#FFD400): it is the ONLY yellow in the image.
STYLE 'ink over realistic light': every form keeps crisp black ink contour lines and cross-hatching, but materials and light are rendered believably underneath: real depth, volumetric light shafts, strong atmospheric perspective and shallow depth of field. Muted palette: ink black, off-white, cold blues and greys. Paper texture still faintly visible in the highlights. It must read as a premium illustrated film frame, never as a photograph.
Sun and light in neutral white tones, no yellow or orange anywhere else. No text, no letters, no labels. Original composition, no reference to famous artworks, logos or recognizable people.
```

Exemplo de preenchimento (rodada 5): `[CENA]` = "Wide scene: a vast Arctic sea on a calm overcast morning, a huge iceberg in the middle distance, camera at water level in split view showing the small top above and the much larger mass below." · `[RESPOSTA]` = "A single thin line tracing the waterline around the iceberg".

## Vetos

- Fotorrealismo, granulação de foto e defeitos de lente (D19).
- Texto, letras ou rótulos dentro da imagem. Todo texto entra por código no Remotion (D35).
- Referência a obras famosas, mesmo em domínio público (a "onda de Hokusai" da rodada 4), a logos e a pessoas reconhecíveis.
- Cara de infantil: olhos grandes e fofos, paleta de cores primárias, formas de brinquedo (D33, item 6).
- Mais de um elemento amarelo, ou sol e luz amarelados.

## Ciência na imagem

- O gerador **não** é fonte de ciência.
- Toda imagem com conteúdo científico passa pela checagem do dossiê antes de entrar no vídeo (D37, que estende a D23 às imagens).
- Em cena de molécula, átomo ou estrutura que precisa estar certa, a estrutura é desenhada por código no Remotion (como os átomos do Short da 2.3), e a imagem gerada serve só de fundo e de ambiente. Motivo: na rodada 5, os 3 mergulhos saíram com oxigênios de 3 hidrogênios, embora o prompt pedisse 2. Na rodada 1, a molécula do ar saiu com 4 ou 5 átomos.

## Thumb

- Valem as regras da [embalagem.md](embalagem.md) (D20): 2 a 4 palavras grandes, a cena da Viagem Impossível, o teste a 120 px (D33, item 5).
- A thumb sai da cena da Viagem Impossível (D18 e D20), enquadrada com **um assunto grande e poucos elementos**. Na rodada 5, a rede do gelo, densa, virou textura ilegível a 120 px; o problema é a densidade, não o mergulho.
- Na thumb, a resposta em amarelo usa um elemento grosso (faixa, seta ou contorno largo), porque a linha fina some a 120 px (rodada 5).
- A 120 px o traço não aparece: a identidade vem do tom (papel claro e azuis frios) e do único ponto amarelo.

## Os 3 níveis do vídeo (D33, item 3)

Ainda não testados no nanquim. Hoje, a ideia é: "Do zero" com a imagem limpa; "O que a escola não contou" com anotações à mão desenhadas por código por cima (como o anel e o "você" do teste de 15 s); "Modo nerd" virando planta técnica. **(a validar)**

## Gancho do vídeo longo (D44)

- Único texto gravado no vídeo longo (D43). Referência: composição `GanchoLongoAjustado` em `lab/2.3-movimento/remotion/`.
- Etiqueta "COMO ASSIM" em bloco de nanquim; a pergunta em serifa grossa com contorno de papel, palavra por palavra no tempo da voz.
- Entrada com quique leve, sem gelatina. A palavra-chave do assunto vai na cor do assunto, tirada da paleta do quadro; sublinhado a pincel preto.
- Texto num canto livre do quadro, longe da figura e do assunto; legível também no feed vertical do TikTok (16:9 a 56%).
- Assunto amarelo (D45): a palavra pode ser amarela, num amarelo menos claro e com contorno escuro.
- Vale também para os Shorts (D45): os textos entram com quique leve, sem gelatina.

## Legenda dos Shorts (D43, D46)

- Gravada no vídeo, palavra por palavra, com o texto do roteiro. Sem SRT.
- Letra de no máximo 60 px em 1080×1920, centralizada, com o topo em 1180 px. A palavra falada ganha bloco de nanquim.
- Some quando um texto grande já está na tela (pergunta em tela cheia, frase final).

## Movimento (D35)

- A imagem é parada. A câmera, os cortes, o traço que respira, os gráficos, as legendas e os contadores são feitos por código no Remotion.
- Gerar em 2K: a imagem em 1K perde nitidez com zoom acima de 1,5× (teste de 15 s).
- **Parallax real (D38):** cenas sem desenho por código preso a objetos (abertura, respiro, "imagine que você encolheu") podem usar um clipe do DepthFlow, sempre com o modelo Depth Anything V2 Small. Cenas com aura, trilha, círculos, setas ou rótulos presos à imagem usam a câmera 2D do Remotion.
- **Vídeo gerado (D39):** só em poucas cenas-chave em que algo precisa se mover dentro da imagem. Parte de um quadro já aprovado. O prompt descreve o que se move e o que fica parado, pede câmera parada e pede para manter o traço a nanquim. Conferir anatomia, estilo e ausência de amarelo antes de usar.
- O traço que respira e a distorção de calor foram ajustados para o nível 1. Conferir se continuam bons sobre o nível 2. **(a validar)**

## Imagens de referência

Os arquivos ficam fora do GitHub (termos do DaVinci, cláusula 5.9). Cada uma é citada pelo id no DaVinci e pelo arquivo local.

| Id no DaVinci | Arquivo local | Na chamada | Para quê |
|---|---|---|---|
| `dc4f7091-e2b9-4d41-99ef-804dca0d0306` | `lab/2.2-arte/saida/r5/n2-ampla.jpg` | envia | Nível 2, cena ampla: a referência principal de luz e profundidade |
| `e821ff69-d409-48df-83ff-c6f12622e20e` | `lab/2.2-arte/saida/r4/eiffel-mundo.jpg` | envia | Traço, papel e figura. É de nível 1, mas foi a única referência usada para gerar as imagens de nível 2 da rodada 5 |
| `a5192509-a47a-4348-b27e-abea26915acb` | `lab/2.2-arte/saida/r5/n2-mergulho.jpg` | **nunca envia** | Só para consulta humana do estilo: a química está errada (oxigênios com 3 hidrogênios) e a referência passaria o erro adiante |

A dupla "envia" ainda não foi testada junta: a rodada de validação confirma se ela segura o nível 2. **(a validar)**

Meta da D33: de 6 a 10 referências. As que faltam saem da rodada de validação: só entram imagens de nível 2 aprovadas pelo usuário.

## Rodada de validação **(a validar)**

6 imagens em 3 temas novos (cena ampla e mergulho), geradas só com o modelo travado, sem ajuste manual. Passa se: o traço continua visível em tamanho grande; o amarelo aparece uma só vez e só na resposta; sol e luz ficam neutros; a figura sai igual nas 6; nenhuma imagem lembra obra famosa; o feed parece um canal só.
