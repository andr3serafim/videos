# Teste 2.4 — legenda

O texto da legenda sai sempre do roteiro (D40). Da transcrição só se aproveitam os tempos das palavras.

- `comparar.py`: mostra onde a transcrição difere do roteiro. Serve para conferir se o TTS pulou ou trocou palavras.
- `alinhar.py`: encaixa o roteiro exato nos tempos da transcrição e gera `<saída>.json` (palavras com `text`, `startMs` e `endMs`, no mesmo formato de `formigas-palavras.json`, lido pelo componente de legenda dos Shorts; o `text` não leva o espaço inicial que o Whisper põe) e `<saída>.srt` (até 2 linhas de 42 caracteres e até 6 s por bloco, para as plataformas). Ele descarta os trechos que o Whisper repete, corta o fim de palavra esticado pela pausa (máximo de 1,5 s), dá pelo menos 0,1 s a cada palavra e reparte o tempo das palavras trocadas pelo tamanho de cada uma.

Só biblioteca padrão. A transcrição vem do Whisper local do Remotion:

```bash
cd ../2.3-movimento/remotion
npx remotion whisper transcribe <audio> --language pt --output ../../2.4-legenda/saida/<nome>-bruto.json
cd ../../2.4-legenda
python comparar.py <roteiro.md> saida/<nome>-bruto.json
python alinhar.py <roteiro.md> saida/<nome>-bruto.json saida/<nome>
```

O roteiro pode ter as linhas `<!-- texto -->` e `<!-- fim -->` (roteiro longo) ou uma seção `## Roteiro` com o texto em citação (roteiro de Short). Áudio, transcrições e saídas ficam em `saida/`, fora do git.
