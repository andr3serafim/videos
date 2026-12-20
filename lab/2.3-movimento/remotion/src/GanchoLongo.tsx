// Teste 2.4 (D43): gancho inicial do vídeo longo (16:9) — o único texto gravado no vídeo longo.
// "Como assim o céu é azul?!" sincronizado com a narração (tempos do alinhar.py), no estilo dos Shorts:
// etiqueta COMO ASSIM em bloco de nanquim, pergunta em serifa grossa com contorno de papel, sublinhado a pincel.
// Sem amarelo: o amarelo é só da resposta (D33).
import React from "react";
import { AbsoluteFill, Audio, Easing, Img, interpolate, Sequence, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { loadFont as loadFraunces } from "@remotion/google-fonts/Fraunces";
import { loadFont as loadInter } from "@remotion/google-fonts/Inter";

const { fontFamily: serif } = loadFraunces("normal", { weights: ["800"], subsets: ["latin", "latin-ext"] });
const { fontFamily: sans } = loadInter("normal", { weights: ["900"], subsets: ["latin", "latin-ext"] });
const INK = "#1c1f26";
const PAPER = "#f2ece0";
const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;

// tempos das palavras na narração (ms), de lab/2.4-legenda/saida/longo.json
const T = { como: 280, assim: 700, o: 920, ceu: 1100, e: 1280, azul: 1680, fimAzul: 2000, olha: 2460 };
const SAIDA = 2380; // o texto sai com um chicote logo antes de "Olha pra cima"

const AZUL = "#2f64a8"; // azul frio da aguada do quadro, saturado para ler sobre o papel

// ajustado (pedido do usuário depois das 3 direções): menos gelatina — quique leve e escala menor — e "azul?" em azul.
// Sem a prop, sai igual à primeira versão, para comparar.
// semNarracao: dentro do vídeo longo (2.5), a narração inteira toca uma vez só, no nível de cima.
type Props = { ajustado?: boolean; semNarracao?: boolean };

export const GanchoLongo: React.FC<Props> = ({ ajustado = false, semNarracao = false }) => {
  const pop = (ms: number, at: number) =>
    interpolate(ms, [at - 70, at + (ajustado ? 150 : 110)], [0, 1], { ...clamp, easing: Easing.out(Easing.back(ajustado ? 0.9 : 2.2)) });
  const escalaPalavra = ajustado ? 1.15 : 1.7;
  const escalaEtiqueta = ajustado ? 1.12 : 1.6;
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const ms = (frame / fps) * 1000;

  // câmera: aproxima devagar e, em "Olha pra cima", sobe o olhar
  const z = interpolate(ms, [0, 6000], [1.14, 1.04], clamp);
  const sobe = interpolate(ms, [T.olha - 100, T.olha + 900], [0, 70], { ...clamp, easing: Easing.inOut(Easing.cubic) });

  const saida = interpolate(ms, [SAIDA, SAIDA + 260], [0, 1], { ...clamp, easing: Easing.in(Easing.cubic) });
  const tag = pop(ms, T.como);
  const sub = interpolate(ms, [T.azul + 60, T.fimAzul + 200], [0, 1], { ...clamp, easing: Easing.out(Easing.cubic) });

  const palavra = (txt: string, at: number, cor = INK) => {
    const p = pop(ms, at);
    return (
      <span
        style={{
          display: "inline-block", fontFamily: serif, fontWeight: 800, fontSize: 168, lineHeight: 1, color: cor,
          WebkitTextStroke: `20px ${PAPER}`, paintOrder: "stroke", textShadow: `10px 12px 0 rgba(28,31,38,0.18)`,
          opacity: p, scale: `${interpolate(p, [0, 1], [escalaPalavra, 1])}`, translate: `0px ${interpolate(p, [0, 1], [ajustado ? -14 : -30, 0])}px`,
        }}
      >
        {txt}
      </span>
    );
  };

  return (
    <AbsoluteFill style={{ backgroundColor: PAPER, overflow: "hidden" }}>
      <AbsoluteFill style={{ scale: `${z}`, translate: `0px ${sobe}px` }}>
        <Img src={staticFile("legenda/ceu-mundo.jpg")} style={{ width: "100%", height: "100%", objectFit: "cover" }} />
      </AbsoluteFill>
      {/* papel nas bordas, para o texto respirar */}
      <AbsoluteFill style={{ background: `radial-gradient(ellipse 75% 70% at 60% 45%, transparent 55%, ${PAPER}cc 100%)` }} />

      <AbsoluteFill
        style={{
          justifyContent: "flex-end", paddingLeft: 140, paddingBottom: 150, // embaixo à esquerda, longe da figura com o pino
          opacity: 1 - saida, translate: `${-saida * 260}px 0px`, filter: `blur(${saida * 14}px)`,
        }}
      >
        <div
          style={{
            alignSelf: "flex-start", fontFamily: sans, fontWeight: 900, fontSize: 70, letterSpacing: 9, color: PAPER,
            background: INK, padding: "12px 34px", rotate: "-2.5deg", boxShadow: `12px 12px 0 rgba(28,31,38,0.25)`,
            opacity: tag, scale: `${interpolate(tag, [0, 1], [escalaEtiqueta, 1])}`, marginBottom: 26,
          }}
        >
          COMO {ms >= T.assim - 70 ? "ASSIM" : ""}
        </div>
        <div style={{ display: "flex", gap: 34, alignItems: "baseline" }}>
          {palavra("o", T.o)}
          {palavra("céu", T.ceu)}
          {palavra("é", T.e)}
          <span style={{ position: "relative", display: "inline-block" }}>
            {palavra("azul?", T.azul, ajustado ? AZUL : INK)}
            {/* sublinhado a pincel, desenhado da esquerda para a direita */}
            <svg width={470} height={60} viewBox="0 0 470 60" style={{ position: "absolute", left: -10, bottom: -46, overflow: "visible" }}>
              <path
                d="M8 38 C 90 22, 200 18, 300 24 S 430 30, 462 20"
                fill="none" stroke={INK} strokeWidth={13} strokeLinecap="round"
                pathLength={1} strokeDasharray={1} strokeDashoffset={1 - sub}
              />
            </svg>
          </span>
        </div>
      </AbsoluteFill>

      {semNarracao ? null : <Audio src={staticFile("legenda/longo-6s.mp3")} />}
      <Sequence from={Math.round((T.como / 1000) * fps) - 2}>
        <Audio src={staticFile("sfx/impacto.wav")} volume={0.35} />
      </Sequence>
      <Sequence from={Math.round((SAIDA / 1000) * fps) - 3}>
        <Audio src={staticFile("sfx/whoosh.wav")} volume={0.5} />
      </Sequence>
    </AbsoluteFill>
  );
};
