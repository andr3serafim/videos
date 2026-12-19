#!/usr/bin/env bash
# Teste 2.3 — monta os comparativos lado a lado: câmera 2D (zoom/pan, como o Remotion) × DepthFlow.
# Uso (Git Bash, nesta pasta), depois de parallax.py: bash comparar.sh
set -euo pipefail
FF=$(ls -d "$LOCALAPPDATA"/Microsoft/WinGet/Packages/Gyan.FFmpeg*/*/bin/ffmpeg.exe | head -1)
Q=../remotion/public/formigas
S=saida
FONT="C\\:/Windows/Fonts/arialbd.ttf"
rot() { echo "drawtext=fontfile='$FONT':text='$1':fontsize=54:fontcolor=white:box=1:boxcolor=black@0.75:boxborderw=18:x=(w-tw)/2:y=60"; }

# câmera 2D: empurrão suave de 1,00 a 1,13 em 4 s (q01 e q05)
for n in q01 q05; do
  "$FF" -v error -y -loop 1 -i $Q/$n.jpg -t 4 -vf "scale=3060:5440,zoompan=z='1+0.13*(0.5-0.5*cos(PI*on/119))':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=120:s=1080x1920:fps=30,setsar=1" -pix_fmt yuv420p $S/$n-2d.mp4
  "$FF" -v error -y -i $S/$n-2d.mp4 -i $S/$n-depthflow.mp4 -filter_complex "[0]$(rot 'camera 2D')[a];[1]$(rot 'DepthFlow')[b];[a][b]hstack" -c:v libx264 -crf 20 -pix_fmt yuv420p $S/$n-comparativo.mp4
done

# trilha sobreposta (q13): a mesma trilha amarela fixa, em multiply, sobre a imagem parada e sobre o DepthFlow
"$FF" -v error -y -loop 1 -i $Q/q13.jpg -t 4 -vf "scale=1080:1920,fps=30,setsar=1" -pix_fmt yuv420p $S/q13-2d.mp4
for n in 2d depthflow; do
  "$FF" -v error -y -i $S/q13-$n.mp4 -loop 1 -i $S/trilha.png -filter_complex "[1]format=gbrp,scale=1080:1920[t];[0]format=gbrp[v];[v][t]blend=all_mode=multiply:shortest=1,format=yuv420p" -t 4 $S/q13-$n-trilha.mp4
done
"$FF" -v error -y -i $S/q13-2d-trilha.mp4 -i $S/q13-depthflow-trilha.mp4 -filter_complex "[0]$(rot 'imagem parada')[a];[1]$(rot 'DepthFlow')[b];[a][b]hstack" -c:v libx264 -crf 20 -pix_fmt yuv420p $S/q13-comparativo.mp4
echo pronto
