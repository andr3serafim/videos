# 2.5 Montagem e renderização

Teste de ponta a ponta do vídeo longo (7,9 min) no Remotion, sem créditos. Quadros provisórios (os que já tínhamos, em ciclo); o teste é da esteira, não da arte.

- `cortes.py`: lista de cenas a partir dos tempos por palavra do `alinhar.py` (corte em fim de frase, 5 a 7 s). Saída em `../2.3-movimento/remotion/src/longo-cenas.json` (66 cenas).
- Composição `VideoLongo` em `../2.3-movimento/remotion/src/VideoLongo.tsx`: gancho aprovado (D44) nos 6 s iniciais e uma cena por trecho, com câmera 2D.
- Narração normalizada antes do render (ffmpeg `loudnorm`, duas passadas, −14 LUFS, estéreo 48 kHz): `public/longo/narracao-14lufs.wav` (fora do git).
- `partes.sh N`: render em N partes sem som, junção sem reencodar e o som inteiro por cima.

Render do arquivo final (D48: render inteiro, BT.709, CRF 18):

```
npx remotion render VideoLongo saida/longo.mp4 --color-space=bt709 --crf=18 --concurrency=12
```

O `partes.sh` fica só para refazer um trecho; no teste, não ganhou tempo.

Os vídeos ficam em `saida/` (fora do git).
