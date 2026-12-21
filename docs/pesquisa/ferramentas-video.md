# Pesquisa — Panorama de ferramentas de vídeo (item 2.0)

> Fatos verificados em 18/12/2026. Todas as fontes foram acessadas nessa data. Preços em US$, sem impostos. Modelos e preços mudaram várias vezes em 2026, então é preciso reverificar antes de basear uma decisão neles.
> **Este arquivo não decide nada.** As escolhas saem dos testes 2.1 (voz), 2.2 (direção de arte) e 2.3 (30 s em movimento) e, depois, do 2.4 (legenda) e do 2.5 (montagem).
> Decisões relacionadas em [../decisoes.md](../decisoes.md): D10 (voz) · D16/D17 (a esteira roda no OpenBot e o laboratório roda aqui) · D18 (DNA criativo) · D19 (conformidade). Regras em [../conformidade.md](../conformidade.md).
> Rótulos: **(of)** = fato de fonte oficial · **(t)** = terceiros (imprensa, ranking, revendedor, fórum) · **(est)** = estimativa, com a conta mostrada · **(op)** = opinião do pesquisador · **(lab)** = medido no nosso laboratório.

## Resumo

- **O dinheiro gasto com ferramentas deixou de ser o gargalo.** Imagem, voz, legenda e render somam poucos dólares por vídeo de 10 min. A exceção é o GPT Image 2.6 no máximo, com ~US$ 30 só de imagem. O que pesa é o movimento gerado por IA e as refações (est, ver "Pilhas candidatas").
- **Nenhum ranking mede consistência de estilo entre cenas**, e é exatamente isso que o canal precisa. O caminho mais controlável é gerar o keyframe estático com o estilo travado e só depois animar: a maior parte em 2.5D determinístico, com image-to-video (i2v) só nos momentos de ação (op).
- **A licença comercial dos geradores de vídeo fechados (Omni, Kling e outros) não foi confirmada em fonte oficial.** Isso não impede testar no 2.3. Impede colocar esses geradores na esteira sem antes ler os termos (op).
- **O risco de fornecedor é concreto.** Em 2026 saíram de cena o Sora, o Veo 3.1 Preview, a Hume, a PlayHT e a LMNT, e o TTS da OpenAI desliga em 06/01/2027. A pilha precisa de camadas trocáveis (of/op).
- **Grafismos:** o HyperFrames CLI e o Remotion são os dois candidatos reais, com prós e contras diferentes. Testar os dois com a mesma cena (op).
- **Música:** a regra atual ("Biblioteca de Áudio do YouTube ou gerador pago") não encaixa numa esteira automatizada multiplataforma (ver "Impacto nas regras").

## Premissas das contas (est)

- Vídeo longo de 10 min: cerca de 80 imagens (no tier 2K, porque o 1K não cobre 1080p em 16:9), cerca de 9.000 caracteres de narração (cerca de 600 s) e de 30% a 50% de movimento gerado, ou seja, 180 a 300 s. A pilha híbrida usa menos movimento gerado (ver cada pilha).
- Multiplicadores de refação (op): imagem 1,75×, movimento 2 a 3×, voz 1,5 a 3×.
- Vídeo curto de 60 a 90 s: de 15 a 25 imagens. Custa cerca de 1/4 a 1/8 de um longo, dependendo da camada.

---

## 1. Imagem com consistência de estilo e de personagem

| Modelo | Consistência | Licença comercial | Preço por imagem (1K / 2K) | API | Nota |
|---|---|---|---|---|---|
| **Nano Banana 3** (Google, lançado em 08/12/2026) | Várias referências de estilo, personagem, edição multi-turno e camadas ([of][nb3]). Até 14 referências ([t][9to5]) | Gemini API paga: o Google não reivindica o output. Exige 18+ ([of][gterms]) | 0,0336 / 0,0504, Batch pela metade ([of][gprice]) | `gemini-nano-banana-3`, Batch ([of][gprice]) | SynthID + C2PA em toda imagem ([of][nb3]). Elo 1212 ([t][aai]) |
| **GPT Image 2.6** Sunburst/Flare (OpenAI) | Várias referências. Máscara guiada por prompt "pode não seguir a forma exata". Multi-turno. Seed não documentado ([of][oaiimg]) | O usuário é dono do output ([of][oaitos]) | Saída a US$ 30/1M tokens ([of][oaiprice]). ~0,211 no máximo, em 1024² ([t][aai]) | Image API e Responses API. Pode exigir verificação da organização ([of][oaiimg]) | 1º no Elo, com 1264 ([t][aai]) |
| **FLUX 3.1 / FLUX.2** (BFL) | LoRA e fine-tuning a partir da licença Builder. Fill, Outpaint ([of][bfl]) | Output comercial pela API. Pesos: depende do checkpoint (abaixo) | 3.1 Fast 0,015 / 0,04. 3.1 Quality 0,03 / 0,06, **com 25% de desconto até 31/12** ([of][bfl]) | Sim ([of][bfl]) | Elo 1183–1185 ([t][aai]) |
| **Ideogram 4.6** | "Unlimited character consistency" nos planos. Modelos customizados por API ([of][ideo]) | Não reivindica propriedade e permite uso comercial ([of][ideo]) | API "a partir de" 0,008 ([of][ideo]) | Sim | Não vi a tarifa por opção |
| **Recraft V4.1** | Estilos customizados não descritos ([of][recraft]) | Só nos planos pagos. No Free, a imagem é da Recraft e fica pública ([of][recraft]) | Não publicado | Sim | — |
| **Midjourney V9** (lançado em 09/12/2026) | sref e moodboards compatíveis ([t][mjv9]). Status oficial de omni/cref desconhecido | Pro/Mega se a receita passar de US$ 1 mi ([t][wsimg]). Os termos oficiais deram erro 403 | US$ 10–120/mês ([t][wsimg]) | **Sem API oficial**. Wrappers arriscam banimento ([t][unif]) | Fora da esteira (op) |
| **Local, Apache 2.0** (Z-Image 6B, FLUX.2 klein-4B, Qwen-Image pré-2026) | Seed e LoRA sob nosso controle | Apache 2.0 ([t][invlic]). Conferir o LICENSE de cada checkpoint | US$ 0 por imagem | ComfyUI ou script | Z-Image em GPU de ~16 GB ([t][invlic]) |

- **Pesos com pegadinha:** FLUX.2 dev e klein-9B usam a FLUX Non-Commercial. O output pode ser comercial, mas rodar o modelo para produção comercial pede licença da BFL ([t][invlic]). O FLUX 3 Image Klein é grátis só abaixo de um teto de receita ([t][vbklein]).
- **Custo de 80 imagens em 2K, com 1,75× de refação (est):** Nano Banana 3 ≈ US$ 7,06 (≈ 3,53 em Batch) · FLUX 3.1 Quality ≈ 8,40 · GPT Image 2.6 no máximo ≈ 29,50 (base 1024² de terceiros, porque a OpenAI só publica preço por token).
- **O ranking mede preferência geral, não fidelidade a um estilo fixo em 80 cenas.** O 2.2 deveria rodar o mesmo roteiro de cenas em 3 ou 4 modelos (op).
- **A "bíblia visual" é o ativo que sobrevive à troca de fornecedor:** de 6 a 14 imagens de referência aprovadas por estilo e, se possível, um LoRA num checkpoint Apache 2.0 (op). O Midjourney serve no máximo para explorar essas referências à mão, e só depois de conferir os termos (op).

[nb3]: https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/
[9to5]: https://9to5google.com/2026/12/08/nano-banana-3-launch/
[gterms]: https://aistudio.google.com/docs/terms
[gprice]: https://aistudio.google.com/docs/pricing
[aai]: https://artificialanalysis.ai/image/leaderboard/text-to-image
[oaiimg]: https://developers.openai.com/api/docs/guides/image-generation
[oaitos]: https://openai.com/policies/row-terms-of-use/
[oaiprice]: https://developers.openai.com/api/docs/pricing
[bfl]: https://bfl.ai/pricing
[ideo]: https://ideogram.ai/pricing
[recraft]: https://www.recraft.ai/pricing
[mjv9]: https://letsdatascience.com/news/midjourney-moves-all-users-to-v9-image-model-with-thinking-m-db1acbf1
[wsimg]: https://wavespeed.ai/blog/posts/best-ai-image-generators-2026/
[unif]: https://unifically.com/blogs/midjourney-api
[invlic]: https://invideo.io/blog/open-source-image-models-licenses/
[vbklein]: https://venturebeat.com/technology/black-forest-labs-opens-flux-3-image-klein-weights-with-free-commercial-use-limited-to-smaller-businesses

---

## 2. Movimento: image/text-to-video e 2.5D por código

| Opção | Duração e aspecto | Controle | Licença comercial | Preço | Acesso |
|---|---|---|---|---|---|
| **Gemini Omni 1.2 Flash** (`gemini-omni-1.2-flash`) | 3 a 15 s (extensão até 30 s). 720p, com 1080p e 4K por upscale. **16:9 e 9:16** ([of][omni]) | i2v, primeiro/último frame (3–10 s), até 6 referências de sujeito, edição multi-turno, áudio nativo ([of][omni]) | **Não verificada** | US$ 12/1M tokens ≈ 0,07/s em 720p e 0,104/s em 1080p ([of][gprice]) | Interactions API ([of][omni]) |
| **Kling 4.0** (Kuaishou) | 720p, 1080p, 4K ([t][krea]) | text, image, reference, edit ([t][segmind]) | **As fontes conflitam** sobre os planos pagos e a API. O Free tem marca d'água e não permite uso comercial ([t][photut]) | 0,157–0,25/s em 1080p via revendedores ([t][krea]). US$ 12,60/min ([t][aav]) | Krea, Segmind, Runway |
| **Runway** (Gen-4.5; revende HappyWan e Kling 4.0) | Duração não informada ([of][runway]) | — | O Standard diz "No watermarks". Direitos comerciais não descritos na página ([of][runway]) | Gen-4.5 = 12 créditos/s ≈ 0,12–0,29/s, conforme o plano (est sobre [of][runway]) | Créditos mensais. O Max dá ~790 s/mês (est) |
| **Topo do ranking I2V**: HappyWan 1186, PixVerse V7 1186, Muse Video 2 1185 | — | — | Não verificada | US$ 12 · 8,45 · 4,80/min ([t][aav]) | Empate estatístico (±12–16). O HappyWan é fechado, só por API ([t][oakgen]) |
| **Wan 2.2** (aberto) | 5 s em 720p em menos de 9 min numa RTX 4090 ([t][decoder]) | — | Apache 2.0 ([t][decoder]) | US$ 0 por clipe | ComfyUI local |
| **LTX-2.5** (Lightricks, aberto) | Multi-shot ([t][ltxnyu]). Com 24 GB a memória fica apertada ([of][nvltx]) | — | Community License, grátis abaixo de US$ 10 mi de receita ([t][gamesbeat]) | US$ 0 por clipe | ComfyUI local |
| **DepthFlow** (2.5D, parallax por mapa de profundidade) | Qualquer duração | Determinístico: a mesma imagem dá o mesmo look | Licença do projeto não verificada | US$ 0 | CLI/Python, build portátil para Windows ([of][depthflow]) |

- **Saíram do mercado:** o Sora (app em 26/04/2026 e API em 24/09/2026) ([of][sora]) e o Veo 3.1 Preview na Gemini API, desligado em 22/10/2026 ([of][gvideo]). Qualquer plano antigo que cite esses dois está desatualizado.
- **Custo líquido de 180 a 300 s de movimento (est):** Omni 720p US$ 12,60–21,00 · Omni 1080p 18,70–31,20 · Kling 4.0 1080p 31–75. Multiplicar por 2 a 3 pelas refações.
- **Não há benchmark de consistência de estilo entre clipes.** O 2.3 vai ter que medir isso por conta própria. Sugestão: os mesmos keyframes em três trilhas, (a) DepthFlow, (b) Omni i2v com primeiro/último frame e (c) um modelo do topo via agregador (op).
- **Arquitetura híbrida:** 60–80% do tempo em 2.5D, motion graphics e Ken Burns, e 20–40% em i2v só nas cenas de ação. O diorama de papel já é feito em camadas e combina com parallax. O limite do 2.5D é que ele não gera ação, como um objeto que se transforma (op).

[omni]: https://aistudio.google.com/docs/omni
[gvideo]: https://aistudio.google.com/docs/video
[sora]: https://help.openai.com/en/articles/20001152-what-to-know-about-the-sora-discontinuation
[krea]: https://www.krea.ai/models/kling-4/api
[segmind]: https://blog.segmind.com/kling-4-0-api-on-segmind-text-image-reference-and-edit-with-real-costs/
[photut]: https://photutorial.com/kling-ai-review/
[aav]: https://artificialanalysis.ai/video/leaderboard/image-to-video
[runway]: https://runway.com/pricing
[oakgen]: https://oakgen.ai/blog/is-happywan-open-source
[decoder]: https://the-decoder.com/alibaba-launches-wan2-2-its-improved-open-source-video-generation-model/
[ltxnyu]: https://rits.shanghai.nyu.edu/ai/ltx-2-5-adds-native-multi-shot-video-and-a-diffusion-decoder/
[nvltx]: https://www.nvidia.com/pt-br/geforce/news/rtx-ai-video-generation-guide/
[gamesbeat]: https://gamesbeat.com/lightricks-open-sources-ltx-2-ai-audio-and-video-generation-model/
[depthflow]: https://pypi.org/project/depthflow/

---

### DaVinci AI (adicionado em 18/12/2026, a pedido do usuário)

- (of) Agregador de modelos de imagem, vídeo, voz e música da HubX (Izmir, Turquia). Tem servidor MCP em `https://mcp.davinci.ai/mcp`, com login OAuth e sem chave de API. Fontes: https://davinci.ai/mcp e https://davinci.ai/terms.
- (of) Preços em créditos por imagem, lidos no próprio conector em 18/12/2026. Exemplos em 1K: Nano Banana 3, 13; Flux 3, 17; Flux 2, 10; Flux 3 Klein, 3; Seedream 5.0 Flash, 10; GPT Image 2, 27. O plano do usuário roda 2 gerações por vez.
- (of) Licença: os termos dizem que a DaVinci não fica com a propriedade das imagens (11.5). Mas também dizem que o app é para uso "pessoal, de entretenimento e criativo", não para negócios, e que o uso comercial é por conta e risco do usuário (5.9). A página do MCP remete aos termos do plano.
- (op) Serve bem para testes de laboratório, porque compara muitos modelos numa conta só. Para a esteira de um canal monetizado, a cláusula 5.9 é uma trava: confirmar com o suporte antes de usar em produção, ou gerar pela API oficial do modelo escolhido.

### Remotion na prática (adicionado em 18/12/2026, a pedido do usuário)

- (of) A licença grátis vale para "um indivíduo, para uso pessoal ou comercial", e para equipes de até 3 pessoas. A FAQ responde "Yes" a "posso ganhar dinheiro com a licença grátis?". Também diz que, com ela, dá para automatizar "qualquer número de renders, local ou na nuvem". A cobrança de Automators só vale para quem não se enquadra na licença grátis. Fonte: https://www.remotion.dev/docs/license/faq.md (lida em 18/12/2026).
- (of) Na versão 5.0, ainda "upcoming" e sem data, freelancers e fundadores passam a contar no limite de pessoas, e quem é Automator passa a ter telemetria obrigatória. Quem não atualiza pode ficar na 4.0. Fonte: https://www.remotion.dev/docs/license/5-0-changes.md (18/12/2026).
- (of) As skills oficiais para agentes ficam em https://github.com/remotion-dev/skills (versão 4.0.550, lida em 18/12/2026). São 14, cobrindo criação, markup, render, legendas, efeitos e licença. Instala com `npx create-video@latest --skills` ou `npx remotion skills add`.
- (lab) Teste em `lab/2.3-movimento/remotion/`: vídeo de 15 s em 1920×1080 feito com 1 imagem do Mundo de nanquim e a narração oficial já gravada. A câmera, o tremor do traço ("line boil"), o calor, o brilho da resposta, as anotações a nanquim, o gancho, o marcador de nível, as legendas e o encerramento foram todos feitos por código. O render local levou cerca de 27 s (Remotion 4.0.550, Node 26). Custo: zero.
- (lab) Limites que o teste mostrou: (1) o código não mexe no que está dentro da imagem (a figura não anda, as vigas não esticam); para isso continua sendo preciso imagem para vídeo; (2) com uma imagem só, não existe paralaxe de verdade, porque frente e fundo não se separam; (3) a imagem em 1K (1344×756) fica mole quando o zoom passa de 1,5×. Para dar zoom, é preciso gerar em 2K.
- (lab) Segundo teste, um Short vertical de 30 s: o Whisper local do Remotion (`npx remotion whisper transcribe --language pt`, modelo small) deu os tempos de cada palavra em PT-BR, com cerca de 13 s de transcrição na RTX 2060, e serviu para a legenda palavra por palavra. A trilha e os efeitos sonoros sintetizados no ffmpeg funcionam como substitutos provisórios, mas soam simples. Ao renderizar só alguns quadros (`--frames`) com vários `<Audio>`, o render falhou com `EINVAL` na mistura de áudio; o contorno foi usar `--muted`. O MP4 sai pesado (151 MB em 30 s) por causa do ruído do traço que respira; recomprimido com CRF 27, ficou em 35 MB.
- (lab) Terceiro teste, o Short das formigas (~65 s, 14 quadros 2K): o Nano Banana 3 errou a pose de "formiga morta" (saiu de pé). Só acertou quando o prompt descreveu a pose ("de costas, barriga para cima, as seis patas encolhidas"), não o estado. Na cena "formiga carregando a morta", 1 de 2 imagens ficou ambígua (a carregada parecia viva) e saiu da edição. Na conferência visual (em tamanho cheio nos quadros com zoom forte), a anatomia saiu certa nos quadros usados: 3 partes, 6 patas no tórax, cintura e antenas com cotovelo. O amarelo do sinal químico funcionou feito por código, em `mix-blend-mode: multiply` sobre a imagem: o chão e a aura ficam amarelos e as formigas continuam escuras, sem máscara. O `remotion still` não aceita `--muted` (só avisa); stills não precisam dele.

### DepthFlow (adicionado em 19/12/2026)

- (of) Licença AGPL-3.0. O README diz "**Commercial** use is encouraged" e fala em "mass production with scripts". Versão 1.0.1 (25/08/2026), "Python >=3.10". Fontes: https://github.com/BrokenSource/DepthFlow e https://pypi.org/project/depthflow/ (lidas em 19/12/2026).
- (of) O estimador padrão é o Depth Anything V2. O Small é Apache-2.0 (https://huggingface.co/depth-anything/Depth-Anything-V2-Small); o Base é CC BY-NC 4.0 (https://huggingface.co/depth-anything/Depth-Anything-V2-Base). A documentação do DepthFlow diz que todos os modelos além do Small são CC BY-NC (https://depth.tremeschin.com/docs/estimators/). Lidas em 19/12/2026.
- (op) A AGPL não pesa sobre os vídeos renderizados. Ela só passa a importar se a esteira do OpenBot (D16) modificar o DepthFlow e distribuir ou servir a versão modificada. Revisar isso na fase 4.
- (lab) Teste em `lab/2.3-movimento/depthflow/`, com 3 quadros das formigas, 4 s em 1080×1920. Foi preciso um Python 3.12 isolado, porque no 3.15 faltam pacotes prontos para Windows (glcontext, numpy-quaternion). O DepthFlow grava cache no AppData por padrão, e o script redireciona isso para `env/`. Os mapas de profundidade saíram limpos mesmo no traço de nanquim, separando até patas e antenas finas. Cada clipe levou cerca de 30 s com a profundidade calculada na CPU (modelo carregado a cada execução) e cerca de 8 s com ela já em cache; o render roda na RTX 2060. A deformação foi mínima: só um leve fantasma nos pelos da ponta de uma antena e perto de uma mandíbula. As bordas não esticam, e a figura "você está aqui" fica com os pés presos ao chão. O uv registra o Python no Registro do Windows e cria um atalho em `~/.local/bin`, a menos que se use `--no-registry --no-bin`. Os dois foram removidos. Achado principal: um desenho por código fixo na tela (a trilha amarela) escorrega em relação às formigas da frente, porque o DepthFlow desloca cada plano numa velocidade. Desenhos presos a objetos precisam entrar na imagem antes do DepthFlow ou ficar em cenas sem parallax.

### PixVerse V7 (adicionado em 18/12/2026, a pedido do usuário)

| Item | O que foi encontrado |
|---|---|
| Lançamento | 15/12/2026; app, API e parceiros (of, [blog](https://pixverse.ai/en/blog/pixverse-unveils-v7)) |
| Recursos | 1 a 60 s (60 s em beta), até 2k, 16:9 e 9:16; imagem para vídeo segue a proporção da imagem. **Sem quadro inicial/final e sem extend** (o V6 tem) (of, [mapa de recursos](https://docs.platform.pixverse.ai/model-capability-map-2394982m0.md)) |
| Ranking | Imagem para vídeo: empatado no topo, Elo 1186; Kling 4.0 em 10º; Gemini Omni 1.2 Flash em 23º. Categoria animação: 1º com áudio (t, [Artificial Analysis](https://artificialanalysis.ai/video/leaderboard/image-to-video)) |
| Preço da API | 225 créditos = US$ 1; V7: 16 créditos/s em 720p (≈ US$ 0,071/s) e 32 em 1080p (≈ US$ 0,142/s). Uma cena de 5 s ≈ US$ 0,36 (720p) (of, [preços](https://docs.platform.pixverse.ai/pixverse-api-pricing-2394995m0.md)). Recarga mínima da API: "a partir de US$ 100" no app, não confirmado |
| App | Grátis só tem V6, com marca d'água e uso não comercial. Standard US$ 10/mês (até 720p); Pro US$ 30/mês (of, [planos](https://app.pixverse.ai/subscribe)) |
| Licença | App pago: "uso comercial irrestrito" dos modelos da PixVerse (of, [termos pagos §3.1.2](https://pixverse.ai/en/terms-of-paid-service)). **API: os termos se contradizem** (§5.3 libera uso comercial, §1.4 proíbe "atividades comerciais com fins lucrativos" sem autorização escrita) e exigem manter o identificador de IA (of, [termos da plataforma](https://pixverse.ai/en/pixverse-platform-terms-of-service)) |
| Empresa | Série C de US$ 439 mi em 07/2026, avaliação acima de US$ 2 bi (t, [TechCrunch](https://techcrunch.com/2026/07/13/video-generation-startup-pixverse-raises-439m-valuation-soars-past-2b/)). Lança versões em ritmo alto |

- (op) É o candidato mais forte para as poucas cenas de ação: mesmo preço do Omni em 720p e muito acima no ranking de imagem para vídeo. Antes de entrar na esteira: confirmação por escrito da licença da API, teste de quanto ele preserva o estilo das nossas ilustrações (2.3) e decidir entre V7 e V6 (o V6 tem quadro inicial/final, útil para emendar no 2.5D).
- (lab) Teste em 19/12/2026, pelo DaVinci AI (48 créditos, 3 s, 720p, 9:16, sem som), partindo do quadro q01b das formigas, em `lab/2.3-movimento/video-gerado/`. O prompt pedia câmera parada, a morta imóvel e a viva andando até tocá-la com as antenas. Resultado: a câmera ficou parada (o fundo quase não muda), a morta continuou de patas para cima e a viva andou e tocou a morta como pedido, sem patas a mais ou a menos visíveis. O contorno a nanquim se manteve, mas a formiga viva ficou um pouco mais brilhante e "renderizada" que o quadro original. Não apareceu amarelo. Sai em 720×1280 a 24 fps: ampliado para 1080×1920, perde um pouco dos pelos e da textura fina, o que é aceitável numa cena de 2 a 3 s. No fim, as antenas se misturam às patas erguidas da morta e a leitura fica menos clara. Foi uma tentativa só, então não mede a taxa de acerto do modelo.

## 3. Grafismos e texto animado

| Ferramenta | Como funciona | Licença | Custo | Automação | Riscos e lacunas |
|---|---|---|---|---|---|
| **HyperFrames CLI** (HeyGen) | Converte HTML/CSS/JS em MP4 com Chrome headless + FFmpeg. Saída determinística. Mais de 150 blocos prontos (lower thirds, legenda cinética, transições) ([of][hfdocs]) | Apache 2.0, sem taxa por render ([of][hfgh]). O output é do usuário, inclusive para uso comercial ([of][hfhelp]) | Render local grátis e ilimitado. Studio Pro a US$ 25/mês. Cloud render em "créditos por minuto", **sem tabela publicada**. 4K custa 1,5× ([of][hfprice], [of][hfcloud]) | CLI não interativa. `cloud render` usa chave de API e webhook. Requer Node 22.19+ e FFmpeg ([of][hfgh], [of][hfcloud]) | Lançado em 17/04/2026 ([t][hfdev]). **CLI no Windows não confirmada.** O cloud render exige mídia em URL pública não assinada ([of][hfcloud]). O README fala em 20 mil créditos grátis e o help center em 5 mil (conflito, ambos of) |
| **HyperFrames conector MCP** | Gera o vídeo dentro do chat | — | Free: 3 vídeos finais/mês no Claude (6 somando todos os assistentes), em 1080p ([of][hfprice]) | Mídia precisa estar em link HTTPS público ([of][hfhelp]) | Serve para protótipo, não para a esteira (op) |
| **Remotion** | Converte React em vídeo. Render local ou em Lambda. Pacote `@remotion/captions` com SRT e presets ([of][remcap]) | Grátis para até 3 pessoas. Company: Creators a US$ 25/assento/mês, Automators a US$ 0,01/render com mínimo de US$ 100/mês ([of][remprice]) | Lambda, 10 min em HD ≈ US$ 0,10 ([of][remlambda]) | Ecossistema maduro | O 5.0 ainda está "upcoming". Nele, freelancers e fundadores passam a contar como pessoas ([of][rem5]). As páginas de preço conflitam entre si |
| **Motion Canvas** | Biblioteca + editor | MIT ([of][mcgh]) | 0 | Render headless não confirmado ([of][mcgh]) | Não serve para a esteira (op) |
| **Revideo** | `renderVideo()` headless, render paralelo ([of][revgh]) | MIT | 0 | Sim | Mudou de organização. ~4,3 mil estrelas ([of][revgh]) |
| **Manim Community** | CLI de diagramas e equações ([of][manim]) | MIT | 0 | Sim | Em refatoração, sem aceitar recursos novos ([of][manim]). A estética pode destoar do canal (op) |
| **Blender + Python** | 2.5D/3D | O output é do usuário. A GPL vale só para o aplicativo ([of][blender]) | 0 | Sim, mas pesado | Curva alta para o agente (op) |
| **After Effects (aerender)** | CLI de render ([of][aerender]) | Licença por nó ambígua ([t][aecomm]) | Assinatura | Frágil para um agente (op) | — |

- **HyperFrames CLI e Remotion são os dois candidatos reais (op).** O HyperFrames usa HTML puro, que o Claude escreve bem, tem licença Apache 2.0 sem condição de tamanho de equipe e já traz blocos prontos. O Remotion é mais maduro, tem legendas nativas e Lambda testado, mas a licença depende do tamanho da equipe. Testar a mesma cena nos dois: pergunta na tela, marcador de nível, legenda palavra a palavra, em 9:16 e 16:9 (op).
- **O conector do HyperFrames no Claude é para protótipo.** A cota é pequena, a mídia tem que ser pública e o fluxo fica preso ao chat (op).
- **Um render de 10 min a 30 fps no Chrome headless captura cerca de 18 mil frames.** O tempo de render local no Windows não tem benchmark e precisa ser medido no 2.5 (est/op).

[hfdocs]: https://developers.heygen.com/docs/hyperframes-overview.md
[hfgh]: https://github.com/heygen-com/hyperframes
[hfhelp]: https://help.heygen.com/en/articles/15001510-hyperframes-x-heygen
[hfprice]: https://help.heygen.com/en/articles/19016846-hyperframes-plans-pricing-and-credits
[hfcloud]: https://hyperframes.heygen.com/deploy/cloud
[hfdev]: https://dev.to/andrew-ooo/hyperframes-review-heygens-html-to-video-for-ai-agents-170i
[remcap]: https://www.remotion.dev/docs/captions/
[remprice]: https://www.remotion.dev/docs/license/pricing.md
[remlambda]: https://www.remotion.dev/docs/lambda/cost-example
[rem5]: https://www.remotion.dev/docs/license/5-0-changes.md
[mcgh]: https://github.com/motion-canvas/motion-canvas
[revgh]: https://github.com/redotvideo/revideo
[manim]: https://github.com/ManimCommunity/manim
[blender]: https://www.blender.org/support/faq/
[aerender]: https://helpx.adobe.com/en/after-effects/using/automated-rendering-network-rendering.html
[aecomm]: https://community.adobe.com/t5/after-effects-discussions/licensing-requirement-to-run-aerender-as-background-job/m-p/14339769

---

## 4. Voz TTS em PT-BR

| Modelo | PT-BR | Elo ([t][aatts]) | Preço oficial | Custo de 10 min (est) | Licença e controle | Riscos |
|---|---|---|---|---|---|---|
| **Eleven v4** | Lista só `pt`, sem separar Brasil e Portugal. O Multilingual v2 separa os dois ([of][elmodels]) | 1340 | US$ 0,08 por mil caracteres ([of][elprice]) | ~0,72 | Planos pagos com licença comercial, **exceto "Beta Services"** ([of][elpub]). Até 100 mil caracteres por requisição, "preservação do locutor" ([of][elmodels]) | Free sem licença ([of][elpub]) |
| **Eleven v4 Turbo** | `pt` | 1344 | US$ 0,04 por mil caracteres | ~0,36 | Audio tags ([of][elmodels]) | — |
| **Fish Audio S3 Pro** (`s3-pro`) | Não verificado especificamente | 1343 | US$ 15/1M bytes UTF-8 ([of][fishapi]) | ~0,14 | Uso comercial só com voz própria e verificada, em plano pago (FAQ, [of][fishplan]). Dicionário de pronúncia ([of][fishapi]) | Concorrência de 5 requisições no PAYG ([of][fishapi]). A página do Free se contradiz ([of][fishplan]) |
| **Gemini 3.8 Flash TTS** | Aparece como "Portuguese", sem pt-BR separado ([of][gtts]) | 1286 | Saída: US$ 9/1M tokens até 31/12/2026 → **US$ 18 a partir de 01/01/2027**. Áudio a 25 tokens/s. Batch pela metade ([of][gprice]) | ~0,27 em 2027 (~0,14 em Batch) | Vozes de estúdio. **Vozes de voice design expiram:** TTL de 1 ano, e a chave stateless dura 7 dias ([of][gtts]). Drift com blocos de estilo longos ([of][gtts]) | O free tier usa os dados para treino ([of][gprice]) |
| **Qwen-Audio-3.1-TTS-Plus** | Não verificado | 1357 | 19,31/1M caracteres ([t][aatts]) | ~0,17 | Não verificada | — |
| **Cartesia Sonic 3.6** | 44 idiomas ([t][stork]) | 1296 | Pro: US$ 5 por 100 mil créditos ([of][cartesia]) | ~0,45–0,59 | O Pro tem licença comercial ([of][cartesia]) | Concorrência de 3 no Pro ([of][cartesia]) |
| **OpenAI** tts-1, tts-1-hd, gpt-4o-mini-tts | — | — | — | — | **Desligados em 06/01/2027.** O substituto é Realtime ([of][oaidep]) | Fora |

- **A arena da AA não tem filtro de português** ([t][aatts]). Ela serve para pré-filtrar, não para decidir. Quem decide é o teste cego do 2.1. Finalistas sugeridos: Eleven v4 (ou v4 Turbo), Gemini 3.8 Flash TTS e Fish S3 Pro, com o Qwen como quarto opcional se tiver PT-BR e licença (op).
- **Encerrados em 12 meses:** Hume Octave (13/11/2026, [t][stork]), PlayHT ([t, arquivo][playht]) e LMNT ([of][lmnt]). Entre os abertos, o Kokoro (Apache 2.0) lista pt-BR, mas não clona voz ([t][bitdoze]). Uma fonte diz que o Chatterbox virou "pesquisa aposentada" ([t][andrewooo]).
- **O preço não decide: no máximo US$ 0,72 por 10 min** (est). O que decide é a qualidade em PT-BR, a estabilidade em 10 min e a solidez do fornecedor (op).
- **Para a voz nunca mudar:** fixar ID da voz + versão do modelo + parâmetros numa config versionada. Normalizar o texto antes da síntese (siglas, números), o que funciona em qualquer fornecedor. Guardar desde o dia 1 uma biblioteca de áudio de referência, depois de verificar se os termos permitem usá-la para recriar a voz (op).

[aatts]: https://artificialanalysis.ai/text-to-speech/leaderboard
[elmodels]: https://elevenlabs.io/docs/overview/models
[elprice]: https://elevenlabs.io/pricing/api
[elpub]: https://elevenlabs.io/docs/help-center/legal/can-i-publish-the-content-i-generate-on-the-platform
[fishapi]: https://docs.fish.audio/developer-guide/models-pricing/pricing-and-rate-limits
[fishplan]: https://fish.audio/plan/
[gtts]: https://aistudio.google.com/docs/speech-generation
[stork]: https://www.stork.ai/blog/playht-alternatives-2026
[cartesia]: https://cartesia.ai/pricing
[oaidep]: https://developers.openai.com/api/docs/deprecations
[playht]: https://web.archive.org/web/20260106201747/https://play.ht/
[lmnt]: https://lmnt.com/
[bitdoze]: https://www.bitdoze.com/md/best-open-source-tts.md
[andrewooo]: https://andrew.ooo/answers/best-open-source-text-to-speech-models-2026/

---

## 5. Legendas

| Opção | Função | Preço | PT-BR e notas |
|---|---|---|---|
| **Alinhamento forçado ElevenLabs** | Recebe texto + áudio e devolve o tempo de cada palavra e caractere ([of][elalign]) | Mesma taxa do STT (Scribe v2 a US$ 0,20/h) ([of][elprice]) | Limites: 3 GB e 10 h por arquivo ([of][elalign]) |
| **WhisperX** (local) | Transcrição + alinhamento wav2vec2 ([of][wxgh]) | 0 | **Tem modelo de alinhamento `pt`** ([of][wxalign]). BSD-2, menos de 8 GB de VRAM, CUDA 12.8 no Windows. O README não confirma alinhar a partir do roteiro |
| **faster-whisper** (local) | STT com timestamp por palavra ([of][fwgh]) | 0 | MIT. No Windows, as bibliotecas NVIDIA vêm do pacote Purfview ([of][fwgh]) |
| **Scribe v2** (ElevenLabs) | STT | US$ 0,20/h ([of][elprice]) | O fornecedor alega WER de 3,1% em PT no FLEURS ([of][elstt]). A Soniox contesta ([t][soniox]) |
| **Deepgram Nova-3 / AssemblyAI** | STT | ~US$ 0,31/h / US$ 0,15–0,21/h ([t][dg], [t][aai2]) | Sem WER independente em PT-BR |
| **OpenAI whisper-1** | STT | US$ 0,36/h ([t][devdig]) | Desligamento em 26/02/2027 segundo terceiros, sem confirmação oficial ([t][devdig]) |
| **Remotion captions / bloco do HyperFrames** | Legenda queimada animada | 0 | O Remotion importa e exporta SRT ([of][remcap]) |

- **Com narração TTS, não é preciso transcrever:** basta alinhar o roteiro exato ao áudio. O resultado gera o SRT para as plataformas e os dados da legenda queimada palavra a palavra. Isso evita erros em nomes próprios e termos técnicos (op). Custo: ~US$ 0,03 por 10 min, ou 0 rodando local (est).
- O STT fica como controle de qualidade: comparar a transcrição com o roteiro para pegar falhas do TTS (op).
- (of) A API de voz da ElevenLabs tem `POST /v1/text-to-speech/{voice_id}/with-timestamps`, que devolve o áudio e o tempo de cada caractere (`alignment` e `normalized_alignment`) na mesma chamada. A página não fala de custo extra nem lista os modelos aceitos além de exigir um modelo de TTS. Fonte: https://elevenlabs.io/docs/api-reference/text-to-speech/convert-with-timestamps (lida em 19/12/2026).
- (of) O WhisperX usa para português o modelo de alinhamento `jonatasgrosman/wav2vec2-large-xlsr-53-portuguese`, Apache-2.0 (https://huggingface.co/jonatasgrosman/wav2vec2-large-xlsr-53-portuguese); o WhisperX é BSD-2-Clause (https://github.com/m-bain/whisperX; padrão em https://raw.githubusercontent.com/m-bain/whisperX/main/whisperx/alignment.py). Lidos em 19/12/2026.
- (lab) Teste na 2.4 (19/12/2026, `lab/2.4-legenda/`), com o Whisper local do Remotion (`npx remotion whisper transcribe --language pt`) e só áudios já gerados. **Short das formigas (63 s, 172 palavras):** 5 trechos diferentes do roteiro ("10" e "40" em algarismos, "vem" sem acento, "formiga argentina" sem hífen), corrigidos à mão naquele Short; mesmo assim, 15 palavras ficaram com pontuação ou maiúscula diferentes do roteiro. **Narração longa da 2.1 (7,9 min, 1.385 palavras):** 3 min 27 s de transcrição na RTX 2060 e 19 trechos diferentes. Entre eles: uma frase de 13 palavras **repetida** (alucinação, apareceria duas vezes na legenda), nomes e grafias errados ("Raylake" no lugar de Rayleigh, "cumprido", "assinzentado", "Mível 3") e "pra" virando "para". Os tempos não derivam ao longo dos 8 min (a última palavra termina em 473,5 s, com o áudio em 473,6 s), mas o fim da palavra costuma se esticar pela pausa seguinte (45 das 115 pausas acima de 0,35 s ficaram cobertas pela palavra anterior). Conclusão: a transcrição sozinha não serve como legenda; o texto tem de vir do roteiro.
- (lab) Opção (a), roteiro encaixado nos tempos do Whisper (`lab/2.4-legenda/alinhar.py`, só biblioteca padrão), em 19/12/2026. **Short das formigas:** saíram as 172 palavras com o texto exato do roteiro e os mesmos tempos da versão corrigida à mão, sem trabalho manual. **Narração longa:** 1.385 palavras; descartou as 15 palavras repetidas pelo Whisper; nenhuma palavra sobreposta e nenhuma acima de 1,5 s; SRT com 154 blocos, todos dentro de 2 linhas de 42 caracteres. O Whisper cola cerca de 20 palavras curtas ("que", "e") na vizinha, com menos de 80 ms; o alinhador dá pelo menos 0,1 s a cada uma, ocupando a pausa ao lado ou tempo da vizinha mais longa (no Short das formigas, isso mexeu em 5 palavras, no máximo 80 ms). Os fins de palavra esticados pela pausa seguinte continuam (até 1,5 s): não pesam no SRT e, nos Shorts, dão o mesmo destaque prolongado do Short aprovado. Limite: um bloco ainda quebra no meio da frase quando não há vírgula ("…preferem / o azul."). Um alinhador forçado (WhisperX ou o da ElevenLabs) ou os tempos que a ElevenLabs devolve junto com a narração dariam tempos mais precisos.
- **A máquina tem Python 3.15.** O torch e o ctranslate2 costumam demorar a suportar versões novas, então WhisperX e faster-whisper devem precisar de um venv separado em 3.11/3.12. Isso não foi verificado (op).

### Áreas seguras e arquivos de legenda por plataforma (pesquisado em 19/12/2026, plataformas da D41)

| Plataforma | Área segura no 9:16 (1080×1920) | Arquivo de legenda |
|---|---|---|
| **Instagram Reels** | (of) 14% em cima, 35% embaixo e 6% de cada lado livres de texto e logo; em 1080×1920, cerca de 269, 672 e 65 px (a conta em px é nossa). É a orientação de **anúncios** no Reels; não há guia oficial para post orgânico. [Meta Ads Guide](https://www.facebook.com/business/ads-guide/update/video/instagram-reels) | (of) A API de publicação não tem campo de arquivo de legenda, só o texto do post. [Content Publishing](https://developers.facebook.com/docs/instagram-platform/content-publishing). O app não foi verificado (a central de ajuda não abre por leitura automática) |
| **YouTube Shorts** | (of) O molde oficial do Google, "YouTube | Vertical Video Ads Safe Zone", 1080×1920: 288 px em cima, 672 embaixo, 48 à esquerda e 192 à direita (lido na imagem do PDF [ytadsafezones.pdf](https://services.google.com/fh/files/helpcenter/ytadsafezones.pdf)). É orientação de **anúncios**; não achamos regra para o Shorts orgânico. (of) O editor do Shorts mostra linhas brancas quando um texto fica perto demais da borda ([ajuda](https://support.google.com/youtube/answer/16215842)) | (of) O YouTube aceita SRT ("só versões básicas", UTF-8, sem estilo) ([formatos](https://support.google.com/youtube/answer/2734698)). Pela API, `captions.insert` custa 400 das 10 mil unidades diárias de cota ([cota](https://developers.google.com/youtube/v3/determine_quota_cost)). As páginas não dizem se vale para Shorts |
| **TikTok** | (of) Só em arquivos .zip das páginas de anúncio, que não baixamos; o tamanho depende do comprimento da legenda do post ([TopView](https://ads.tiktok.com/help/article/tiktok-reservation-topview), [In-Feed](https://ads.tiktok.com/help/article/video-ads-specifications)). (t) Terceiros citam de 108 a 288 px em cima e 310 a 320 px embaixo, com 120 px à direita ([Ignite](https://www.ignitesocialmedia.com/?p=57511), [Adaptly](https://adaptlypost.com/blog/social-media-safe-zones-2027-complete-guide)) | (of) A API de publicação direta não tem campo de legenda, só título e opções do post ([Direct Post](https://developers.tiktok.com/doc/content-posting-api-reference-direct-post)). A central de ajuda não abriu. Sem arquivo de legenda confirmado |
| **YouTube longo (16:9)** | Não pesquisado a fundo: o player some com os controles e não há botões sobre a imagem | SRT aceito (acima) |
| **TikTok longo (16:9)** | (of) Nas páginas de anúncio, o horizontal 16:9 é aceito (mínimo 960×540), mas não recomendado; não há regra oficial sobre a tela cheia horizontal no feed orgânico | Sem arquivo de legenda confirmado (acima) |

- (op) **Zona segura conservadora para os Shorts, válida nas três plataformas ao mesmo tempo:** texto importante dentro de x 65–888 e y 288–1248 (a união das margens mais restritas acima). As margens vêm de anúncios: embaixo, o anúncio tem botão de ação, e o post orgânico só tem a descrição e o nome do perfil, então os 672 px de baixo devem sobrar. A margem da direita (coluna de botões) vale também no orgânico. Conferir a de baixo com capturas de tela reais de cada aplicativo.
- (of) TikTok: o criador liga as legendas automáticas na tela de edição, depois de gravar ou enviar o vídeo, e pode corrigir o texto ([newsroom](https://newsroom.tiktok.com/en-us/introducing-auto-captions)); a página é antiga. Como a API de publicação não tem esse campo, uma esteira automática não liga a legenda sozinha.
- (lab) Antes e depois em `lab/2.4-legenda/saida/legenda-opcoes.png` (props `capTop` e `capLargura` no `FormigasShort`, sem mudar o Short aprovado). Achado: estreitar a legenda para 700 px faz a frase quebrar em 2 linhas e descer; subir a legenda até caber na zona coloca o texto em cima da formiga. A solução é de composição: o quadro gerado precisa reservar uma faixa sem assunto para a legenda. Com essa zona sobre o Short das formigas (`lab/2.4-legenda/saida/zonas-formigas.png`), a legenda (topo em y 1180, até cerca de y 1390, e largura de até 940 px) fica com a parte de baixo fora da zona e pode passar por baixo dos botões da direita.

[elalign]: https://elevenlabs.io/docs/overview/capabilities/forced-alignment
[wxgh]: https://github.com/m-bain/whisperX
[wxalign]: https://raw.githubusercontent.com/m-bain/whisperX/main/whisperx/alignment.py
[fwgh]: https://github.com/SYSTRAN/faster-whisper
[elstt]: https://elevenlabs.io/speech-to-text/portuguese
[soniox]: https://soniox.com/compare-stt/soniox-vs-elevenlabs/portuguese
[dg]: https://convertaudiototext.com/blog/deepgram-nova-3-explained
[aai2]: https://assemblyai.com/blog/speech-to-text-api-pricing
[devdig]: https://www.developersdigest.tech/models/speech/openai

---

## 6. Montagem e render

| Opção | Custo por 10 min | Automação | Licença e riscos |
|---|---|---|---|
| **HyperFrames CLI local** | 0 ([of][hfhelp]) | Script com Node e FFmpeg | Ver camada 3 |
| **Remotion local / Lambda** | 0 / ~US$ 0,10 ([of][remlambda]) | Script | Licença conforme o tamanho da equipe |
| **ffmpeg direto** | 0 | Concatenar, mixar, queimar legenda, encode final | Base comum de qualquer arquitetura (op) |
| **MoviePy 2.x** | 0 | Python | A última versão encontrada é a 2.2.1, de 21/05/2025. O projeto pede mantenedores ([of][moviepy]) |
| **Shotstack** | US$ 2–3 (0,20–0,30/min) ([of][shotstack]) | API JSON | O template limita o design (op) |
| **Creatomate / JSON2Video** | ~37 créditos/min em 1080p30 ([t][creato]) / planos conflitantes ([of][j2v]) | API | Preços conflitantes entre as fontes |
| **DaVinci Resolve Free** | — | O Python externo saiu do Free na versão 21.1 ([t][puget]) | Não serve (op) |
| **CapCut** | — | Sem API oficial. Os termos proibiriam scripts automatizados ([t][wfcapcut]) | Não serve (op) |

- **O render custa de US$ 0 a cerca de US$ 3 por vídeo.** O que decide é a qualidade visual, a facilidade para o agente e a robustez (est/op).
- **Usar formatos abertos entre as etapas** (WAV, JSON de palavras, SRT, HTML/CSS) mantém cada camada trocável. Se a HeyGen mudar algo, o fork Apache 2.0 continua utilizável (op).

[moviepy]: https://pypi.org/project/moviepy
[shotstack]: https://www.shotstack.io/pricing
[creato]: https://www.wireflow.ai/blog/creatomate-pricing
[j2v]: https://json2video.com/docs/v2/reference/credits/plans.md
[puget]: https://www.pugetsystems.com/?p=49790
[wfcapcut]: https://www.wireflow.ai/blog/capcut-api

---

## 7. Trilha e efeitos com licença comercial

| Fonte | Licença para YouTube + TikTok | Download / API | Preço | Riscos |
|---|---|---|---|---|
| **Biblioteca de Áudio do YouTube** | Não recebe claim do Content ID. Faixa CC exige crédito na descrição ([of][ytal]). **O uso fora do YouTube não é tratado**, e as fontes secundárias divergem ([t][licorg]) | Só dentro do Studio, com um prompt manual por download ([of][ytal]). API não encontrada | Grátis | Não encaixa na esteira multiplataforma (op) |
| **TikTok CML** | Pré-liberada, 1 milhão de faixas. Empresas devem usá-la ([of][tkcml]) | Via API só em Direct Post, com o escopo `discovery.cml.read` ([of][tkapi]) | Grátis | Prende a música ao TikTok e não entra na trilha mixada (op) |
| **ElevenLabs Music + SFX** | Todo uso comercial online e offline, exceto filme, TV, rádio e games. O output é do usuário (termos de 09/10/2026, [of][elmusic]) | **API: o FAQ diz que exige o Pro, mas a página da Music API cita um Self-Serve PAYG** (conflito, [of][elpricing], [of][elmapi]) | Creator US$ 22, Pro US$ 99. ~900 créditos por minuto de música e ~200 por SFX ([of][elpricing]) | "Music library creation" é proibida até o plano Business ([of][elmusic]). Não está claro se um banco próprio de stingers conta |
| **Suno** | Os planos pagos cedem os direitos, sem garantia de copyright, e só valem para downloads por canal aprovado ([of][sunotos]) | Sem API oficial encontrada. 20 downloads/mês no Pro ([of][sunoprice]) | Pro US$ 8/mês no anual ([of][sunoprice]) | Sem acordo público com UMG e Sony ([t][dynamoi]) |
| **Udio** | — | Downloads desligados desde 29–30/10/2025 ([t][mbwudio]) | — | Não usar (op) |
| **Stable Audio 3.0** (Small, Medium e Small SFX abertos) | Treinado com dados licenciados. O output é do usuário e o uso comercial é grátis abaixo de US$ 1 mi de receita ([of][sa3]) | Pesos locais. O Large é via API ([of][sa3]) | 0 local | Qualidade ainda não testada (op) |
| **Google Lyria 3 / 3.5** | Uso comercial permitido no Vertex, em preview ([of][lyria]). SynthID em todo output ([of][lyriasid]) | API | ~US$ 0,03–0,08 por faixa, com fontes conflitantes ([t][pika]) | Indenização não confirmada ([t][invlyria]) |
| **Epidemic Sound Creator** | 1 canal monetizado por plataforma. **Só fica liberado o que foi publicado durante a assinatura** ([of][epid]) | Downloads ilimitados. API não verificada | ~US$ 9,99/mês no anual ([t][actp]) | Se cancelar, o que for publicado depois perde a cobertura ([of][epid]) |
| **Pixabay / Zapsplat / Freesound** | Pixabay grátis e sem atribuição ([of][pixa]). Zapsplat aceita vídeo monetizado ([of][zap]). Freesound tem licença por som ([t][fsforum]) | Manual | 0 ou baixo | Sem processo de liberação de claims (op) |

- **Para a esteira:** ElevenLabs Music/SFX via API ou Stable Audio 3.0 local. Suno só para gerar à mão poucas faixas, como o sting (op).
- **Banco próprio pequeno e já testado:** tema, sting "Como assim?!" e 3 a 5 trilhas, com um manifesto de licença por arquivo (fornecedor, plano, data, ID, prompt, texto da licença). Isso viabiliza contestar claims rápido (op).
- **Os casos de 2026 mostram claims indevidos e contestações rejeitadas** ([t][techspot], [t][mbwfolk]). A defesa é documental. Nunca registrar as próprias faixas em distribuidoras com Content ID, e fazer um upload-teste não listado antes de usar uma faixa em escala (op).

[ytal]: https://support.google.com/youtube/answer/3376882?hl=en
[licorg]: https://www.licenseorg.com/guide/music-audio/youtube-audio-library
[tkcml]: https://ads.tiktok.com/help/article/commercial-music-library
[tkapi]: https://developers.tiktok.com/doc/content-posting-api-add-music
[elmusic]: https://elevenlabs.io/eleven-music-model-specific-terms
[elpricing]: https://elevenlabs.io/pricing
[elmapi]: https://elevenlabs.io/it/music-api
[sunotos]: https://suno.com/terms
[sunoprice]: https://suno.com/pricing
[dynamoi]: https://dynamoi.com/learn/ai-music-distribution/suno-vs-udio-for-commercial-distribution
[mbwudio]: https://www.musicbusinessworldwide.com/universal-music-settles-udio-lawsuit-strikes-deal-for-licensed-ai-music-platform
[sa3]: https://stability.ai/news-updates/meet-stable-audio-3-the-model-family-built-for-artistic-experimentation-with-open-weight-models
[lyria]: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/lyria/lyria-3
[lyriasid]: https://blog.google/innovation-and-ai/technology/developers-tools/lyria-3-developers/
[pika]: https://dev.pika.art/models/google/lyria-3/text-to-audio/pricing
[invlyria]: https://invideo.io/blog/lyria-ai-music-generator/
[epid]: https://www.epidemicsound.com/our-plans/creator-plan/
[actp]: https://www.activepieces.com/blog/epidemic-sound-pricing-plans-and-costs-2026-guide.md
[pixa]: https://pixabay.com/service/license-summary/
[zap]: https://www.zapsplat.com/faq-category/license-and-usage/
[fsforum]: https://freesound.org/forum/legal-help-and-attribution-questions/43120/?page=1
[techspot]: https://www.techspot.com/community/topics/ai-music-company-claims-copyright-over-musicians-own-recording-gets-her-youtube-video-removed.299488/
[mbwfolk]: https://musicbusinessworldwide.com/a-folk-musician-had-her-voice-cloned-by-ai-and-her-recordings-claimed-by-a-copyright-troll-welcome-to-2026

---

## Pilhas candidatas (para os testes 2.1–2.3)

As três pilhas são propostas para teste (op), não recomendações finais.

| Camada | A · Qualidade máxima | B · Melhor custo | C · Código primeiro |
|---|---|---|---|
| Imagem | GPT Image 2.6 Sunburst (referências + edição). Reserva: Nano Banana 3 | Nano Banana 3 em 2K, Batch, referências de estilo | FLUX 3.1 via API, ou checkpoint Apache 2.0 local + LoRA (se a GPU tiver 16 GB ou mais) |
| Movimento | 30–50% em i2v: topo do ranking via agregador (Kling 4.0 / HappyWan) + Omni 1.2 Flash | ~20% em i2v com Omni 1.2 Flash 720p. O resto em DepthFlow 2.5D | 0–10% em i2v (Wan 2.2 local ou Omni). O resto em DepthFlow + grafismos |
| Grafismos | Remotion ou HyperFrames CLI | HyperFrames CLI ou Remotion | HyperFrames CLI ou Remotion (+ Manim para diagramas) |
| Voz | Eleven v4 | Gemini 3.8 Flash TTS (Batch) ou Fish S3 Pro | Fish S3 Pro (Kokoro local como reserva) |
| Legendas | Alinhamento forçado ElevenLabs | Alinhamento ElevenLabs ou WhisperX | WhisperX local |
| Montagem | Remotion (local ou Lambda) + ffmpeg | Local + ffmpeg | Local + ffmpeg |
| Trilha e SFX | ElevenLabs Music + SFX via API | Banco próprio (Stable Audio 3.0 local ou ElevenLabs Creator à mão) | Stable Audio 3.0 local + banco próprio |

**Custo estimado por vídeo de 10 min, com refação (est):**

| Item | A | B | C |
|---|---|---|---|
| Imagem | 80 × 0,211 × 1,75 ≈ **29,50** | 80 × 0,0252 (2K Batch) × 1,75 ≈ **3,53** (sem Batch ≈ 7,06) | Local = 0, ou FLUX 3.1 Quality 2K: 80 × 0,06 × 1,75 ≈ **8,40** |
| Movimento | 180–300 s × 0,17–0,25 × 2–3 ≈ **61–225** | 120 s × 0,07 × 2–3 ≈ **16,80–25,20** | 0–60 s: Wan local = 0 (~1,8 h de GPU por 60 s numa 4090, sem refação), ou Omni 60 × 0,07 × 2–3 ≈ **8,40–12,60** |
| Voz | 0,72 × 1,5–3 ≈ **1,08–2,16** | 0,27 × 1,5–3 ≈ **0,41–0,81** (Fish: 0,21–0,42) | 0,14 × 1,5–3 ≈ **0,21–0,42** |
| Legenda + render | ~0,03–0,13 | ~0–0,03 | 0 |
| **Total por vídeo** | **≈ US$ 92–257** | **≈ US$ 21–33** | **≈ US$ 0,2–21** |
| Custos fixos/mês | ElevenLabs Pro US$ 99 (se a Music API exigir) + plano de vídeo + Remotion (0 ou US$ 25/assento) | ElevenLabs Creator US$ 22 (opcional) | ~0 (Remotion, se 4 pessoas ou mais) |
| Ordem de grandeza/mês no ritmo da D12* | ~US$ 2.300–6.400 | ~US$ 525–825 | ~US$ 5–525 |

\* Conta da última linha (est): 15 longos/mês (D12 prevê 3 a 4 por semana) mais 60 curtos/mês (2 por dia), com cada curto custando cerca de 1/6 de um longo. Pela D21, esse ritmo só começa depois que a esteira for aprovada.

**Riscos principais:**
- **A:** a licença comercial dos i2v fechados não foi verificada (os termos do Kling conflitam e os do Omni não foram lidos). O custo e a variância são altos. O GPT Image não tem seed documentado. A pilha depende de mais fornecedores, e a disponibilidade de APIs chinesas no Brasil não foi pesquisada.
- **B:** a licença do Omni não foi verificada, e o ID do modelo já mudou de 1.1 para 1.2 em meses. O preço do Gemini TTS dobra em 01/01/2027. SynthID e C2PA vêm em toda imagem. O Nano Banana 3 tem 10 dias de vida. O 2.5D tem menos "vida" que o i2v.
- **C:** depende da GPU, que não sabemos qual é. Exige manutenção (ComfyUI, drivers). A qualidade local fica abaixo do topo. Menos movimento pode pesar na retenção (op). O desconto do FLUX 3.1 acaba em 31/12. A Fish é um fornecedor menor, com concorrência de 5 requisições.

---

## Riscos de fornecedor

| Evento | Data | Fonte |
|---|---|---|
| Sora: app encerrado / API encerrada | 26/04/2026 / 24/09/2026 | [of][sora] |
| Veo 3.1 Preview desligado na Gemini API. A migração para o Omni exige a Interactions API | 22/10/2026 | [of][gvideo]; reescrita: [t][aiide] |
| `gemini-omni-1.1-flash` descontinuado e roteado para o 1.2 | 2026 | [of][omni] |
| Fish `s1` aposentado e cobrado como `s3-pro` | 31/12/2026 | [of][fishapi] |
| Gemini 3.8 Flash TTS: saída de US$ 9 para US$ 18/1M tokens | 01/01/2027 | [of][gprice] |
| TTS da OpenAI (tts-1, tts-1-hd, gpt-4o-mini-tts) desligado | 06/01/2027 | [of][oaidep] |
| whisper-1 desligado (não confirmado oficialmente) | 26/02/2027 | [t][devdig] |
| `gemini-2.5-flash-image` desligado | 15/03/2027 | [of][gprice] |
| Hume Octave / PlayHT / LMNT encerrados | 11/2026 / 2026 / — | [t][stork], [t, arquivo][playht], [of][lmnt] |
| Midjourney sem API oficial. Udio sem downloads | — / desde 10/2025 | [t][unif], [t][mbwudio] |
| Remotion 5.0 com regra de pessoas mais estrita | sem data | [of][rem5] |

**Mitigação (op):**
- **Fixar o ID exato de cada modelo** numa config versionada (por exemplo `gemini-nano-banana-3`, `gpt-image-2.6-sunburst`, `gemini-omni-1.2-flash`, e voz + modelo de TTS) e acompanhar as páginas de deprecations.
- **Bíblia de estilo independente de fornecedor:** referências aprovadas, keyframes estáticos sempre guardados e LoRA num checkpoint Apache 2.0. É isso que permite recriar o look em outro modelo.
- **Camada trocável:** um adaptador por fornecedor, ou um agregador, com formatos abertos entre as etapas. Ter dois fornecedores validados nas camadas críticas (imagem e voz).
- **Plano B local e 2.5D:** DepthFlow + Wan 2.2/LTX + Kokoro + Stable Audio 3.0 + WhisperX rodam sem fornecedor externo, se a GPU permitir.

[aiide]: https://aiidelist.com/blog/veo-3-1-preview-api-shutdown-omni-flash-migration

---

## Impacto nas regras já aprovadas (só sinalização; nada foi alterado)

**(a) Conformidade: "Música só da Biblioteca de Áudio do YouTube ou de um gerador com licença comercial paga".**
- A Biblioteca só existe dentro do Studio, com um prompt manual por download e sem API conhecida ([of][ytal]). A licença padrão não trata do uso fora do YouTube, e as fontes divergem ([t][licorg]). **Não encaixa numa esteira automatizada para YouTube + TikTok.**
- Na prática sobra a segunda metade da regra (gerador pago). Vale avaliar se a regra deve incluir bibliotecas com licença multiplataforma (Epidemic) e modelos abertos com licença comercial (Stable Audio 3.0), que hoje ficam de fora pelo texto (op).

**(b) D10, candidatas de voz.**
- **A OpenAI sai:** o TTS é desligado em 06/01/2027 ([of][oaidep]).
- **A Fish S3 Pro subiu:** empata com o Eleven v4 na arena (1343 contra 1340) custando ~1/5 ([t][aatts]).
- **O Gemini 3.8 Flash TTS dobra de preço** em 01/01/2027 e continua barato (~US$ 0,27 por 10 min) ([of][gprice]).
- **O Eleven v4 lista só `pt`** ([of][elmodels]). O sotaque brasileiro precisa ser confirmado no 2.1.
- **O Gemini conflita com "voz que nunca muda":** as vozes criadas por voice design expiram em 1 ano, e a chave stateless em 7 dias ([of][gtts]). Usar voz de estúdio pré-pronta.

**(c) Outros pontos.**
- **Conformidade, Fish Free:** a regra diz "sem licença comercial", o que bate com o FAQ. A lista de recursos do plano diz o contrário ([of][fishplan]). A regra atual é a leitura conservadora e pode ficar como está.
- **Conformidade, modelos abertos de TTS:** o status "não comercial" de XTTS v2 e F5-TTS não foi reverificado. O Chatterbox teria virado "pesquisa aposentada" ([t][andrewooo]).
- **Conformidade, rótulo de IA só para conteúdo realista:** o SynthID + C2PA do Nano Banana 3 ([of][nb3]) e o SynthID do Lyria ([of][lyriasid]) podem disparar rótulos automáticos nas plataformas. Verificar.
- **D3 × termos da Gemini API** (exige 18+ e proíbe cliente voltado a menores, [of][gterms]): a esteira é uso interno de um adulto, mas os vídeos alcançam adolescentes. Provavelmente é compatível (op). Confirmar na leitura dos termos.
- **D18 (o teste de 30 s decide entre diorama e neon):** com 2.5D a consistência é garantida por construção, e o parallax combina com camadas de papel. O 2.3 precisa definir se mede i2v, 2.5D ou o híbrido, senão o critério muda de sentido (op).
- **DNA, som-marca "Como assim?!":** deve ser áudio próprio com licença paga. A proibição de "music library creation" da ElevenLabs até o Business pode alcançar um banco de stingers ([of][elmusic]).
- **D27 (Kwai depois):** o Epidemic Creator cobre 1 canal por plataforma. Não verifiquei se o Kwai entra ([of][epid]).
- **Conformidade, "fontes de letra só com licença comercial":** a regra vale também para os templates HTML/React de grafismos. Registrar a licença de cada fonte (op).
- **`pesquisa/tts.md`:** os preços de novembro/2026 estão desatualizados (Gemini em 2027, Fish `drama-3` a US$ 50) ([of][gprice], [of][fishapi]).
- **Ambiente (CLAUDE.md, Python 3.15):** WhisperX e faster-whisper devem precisar de um venv 3.11/3.12 (op).

---

## Licença da Fish Audio (verificada em 18/12/2026)

- (of) O plano Plus ou superior traz "Commercial use allowed". O plano Free se contradiz: a lista de recursos diz uma coisa e o FAQ diz que o uso é só pessoal ([plan](https://fish.audio/plan/)).
- (of) O FAQ diz que assinantes premium podem usar comercialmente "vozes verificadas que você possui". Pela documentação, "verificada" corresponde ao clone profissional com prova de propriedade ou de consentimento ([PVC](https://docs.fish.audio/overview/platform/create-voice/professional-voice-clone.md)). Nenhuma página diz que uma voz de Voice Design conta como sua ([Voice Design](https://docs.fish.audio/overview/platform/create-voice/voice-design.md)).
- (of) Não há regra explícita para o uso comercial das vozes da biblioteca ou das vozes padrão. Os termos proíbem explorar conteúdo de terceiros sem consentimento ([terms](https://fish.audio/terms/), versão de 18/08/2024).
- (of) A página de preços da API não diz se o crédito pré-pago dá direito comercial ([pricing](https://docs.fish.audio/developer-guide/models-pricing/pricing-and-rate-limits)).
- (of) Os termos permitem que a Fish use o conteúdo para treinar os modelos dela, não exigem crédito e incentivam declarar o uso de IA.
- (op) A Fish pode entrar no teste cego. Para virar a voz oficial, precisa de uma confirmação por escrito do suporte.

## Perguntas para o usuário

> **Respostas (18/12/2026):** o PC tem uma RTX 2060 de 6 GB, 16 GB de RAM e um i7. Com isso, gerar imagem e vídeo localmente (Z-Image, FLUX local, Wan, LTX) fica fora. DepthFlow, WhisperX e Stable Audio Small ainda precisam ser testados nos 6 GB (2.3). Orçamento: começar gastando pouco e subir conforme a receita entrar, sem um teto em número. A pilha enxuta foi aprovada para os testes (D30). O tamanho da equipe ficou para a 2.5, porque só importa se o Remotion vencer.

1. **Qual é a GPU do PC (modelo e VRAM)?** Isso decide as opções locais: Z-Image precisa de ~16 GB, Wan 2.2 e LTX ficam no limite em 24 GB, e WhisperX usa menos de 8 GB.
2. **Quantas pessoas vão operar o canal**, contando freelancers, parceiros e sócios? O Remotion é grátis até 3 pessoas, e no 5.0 os freelancers passam a contar.
3. **Existe um teto mensal para ferramentas?** Ele decide entre as pilhas A, B e C (ordens de grandeza acima).

## Lacunas

- Termos oficiais de licença comercial dos i2v fechados (Omni, Kling, Seedance, MiniMax, PixVerse, Luma, Pika, Muse, HappyWan), e as specs oficiais de duração e aspecto desses modelos (exceto o Omni).
- Não existe benchmark de consistência de estilo entre cenas, nem benchmark independente de TTS em PT-BR. Os snapshots da AA não têm data, e os rankings em cache conflitam com os atuais.
- HyperFrames: preço do cloud render por minuto, suporte da CLI no Windows e tempo de render local. Remotion: data do 5.0.
- Termos não lidos (erro 403): Midjourney, Artlist e a licença completa da Zapsplat. Leonardo e Firefly API não verificados.
- ElevenLabs: se o uso da API desconta dos créditos do plano, se existe o endpoint "with-timestamps", o texto do Voice Library Addendum e o escopo de "music library creation". Fish: se o PAYG dá uso comercial e se uma voz de Voice Design conta como "verificada".
- Preço oficial do Lyria, do Stable Audio Large e do Epidemic Sound (e se há API). Render headless do Motion Canvas.
- Disponibilidade de APIs chinesas no Brasil. Data oficial do desligamento do whisper-1. Limites de taxa (RPM) da OpenAI e do Gemini para imagem e TTS.

### Licença do Remotion para um operador só (verificado em 19/12/2026)

- (of) A licença gratuita cobre "an individual, whether for personal or commercial use", empresas com fins lucrativos de até 3 funcionários e organizações sem fins lucrativos ([LICENSE.md](https://github.com/remotion-dev/remotion/blob/main/LICENSE.md), [FAQ](https://www.remotion.dev/docs/license/faq)).
- (of) A FAQ diz que a licença gratuita permite automatizar "any number of renders locally or in the cloud" e ganhar dinheiro. A única proibição é vender o próprio Remotion como produto.
- (of) O plano pago "Remotion for Automators" (US$ 0,01 por render, mínimo de US$ 100/mês) só vale para quem não se enquadra na licença gratuita ([licença](https://www.remotion.dev/license)).
- (of) Remotion 5.0: a FAQ anuncia telemetria obrigatória só para clientes do Automators; para quem usa a licença gratuita, a telemetria na renderização no servidor continua opcional. O LICENSE.md diz apenas que a licença "will slightly change". Reverificar quando a 5.0 sair.
- (op) Com o canal operado só pelo usuário, a esteira inteira no Remotion fica na licença gratuita. Se o canal virar empresa com 4 ou mais pessoas, a licença precisa ser revista.


### Especificações de envio (2.5, verificado em 20/12/2026)

- (of) **YouTube**, 1080p a 30 fps em SDR: MP4 com o "moov atom" no início (Fast Start) e sem edit lists; H.264 High Profile, varredura progressiva, 2 quadros B, GOP fechado de meia taxa de quadros, CABAC, 4:2:0; taxa sugerida de 8 Mbps, sem limite ("No bitrate limit is required"); áudio AAC-LC ou Opus, estéreo, 48 kHz, 384 kbps ([configurações recomendadas](https://support.google.com/youtube/answer/1722171)).
- (of) **TikTok Studio na web**: vídeos de até 60 min, em 1080p, 2K ou 4K, com até 30 GB ([Creator Academy, atualizada em 13/01/2026](https://www.tiktok.com/creator-academy/article/power-of-tiktok-studio-web)).
- (of) **API de publicação do TikTok**: MP4, H.264, de 23 a 60 fps, até 4 GB e **até 10 min**. "All creators can post 3-minute videos", e só algumas contas chegam a 5 ou 10 min; o limite de cada conta vem do endpoint Query Creator Info ([requisitos de mídia, atualizado em 16/12/2026](https://developers.tiktok.com/docs/en/content-posting-api-media-requirements)).
- (op) Consequência: um vídeo longo de 8 a 12 min (D41) não sai pela API do TikTok se passar de 10 min ou do limite da conta. Nesse caso, o envio é manual pelo TikTok Studio na web, ou o vídeo do TikTok precisa de uma versão mais curta. **Decisão do usuário (D47, 20/12/2026):** envio manual do vídeo longo pelo TikTok Studio na web; Shorts pela API.
- (of) **Remotion e telemetria**: passar `--license-key=free-license` no render envia um evento com o IP da máquina, sem dados do vídeo; antes do Remotion 5.0 isso é opcional ([telemetria](https://www.remotion.dev/docs/telemetry)). (op) Nos testes, a chave não foi passada.

### Licenças de música para a esteira (2.6, verificado em 20/12/2026)

Reverificação da seção 7 nas páginas oficiais, agora com as plataformas da D41 (YouTube, TikTok e Instagram).

- (of) **Biblioteca de Áudio do YouTube:** a página diz que as faixas são "copyright-safe", mas não trata do uso fora do YouTube e avisa que o YouTube não dá orientação sobre problemas fora da plataforma. Fica só dentro do YouTube Studio, com um prompt de licença por download; sem API ([ajuda do YouTube][ytal]). **Não serve para TikTok e Instagram nem para a esteira.**
- (of) **Stable Audio 3.0** (Small Music, Small SFX e Medium, pesos abertos): treinado com dados "fully licensed"; pela Stability AI Community License, o output é nosso; o Small compõe até 2 min e há um modelo só de efeitos (Small SFX) ([anúncio][sa3]). Pelo acordo genérico ([Community License, atualizada em 05/07/2024][sacl]): a licença comercial é grátis enquanto a receita anual for menor que US$ 1 milhão; usar o modelo com fim comercial **exige registro na Stability AI** (gratuito); o output não conta como obra derivada e é nosso; o crédito "Powered by Stability AI" vale para quem distribui o modelo ou obra derivada, e o texto não o estende ao output (op: um vídeo com o áudio não deve precisar de crédito, mas uma frase sobre "produto ou serviço" deixa margem); proíbe usar o output para treinar outro modelo. **A licença própria do modelo (`LICENSE.md`) não foi lida, porque exige login; confirmar antes de usar.** No Hugging Face, os três modelos são **fechados por aceite** (`gated: auto`): o download pede conta e aceite dos termos; a licença no cartão é a `stable-audio-community` (API do Hugging Face, modelos atualizados em 06/10/2026, [hf][sahf]). Requisito de VRAM não confirmado (o cartão do modelo pede login).
- (of) **ElevenLabs Music** (termos de 09/10/2026, [termos][elmusic]): todos os planos permitem uso comercial online e offline, exceto filme, TV, rádio e games. Free a Pro são "For Individual Use Only" (serve para o usuário, que opera sozinho). A "distribuição em streaming" proibida no Free e no Starter é pôr a música em plataformas de música (Spotify e afins); vídeo no YouTube, TikTok e Instagram entra no uso comercial online permitido (op, leitura do texto). **No Starter, que é o plano do usuário:** 17 min de música gerada por mês, 30 min de download, sem WAV. **"Music Library Creation" é proibida do Free ao Business**; a definição é uma coleção de outputs oferecida a terceiros para eles usarem, então um banco interno de stingers do próprio canal parece não se enquadrar (op). Música custa ~900 créditos por minuto e efeito sonoro ~200 por geração ([preços][elpricing]). Os termos de música não falam dos efeitos sonoros. Gasta créditos da ElevenLabs, que só se usam com liberação do usuário.
- (of) **Google Lyria 3:** em preview (Pro até 184 s; clipe até 30 s), pode ser usado em produção pelos termos de pré-GA do Google Cloud; marca d'água de áudio e C2PA ([doc][lyria]). Preço e indenização não confirmados em texto literal.
- (of) **Epidemic Sound Creator:** publicar "anywhere online", monetizar 1 canal por plataforma, sem anúncios pagos. O que foi publicado durante a assinatura fica liberado para sempre; o que for publicado depois de cancelar, ou baixado e não usado durante a assinatura, pode receber claim ([plano][epid]). Preço não lido (a página não renderizou os valores).
- (of) **Pixabay:** uso comercial sem atribuição; proíbe redistribuir o áudio sozinho e baixar em massa ou de forma automatizada; não fala de Content ID; se houver reclamação, é preciso parar de usar e avisar a Pixabay ([termos, atualizados em 20/10/2026][pixaterms]). **Não serve para download automatizado;** escolher à mão poucas faixas para um banco curado é permitido, com o risco de claim sem processo de liberação.
- (op) **Bibliotecas dentro dos aplicativos** (TikTok CML, Meta Sound Collection, músicas do Reels): a música entra no aplicativo, não na trilha mixada pelo Remotion, e prende o vídeo a uma plataforma. As páginas da Meta não carregaram sem navegador; não verificado.
- (op) **Som sintetizado por nós** (ffmpeg ou código, como na trilha e nos efeitos do Short de 30 s): sem licença de terceiros, sem claim possível, custo zero; o limite é a qualidade musical.

[sacl]: https://stability.ai/community-license-agreement
[sahf]: https://huggingface.co/api/models/stabilityai/stable-audio-3-small-music
[pixaterms]: https://pixabay.com/service/terms/

### Preços para a conta de custo (2.7, verificado em 20/12/2026)

- (of) **Nano Banana 3** (`gemini-nano-banana-3`): US$ 0,0336 (1K), 0,0504 (2K), 0,113 (4K) por imagem; **lote (Batch) pela metade**: 0,0168 / 0,0252 / 0,0567. Sem nível grátis. Imagem de referência entra como token de entrada (US$ 1,50 por 1M; 0,75 no lote). Nenhuma mudança de preço anunciada para os modelos de imagem ([preços da Gemini API][gprice]).
- (of) **FLUX 3.1 Image** (BFL), por imagem e por tamanho de saída: Fast 0,015 (1K) / 0,04 (2K); Quality 0,03 / 0,06. **25% de desconto até 31/12** (ano não escrito na página). Edição custa o mesmo e as referências não são cobradas. Sem desconto de lote publicado ([preços da BFL][bfl]).
- (of) **PixVerse V7, API**: 225 créditos = US$ 1; 480p 8 créditos/s, **720p 16 (US$ 0,071/s)**, 1080p 32, 2K 60; com ou sem áudio, mesmo preço. Pacotes e recarga mínima não aparecem na página ([preços da API][pvprice]).
- (of) **ElevenLabs, planos de API (ElevenAPI)**: Starter US$ 6 (75 mil caracteres do Eleven v4 por mês), Creator US$ 22 (275 mil), Pro US$ 99 (1,238 milhão), Scale US$ 299 (3,738 milhões); pré-pago a **US$ 0,08 por 1.000 caracteres do v4** (Flash e Turbo pela metade), com validade de 12 meses ([API][elapi]). Os planos do aplicativo (ElevenCreative) têm os mesmos preços, mas contam créditos: Starter 30 mil, Creator 121 mil, Pro 600 mil, 1 crédito por caractere ([preços][elpricing]). As páginas não dizem se uma assinatura vale para os dois, nem se há cobrança automática além do limite (só o pré-pago aparece).
- (lab) **Conta do usuário** (lida pela API em 20/12/2026, sem gastar créditos): plano Starter, **limite de 40 mil caracteres por mês pela API, sem extensão** (`can_extend_character_limit: false`). Não bate com os 75 mil do Starter da página de API, então a conta deve estar num plano do aplicativo ou numa tabela antiga.

[elapi]: https://elevenlabs.io/pricing/api
[pvprice]: https://docs.platform.pixverse.ai/pixverse-api-pricing-2394995m0.md

### Termos de uso dos fornecedores de imagem (2.7, verificado em 21/12/2026)

Não é parecer jurídico. (lit) = texto lido na página; (res) = só num resumo da página, ainda sem leitura literal.

- (lit) **Gemini API, termos adicionais** ([termos][gterms]; `ai.google.dev/gemini-api/terms` redireciona para lá; "Effective March 23, 2026"). Seção de idade: o desenvolvedor precisa ter 18 anos ou mais, e não pode usar os serviços como parte de um site, aplicativo ou outro serviço ("API Clients") "directed towards or is likely to be accessed by individuals under the age of 18". Os serviços são para uso profissional ou de negócio, não de consumidor. O Google não reivindica a posse do conteúdo gerado, e quem usa responde pelo uso. Nos serviços sem cobrança, o Google usa o que é enviado para melhorar produtos e pode haver revisão humana; nos pagos (projeto do Cloud com faturamento ativo), não usa os prompts nem as respostas para isso.
- (res) **Vertex AI** (termos específicos do Google Cloud, [service terms][gcloud], seção 20(d)): segundo o resumo, tem a mesma regra de menores de 18. Ou seja, trocar a Gemini API pela Vertex não muda o ponto. Conferir a redação literal antes de usar este fato.
- (lit) **Política de uso proibido de IA generativa do Google** ([política][gpup], "Last Modified: December 17, 2024"): menores só aparecem na proibição de abuso sexual infantil. Não há dever geral de rotular imagem gerada; proíbe-se enganar (fingir autoria só humana, imitar pessoa). **Uma versão nova entra em vigor em 5/1/2027 e não foi lida**: reverificar antes de produzir.
- (lit) **Lote (Batch) da Gemini API** ([lote][gbatch]): a geração de imagens do Nano Banana roda no lote ("Generating images in batch"). Prazo-alvo de 24 h, "in majority of cases, it is much quicker". **Um trabalho pendente ou rodando por mais de 48 h expira sem resultado**, então a esteira precisa reenviar o que expirar. Preço de 50% do padrão. Arquivo de entrada de até 2 GB.
- (lit) **FLUX (Black Forest Labs), termos de desenvolvedor** ([dev terms][bfldev], revistos em 4/8/2026): a saída é nossa e pode ter uso comercial (4(b)). Sem idade mínima numérica nos termos de desenvolvedor (basta capacidade de contratar); os [termos do site][bflsite] (1/8/2026) exigem 18+ para o site e o playground. **Sem regra contra produto voltado a menores**; a 6(k) proíbe só *enviar* imagens ou dados de menores de 18, o que não nos afeta (figura estilizada e sem rosto). Não se pode remover a marca de procedência (C2PA) nem dizer que a imagem é feita por humano. A [política de uso][bflup] (4/8/2026) proíbe retratar menores de modo sexual, violento ou nocivo e não exige rótulo além de não enganar.

**Leitura da regra de menores do Google (opinião, a decidir pelo usuário):** o "API Client" é o software que chama a API, ou seja, a nossa esteira, que só o operador usa. O público vê arquivos de vídeo prontos no YouTube e no TikTok, sem contato com a API. Nessa leitura, o Nano Banana 3 serve. A leitura cautelosa trata o canal, que tem adolescentes no público (D3), como um serviço "likely to be accessed" por menores, e aí o Google ficaria vetado. O FLUX não tem essa regra.

[gterms]: https://aistudio.google.com/docs/terms
[gcloud]: https://cloud.google.com/terms/service-terms
[gpup]: https://policies.google.com/terms/generative-ai/use-policy
[gbatch]: https://aistudio.google.com/docs/batch-api
[bfldev]: https://bfl.ai/legal/developer-terms-of-service
[bflup]: https://bfl.ai/legal/usage-policy
[bflsite]: https://bfl.ai/legal/terms-of-service

### Nano Banana 3 fora do Google: DaVinci e revendedores (2.7, verificado em 21/12/2026)

- (lit) **DaVinci AI, termos** ([termos][dvterms], em vigor desde 22/10/2026; HubX, Turquia): a 5.9 diz que o app é "for personal, entertainment, and creative purposes only" e não é feito para uso de negócio ou profissional, por conta e risco de quem usar. A 5.2 proíbe "automated systems, bots" para acessar o app. A 4.3 proíbe explorar o app comercialmente. A saída não é reivindicada pelo DaVinci (11.5). Idade mínima de 18 anos (1.2). A 6.1 repassa as restrições dos serviços de terceiros, sem citar o Google. Pagamentos não reembolsáveis (12.8), renovação automática (12.4), e os créditos do plano voltam ao teto a cada período (12.4).
- (lit) **DaVinci AI, preços** ([planos][dvprice]): créditos por mês: Pro 2.200, Max 4.500, Ultimate 6.500, Criador 11.500. Sem login, a página mostrou US$ 0 em todos os planos, então o preço não foi lido. Para empatar com o lote do Google (US$ 0,0252 por imagem 2K ÷ 19 créditos ≈ US$ 0,0013 por crédito), o plano Criador teria de custar menos de cerca de US$ 15 por mês; e ele dá só cerca de 605 imagens 2K por mês, contra cerca de 4.250 no ritmo inicial da D12 (2.120 com Shorts reaproveitando). Nano Banana 3 custa 13 créditos em 1K e **19 em 2K** (lido no conector, sem gasto).
- (lit) **Revendedores do Nano Banana 3** (páginas oficiais de cada um): kie.ai cobra US$ 0,02 (1K) e **0,03 (2K)** por imagem, sem lote ([kie][kie]); a OpenRouter cobra por token o mesmo que o Google no modo padrão, US$ 30 por milhão de tokens de imagem gerada, sem lote para o NB3 ([openrouter][or]); a fal cobra por token, com preço próprio ([fal][fal]); a Replicate não mostra o valor ([replicate][rep]). **Nenhum fica abaixo do lote do próprio Google (US$ 0,0252 em 2K).** Nenhum desses revendedores cita os termos do Google na página do modelo, e os termos próprios deles não foram lidos. Opinião, não verificada: um revendedor na frente do Google provavelmente não afasta a regra de menores do Google.

[dvterms]: https://davinci.ai/terms
[dvprice]: https://davinci.ai/app/pricing
[kie]: https://kie.ai/nano-banana-3
[or]: https://openrouter.ai/google/gemini-nano-banana-3
[fal]: https://fal.ai/models/google/nano-banana-3
[rep]: https://replicate.com/google/nano-banana-3

### Muse Image 2.0 (Meta Model API) (2.7, verificado em 21/12/2026)

Proposta do usuário, com um script de lote escrito pelo Muse (`lab/2.7-custo/muse/`, fora do git por enquanto).

- (lit) **Preço** ([preços][metaprice]): `muse-image-2.0`, **US$ 0,01 por imagem retornada**, cobrança pré-paga por uso (pay-as-you-go). A página não fala em cobrança à parte das imagens de referência nem em desconto de lote ou nível grátis. O limite de requisições do 2.0 não aparece (só o do 1.0, 150 por minuto).
- (lit) **Assinatura ≠ API**: a assinatura do Muse Code vale só para a chave do Muse Code, "for use with Muse Code only" ([assinaturas][metasub]); outras chaves vão para o pré-pago. Os termos (3.2) proíbem usar essa chave fora do ambiente de código. O README do script já avisa: o erro 402 no OpenBot era falta de billing na API.
- (lit) **Formato** ([Muse Image][metaimg]): tamanho livre em pixels, de 1:4 a 4:1, entre 262.144 e 4.608.000 pixels, então **1080×1920 nativo** (Full HD sem arredondar para um nível); até 10 imagens de referência no `/images/edits`; n de 1 a 10.
- (lit) **Termos** ([termos][metatos], 2/12/2026; [política de uso][metaaup], 16/12/2026): os serviços são para uso comercial, e entradas e saídas são de quem usa (4.1). Idade mínima de 18 anos, e **"you will not create Integrated Products targeted at individuals under the age of 18"** (10.1). A redação é "targeted at", mais estreita que o "likely to be accessed" do Google, mas a D3 põe adolescentes no público-alvo. Como "Integrated Product" descreve o software feito sobre a API, a redação apoia mais que a do Google a leitura de que a regra vale para a esteira, não para os vídeos. A política de uso também proíbe **distribuir** as saídas sem preservar marcas, metadados ou sinais de procedência; um vídeo renderizado no Remotion não leva os metadados da imagem, então isso é uma questão de leitura do mesmo nível (vale também para o C2PA do FLUX). Proíbe remover marcas de procedência e dizer que a imagem é feita por humano; não exige rótulo além da lei. O conteúdo enviado não treina os modelos (5.1).
- (lab) **Script** (`gerar_lote.py`, só biblioteca padrão, lido inteiro antes de rodar): os 10 testes passam com cliente falso, sem rede; o `--dry-run` valida o manifesto e as referências e não cria nada. Um manifesto de Short com 15 cenas, o prompt travado da bíblia e as 2 referências "envia" deu 15 imagens ≈ US$ 0,15. Achados: (1) a chave é lida só da variável de ambiente `MODEL_API_KEY`, não do `.env`; (2) o script repete a chamada em queda de rede, timeout, 409 e 5xx, e um POST que gerou a imagem mas perdeu a resposta pode ser cobrado duas vezes (centavos, mas convém saber); (3) as referências viajam em base64 a cada chamada (cerca de 4,8 MB com as 2 da bíblia).

[metaprice]: https://dev.meta.ai/docs/pricing-rate-limits
[metasub]: https://dev.meta.ai/docs/muse-code/subscriptions
[metaimg]: https://dev.meta.ai/docs/muse-image
[metatos]: https://dev.meta.ai/legal/terms-of-service
[metaaup]: https://dev.meta.ai/legal/acceptable-use-policy

### Muse Image 2 na fal.ai (2.7, verificado em 21/12/2026)

- (lit) **Endpoints e preço** ([texto][falmuse], [edição][falmuseed]): `meta/muse-image-2` (texto) e `meta/muse-image-2/edit` (com 1 a 10 imagens de referência em `image_urls`, URL ou data URL). **US$ 0,01 por imagem gerada**, sem cobrança à parte das referências na página. `image_size` em pixels, cada lado arredondado para cima a múltiplo de 16 (1080 vira 1088; o Full HD sai com 8 px a mais para cortar), de 262.144 a 4.608.000 pixels; até 10 imagens por pedido. Fila em `queue.fal.run`, autenticação `Authorization: Key …`.
- (lit) **Cobrança** ([termos][falterms]): créditos pré-pagos ("purchase credits in advance"), que vencem em 365 dias e não são reembolsáveis; promocionais vencem em 90 dias. Valor mínimo de recarga e teto de gasto não aparecem nas páginas lidas.
- (lit) **MCP** ([fal MCP][falmcp]): o servidor `mcp.fal.ai/mcp-relay` entra com login OAuth no navegador, não com a chave; é grátis, e as gerações gastam os créditos normais.
- (lit) **Termos**: idade mínima de 18 anos; modelos de terceiros são chamados pela API do fornecedor e o conteúdo vai para ele (API Services 2.3), e materiais de terceiros "may be subject to additional terms" (14.2), sem citar a Meta. Posse da saída e regra de menores não aparecem nas partes lidas; a página do modelo mostra o selo "Commercial use".
- (of) **Preços na fal pelo MCP da fal** (`get_pricing` e `estimate_cost`, 21/12/2026): Muse Image 2 e edição, US$ 0,01 por imagem; FLUX 3.1 Fast (texto e edição), US$ 0,015 por imagem, sem dizer se vale para 2K (o `estimate_cost` não cobre esse endpoint; no site da BFL, o 2K custa US$ 0,04); FLUX 3.1, US$ 0,03 por imagem; **Nano Banana 3 na fal, cerca de US$ 0,066 por imagem 2K 16:9** (cobrança por tokens, estimativa "approximate"), contra US$ 0,0252 no lote direto do Google. Conta do usuário sem gerações grátis para o Muse.
- (usuário) **Recarga mínima na fal: US$ 10** (informada pelo usuário em 21/12/2026, na página de cobrança). Depois da recarga, o MCP mostrou a conta liberada.
- (lab) **Teste de 12 imagens** (`lab/2.7-custo/muse/fal_lote.py`, mesmo manifesto do teste da Meta): a fal recusou com **HTTP 403, saldo esgotado** ("Exhausted balance"). Nada gerado, nada cobrado.

[falmuse]: https://fal.ai/models/meta/muse-image-2/llms.txt
[falmuseed]: https://fal.ai/models/meta/muse-image-2/edit/llms.txt
[falterms]: https://fal.ai/legal/terms-of-service
[falmcp]: https://fal.ai/mcp
