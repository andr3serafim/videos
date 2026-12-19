#!/usr/bin/env bash
# Teste 2.3 — vídeo gerado (PixVerse V7, 720p) ampliado para 1080x1920, lado a lado com a câmera 2D do Remotion.
# Uso (Git Bash, nesta pasta), depois de baixar saida/q01b-pixverse.mp4 e rodar depthflow/comparar.sh (q01-2d.mp4).
set -euo pipefail
FF=$(ls -d "$LOCALAPPDATA"/Microsoft/WinGet/Packages/Gyan.FFmpeg*/*/bin/ffmpeg.exe | head -1)
FONT="C\\:/Windows/Fonts/arialbd.ttf"
rot() { echo "drawtext=fontfile='$FONT':text='$1':fontsize=54:fontcolor=white:box=1:boxcolor=black@0.75:boxborderw=18:x=(w-tw)/2:y=60"; }
"$FF" -v error -y -i saida/q01b-pixverse.mp4 -vf "scale=1080:1920:flags=lanczos,fps=30,setsar=1" -t 3 -c:v libx264 -crf 16 -pix_fmt yuv420p saida/q01b-pixverse-1080.mp4
"$FF" -v error -y -i ../depthflow/saida/q01-2d.mp4 -i saida/q01b-pixverse-1080.mp4 -filter_complex "[0]trim=0:3,setpts=PTS-STARTPTS,$(rot 'Remotion - camera 2D')[a];[1]$(rot 'PixVerse V7 (720p ampliado)')[b];[a][b]hstack" -c:v libx264 -crf 20 -pix_fmt yuv420p saida/q01b-comparativo.mp4
echo pronto
