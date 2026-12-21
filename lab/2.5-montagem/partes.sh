#!/usr/bin/env bash
# Teste 2.5: render do vídeo longo em partes (sem som), junção sem reencodar e som inteiro por cima.
# Uso: bash partes.sh <n_partes>   (roda a partir de lab/2.5-montagem)
set -euo pipefail
N=${1:-4}
TOTAL=14208
R=../2.3-movimento/remotion
S=$(pwd)/saida
FF=$(ls -d "$LOCALAPPDATA"/Microsoft/WinGet/Packages/Gyan.FFmpeg*/*/bin/ffmpeg.exe | head -1)
: > "$S/partes.txt"
ini=$(date +%s)
for ((i = 0; i < N; i++)); do
  a=$((TOTAL * i / N)); b=$((TOTAL * (i + 1) / N - 1))
  (cd "$R" && npx remotion render VideoLongo "$S/parte$i.mp4" --frames=$a-$b --muted --color-space=bt709 --crf=18 --concurrency=12 --log=error)
  echo "file 'parte$i.mp4'" >> "$S/partes.txt"
done
meio=$(date +%s)
"$FF" -v error -y -f concat -safe 0 -i "$S/partes.txt" -i "$R/public/longo/narracao-14lufs.wav" \
  -map 0:v -map 1:a -c:v copy -c:a aac -b:a 320k -ar 48000 -movflags +faststart -shortest "$S/longo-partes.mp4"
fim=$(date +%s)
echo "partes: $((meio - ini)) s de render + $((fim - meio)) s de junção"
