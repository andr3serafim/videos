# HANDOFF — Projeto "Como Assim?" (sessão de planejamento no claude.ai → Claude Code)

> Documento de passagem. Resume as decisões, regras, pesquisa e o roadmap definidos na sessão de planejamento (17/12/2026).
> Ele não substitui os arquivos de governança: serve de fonte para criá-los. Depois que eles existirem, este arquivo fica arquivado em `docs/handoff/`.

---

## 1. O projeto em uma frase

Canal de vídeos educativos **"Como Assim?"**, para adultos curiosos, que explica assuntos complexos do cotidiano de forma simples. Ele é produzido por uma **esteira automatizada de agentes de IA no OpenBot** (instalado localmente, com Claude como inteligência) e publicado no YouTube (vídeos longos 16:9 e Shorts), TikTok e Kwai.

**Princípio fundamental:** automatizar o processo, não a mediocridade. O diferencial é a qualidade editorial e a experiência de quem assiste, não o volume.

**Comando futuro esperado:** "Produza um vídeo explicando como funciona X, com uma analogia simples, e prepare as versões para todas as plataformas." A equipe de agentes pesquisa, roteiriza, produz, revisa, edita, prepara a publicação, analisa os resultados e aprende com eles.

---

## 2. Regras de trabalho (definidas pelo usuário — obrigatórias)

- Especificar o projeto em detalhe, fazendo perguntas e esclarecendo os requisitos.
- Criar protótipos interativos em HTML para validar design e fluxos principais antes de implementar.
- Pedir todo o contexto necessário e dividir o trabalho em tarefas menores (micro passos são bem-vindos).
- Ajustar conforme o resultado aparece. Recomeçar incorporando os aprendizados se o resultado se afastar demais do esperado.
- Evitar regressões e complexidade desnecessária.
- **Evitar inferências: perguntar o que for necessário.**
- O **Advisor** (o advisor do Claude Code, configurado com Opus) deve sempre revisar design, specs, planos e implementações.
- Trabalhar numa **worktree própria** nas fases de implementação.
- **Um passo de cada vez, sem pular etapas.** O roadmap é um arquivo vivo, atualizado a cada avanço.
- Preferências de comunicação: respostas breves e objetivas, com profundidade quando o assunto exige. Opinião direta quando pedida. Apontar quando uma ideia é ruim e por quê. Manter a posição se estiver certo. Exemplos práticos. Tom animado e ambicioso: o objetivo é ser fora da curva, com uma régua de qualidade alta.

---

## 3. Decisões tomadas

| # | Decisão | Status |
|---|---|---|
| D1 | Nome / marca principal: **"Como Assim?"** (ainda depende de verificar os @ e o INPI na fase 1) | ✅ |
| D2 | Slogan / identidade: "O mundo é complicado. Entender não precisa ser." Missão: transformar assuntos complexos em histórias simples, divertidas e visualmente memoráveis. Personalidade: curiosa, inteligente, bem-humorada e acessível. | ✅ |
| D3 | Público: **adolescentes e adultos curiosos. NÃO é um canal infantil** (configurar "não é conteúdo para crianças"). Inspiração no conceito ELI5. | ✅ |
| D4 | Pilares de temas: (1) tecnologia do dia a dia, (2) ciência do cotidiano, (3) como o mundo funciona por trás. | ✅ |
| D5 | **Finanças, saúde e jurídico ficam fora do lançamento.** O YouTube não monetiza personas de IA nesses temas, e a narração será sintética. Reavaliar na fase 7. | ✅ |
| D6 | **Mascote adiado.** Os primeiros vídeos terão só narração, animação e legenda. Ideia futura: um explorador extraterrestre que chega à Terra e tenta entender o que os humanos acham "normal" (personagem 100% IA, com Character Bible). | ✅ |
| D7 | Formato: vídeo longo 16:9 de **8 a 12 min**. Curtos de **60 a 90 s com roteiro próprio** (não são cortes do longo) e **valem sozinhos**: uma ideia, fechada e com loop. | ✅ |
| D8 | Gancho: a pergunta "como assim…?" como texto na tela nos primeiros 3 s, seguida de analogia → explicação em camadas → surpresa final. | ✅ |
| D9 | Thumbnail: 2 a 4 palavras grandes sobre o tema + **selo pequeno fixo "explica como se eu tivesse 10"** num canto. | ✅ |
| D10 | Narrador: voz sintética fixa, que nunca muda depois de escolhida. Candidatas: **ElevenLabs v4** (melhor qualidade), **Gemini 3.8 Flash TTS** (melhor custo-benefício), Fish Audio (alternativa). Escolha final por **teste cego** (fase 2.1). | 🟡 teste pendente |
| D11 | Personagem / visual 100% feito com IA (o usuário não quer ilustrador). | ✅ |
| D12 | Disponibilidade do usuário: **8 h por dia**. Ritmo inicial: **3 a 4 vídeos longos por semana + 2 curtos por dia**. Subir para 1 longo por dia quando os pilotos provarem a qualidade. | ✅ |
| D13 | Revisão: o Advisor (Opus) + **um agente revisor por etapa** da esteira + **um revisor final** de conformidade e qualidade. | ✅ |
| D14 | OpenBot **instalado localmente** (implica que a máquina precisa estar ligada quando as rotinas rodarem). | ✅ |
| D15 | Pasta local: `D:\andr3\videos` · Repositório: https://github.com/andr3serafim/videos.git | ✅ |

### DNA criativo V1 (item 0.4 do roadmap) — 🟡 aguarda aprovação formal

- 🌌 **Viagem Impossível:** toda vez, uma cena-assinatura que só a IA consegue "filmar" (encolher até dentro de um chip, pegar carona num fóton). É **sempre apresentada como metáfora** ("imagine que…") para não ensinar física errada. A thumbnail e o gancho saem dela.
- 🎨 **Um único estilo de arte:** a aposta é o **diorama de papel**; o plano B é a **planta neon**. A decisão sai de um teste de 30 s em movimento: se a IA não mantiver a consistência entre as cenas, fica o neon.
- 🎚️ **3 Níveis** (10 anos → o que a escola não contou → modo nerd) **como ritmo, só nos vídeos longos.** O gancho vem primeiro e o Nível 1 dura menos de 1 min. Se o tema não tiver um bom Nível 3, não forçar. Os níveis aparecem como marcadores na tela.
- 📦 **A embalagem vem antes do roteiro:** o título é a pergunta, e a thumb sai da Viagem Impossível no estilo do canal.
- ✅ **Selo "checado com fontes"** só pode ser usado se existir **uma etapa humana do usuário conferindo as fontes** antes de publicar.
- 🔊 **Primeiro a voz.** O som-marca "Como assim?!" entra só nos momentos de revelação, nunca na abertura.
- ⏸️ **Adiados:** "A pergunta é sua" (só quando houver comentários reais; até lá, usar dúvidas reais de busca, com enquadramento honesto) e "Prova Real" (só quando existir um experimento seguro que o usuário mesmo testou).
- **Como medir:** retenção nos primeiros 30 s e nas transições entre níveis; pico de re-assistida na Viagem (sem pico em 3 a 5 vídeos, a cena não entrega o "uau"); "Testar e comparar" do YouTube para thumbnails (CTR); taxa de swipe-away nos Shorts (taxa alta = o problema é o primeiro frame).

### Regras de conformidade (item 0.5) — 🟡 aguarda aprovação formal

**YouTube**
- "Não é conteúdo para crianças", no canal e em cada vídeo.
- Rótulo de IA: só é obrigatório para conteúdo **realista**. Manter o visual estilizado (sem fotorrealismo). Se algum cenário parecer real, marcar "Sim".
- **Nunca clonar a voz de outra pessoa.**
- Originalidade: cada vídeo com analogia própria, arco narrativo e roteiro escrito do zero (evita a regra contra "conteúdo genérico, repetitivo ou de template").
- Imagens só geradas por nós ou licenciadas. Música só da Biblioteca de Áudio do YouTube ou de um gerador com licença comercial paga. Nunca trechos de filmes, TV ou outros criadores. Fontes de letra só com licença comercial.
- Toda afirmação com fonte registrada no arquivo de pesquisa, conferida pelo revisor e pelo usuário.
- Título e thumb nunca prometem algo que o vídeo não entrega.

**TikTok e Kwai**
- Rotular a IA quando houver conteúdo realista.
- Vídeos com mais de 1 min para o programa de recompensas. Arquivo limpo por plataforma, sem marca d'água de outra.

**Licenças de ferramentas**
- O plano grátis da ElevenLabs e o plano grátis da Fish Audio **não têm licença comercial**. Na Fish Audio, mesmo no plano pago, só vale para vozes próprias ou verificadas (as vozes da biblioteca da comunidade não servem).
- Os modelos abertos XTTS v2 e F5-TTS (inclusive o F5 PT-BR) são **não comerciais**. Os abertos com licença comercial são Qwen3-TTS (Apache 2.0) e Chatterbox (MIT), mas têm qualidade inferior.

**Marca:** consultar e registrar no INPI. A proteção autoral de imagens 100% IA é incerta, por isso o registro de marca é a proteção principal.

---

## 4. Pesquisa de referência (fatos verificados em 17/12/2026)

- **YouTube — conteúdo inautêntico (atualização de 16/07/2026):** três categorias não monetizáveis: (1) genérico, repetitivo ou de template; (2) insatisfatório ou chocante, incluindo conteúdo sem arco narrativo e imagens enganosas; (3) **personas de IA em temas sensíveis** (saúde, finanças, jurídico, política). Fontes: tubefilter.com/2026/07/13/youtube-inauthentic-content-monetization-policy-update/ · techcrunch.com/2026/07/20/youtube-clarifies-policies-around-ai-slop-and-upsetting-videos/
- **YPP:** hoje são 1.000 inscritos + 4.000 h em 12 meses ou 10 M de views de Shorts em 90 dias. **A partir de 01/02/2027, canais novos precisam de 8.000 h em 365 dias ou 20 M de views de Shorts em 90 dias.** Conclusão: o vídeo longo é o motor da monetização, e os Shorts são vitrine. Fontes: support.google.com/youtube/answer/72851 · canaltech.com.br (youtube-muda-regras-e-dificulta-monetizacao-de-novos-canais)
- **TikTok Creator Rewards (Brasil):** 18+, 10 mil seguidores, 100 mil views em 30 dias, vídeos originais com mais de 1 min. O RPM no Brasil é baixo.
- **Divulgação de IA:** YouTube: support.google.com/youtube/answer/14328491 · TikTok: support.tiktok.com/en/using-tiktok/creating-videos/ai-generated-content
- **Postagem automática no TikTok:** apps não auditados só publicam em modo privado (até 5 usuários em 24 h). Para publicar publicamente: passar pela auditoria do TikTok, usar um serviço já auditado ou mandar como rascunho e publicar com um clique. Fonte: developers.tiktok.com/doc/content-sharing-guidelines. **Kwai: verificar como postar automaticamente (pendente).**
- **TTS (preço por 1 M de caracteres, novembro/2026):** ElevenLabs v4/v3 US$ 80; Flash/Turbo US$ 40. Fish Audio ~US$ 15. Gemini 3.8 Flash TTS cobra por tokens de áudio (US$ 9 por 1 M de tokens de saída até o fim de 2026). O ElevenLabs Starter (cerca de US$ 6/mês) é o plano mais barato com licença comercial.
- **OpenBot** (openbot.run/guides), aplicativo desktop:
  - Cada agente tem workspace próprio (`~/OpenBot/Agents/<id>`) e memória própria. **Os agentes NÃO compartilham memória.** A passagem de trabalho é feita por arquivos em `~/OpenBot/Shared`.
  - **Canais** reúnem vários agentes, com um agente líder.
  - A página **Workflows** encadeia etapas, tem etapas de **aprovação humana** e agendamento.
  - **Routines** são instruções agendadas.
  - Provedor Claude via Claude Code.
  - A máquina precisa estar ligada para rodar.
  - Não renderiza vídeo por conta própria: voz, imagem e montagem vão ser scripts e ferramentas executados pelos agentes.
  - Guias úteis: openbot-101, ai-agents-for-content-creation, ai-agent-workflows.

---

## 5. Roadmap (arquivo vivo — atualizar a cada avanço)

**Fase 0 · Fundação** ← *estamos aqui*
- 0.1 Identidade ✅
- 0.2 Pilares ✅
- 0.3 Formato ✅
- 0.4 DNA criativo V1 🟡
- 0.5 Regras de conformidade 🟡
- 0.6 Regras de embalagem (título e thumbnail) ⏳
- 0.7 Ritmo de publicação e critérios de sucesso dos pilotos ⏳
- 0.8 Pontos de participação humana (pauta, fontes, corte final) ⏳

**Fase 1 · Marca e contas**
- 1.1 Verificar se os @ estão livres (YouTube, TikTok, Kwai)
- 1.2 Consultar o INPI
- 1.3 Nome final e um plano B
- 1.4 Criar um e-mail dedicado com verificação em duas etapas
- 1.5 Criar e configurar as contas ("não é para crianças", idioma, país)

**Fase 2 · Laboratório de ferramentas**
- 2.1 Teste cego de voz → voz oficial
- 2.2 Protótipo HTML com 3 direções de arte
- 2.3 Teste de 30 s em movimento
- 2.4 Legenda
- 2.5 Montagem e renderização
- 2.6 Trilhas e o som "Como assim?!", com licença
- 2.7 Custo e tempo por minuto de vídeo
- 2.8 Logo e banner
- 2.9 Protótipo HTML do fluxo de produção

**Fase 3 · Pilotos assistidos**
- 3.1 Escolher 5 pautas
- 3.2 Pesquisa com fontes + checagem do usuário
- 3.3 Embalagem
- 3.4 Roteiro
- 3.5 Piloto 1: produzir, revisar e ajustar
- 3.6 Pilotos 2 a 5, registrando tempo, custo e decisões (vira o manual dos agentes)
- 3.7 Publicar e medir
- 3.8 Retrospectiva

**Fase 4 · Design da esteira no OpenBot**
- 4.1 Etapas viram tarefas
- 4.2 Agentes, revisores por etapa e revisor final
- 4.3 Arquivos que um agente entrega ao outro
- 4.4 Aprovações humanas
- 4.5 Protótipo HTML
- 4.6 Spec + plano revisados pelo Advisor → .md final de design

**Fase 5 · Construção** (worktree própria)
- 5.1 Um agente por vez, testado isoladamente
- 5.2 Encadear de dois em dois
- 5.3 Rodar de ponta a ponta e comparar com o piloto (sem regressão)

**Fase 6 · Publicação e aprendizado**
- 6.1 YouTube por API
- 6.2 TikTok (auditoria, serviço auditado ou rascunho)
- 6.3 Kwai
- 6.4 Agente de análise
- 6.5 Aumentar o ritmo

**Fase 7 · Expansão:** mascote, finanças, "A pergunta é sua" e "Prova Real".

---

## 6. Próximos passos na nova sessão (nesta ordem, um de cada vez)

1. Confirmar que `D:\andr3\videos` está ligado ao remoto `https://github.com/andr3serafim/videos.git`.
2. **Propor** (sem criar ainda) a estrutura de governança, por exemplo `docs/roadmap.md`, `docs/decisoes.md` (registro de decisões numeradas), `docs/contexto.md`, `docs/conformidade.md`, `docs/pesquisa/` e `docs/handoff/`, e esperar a aprovação do usuário.
3. Criar os arquivos aprovados a partir deste handoff, sem perder informação, e fazer commit.
4. O usuário roda **`/init`** (comando nativo) para gerar o `CLAUDE.md` já com os documentos presentes. Depois, revisar o `CLAUDE.md` junto com o usuário para garantir que as regras da seção 2 estão nele.
5. Commit + push.
6. Retomar o roadmap em **0.4 / 0.5** (pedir aprovação formal) e seguir para **0.6**.
