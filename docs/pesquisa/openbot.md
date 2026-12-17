# Pesquisa — OpenBot

> Fatos verificados em 17/12/2026 (sessão de planejamento, `docs/handoff/HANDOFF.md`). Reverificar antes de decisões que dependam deles.
> Fonte: openbot.run/guides (aplicativo desktop). Decisões relacionadas: D14 e D16 em [../decisoes.md](../decisoes.md).

- Cada agente tem workspace próprio (`~/OpenBot/Agents/<id>`) e memória própria. **Os agentes NÃO compartilham memória.** A passagem de trabalho é feita por arquivos em `~/OpenBot/Shared`.
- **Canais** reúnem vários agentes, com um agente líder.
- A página **Workflows** encadeia etapas, tem etapas de **aprovação humana** e agendamento.
- **Routines** são instruções agendadas.
- Provedor Claude via Claude Code.
- A máquina precisa estar ligada para rodar.
- Não renderiza vídeo por conta própria: voz, imagem e montagem vão ser scripts e ferramentas executados pelos agentes.
- Guias úteis: openbot-101, ai-agents-for-content-creation, ai-agent-workflows.
