// Teste 2.3 (DepthFlow): a câmera 2D do Remotion sozinha, para comparar lado a lado com o parallax.
// Mesma aproximação do clipe do DepthFlow (zoom 0,88 => escala 1/0,88) e mesma curva (cosseno), 4 s.
import React from "react";
import { AbsoluteFill, Img, interpolate, staticFile, useCurrentFrame, useVideoConfig } from "remotion";

export const TesteCamera: React.FC<{ src: string }> = ({ src }) => {
  const frame = useCurrentFrame();
  const { width, height, durationInFrames } = useVideoConfig();
  const p = frame / (durationInFrames - 1);
  const e = 0.5 - 0.5 * Math.cos(Math.PI * p);
  const z = interpolate(e, [0, 1], [1, 1 / 0.88]);
  return (
    <AbsoluteFill style={{ overflow: "hidden" }}>
      <Img src={staticFile(src)} style={{ width, height, scale: `${z}`, transformOrigin: "50% 50%" }} />
    </AbsoluteFill>
  );
};
