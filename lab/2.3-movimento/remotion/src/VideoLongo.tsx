// Teste 2.5: o vídeo longo inteiro (7,9 min) montado no Remotion, para medir render, tamanho e volume.
// Gancho aprovado (D44) nos 6 s iniciais; depois, uma cena por trecho da narração (cortes.py, fim de frase),
// com os quadros que já temos girando em ciclo e câmera 2D (D35). Os quadros são provisórios: o teste é da esteira.
import React from "react";
import { AbsoluteFill, Audio, Img, interpolate, Sequence, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { GanchoLongo } from "./GanchoLongo";
import cenas from "./longo-cenas.json";

const QUADROS = ["q01", "q02", "q03", "q04", "q05", "q06", "q07", "q08", "q09"];
const GANCHO_MS = 6000;

// seis movimentos de câmera, alternados: aproxima, afasta, panorâmica para cada lado, sobe e desce
const MOVES = [
  { z: [1.0, 1.12], x: [0, 0], y: [0, 0] },
  { z: [1.14, 1.02], x: [0, 0], y: [0, 0] },
  { z: [1.1, 1.1], x: [-50, 50], y: [0, 0] },
  { z: [1.1, 1.1], x: [50, -50], y: [0, 0] },
  { z: [1.08, 1.14], x: [0, 0], y: [30, -30] },
  { z: [1.12, 1.06], x: [-30, 20], y: [-20, 20] },
];

const Cena: React.FC<{ src: string; move: (typeof MOVES)[number] }> = ({ src, move }) => {
  const frame = useCurrentFrame();
  const { durationInFrames, width, height } = useVideoConfig();
  const t = frame / Math.max(1, durationInFrames - 1);
  const e = 0.5 - 0.5 * Math.cos(Math.PI * t);
  const z = interpolate(e, [0, 1], move.z);
  const x = interpolate(e, [0, 1], move.x);
  const y = interpolate(e, [0, 1], move.y);
  return (
    <AbsoluteFill style={{ overflow: "hidden", backgroundColor: "#f2ece0" }}>
      <Img src={staticFile(src)} style={{ width, height, objectFit: "cover", scale: `${z}`, translate: `${x}px ${y}px` }} />
    </AbsoluteFill>
  );
};

export const VideoLongo: React.FC = () => {
  const { fps } = useVideoConfig();
  const f = (ms: number) => Math.round((ms / 1000) * fps);
  const lista = cenas
    .filter((c) => c.endMs > GANCHO_MS)
    .map((c) => ({ ...c, startMs: Math.max(c.startMs, GANCHO_MS) }));
  return (
    <AbsoluteFill style={{ backgroundColor: "#f2ece0" }}>
      {lista.map((c, i) => (
        <Sequence key={i} name={`Cena ${i + 1}`} from={f(c.startMs)} durationInFrames={f(c.endMs) - f(c.startMs)}>
          <Cena src={`longo/${QUADROS[i % QUADROS.length]}.jpg`} move={MOVES[i % MOVES.length]} />
        </Sequence>
      ))}
      <Sequence name="Gancho" durationInFrames={f(GANCHO_MS)}>
        <GanchoLongo ajustado semNarracao />
      </Sequence>
      <Audio src={staticFile("longo/narracao-14lufs.wav")} />
    </AbsoluteFill>
  );
};
