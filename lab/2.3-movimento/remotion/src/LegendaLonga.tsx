// Teste 2.4 (D42): legenda gravada discreta da versão do vídeo longo para o TikTok.
// Duas linhas no rodapé, sem destaque palavra por palavra. Texto do roteiro (SRT do alinhar.py).
import React from "react";
import { AbsoluteFill, Audio, Img, interpolate, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { loadFont as loadInter } from "@remotion/google-fonts/Inter";
import blocos from "./legenda-longa-amostra.json";

const { fontFamily: sans } = loadInter("normal", { weights: ["700"], subsets: ["latin", "latin-ext"] });
const INK = "#1c1f26";
const PAPER = "#f2ece0";

export const LegendaLonga: React.FC<{ tamanho?: number }> = ({ tamanho = 50 }) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const ms = (frame / fps) * 1000;
  const bloco = blocos.find((b) => ms >= b.startMs && ms < b.endMs);
  const z = interpolate(frame, [0, durationInFrames], [1, 1.08]);
  return (
    <AbsoluteFill style={{ backgroundColor: INK }}>
      <AbsoluteFill style={{ scale: `${z}` }}>
        <Img src={staticFile("eiffel-mundo.jpg")} style={{ width: "100%", height: "100%", objectFit: "cover" }} />
      </AbsoluteFill>
      <Audio src={staticFile("legenda/longo-22s.mp3")} />
      {bloco ? (
        <AbsoluteFill style={{ justifyContent: "flex-end", alignItems: "center", paddingBottom: 70 }}>
          <div
            style={{
              maxWidth: 1400, textAlign: "center", whiteSpace: "pre-line",
              fontFamily: sans, fontWeight: 700, fontSize: tamanho, lineHeight: 1.25, color: PAPER,
              background: "rgba(28,31,38,0.62)", padding: "10px 26px", borderRadius: 6,
            }}
          >
            {bloco.text}
          </div>
        </AbsoluteFill>
      ) : null}
    </AbsoluteFill>
  );
};
