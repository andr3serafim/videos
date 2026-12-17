# Registro de decisões

> Numeração sequencial e permanente: uma decisão nunca é renumerada nem apagada. Se for revista, registrar uma nova decisão que a substitui e marcar a antiga.
> Legenda: ✅ decidido · 🟡 pendente (teste ou aprovação formal) · ⏳ não iniciado
> D1–D15: sessão de planejamento de 17/12/2026 (`docs/handoff/HANDOFF.md`).

| # | Decisão | Status |
|---|---|---|
| D1 | Nome / marca principal: **"Como Assim?"** (ainda depende de verificar os @ e o INPI na fase 1) *(Mantido depois da consulta ao INPI: ver D25.)* | ✅ |
| D2 | Slogan / identidade: "O mundo é complicado. Entender não precisa ser." Missão: transformar assuntos complexos em histórias simples, divertidas e visualmente memoráveis. Personalidade: curiosa, inteligente, bem-humorada e acessível. | ✅ |
| D3 | Público: **adolescentes e adultos curiosos. NÃO é um canal infantil** (configurar "não é conteúdo para crianças"). Inspiração no conceito ELI5. | ✅ |
| D4 | Pilares de temas: (1) tecnologia do dia a dia, (2) ciência do cotidiano, (3) como o mundo funciona por trás. | ✅ |
| D5 | **Finanças, saúde e jurídico ficam fora do lançamento.** O YouTube não monetiza personas de IA nesses temas, e a narração será sintética. Reavaliar na fase 7. | ✅ |
| D6 | **Mascote adiado.** Os primeiros vídeos terão só narração, animação e legenda. Ideia futura: um explorador extraterrestre que chega à Terra e tenta entender o que os humanos acham "normal" (personagem 100% IA, com Character Bible). | ✅ |
| D7 | Formato: vídeo longo 16:9 de **8 a 12 min**. Curtos de **60 a 90 s com roteiro próprio** (não são cortes do longo) e **valem sozinhos**: uma ideia, fechada e com loop. | ✅ |
| D8 | Gancho: a pergunta "como assim…?" como texto na tela nos primeiros 3 s, seguida de analogia → explicação em camadas → surpresa final. | ✅ |
| D9 | Thumbnail: 2 a 4 palavras grandes sobre o tema + **selo pequeno fixo "explica como se eu tivesse 10"** num canto. *(Selo removido pela D24.)* | ✅ |
| D10 | Narrador: voz sintética fixa, que nunca muda depois de escolhida. Candidatas: **ElevenLabs v4** (melhor qualidade), **Gemini 3.8 Flash TTS** (melhor custo-benefício), Fish Audio (alternativa). Escolha final por **teste cego** (fase 2.1). | 🟡 teste pendente |
| D11 | Personagem / visual 100% feito com IA (o usuário não quer ilustrador). | ✅ |
| D12 | Disponibilidade do usuário: **8 h por dia**. Ritmo inicial: **3 a 4 vídeos longos por semana + 2 curtos por dia**. Subir para 1 longo por dia quando os pilotos provarem a qualidade. *(Início do ritmo e gatilho de escala revistos pela D21.)* | ✅ |
| D13 | Revisão: o Advisor (Opus) + **um agente revisor por etapa** da esteira + **um revisor final** de conformidade e qualidade. | ✅ |
| D14 | OpenBot **instalado localmente** (implica que a máquina precisa estar ligada quando as rotinas rodarem). | ✅ |
| D15 | Pasta local: `D:\andr3\videos` · Repositório: https://github.com/andr3serafim/videos.git | ✅ |
| D16 | **A esteira automatizada de produção roda nos agentes do OpenBot**: os vídeos dela não são criados neste repositório. O repositório guarda a base: governança, decisões, regras, pesquisa, especificações e protótipos. Primeiro a base inteira, depois a esteira. (17/12/2026) | ✅ |
| D17 | Os testes do laboratório de ferramentas (fase 2) e os pilotos assistidos (fase 3) são produzidos **neste repositório**. Só a esteira automatizada roda no OpenBot (D16). (17/12/2026) | ✅ |
| D18 | **DNA criativo V1 aprovado** (item 0.4), conforme [dna-criativo.md](dna-criativo.md). (17/12/2026) *(Selo "checado com fontes" removido pela D23. Nível 1 renomeado pela D24.)* | ✅ |
| D19 | **Regras de conformidade aprovadas** (item 0.5), conforme [conformidade.md](conformidade.md), incluindo o visual estilizado, sem fotorrealismo. (17/12/2026) *(Quem confere as fontes revisto pela D23.)* | ✅ |
| D20 | **Regras de embalagem aprovadas** (item 0.6), conforme [embalagem.md](embalagem.md). Título no formato C: a pergunta que alguém digitaria na busca, com a surpresa dentro; o "Como assim?!" fica no gancho e no som das revelações, não no título. (17/12/2026) | ✅ |
| D21 | **Ritmo e critérios dos pilotos aprovados** (item 0.7), conforme [ritmo-e-pilotos.md](ritmo-e-pilotos.md). Pilotos sem calendário; o ritmo da D12 só começa quando a esteira passar na ficha "Arrebatou?" (5.3); 1 longo por dia após 10 vídeos seguidos aprovados; o piloto com a melhor ficha vira o padrão-ouro. (17/12/2026) *(Pessoas de fora e curtos por amostragem após os pilotos: complementado pela D22.)* | ✅ |
| D22 | **Princípio da participação humana e item 0.8 aprovados**, conforme [participacao-humana.md](participacao-humana.md). O usuário só decide o que é crucial e que um agente não consegue fazer; todo o resto fica com os agentes e revisores. Pontos do usuário: pauta e embalagem semanal (aprovação final do assunto; resolve a pendência da D20), corte final de todo longo com a ficha, referências visuais quando pedidas; curtos e pessoas de fora por amostragem. (17/12/2026) | ✅ |
| D23 | **Checagem de fontes delegada a um agente** separado do que pesquisa, no dossiê antes do roteiro, com o revisor final conferindo roteiro × dossiê. O usuário confere uma única vez nos pilotos, para calibrar. **Revisa a D19** (antes: conferida pelo revisor e pelo usuário) e **a D18** (o selo "checado com fontes" sai; as fontes vão na descrição, sem selo). (17/12/2026) | ✅ |
| D24 | **Sem o selo "explica como se eu tivesse 10" e sem idade nos níveis.** Uma idade abaixo de 13 anos em toda thumbnail podia levar o YouTube a classificar o canal como infantil (contra a D3; ver [pesquisa/youtube.md](pesquisa/youtube.md)). A thumb fica só com as 2 a 4 palavras e a Viagem Impossível. Os níveis passam a ser **"Do zero" → "O que a escola não contou" → "Modo nerd"**. A promessa de explicação simples ("do zero ao nerd") vai para o banner e para o "Sobre" do canal. **Revisa a D9 e a D18.** (17/12/2026) | ✅ |
| D25 | **Manter "Como Assim?" e pedir o registro no INPI.** O registro que bloqueava a marca na classe 41 foi extinto em 10/11/2026 (ver [pesquisa/marca.md](pesquisa/marca.md)). O pedido é feito pelo usuário, de preferência com um agente de propriedade industrial avaliando antes. Logo e banner (2.8) esperam o parecer. O nome é mantido apesar de existirem dezenas de canais homônimos pequenos no YouTube. (17/12/2026) | ✅ |
| D26 | **@ do canal:** `@comoassimexplicaa` no YouTube e `@comoassimexplica` no TikTok e no Kwai (ver [pesquisa/tiktok-kwai.md](pesquisa/tiktok-kwai.md)). Risco conhecido e aceito pelo usuário: no YouTube, `@comoassimexplica` pertence a outro canal "Como Assim?" com proposta igual à nossa, e quem digitar o @ do TikTok ou do Kwai no YouTube cai nele. Precaução: o link direto do canal do YouTube fica sempre na bio do TikTok e do Kwai. (17/12/2026) | ✅ |
