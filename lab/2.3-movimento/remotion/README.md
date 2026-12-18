# Teste Remotion — Mundo de nanquim (2.3)

Vídeo de 15 s (1920×1080, 30 fps) feito só com código a partir de uma imagem estática e da narração oficial já gravada.

- Composição: `src/NanquimEiffel.tsx` (id `NanquimEiffel`).
- Mídia em `public/` (fora do git): `eiffel-mundo.jpg` (de `lab/2.2-arte/saida/r4/`) e `narracao.mp3` (de `lab/2.1-voz/saida/bruto/05-masculina.mp3`).
- Skills oficiais do Remotion (fora do git; reinstalar com `npx remotion skills add`).

Composições: `NanquimEiffel` (16:9, 15 s) e `ShortEiffel` (9:16, 30 s, `src/ShortEiffel.tsx`, legendas em `src/palavras.json`, geradas com `npx remotion whisper transcribe public/narracao-30s.wav --language pt`). A mídia de `public/` se recria com `bash preparar-midia.sh`.

```bash
npm i
bash preparar-midia.sh
npx remotion studio                       # pré-visualizar
npx remotion render NanquimEiffel out/nanquim-eiffel-15s.mp4
npx remotion render ShortEiffel out/short-eiffel-30s.mp4   # stills de teste: use --muted com --frames
```

Licença: grátis para indivíduos e equipes de até 3 pessoas, inclusive uso comercial (ver `docs/pesquisa/ferramentas-video.md`).
