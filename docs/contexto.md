# Contexto — Projeto "Como Assim?"

> Fonte: sessão de planejamento de 17/12/2026 (`docs/handoff/HANDOFF.md`).
> Documentos relacionados: [decisoes.md](decisoes.md) · [roadmap.md](roadmap.md) · [dna-criativo.md](dna-criativo.md) · [conformidade.md](conformidade.md) · [pesquisa/](pesquisa/)

---

## Regras de trabalho (definidas pelo usuário — obrigatórias)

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

## O projeto em uma frase

Canal de vídeos educativos **"Como Assim?"**, para adultos curiosos, que explica assuntos complexos do cotidiano de forma simples. Ele é produzido por uma **esteira automatizada de agentes de IA no OpenBot** (instalado localmente, com Claude como inteligência) e publicado assim (D41): vídeos longos 16:9 no YouTube e no TikTok; Shorts 9:16 no YouTube Shorts, no Instagram Reels e no TikTok. O Kwai saiu dos planos.

**Princípio fundamental:** automatizar o processo, não a mediocridade. O diferencial é a qualidade editorial e a experiência de quem assiste, não o volume.

**Comando futuro esperado:** "Produza um vídeo explicando como funciona X, com uma analogia simples, e prepare as versões para todas as plataformas." A equipe de agentes pesquisa, roteiriza, produz, revisa, edita, prepara a publicação, analisa os resultados e aprende com eles.

---

## O papel deste repositório (D16, D17)

Este repositório guarda a **base do projeto**: governança, decisões, regras, pesquisa, especificações e protótipos. **A esteira automatizada de produção roda nos agentes do OpenBot**: os vídeos dela não são criados aqui. Primeiro estabelecemos a base inteira; depois construímos a esteira.

Os testes do laboratório de ferramentas (fase 2) e os pilotos assistidos (fase 3) são produzidos **neste repositório**.
