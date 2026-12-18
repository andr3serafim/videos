#!/usr/bin/env bash
# Recria a mídia local de public/ (fora do git) para as composições de teste.
# Uso (Git Bash, na pasta do projeto): bash preparar-midia.sh
set -euo pipefail
FF=$(ls -d "$LOCALAPPDATA"/Microsoft/WinGet/Packages/Gyan.FFmpeg*/*/bin/ffmpeg.exe | head -1)
mkdir -p public/sfx

# Narração oficial (teste 2.1, voz "ComoAssim design masculina") e a imagem da rodada 4
cp ../../2.1-voz/saida/bruto/05-masculina.mp3 public/narracao.mp3
cp ../../2.2-arte/saida/r4/eiffel-mundo.jpg public/eiffel-mundo.jpg

# Narração editada para ~29,4 s (corta "a torre, inaugurada em 1889," e encurta pausas)
"$FF" -v error -y -i public/narracao.mp3 -filter_complex "[0]atrim=0:3.20,asetpts=PTS-STARTPTS,afade=t=out:st=3.15:d=0.05[a];[0]atrim=3.55:12.85,asetpts=PTS-STARTPTS,afade=t=in:d=0.03[b];[0]atrim=13.00:19.10,asetpts=PTS-STARTPTS,afade=t=in:d=0.03[c];[0]atrim=19.20:26.30,asetpts=PTS-STARTPTS,afade=t=in:d=0.03[d];[0]atrim=26.45:27.30,asetpts=PTS-STARTPTS,afade=t=in:d=0.03,afade=t=out:st=0.8:d=0.05[e];[0]atrim=30.45:33.30,asetpts=PTS-STARTPTS,afade=t=in:d=0.03,afade=t=out:st=2.75:d=0.1[f];[a][b][c][d][e][f]concat=n=6:v=0:a=1" -ar 44100 public/narracao-30s.wav

# Efeitos sonoros e trilha sintetizados (nossos, sem licença de terceiros)
"$FF" -v error -y -f lavfi -i "anoisesrc=d=0.5:c=pink:a=0.9" -af "afade=t=in:d=0.22:curve=exp,afade=t=out:st=0.22:d=0.28,bandpass=f=1400:w=1.2,highpass=f=300,volume=2.2" public/sfx/whoosh.wav
"$FF" -v error -y -f lavfi -i "aevalsrc='0.9*sin(2*PI*(45+90*exp(-t*18))*t)*exp(-t*5)+0.25*(random(0)-0.5)*exp(-t*40)':d=1.2:s=44100" -af "lowpass=f=4000" public/sfx/impacto.wav
"$FF" -v error -y -f lavfi -i "aevalsrc='(random(0)-0.5)*pow(t/2.2,2)*0.9+0.25*sin(2*PI*(200+600*pow(t/2.2,2))*t)*(t/2.2)':d=2.2:s=44100" -af "highpass=f=400" public/sfx/riser.wav
"$FF" -v error -y -f lavfi -i "aevalsrc='0.6*sin(2*PI*2400*t)*exp(-t*90)':d=0.08:s=44100" public/sfx/tique.wav
"$FF" -v error -y -f lavfi -i "aevalsrc='0.8*sin(2*PI*(900-600*t*12)*t)*exp(-t*35)':d=0.12:s=44100" public/sfx/pop.wav
"$FF" -v error -y -f lavfi -i "aevalsrc='(0.25*sin(2*PI*880*t)+0.2*sin(2*PI*1318.5*t)+0.15*sin(2*PI*1760*t))*exp(-t*1.6)*(1-exp(-t*60))':d=2:s=44100" public/sfx/brilho.wav
"$FF" -v error -y -f lavfi -i "aevalsrc='0.55*sin(2*PI*(48+110*exp(-mod(t,0.5)*30))*mod(t,0.5))*exp(-mod(t,0.5)*7)+0.10*(random(0)-0.5)*exp(-mod(t+0.25,0.5)*70)+0.06*(random(0)-0.5)*exp(-mod(t+0.125,0.25)*110)+0.09*sin(2*PI*55*t)*(0.6+0.4*sin(2*PI*0.5*t))+0.05*sin(2*PI*82.4*t)':d=30:s=44100" -af "afade=t=in:d=0.3" public/sfx/trilha.wav

echo "Pronto. Os quadros s1-torre, s2-topo, s3-atomos e s4-rebites (DaVinci, Nano Banana 3, 9:16 2K) precisam estar em public/."

# --- Short das formigas (FormigasShort, ~65 s) ---
# Quadros: DaVinci, Nano Banana 3, 9:16 2K, gerados por ../formigas/quadros.py (q08 ficou fora da edição;
# o q01 usado é a versão refeita, q01b). Narração: ../formigas/narrar.py (ElevenLabs, voz D32).
mkdir -p public/formigas
for i in 02 03 04 05 06 07 09 10 11 12 13 14 15; do cp ../formigas/saida/quadros/q$i.jpg public/formigas/q$i.jpg; done
cp ../formigas/saida/quadros/q01b.jpg public/formigas/q01.jpg
cp ../formigas/saida/narracao.mp3 public/formigas/narracao.mp3
# Trilha ambiente de 66 s, mais calma que a do Eiffel (pulso a 100 bpm + notas graves)
"$FF" -v error -y -f lavfi -i "aevalsrc='0.30*sin(2*PI*(50+70*exp(-mod(t,0.6)*30))*mod(t,0.6))*exp(-mod(t,0.6)*9)+0.05*(random(0)-0.5)*exp(-mod(t+0.3,0.6)*80)+0.08*sin(2*PI*55*t)*(0.6+0.4*sin(2*PI*0.2*t))+0.05*sin(2*PI*82.4*t)*(0.5+0.5*sin(2*PI*0.1*t))+0.03*sin(2*PI*164.8*t)*(0.5+0.5*sin(2*PI*0.15*t+1))':d=66:s=44100" -af "afade=t=in:d=0.5,lowpass=f=3000" public/formigas/ambiente.wav
