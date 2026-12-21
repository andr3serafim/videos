# Roadmap — arquivo vivo (atualizar a cada avanço)

> Legenda: ✅ concluído · 🟡 pendente (teste ou aprovação formal) · ⏳ não iniciado · ⏭️ pulado · ← *estamos aqui*
> Regra: **um passo de cada vez, sem pular etapas** (ver [contexto.md](contexto.md)).
> Última atualização: 18/12/2026.

---

## Setup do repositório (próximos passos do handoff)

1. Confirmar que `D:\andr3\videos` está ligado ao remoto `https://github.com/andr3serafim/videos.git`. ✅
2. **Propor** (sem criar ainda) a estrutura de governança e esperar a aprovação do usuário. ✅ (aprovada sem README.md)
3. Criar os arquivos aprovados a partir do handoff, sem perder informação, e fazer commit. ✅
4. O usuário roda **`/init`** (comando nativo) para gerar o `CLAUDE.md` já com os documentos presentes. Depois, revisar o `CLAUDE.md` junto com o usuário para garantir que as regras de trabalho de [contexto.md](contexto.md) estão nele. ✅
5. Commit + push. ✅
6. Retomar o roadmap em **0.4 / 0.5** (pedir aprovação formal) e seguir para **0.6**. ✅

---

## Fase 0 · Fundação

- 0.1 Identidade ✅
- 0.2 Pilares ✅
- 0.3 Formato ✅
- 0.4 DNA criativo V1 ✅ (D18) → [dna-criativo.md](dna-criativo.md)
- 0.5 Regras de conformidade ✅ (D19) → [conformidade.md](conformidade.md)
- 0.6 Regras de embalagem (título e thumbnail) ✅ (D20) → [embalagem.md](embalagem.md)
- 0.7 Ritmo de publicação e critérios de sucesso dos pilotos ✅ (D21) → [ritmo-e-pilotos.md](ritmo-e-pilotos.md)
- 0.8 Pontos de participação humana (pauta, fontes, corte final) ✅ (D22, D23) → [participacao-humana.md](participacao-humana.md)

## Fase 1 · Marca e contas ✅ (falta só o depósito no INPI, que é do usuário)

- Antes de 1.1: resolver a pendência do selo "explica como se eu tivesse 10" ✅ (D24: selo removido)
- 1.1 Verificar se os @ estão livres (YouTube, TikTok, Kwai). ✅ (D26): `@comoassimexplicaa` no YouTube e `@comoassimexplica` no TikTok e no Kwai (ver [pesquisa/tiktok-kwai.md](pesquisa/tiktok-kwai.md))
- 1.2 Consultar o INPI ✅ → [pesquisa/marca.md](pesquisa/marca.md)
  - Depósito do pedido de registro: feito pelo usuário, de preferência com um agente de propriedade industrial. **Urgente**, porque a janela abriu em 10/11/2026 (D25). ⏳
- 1.3 Nome final ✅ ("Como Assim?", D25) e um plano B ⏭️ (pulado por decisão do usuário em 17/12/2026)
- 1.4 Criar um e-mail dedicado com verificação em duas etapas (feito pelo usuário) ✅
- 1.5 Criar e configurar as contas ("não é para crianças", idioma, país; "Sobre" com "do zero ao nerd" e público adolescente e adulto, D24; @ da D26; link do YouTube na bio do TikTok) ✅
  - TikTok `@comoassimexplica`: conferido em 18/12/2026. Nome, @ e bio da D29 ✅
  - YouTube `@comoassimexplicaa`: conferido em 18/12/2026. Nome, identificador, país Brasil e "Sobre" da D28 ✅. As configurações privadas ("não destinado a crianças", envio padrão, verificação por telefone) foram feitas pelo usuário e não aparecem de fora.
  - Kwai: ⏭️ adiado (D27)
  - **Checklist do YouTube (feito pelo usuário):**
    1. Canal como conta de marca, com o nome "Como Assim?".
    2. Identificador `@comoassimexplicaa`.
    3. País Brasil; canal "não destinado a crianças".
    4. Envio padrão: português (Brasil) e "não é conteúdo para crianças". O rótulo de "alterado ou sintético" é marcado vídeo a vídeo, só quando houver cena realista (D19).
    5. Verificação por telefone, que libera vídeos com mais de 15 minutos e thumbnails personalizadas.
    6. "Sobre" da D28.
    7. Logo e banner esperam o parecer sobre a marca (D25).
  - **Checklist do TikTok (feito pelo usuário):**
    1. Nome de exibição "Como Assim?".
    2. Bio da D28, com o link do YouTube. Se o campo de link não estiver liberado, colocar `@comoassimexplicaa` no texto.
    3. Conta pública, no tipo padrão.
    4. Nada publicado por enquanto.
  - **Verificação pendente:** confirmar se uma conta comercial do TikTok fica de fora do programa de recompensas (antes da Fase 6).
  - **"Sobre" do YouTube (D28):**
    > O mundo é complicado. Entender não precisa ser.
    > No Como Assim?, perguntas do dia a dia viram explicações **do zero ao nerd**: a tecnologia que você usa sem pensar, a ciência por trás do cotidiano e como o mundo funciona por trás das cortinas. Para adolescentes e adultos curiosos.
    > As fontes de cada vídeo ficam na descrição. Visual e narração produzidos com IA.
  - **Bio do TikTok (D29, revisa a da D28):**
    > O mundo é complicado. Entender não precisa ser. YouTube @comoassimexplicaa

## Fase 2 · Laboratório de ferramentas ← *estamos aqui* (pilha enxuta da D30)

> Como o usuário quer trabalhar (18/12/2026): testar a pilha enxuta e, quando uma ferramenta não atender à régua de qualidade, testar outras até encontrar as que se enquadram.

- 2.0 Panorama de ferramentas de geração de vídeo ✅ (pesquisa entregue em 18/12/2026 → [pesquisa/ferramentas-video.md](pesquisa/ferramentas-video.md)). Hardware e orçamento respondidos, pilha enxuta aprovada (D30). Escopo original: pesquisa ampla e com fontes, sem favorecer nenhuma ferramenta (inclusive o HyperFrames). Cobre todas as camadas: imagem das cenas, movimento, textos e grafismos animados, voz, montagem e renderização. Compara qualidade, consistência de estilo, licença comercial, custo, acesso por API e se roda dentro do OpenBot. Resultado em `pesquisa/`.
- 2.1 Teste cego de voz → voz oficial ✅ (D32: a voz masculina do canal, criada por Voice Design)
  - **D31: só ElevenLabs.** As notas abaixo sobre Gemini e Fish ficam como histórico. Proposta de teste: 6 vozes no Eleven v4, sendo 4 da biblioteca pt-BR (2 masculinas e 2 femininas, as mais usadas, sem custo extra) e 2 criadas por Voice Design (1 masculina e 1 feminina), que pertencem ao canal e não podem ser retiradas por terceiros.
  - 18/12/2026: a chave no `.env` é de uma conta no plano **Free**. A API recusou o Voice Design ("only available on a paid plan"), e no Free ela não gera áudio com vozes da biblioteca. As 4 vozes da biblioteca já foram adicionadas em "My Voices" e serão reaproveitadas. O usuário assinou o Starter e, no mesmo dia, os 6 áudios foram gerados e nivelados (de 81 a 93 s cada). A transcrição automática confirmou que os 6 leem o roteiro inteiro em português. Próximo passo: o usuário e 2 ou 3 ouvintes de fora fazem o teste; depois, `python gerar.py contar`.
  - Rodada 1 (18/12/2026, 1 ouvinte): as 2 vozes de Voice Design ficaram em 1º e 2º no ranking (masculina, depois feminina), as duas com média 5. A masculina "Will", da biblioteca, também teve média 5 e ficou em 3º. As outras 3 vozes da biblioteca tiveram média 1. Passam para a rodada 2 as vozes de Voice Design, que são do canal e resolvem o risco de retirada. Falta a opinião de ouvintes de fora.
  - Rodada 2 (18/12/2026): narração longa de cada voz do canal com [roteiro-10min.md](../lab/2.1-voz/roteiro-10min.md) (céu azul, fatos da NASA e do Met Office). Duração real: **7,9 min** (masculina) e **8,4 min** (feminina), dentro da faixa de 8–12 min da D7, mas abaixo dos 10 previstos. A transcrição confere que nenhuma palavra foi pulada ou trocada; ela **não** mede timbre, energia nem sotaque ao longo do tempo, e isso fica para o ouvido do usuário (comparar o minuto 1 com o minuto 7). Trecho do dia 1 salvo; `python gerar.py longo` no dia seguinte gera o trecho do dia 2 e compara os dois arquivos (seed fixa 1889).
  - **18/12/2026, pedido do usuário: parar de gastar créditos da ElevenLabs.** Nenhuma chamada nova à API sem autorização explícita. A regeração do trecho no dia seguinte fica suspensa. Daqui em diante, o 2.1 usa só o que já foi gerado: as narrações longas, o trecho do dia 1 e o duelo. A contagem das notas é local e não gasta crédito.
  - Duelo masculina × feminina para 2 ou 3 ouvintes de fora (`saida/duelo-ouvinte.html`, notas em `notas/duelo/`). Homem ou mulher é decisão de marca e fica com o usuário (D22): o duelo é insumo. Um "tiraria" de fora ainda veta a voz.
  - Duelo (18/12/2026, 1 ouvinte, o mesmo da rodada 1): as duas vozes do canal tiveram média 5 e nenhum "tiraria". A masculina ficou em 1º no ranking, como na rodada 1. Ainda não houve ouvintes de fora.
  - Quando a voz virar oficial, registrar na decisão que suceder a D10: `voice_id`, descrição do Voice Design, seed e modelo `eleven_ttv_v4`. A voz fica presa à conta paga; segundo a doc, a mesma seed com as mesmas entradas recria a voz.
  - Laboratório em [lab/2.1-voz/](../lab/2.1-voz/): roteiro, `gerar.py` (comandos `vozes`, `audios` e `contar`) e a página do teste cego. Os áudios, as chaves (`.env`) e as notas dos ouvintes ficam fora do git.
  - ElevenLabs: o plano Free não usa vozes da biblioteca pela API, então o teste precisa do Starter. Uma voz da biblioteca tem dono e prazo de aviso (`notice_period`), ou seja, pode ser retirada, e isso conflita com a voz fixa da D10. Se a ElevenLabs vencer, aceitar esse risco por escrito ou trocar por uma voz de Voice Design do próprio canal.
  - Gemini: a saída tem teto de cerca de 16 mil tokens (≈ 10,9 min a 25 tokens/s). Na rodada 2, a narração de 10 min pode precisar ser gerada em partes.
  - Licença da Fish (conferida em 18/12/2026, ver [pesquisa/ferramentas-video.md](pesquisa/ferramentas-video.md)): os termos não garantem o uso comercial de uma voz de Voice Design nem das vozes da biblioteca, nem dizem se a API pré-paga dá esse direito. Decisão do usuário: a Fish **entra no teste cego**, porque o teste não é uso comercial. Se ela vencer, só vira a voz oficial depois de uma confirmação por escrito do suporte da Fish, e quem pede essa confirmação é o usuário.
  - Do 2.0: no Gemini, usar uma voz de estúdio pronta, porque vozes criadas por voice design expiram e isso conflita com a voz fixa da D10. O Eleven v4 lista só `pt`, então o teste precisa conferir se o sotaque é brasileiro. O TTS da OpenAI sai em 06/01/2027.
- 2.2 🟡 · Assinaturas visuais e as 3 direções aprovadas (D33). Mesma cena para as três (a carona no raio de luz do roteiro do céu azul, mais uma thumb), gerada em dois modelos, com teto de US$ 3. Pedido do usuário: nada realista, nem com gráficos muito realistas. Isso vale principalmente para o 3D, que fica estilizado, com formas simples, fosco e de cores chapadas. **Rodada 1 (18/12/2026):** a pedido do usuário, as imagens foram geradas pelo **DaVinci AI** (conector MCP, na conta dele com créditos), no lugar das chaves da Black Forest Labs e do Google. Foram 12 imagens em 1K: 3 direções × (cena + thumb) × (Nano Banana 3 e Flux 3), por 180 créditos (13 por imagem no Nano Banana 3 e 17 no Flux 3). O plano roda só 2 imagens por vez. O protótipo comparativo fica em `lab/2.2-arte/saida/prototipo-2.2.html`, fora do git. Ele tem as direções, a troca de modelo, o título aplicado na thumb, o teste a 120 px e a simulação do feed. Achados: (1) primeiro sinal, com uma imagem por célula: o Nano Banana 3 seguiu melhor o prompt e custou menos que o Flux 3 no DaVinci. Isso não fecha a comparação de preço por API da D30 (FLUX 3.1 Fast × Nano Banana 3 Batch) nem a revisão de custo da 2.7, que continuam abertas; (2) várias imagens desenharam a molécula do ar com 4 ou 5 átomos, mas o ar é quase todo N₂ e O₂ (duas bolinhas), então a bíblia visual precisa travar isso no prompt; (3) o 3D tende a boneco de brinquedo, o que puxa para o infantil; (4) a cor da resposta funciona nas direções escuras e falha no papel claro: o título amarelo do Desenho some a 120 px, então essa direção precisaria de contorno no destaque ou de um papel mais escuro; (5) as figuras saíram detalhadas demais (homem de terno, cabelo visível, sobretudo no Desenho do Flux), contra o pedido de figura simples e sem rosto e contra o "nada realista", e todas viraram um homem de terno. A bíblia visual precisa travar a aparência da figura, não só a molécula. O usuário ainda não escolheu e pediu outras direções. **Rodada 2 (18/12/2026):** o usuário pediu 3 direções novas, só no Nano Banana 3, com outros temas e cores. Foram 6 imagens por 78 créditos (742 restantes): Risografia (rosa fluorescente e azul-petróleo; tema: a Torre Eiffel cresce no verão), Linogravura (preto e laranja queimado; tema: dentro de um chip) e Guache editorial (verde-azulado e areia com destaque coral; tema: por que o mar é salgado). O protótipo `lab/2.2-arte/saida/prototipo-2.2-r2.html`, fora do git, mostra as seis direções juntas, inclusive no feed. Achados: travar a figura no prompt funcionou nas três (simples, sem rosto, sem gênero); a cor da resposta passa a variar com a paleta; o guache é o mais próximo de paisagem, então fica de olho no "nada realista"; a cena da linogravura é densa, o que pode cansar ao longo de 80 cenas e dificultar o parallax. **Rodada 3 (18/12/2026):** o usuário escolheu o **Caderno do curioso** como opção provisória, ainda não definitiva. Pediu mais profundidade e um pouco mais de realismo, porque já há muitos vídeos nos estilos das rodadas 1 e 2 e ele quer um diferencial. Isso ajusta o pedido anterior de "nada realista". O limite da D19 continua: sem fotorrealismo. Foram 3 evoluções do Caderno, na mesma cena do céu azul, só no Nano Banana 3: 6 imagens por 78 créditos (664 restantes). **Caderno vivo:** o caderno de verdade na mesa, com luz de luminária, e o desenho saindo da página em 3D. **Mundo de nanquim:** um espaço 3D inteiro desenhado a nanquim, com perspectiva, névoa e profundidade de campo. **Prancha científica viva:** gravura de enciclopédia com aguadas, encenada como um quadro de cinema. O protótipo é `lab/2.2-arte/saida/prototipo-2.2-r3.html`, fora do git. Achados: com a molécula travada no prompt (duas esferas), as 6 imagens saíram com a ciência certa. A mesa e a luminária do Caderno vivo são o elemento mais próximo de foto, então é preciso checar esse limite com a D19. **Rodada 4 (18/12/2026):** a pedido do usuário, testei a dupla Caderno vivo (abertura) + Mundo de nanquim (mergulho na Viagem Impossível) em 3 temas novos: Torre Eiffel, chip e mar salgado. Cada tema teve abertura, mergulho e thumb: 9 imagens por 117 créditos (547 restantes). O protótipo é `lab/2.2-arte/saida/prototipo-2.2-r4.html`, fora do git, e mostra os 4 temas juntos no feed. Achados: o estilo se sustentou nos 4 temas (mesma cara, mesma figura, mesmo amarelo), e o feed parece um canal só. Dois desvios: (1) na thumb da Torre, o sol também saiu amarelo, quebrando a regra de um só destaque; a bíblia visual precisa pedir sol e luz em tom neutro; (2) na thumb do mar, a onda lembra a Grande Onda de Hokusai. A obra é de domínio público, mas é clichê e foge da regra de não copiar visual de terceiros, então a bíblia precisa vetar referências a obras famosas. **Retorno do usuário (18/12/2026):** gostou do **Mundo de nanquim** e da **Prancha científica viva** (rodada 3). Achou a rodada 4 boa, mas não quer o enquadramento do Caderno vivo (a cena vista de um caderno na mesa), que sai da disputa. **Escolha (D34):** Mundo de nanquim, com polimentos a fazer. **Desvio aprovado pelo usuário:** antes de polir, fazer um teste de 15 s com o Remotion (vídeo feito por código) no estilo nanquim, para ver se dispensa ferramenta paga de movimento. Depois, voltar ao polimento da 2.2. **Teste Remotion feito (18/12/2026):** 15 s em 1080p, a partir de 1 imagem do nanquim e da narração oficial (`lab/2.3-movimento/remotion/`; o MP4 fica fora do git). Custo zero, render local de cerca de 27 s. As 14 skills oficiais foram instaladas no projeto. Os achados estão em `docs/pesquisa/ferramentas-video.md` e aguardam o retorno do usuário. **Teste Remotion 2 (18/12/2026), a pedido do usuário:** Short vertical de 30 s (1080×1920) no estilo viral, com gancho em texto palavra por palavra, cortes no ritmo, mergulho no átomo, gráfico animado dos átomos, contadores (35 °C, 18.038, 2,5 mi), pausa no "Resultado?" e resposta em amarelo fechando em loop. Usou 4 quadros novos em 9:16 2K (Nano Banana 3, 76 créditos), a narração oficial editada para 30 s, legendas com tempos por palavra tirados por um Whisper local (`@remotion/whisper-webgpu`, grátis, na RTX 2060) e trilha e efeitos sonoros sintetizados por nós com ffmpeg. O render local levou cerca de 1 min. **Método aprovado pelo usuário (D35):** imagens geradas + edição por código no Remotion. Próximo passo: voltar ao polimento da 2.2. **Direção do usuário para o polimento (18/12/2026):** os quadros gerados por modelos robustos devem ficar um pouco mais realistas e com mais profundidade, para se destacar de outros vídeos do mesmo gênero. O limite da D19 continua valendo: sem fotorrealismo. Proposta: calibrar o grau de realismo numa escada de 3 níveis sobre a mesma cena antes de travar a bíblia visual. **Rodada 5, escada de realismo (18/12/2026):** o usuário aprovou o gasto e esclareceu que "modelos robustos" quer dizer modelos como o Nano Banana 3. Foram 6 imagens em 2K, 16:9, por 114 créditos (357 restantes), no tema "por que o gelo flutua?": uma cena ampla (o iceberg, com a linha d'água em amarelo) e um mergulho (a rede hexagonal do gelo), cada uma em 3 níveis: (1) o nanquim atual, (2) nanquim com luz e materiais realistas e (3) quase cinema. O protótipo é `lab/2.2-arte/saida/prototipo-2.2-r5.html`, fora do git. Achados: (a) a profundidade cresce do nível 1 ao 3, mas no nível 3 o traço some e a imagem vira concept art genérica de IA; a aposta é o nível 2; a 120 px o traço não aparece em nenhum nível: muda o tom (papel quente no 1, maior contraste e silhueta no 3), a linha amarela fina some nos três e os mergulhos ficam ilegíveis como thumb; (b) pedir sol e luz neutros funcionou, e o amarelo ficou só na resposta nas 6 imagens; (c) **erro de ciência nos 3 mergulhos**: vários oxigênios saíram com 3 hidrogênios, embora o prompt pedisse exatamente 2. Para cenas de molécula, a bíblia deve mandar desenhar a estrutura por código no Remotion (D35) e usar a imagem gerada só como fundo. **Escolha do usuário (D36):** nível 2. **Bíblia visual escrita (18/12/2026):** [biblia-visual.md](biblia-visual.md), **aprovada pelo usuário com as três propostas (D37)**. A rodada de validação em 3 temas foi trocada, a pedido do usuário, por um Short de um tema só, com mais quadros e mais detalhe (ver 2.3, Short das formigas). **Checar o fato antes de virar modelo:** a narração diz que a torre cresce "alguns milímetros", mas uma conta de dilatação (cerca de 300 m × 1,2×10⁻⁵/°C × 20 a 40 °C) dá centímetros. O site oficial recusou a consulta automática (403), então isso ainda precisa ser checado. Escopo original: protótipo HTML com 3 direções de arte, sempre estilizadas, sem fotorrealismo (D19). O usuário vai trazer referências visuais nesta etapa e quer receber novas direções, rodada após rodada, até decidir o estilo que vai para a esteira de produção. Diorama de papel e planta neon (D18) são só os primeiros candidatos.
- 2.3 Teste de 30 s em movimento ✅ (fechada em 19/12/2026 com o OK do usuário: câmera 2D no Remotion como base, D35; parallax do DepthFlow sem desenho por cima, D38; vídeo gerado em poucas cenas, D39)
  - **Método aprovado (D35):** imagens paradas + Remotion (testes de 15 s e 30 s em `lab/2.3-movimento/remotion/`). Falta testar o que o código não faz: a ação dentro da imagem (vídeo gerado, poucas cenas) e o parallax real (DepthFlow).
  - **Short das formigas (18/12/2026), a pedido do usuário:** cerca de 65 s em 9:16, no tema da história do usuário (uma formiga morta levada por outra; barata e doce que atraem formigas). Roteiro e dossiê checados por um verificador separado (D23), em `lab/2.3-movimento/formigas/roteiro.md`, aprovados pelo usuário com 65 s. Narração: uma única geração no ElevenLabs, liberada pelo usuário (voz D32, 956 caracteres, 62,96 s). Quadros: 16 imagens Nano Banana 3 2K no DaVinci com o prompt travado da bíblia (D37), por 304 créditos (53 restantes). Foram 15 cenas e mais 1 refeita: a formiga "morta" do primeiro quadro saiu de pé, e o prompt passou a pedir "de costas, patas encolhidas". Edição em `remotion/src/FormigasShort.tsx`, com 14 quadros. O q08 ficou fora porque a formiga carregada não parece morta. O amarelo aparece só no sinal químico (aura "estou viva", medidor do sinal, trilha de cheiro). O vídeo termina no mesmo quadro em que começa (loop). O MP4 fica fora do git. **Aprovado pelo usuário (19/12/2026).** Melhorias anotadas para os próximos: legenda que às vezes cobre o assunto, quadros da mesma cena com chão diferente (madeira × piso) e trilha e efeitos sintetizados ainda simples.
  - **Teste de parallax com o DepthFlow (19/12/2026), liberado pelo usuário:** feito em `lab/2.3-movimento/depthflow/`, num ambiente isolado de 1,2 GB fora do git, sem custo. Usou 3 quadros das formigas (a morta, a cabeça com antenas e a fila), lado a lado com a câmera 2D. Achados: a profundidade sai limpa no nanquim, cada clipe leva cerca de 30 s (8 s com a profundidade em cache) e a deformação é mínima. Desenhos por código presos a objetos escorregam quando há parallax. Licenças conferidas: AGPL-3.0 no programa, e só o modelo Small (Apache-2.0) pode ser usado. **Decisão do usuário (D38):** o DepthFlow entra no método só em cenas sem desenho por cima.
  - **Teste de vídeo gerado (19/12/2026), liberado pelo usuário:** um clipe de 3 s no PixVerse V7 a partir do quadro da formiga morta (48 créditos do DaVinci; restam 5 até 26/12). A formiga viva anda até a morta e a toca com as antenas, com a câmera parada e o nanquim preservado. Sai em 720p e perde um pouco de detalhe ampliado para 1080. Foi uma tentativa só. **Decisão do usuário (D39):** o vídeo gerado entra no método só em poucas cenas. A licença da API da PixVerse continua contraditória e precisa de confirmação por escrito antes de entrar na produção.
  - Do 2.0 (respondido pelas D35, D38 e D39: híbrido): definir se o teste mede vídeo gerado, 2.5D ou um híbrido. Com 2.5D sobre imagens de estilo travado, a consistência sai garantida, e o critério da D18 ("se não mantiver consistência, fica o neon") perde o poder de decidir.
  - Do 2.0 e da D30: teste rápido de DepthFlow, WhisperX e Stable Audio Small na RTX 2060 de 6 GB, para confirmar que rodam. Incluir uma amostra da pilha de qualidade máxima (algumas imagens e um clipe gerado), para comparar.
  - **Fechamento (19/12/2026):** do item acima, o DepthFlow foi testado; o WhisperX passa para a 2.4 e o Stable Audio Small para a 2.6. Proposta minha, ainda sem o OK do usuário: tratar a amostra da pilha de qualidade máxima como coberta pelos quadros Nano Banana 3 em 2K e pelo clipe do PixVerse V7 (o clipe saiu em 720p, mais perto da pilha enxuta).
- 2.4 Legenda ✅ (fechada em 19/12/2026 com o OK do usuário: texto sempre do roteiro, com o alinhador local, D40; vídeo longo sem legenda e sem SRT, só o gancho gravado, D43 e D44; Shorts com legenda dinâmica de 60 px, quique leve e a palavra-chave na cor do assunto, D45 e D46; plataformas, D41)
  - **Medição (19/12/2026), sem custo:** o Whisper local erra o texto (5 trechos em 63 s no Short das formigas; 19 em 7,9 min na narração longa, inclusive uma frase repetida e "Raylake" no lugar de Rayleigh), mas os tempos não derivam em 8 min. Detalhes em [pesquisa/ferramentas-video.md](pesquisa/ferramentas-video.md); ferramenta de comparação em `lab/2.4-legenda/comparar.py`. Caminhos para os tempos: (a) roteiro exato encaixado nos tempos do Whisper, só com biblioteca padrão; (b) alinhamento forçado com WhisperX (modelo pt Apache-2.0, exige ambiente isolado); (c) na produção, o endpoint `with-timestamps` da ElevenLabs, que devolve os tempos junto com a narração. Minha proposta: (c) na produção e (a) no laboratório e como conferência. **Decisão do usuário (D40):** no vídeo longo, só SRT e texto gravado no gancho.
  - **Teste da opção (a) (19/12/2026), sem custo:** `lab/2.4-legenda/alinhar.py` gera a legenda dos Shorts e o SRT a partir do roteiro exato. No Short das formigas, reproduziu sem trabalho manual a legenda corrigida à mão; na narração longa, descartou a frase repetida pelo Whisper e gerou um SRT de 154 blocos sem erros de formato. Limites: o fim da palavra ainda se estica pela pausa seguinte e um ou outro bloco quebra no meio da frase. **Áreas seguras e arquivos de legenda (19/12/2026):** nenhuma plataforma publica regra oficial para post orgânico; a proposta é uma zona conservadora comum aos três Shorts (x 65–888, y 288–1248), e a legenda do Short das formigas sai um pouco dela. Só o YouTube tem arquivo SRT confirmado; TikTok e Instagram não têm campo de legenda na API de publicação (os aplicativos não foram verificados). Isso afeta a D40 no TikTok longo. **Decisão do usuário (D42):** no TikTok, o vídeo longo sai numa versão própria com legenda gravada discreta (duas linhas no rodapé). Protótipo de 22 s (composição `LegendaLonga` no Remotion, saída em `lab/2.4-legenda/saida/legenda-longa-tiktok.mp4`): Inter 700 em 50 px sobre faixa escura translúcida, a 70 px da borda de baixo. No feed vertical do TikTok o 16:9 aparece a 56%, e a letra fica pequena; aguarda o retorno do usuário sobre o tamanho. **Decisão do usuário (D43):** vídeo longo sem legenda e sem SRT (no YouTube, a legenda automática nativa; o TikTok fica sem), com texto gravado só no gancho inicial, caprichado; Shorts com legenda gravada dinâmica, sem SRT. O protótipo `LegendaLonga` fica só como registro do teste. Alertado de que a legenda automática erra nomes ("Raylake") e de que o SRT só apareceria no botão de legenda, o usuário confirmou: sem SRT. **Protótipo do gancho do vídeo longo (19/12/2026):** composição `GanchoLongo` (6 s, 16:9), com a abertura da narração longa ("Como assim o céu é azul?!"): etiqueta COMO ASSIM em bloco de nanquim, pergunta em serifa grossa com contorno de papel, palavras sincronizadas com a voz pelos tempos do alinhador, sublinhado a pincel em "azul?", saída em chicote antes de "Olha pra cima" e a câmera subindo o olhar. Sem amarelo (D33). O texto fica embaixo à esquerda, longe da figura com o pino, e continua legível no feed vertical do TikTok. Usa um quadro antigo de nível 1 (1344 px), então a imagem sai mais mole que na produção. **Não aprovado (19/12/2026):** o usuário pediu a palavra-chave na cor do assunto ("azul" em azul, sublinhado preto), uma tipografia menos simples e nada de efeito gelatina, e quis 3 direções, a terceira diferente de tudo. Composição `GanchoDirecoes` (`GanchoA`, `GanchoB`, `GanchoC`), mesmo quadro, mesma voz e mesmos tempos: **A, Manchete** (Inter, Playfair Display itálico e Anton; as palavras sobem de trás de uma linha); **B, Nanquim e aguada** (Caveat Brush escrita da esquerda para a direita; "azul?" ganha uma aguada azul que se espalha); **C, Luz espalhada** (o "AZUL?" se forma com pontos de luz que saem do feixe do sol e se espalham de novo na saída: a ideia do vídeo vira a letra). Fontes com licença OFL. Saída em `lab/2.4-legenda/saida/gancho-A/B/C.mp4` e `gancho-direcoes.png`. **As três foram reprovadas (19/12/2026);** o usuário prefere a primeira versão, com ajustes. Composição `GanchoLongoAjustado` (prop `ajustado` no `GanchoLongo`): quique leve (back 0,9 em vez de 2,2), escala de entrada 1,15 nas palavras e 1,12 na etiqueta (antes, 1,7 e 1,6), e "azul?" em azul #2f64a8 com sublinhado preto. Saída em `lab/2.4-legenda/saida/gancho-longo-ajustado.mp4`. **Aprovado pelo usuário: D44** (estilo registrado na bíblia visual). **D45:** assunto amarelo pode ser amarelo escurecido com contorno escuro; o estilo vale também para os Shorts. Aplicado no `FormigasShort`: etiqueta COMO ASSIM, pergunta em tela cheia, caixas de rótulo, nome da espécie e frase final com quique leve (escala 1,12–1,15, back 0,9). A "batida" de câmera da cena do giro continua, porque não é texto. Saída em `lab/2.4-legenda/saida/formigas-d45.mp4`. **Retorno do usuário:** a posição da legenda está boa, mas ela é grande demais e tira a atenção do vídeo. Nova prop `capMax` (tamanho máximo da letra); comparação de 92, 72 e 60 px em `legenda-tamanhos.png` e o Short com 60 px em `formigas-legenda60.mp4` (proposta minha). **Escolha do usuário (D46):** 60 px, na posição atual, que ele aprovou. Isso dispensa as capturas de tela para a posição. Antes e depois da legenda em `lab/2.4-legenda/saida/legenda-opcoes.png`: subir a legenda até a zona a põe em cima do assunto, então a bíblia deve pedir uma faixa livre no quadro. A margem de baixo vem de anúncios e será conferida com capturas de tela reais. Detalhes em [pesquisa/ferramentas-video.md](pesquisa/ferramentas-video.md). Falta: (1) testar os tempos da ElevenLabs, seja o alinhamento forçado sobre uma narração que já existe (custa créditos de STT), seja o `with-timestamps` na próxima narração; os dois precisam da liberação do usuário; (2) regras de tamanho e posição da legenda na bíblia, com as áreas seguras de cada plataforma tiradas de fontes oficiais; (3) conferir quais plataformas aceitam arquivo de legenda.
- 2.5 Montagem e renderização ✅ (fechada em 20/12/2026 com o OK do usuário: render inteiro, BT.709 e CRF 18, D48; licença gratuita do Remotion para operador único; no TikTok, o vídeo longo vai à mão e os Shorts pela API, D47)
  - Do 2.0: se o Remotion vencer o HyperFrames CLI, perguntar quantas pessoas operam o canal (o Remotion só é grátis até 3). **Respondido (19/12/2026):** só o usuário opera o canal. Pela FAQ oficial da licença, a pessoa física usa a licença gratuita, inclusive com fim comercial e com automação local de qualquer número de renders; o plano pago "Automators" vale só para quem não se enquadra (empresa com 4 ou mais pessoas). Ver a pesquisa.
  - **Teste de render do vídeo longo (20/12/2026), sem créditos:** `lab/2.5-montagem/` e composição `VideoLongo` (7,9 min, 14.208 quadros, 66 cenas cortadas em fim de frase pelos tempos do alinhador, gancho da D44 nos 6 s iniciais, quadros provisórios em ciclo). Resultados na RTX 2060 com 12 núcleos: **render inteiro em 538 s** (cerca de 1,1 min de render por minuto de vídeo), 1,16 GB a 19,7 Mbps; **em 4 partes, 541 s + 9 s de junção**, sem ganho de tempo (cada parte já usa a máquina toda), arquivo equivalente (mesmos 14.208 quadros e 473,6 s). Concorrência 6 e 12 deram quase o mesmo tempo. Volume: narração normalizada antes do render; o arquivo final mede −14,3 LUFS e pico de −3,1 dBTP, em AAC estéreo 48 kHz a 320 kbps, com o "moov" no início (Fast Start). Sem quadro vazio nos cortes. **Achado:** por padrão o Remotion grava a cor em faixa completa e BT.601 (`yuvj420p`); com `--color-space=bt709` sai em BT.709 e faixa de TV, como o YouTube recomenda. Compressão (CRF): 18 dá cerca de 16 Mbps, 23 dá 5,5 Mbps (SSIM 0,981 contra o 18) e 26 dá 2,4 Mbps (0,973); a diferença quase não se vê no recorte. **Achado da pesquisa:** a API de publicação do TikTok aceita vídeos de até 10 min, e todas as contas podem postar só 3 min (algumas chegam a 5 ou 10); o TikTok Studio na web aceita até 60 min. **Decisão do usuário (D47):** no TikTok, o vídeo longo vai à mão pelo TikTok Studio na web e os Shorts vão pela API. **Decisão do usuário (D48):** render inteiro (partes só para refazer um trecho), `--color-space=bt709` e CRF 18 para o arquivo final.
- 2.6 Trilhas e o som "Como assim?!", com licença ← *estamos aqui*
  - Do 2.0: a regra de música da conformidade (Biblioteca de Áudio do YouTube ou gerador pago) não encaixa numa esteira automatizada que publica em várias plataformas, porque a biblioteca não tem API e não diz se vale fora do YouTube. Rever a regra aqui.
- 2.7 Custo e tempo por minuto de vídeo
  - Do 2.1: um roteiro de 10 min tem cerca de 7 a 9 mil caracteres. O Starter da ElevenLabs (40 mil caracteres por mês) cobre só 4 ou 5 narrações longas, então os 5 pilotos da fase 3 não cabem nele junto com os testes. Rever a estimativa da D30.
- 2.8 Logo e banner (o banner leva a promessa "do zero ao nerd", D24; espera o parecer sobre a marca, D25)
- 2.9 Protótipo HTML do fluxo de produção

## Fase 3 · Pilotos assistidos

- 3.1 Escolher 5 pautas
- 3.2 Pesquisa com fontes + checagem pelo agente de checagem; o usuário confere uma única vez, para calibrar o agente (D23)
- 3.3 Embalagem
- 3.4 Roteiro
- 3.5 Piloto 1: produzir, revisar e ajustar
- 3.6 Pilotos 2 a 5, registrando tempo, custo e decisões (vira o manual dos agentes)
- 3.7 Publicar e medir
- 3.8 Retrospectiva

## Fase 4 · Design da esteira no OpenBot

- 4.1 Etapas viram tarefas
- 4.2 Agentes, revisores por etapa e revisor final
- 4.3 Arquivos que um agente entrega ao outro
- 4.4 Aprovações humanas
  - Questão aberta: com as pessoas de fora assistindo só por amostragem (D22), como fica a regra de aprovação "nenhum trecho marcado 'pularia' por mais de uma pessoa" (D21) nos vídeos de produção que ninguém de fora assistiu?
- 4.5 Protótipo HTML
- 4.6 Spec + plano revisados pelo Advisor → .md final de design

### Insumos para a fase 4: sugestões do usuário (17/12/2026, ainda não aprovadas como decisão)

Estrutura completa de agentes sugerida:

| # | Agente | Responsabilidade |
|---|---|---|
| 01 | Executive Producer | Coordena toda a operação, distribui tarefas e controla orçamento. |
| 02 | Trend Scout | Identifica tendências, oportunidades e assuntos relevantes. |
| 03 | Research Analyst | Pesquisa informações em fontes confiáveis. |
| 04 | Scriptwriter | Produz roteiros originais, narrativas e analogias. |
| 05 | Fact Checker | Verifica fatos, números, fontes e possíveis alucinações. |
| 06 | Creative Director | Define a direção artística e a linguagem narrativa. |
| 07 | Storyboard Artist | Transforma o roteiro em cenas planejadas. |
| 08 | Visual Artist | Gera imagens, personagens, cenários e ilustrações. |
| 09 | Motion Designer | Produz animações, movimentos e efeitos visuais. |
| 10 | Audio Engineer | Produz narração, trilha sonora e efeitos sonoros. |
| 11 | Video Editor | Monta vídeos, sincroniza áudio e adiciona legendas. |
| 12 | Compliance Officer | Fiscaliza direitos autorais e políticas das plataformas. |
| 13 | SEO & Packaging Specialist | Cria títulos, thumbnails e descrições. |
| 14 | Publishing Manager | Prepara, agenda e publica conteúdos autorizados. |
| 15 | Growth Analyst | Analisa retenção, audiência, receitas e desempenho. |

Correções de organização indicadas pelo usuário:

- O **Video Editor** integra a equipe de criação.
- O **Compliance Officer** é responsável pelo controle de conformidade.
- A **verificação factual** (Fact Checker) também funciona como uma etapa independente de qualidade.

Implantação gradual sugerida: nem todos precisam ser agentes independentes no primeiro momento. Começar com **seis agentes multifuncionais** e, conforme a complexidade aumentar, dividir as responsabilidades até atingir a estrutura completa. (A composição dos seis agentes ainda não foi definida.)

## Fase 5 · Construção (worktree própria)

- 5.1 Um agente por vez, testado isoladamente
- 5.2 Encadear de dois em dois
- 5.3 Rodar de ponta a ponta e comparar com o piloto (sem regressão)

## Fase 6 · Publicação e aprendizado

- 6.1 YouTube por API
- 6.2 TikTok (auditoria, serviço auditado ou rascunho)
- 6.3 ~~Kwai~~ fora dos planos (D41). No lugar: Instagram Reels (antes, checar o @, criar a conta e estudar as regras de publicação automática)
- 6.4 Agente de análise
- 6.5 Aumentar o ritmo

## Fase 7 · Expansão

Mascote, finanças, "A pergunta é sua" e "Prova Real".

---

## Pendências abertas

- **Marca (D25):** o usuário deposita o pedido no INPI, de preferência com um especialista, que também avalia o direito de precedência de usuários anteriores e as classes. Logo e banner (2.8) esperam esse parecer.
- **@ (D26):** YouTube e TikTok garantidos (contas criadas). **Instagram (D41):** checar se o @ está livre; a conta é criada pelo usuário.
- **Conformidade do Instagram (D41):** pesquisar rótulo de IA, música e monetização dos Reels, com fonte e data, e acrescentar ao [conformidade.md](conformidade.md).
- **Voz (D32):** ouvir as narrações longas e confirmar que voz, energia e sotaque se mantêm do minuto 1 ao 7. Se der, colher a opinião de ouvintes de fora. Gerar de novo o trecho do dia seguinte, para conferir a consistência, só quando o usuário liberar créditos da ElevenLabs.
- **Embalagem (0.6):** confirmar o limite de caracteres do título antes do corte no celular e como Shorts, Reels e TikTok tratam a capa dos vídeos (ver [embalagem.md](embalagem.md)).
- **Fato do Short da Torre Eiffel (2.3):** checar quanto a Torre Eiffel cresce no verão (a narração diz "alguns milímetros"; a conta dá centímetros) antes de usar o roteiro como modelo.
- **Imagens para produção (D35):** escolher o fornecedor pela comparação de preços por API da D30; o DaVinci AI fica só no laboratório (termos de uso, cláusula 5.9).
