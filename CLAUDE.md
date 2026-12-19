# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## O que é este repositório

A base do canal de vídeos educativos **"Como Assim?"** (vídeos longos 16:9 no YouTube e no TikTok; Shorts 9:16 no YouTube Shorts, Instagram Reels e TikTok; D41). Ele guarda a governança, as decisões, as regras, a pesquisa, as especificações e os protótipos HTML.

- **D16:** a esteira automatizada de produção roda nos agentes do **OpenBot** (instalado localmente, com Claude como inteligência). Os vídeos dela não são criados aqui.
- **D17:** os testes do laboratório de ferramentas (fase 2) e os pilotos assistidos (fase 3) são produzidos **neste repositório**.

Os documentos ficam em `docs/`. Os testes do laboratório (D17) ficam em `lab/`, uma pasta por item do roadmap (ex.: `lab/2.1-voz/`), com scripts Python só de biblioteca padrão e o ffmpeg (instalado via winget). Áudio, vídeo, chaves (`.env`) e notas de ouvintes ficam fora do git (ver `.gitignore`). Ainda não há build nem testes automatizados.

## Regras de trabalho (do usuário — obrigatórias)

A fonte destas regras é [docs/contexto.md](docs/contexto.md). Se uma delas mudar, atualizar os dois arquivos.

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

## Como manter os documentos

- [docs/roadmap.md](docs/roadmap.md) diz onde estamos (marcador "← *estamos aqui*") e quais são as pendências abertas. Ler antes de começar qualquer trabalho. A cada passo concluído, atualizar o status e mover o marcador.
- [docs/decisoes.md](docs/decisoes.md) é o registro numerado (D1, D2…). Uma decisão nunca é renumerada nem apagada: se for revista, registrar uma decisão nova que substitui a antiga. Toda decisão nova do usuário entra aqui.
- Status: ✅ decidido · 🟡 pendente (teste ou aprovação formal) · ⏳ não iniciado. **Nunca promover 🟡 para ✅ sem a aprovação explícita do usuário.** O que está pendente hoje fica na seção "Pendências abertas" do roadmap.
- `docs/pesquisa/`: cada fato traz a data de verificação e a URL da fonte. Reverificar antes de basear uma decisão nele, porque regras de plataforma e preços mudam.
- `docs/handoff/HANDOFF.md` é um arquivo histórico. Não editar.
- Sugestões do usuário ainda não aprovadas ficam como insumo na fase do roadmap a que se referem, por exemplo a estrutura de agentes na fase 4. Elas não viram decisão sem aprovação.

## Restrições de conteúdo que valem para tudo

- Público: adolescentes e adultos. **Não é conteúdo para crianças** (D3).
- Finanças, saúde e jurídico ficam fora do lançamento (D5), porque o YouTube não monetiza personas de IA nesses temas.
- Visual estilizado, sem fotorrealismo. Nunca clonar a voz de outra pessoa. Só usar material gerado por nós ou com licença comercial. Os detalhes estão em [docs/conformidade.md](docs/conformidade.md).

## Ambiente

- Windows 11. Pasta `D:\andr3\videos`. Remoto `origin` = https://github.com/andr3serafim/videos.git, branch `main`.
- Python 3.15 disponível (`python` / `py`).
- Node 26 disponível. Exceção à regra de "só Python": o teste do Remotion em `lab/2.3-movimento/remotion/` é um projeto Node, feito a pedido do usuário. Lá, `node_modules/`, `out/`, `public/` e as skills instaladas ficam fora do git.
- Outra exceção, aprovada pelo usuário: o teste do DepthFlow em `lab/2.3-movimento/depthflow/` usa um ambiente isolado em `env/` (uv, Python 3.12, PyTorch de CPU, caches e modelo), fora do git. Apagar `env/` desfaz tudo. Usar só o modelo Depth Anything V2 Small (Apache-2.0).
