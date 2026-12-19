// Teste 2.4: três direções para o gancho do vídeo longo (16:9), pedidas depois que o GanchoLongo não foi aprovado.
// Regras do usuário: a palavra-chave na cor do assunto ("azul" em azul, sublinhado preto), tipografia mais rica
// e nada de efeito "gelatina" (sem overshoot nem escala que quica). Mesmo quadro, mesma narração e mesmos tempos.
//   a — Manchete: hierarquia editorial, três famílias, revelação por máscara.
//   b — Nanquim e aguada: letra de pincel escrita da esquerda para a direita; "azul" ganha uma aguada que se espalha.
//   c — Luz espalhada: o "azul?" é formado pela própria luz que se espalha no céu (a ideia do vídeo vira a letra).
import React, { useEffect, useMemo, useState } from "react";
import {
  AbsoluteFill, Audio, Easing, Img, interpolate, random, Sequence, staticFile, useCurrentFrame, useVideoConfig,
  continueRender, delayRender,
} from "remotion";
import { loadFont as loadAnton } from "@remotion/google-fonts/Anton";
import { loadFont as loadCaveatBrush } from "@remotion/google-fonts/CaveatBrush";
import { loadFont as loadInter } from "@remotion/google-fonts/Inter";
import { loadFont as loadPlayfair } from "@remotion/google-fonts/PlayfairDisplay";

const anton = loadAnton("normal", { weights: ["400"], subsets: ["latin", "latin-ext"] });
const { fontFamily: brush } = loadCaveatBrush("normal", { weights: ["400"], subsets: ["latin", "latin-ext"] });
const { fontFamily: sans } = loadInter("normal", { weights: ["900"], subsets: ["latin", "latin-ext"] });
const { fontFamily: playfair } = loadPlayfair("italic", { weights: ["500", "800"], subsets: ["latin", "latin-ext"] });

const INK = "#1c1f26";
const PAPER = "#f2ece0";
const AZUL = "#2f64a8"; // azul frio da aguada do quadro, saturado o bastante para ler sobre o papel
const AGUADA = "#7aa3d4";
const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const suave = Easing.out(Easing.cubic);
const T = { como: 280, assim: 700, o: 920, ceu: 1100, e: 1280, azul: 1680, fimAzul: 2000, olha: 2460 };
const SAIDA = 2380;

type Direcao = "a" | "b" | "c";

const useMs = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  return (frame / fps) * 1000;
};

// entra subindo de trás de uma linha (máscara), sem quicar
const Sobe: React.FC<{ at: number; sai?: number; children: React.ReactNode; dur?: number }> = ({ at, sai = SAIDA, children, dur = 260 }) => {
  const ms = useMs();
  const p = interpolate(ms, [at - 60, at - 60 + dur], [0, 1], { ...clamp, easing: Easing.out(Easing.exp) });
  const s = interpolate(ms, [sai, sai + 240], [0, 1], { ...clamp, easing: Easing.in(Easing.cubic) });
  return (
    <span style={{ display: "inline-block", overflow: "hidden", verticalAlign: "bottom", paddingBottom: "0.08em" }}>
      <span style={{ display: "inline-block", translate: `0px ${(1 - p) * 105 + s * 105}%` }}>{children}</span>
    </span>
  );
};

// sublinhado a pincel preto, com borda irregular
const Pincel: React.FC<{ de: number; ate: number; largura: number; espessura?: number; id: string }> = ({ de, ate, largura, espessura = 22, id }) => {
  const ms = useMs();
  const p = interpolate(ms, [de, ate], [0, 1], { ...clamp, easing: suave });
  const s = interpolate(ms, [SAIDA, SAIDA + 200], [1, 0], clamp);
  return (
    <svg width={largura} height={70} viewBox={`0 0 ${largura} 70`} style={{ display: "block", overflow: "visible", opacity: s }}>
      <defs>
        <filter id={id}>
          <feTurbulence type="fractalNoise" baseFrequency="0.035 0.6" numOctaves={2} seed={4} />
          <feDisplacementMap in="SourceGraphic" scale={9} />
        </filter>
      </defs>
      <path
        d={`M6 40 C ${largura * 0.25} 26, ${largura * 0.55} 24, ${largura * 0.75} 30 S ${largura - 20} 36, ${largura - 4} 26`}
        fill="none" stroke={INK} strokeWidth={espessura} strokeLinecap="round" filter={`url(#${id})`}
        pathLength={1} strokeDasharray={1} strokeDashoffset={1 - p}
      />
    </svg>
  );
};

// ---------- A: Manchete ----------
const Manchete: React.FC = () => {
  const ms = useMs();
  const regua = interpolate(ms, [T.como, T.assim + 250], [0, 1], { ...clamp, easing: suave });
  const sai = interpolate(ms, [SAIDA, SAIDA + 200], [1, 0], clamp);
  return (
    <AbsoluteFill style={{ justifyContent: "flex-end", paddingLeft: 140, paddingBottom: 64 }}>
      <div style={{ display: "flex", alignItems: "center", gap: 22, marginBottom: 6 }}>
        <div style={{ fontFamily: sans, fontWeight: 900, fontSize: 44, letterSpacing: 14, color: INK, WebkitTextStroke: `8px ${PAPER}`, paintOrder: "stroke" }}>
          <Sobe at={T.como}>COMO</Sobe> <Sobe at={T.assim}>ASSIM</Sobe>
        </div>
        <div style={{ height: 6, width: 260 * regua, background: INK, opacity: sai }} />
      </div>
      <div style={{ fontFamily: playfair, fontStyle: "italic", fontWeight: 800, fontSize: 118, lineHeight: 1.0, color: INK, WebkitTextStroke: `12px ${PAPER}`, paintOrder: "stroke" }}>
        <Sobe at={T.o}>o</Sobe> <Sobe at={T.ceu}>céu</Sobe> <Sobe at={T.e}>é</Sobe>
      </div>
      <div style={{ position: "relative", alignSelf: "flex-start", marginTop: -10 }}>
        <div style={{ fontFamily: anton.fontFamily, fontSize: 270, lineHeight: 0.95, letterSpacing: 4, color: AZUL, WebkitTextStroke: `16px ${PAPER}`, paintOrder: "stroke" }}>
          <Sobe at={T.azul} dur={320}>AZUL?</Sobe>
        </div>
        <div style={{ position: "absolute", left: -6, bottom: -40 }}>
          <Pincel de={T.azul + 120} ate={T.fimAzul + 260} largura={580} id="pincel-a" />
        </div>
      </div>
    </AbsoluteFill>
  );
};

// ---------- B: Nanquim e aguada ----------
// revela da esquerda para a direita com borda macia, como uma pena correndo
const Escrita: React.FC<{ de: number; ate: number; children: React.ReactNode; style?: React.CSSProperties }> = ({ de, ate, children, style }) => {
  const ms = useMs();
  const p = interpolate(ms, [de, ate], [0, 1], { ...clamp, easing: Easing.inOut(Easing.sin) });
  const s = interpolate(ms, [SAIDA, SAIDA + 300], [0, 1], { ...clamp, easing: Easing.in(Easing.cubic) });
  const frente = -10 + p * 120;
  const fim = s * 120 - 10;
  const mask = `linear-gradient(90deg, transparent ${fim - 8}%, #000 ${fim}%, #000 ${frente}%, transparent ${frente + 8}%)`;
  return <span style={{ display: "inline-block", WebkitMaskImage: mask, maskImage: mask, ...style }}>{children}</span>;
};

const Nanquim: React.FC = () => {
  const ms = useMs();
  const aguada = interpolate(ms, [T.azul, T.fimAzul + 400], [0, 1], { ...clamp, easing: suave });
  const sai = interpolate(ms, [SAIDA, SAIDA + 300], [1, 0], clamp);
  const borda: React.CSSProperties = { filter: "url(#tinta-b)", WebkitTextStroke: `10px ${PAPER}`, paintOrder: "stroke" };
  return (
    <AbsoluteFill style={{ justifyContent: "flex-end", paddingLeft: 130, paddingBottom: 120 }}>
      <svg width={0} height={0} style={{ position: "absolute" }}>
        <filter id="tinta-b">
          <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves={2} seed={7} />
          <feDisplacementMap in="SourceGraphic" scale={4} />
        </filter>
        <filter id="aguada-b" filterUnits="userSpaceOnUse" x={-200} y={-200} width={1100} height={820}>
          <feTurbulence type="fractalNoise" baseFrequency="0.02" numOctaves={3} seed={3} />
          <feDisplacementMap in="SourceGraphic" scale={38} />
          <feGaussianBlur stdDeviation={3} />
        </filter>
      </svg>
      <div style={{ fontFamily: brush, fontSize: 92, color: INK, rotate: "-3deg", marginBottom: 4, ...borda }}>
        <Escrita de={T.como - 60} ate={T.assim + 260}>como assim</Escrita>
      </div>
      <div style={{ display: "flex", alignItems: "baseline", gap: 30, fontFamily: brush, fontSize: 190, lineHeight: 1, color: INK }}>
        <Escrita de={T.o - 60} ate={T.e + 200} style={borda}>o céu é</Escrita>
        <span style={{ position: "relative", display: "inline-block" }}>
          {/* aguada azul que se espalha por trás da palavra */}
          <svg width={700} height={420} viewBox="0 0 700 420" style={{ position: "absolute", left: -130, top: -120, overflow: "visible", opacity: 0.7 * Math.min(1, aguada * 2.5) * sai, mixBlendMode: "multiply" }}>
            <g filter="url(#aguada-b)">
              <ellipse cx={345} cy={215} rx={40 + 200 * aguada} ry={25 + 95 * aguada} fill={AGUADA} opacity={0.55} />
              <ellipse cx={320} cy={225} rx={30 + 170 * aguada} ry={20 + 75 * aguada} fill={AGUADA} opacity={0.55} />
              <ellipse cx={375} cy={205} rx={20 + 120 * aguada} ry={15 + 60 * aguada} fill={AZUL} opacity={0.35} />
            </g>
          </svg>
          <Escrita de={T.azul - 60} ate={T.fimAzul + 120} style={{ ...borda, color: AZUL, position: "relative" }}>azul?</Escrita>
          <div style={{ position: "absolute", left: 0, bottom: -44 }}>
            <Pincel de={T.fimAzul} ate={T.fimAzul + 330} largura={430} espessura={18} id="pincel-b" />
          </div>
        </span>
      </div>
    </AbsoluteFill>
  );
};

// ---------- C: Luz espalhada ----------
const PALAVRA = "AZUL?";
const TAM = 330;
const W = 1920;
const H = 1080;
const X0 = 150; // onde a palavra fica, na tela
const Y0 = 960; // linha de base

const usePontos = () => {
  const [pontos, setPontos] = useState<{ x: number; y: number }[] | null>(null);
  const [handle] = useState(() => delayRender("amostrando a palavra"));
  useEffect(() => {
    anton.waitUntilDone().then(() => {
      const c = document.createElement("canvas");
      c.width = W;
      c.height = H;
      const g = c.getContext("2d")!;
      g.font = `${TAM}px ${anton.fontFamily}`;
      g.fillStyle = "#000";
      g.fillText(PALAVRA, X0, Y0);
      const dados = g.getImageData(0, 0, W, H).data;
      const out: { x: number; y: number }[] = [];
      const passo = 7;
      for (let y = 0; y < H; y += passo) {
        for (let x = 0; x < W; x += passo) {
          if (dados[(y * W + x) * 4 + 3] > 128) out.push({ x, y });
        }
      }
      setPontos(out);
      continueRender(handle);
    });
  }, [handle]);
  return pontos;
};

const Luz: React.FC = () => {
  const ms = useMs();
  const pontos = usePontos();
  const particulas = useMemo(() => {
    if (!pontos) return [];
    return pontos.map((p, i) => {
      // nasce no feixe de luz que vem do canto de cima, à esquerda
      const t = random(`t${i}`);
      const sx = 40 + t * 900 + (random(`x${i}`) - 0.5) * 260;
      const sy = -60 + t * 620 + (random(`y${i}`) - 0.5) * 220;
      // ao sair, volta a se espalhar para o alto
      const ang = -Math.PI / 2 + (random(`a${i}`) - 0.5) * 2.4;
      const dist = 300 + random(`d${i}`) * 900;
      return { ...p, sx, sy, ex: p.x + Math.cos(ang) * dist, ey: p.y + Math.sin(ang) * dist, atraso: random(`r${i}`) * 520, r: 2.4 + random(`s${i}`) * 2.6 };
    });
  }, [pontos]);
  const saiTexto = interpolate(ms, [SAIDA, SAIDA + 200], [1, 0], clamp);
  const linha = (txt: string, at: number) => {
    const p = interpolate(ms, [at - 60, at + 180], [0, 1], { ...clamp, easing: suave });
    return <span style={{ display: "inline-block", opacity: p * saiTexto, translate: `0px ${(1 - p) * 16}px` }}>{txt}</span>;
  };
  const preenche = interpolate(ms, [T.fimAzul - 100, T.fimAzul + 250], [0, 0.85], clamp) * saiTexto;
  return (
    <AbsoluteFill>
      {/* a palavra sólida aparece por baixo dos pontos quando eles chegam, para ler bem no celular */}
      <div style={{ position: "absolute", left: X0, top: Y0 - TAM * 0.86, fontFamily: anton.fontFamily, fontSize: TAM, lineHeight: 1, color: AZUL, opacity: preenche, WebkitTextStroke: `14px ${PAPER}`, paintOrder: "stroke" }}>
        {PALAVRA}
      </div>
      <svg width={W} height={H} style={{ position: "absolute", inset: 0 }}>
        {particulas.map((p, i) => {
          const chega = interpolate(ms, [T.azul - 650 + p.atraso, T.azul + 80 + p.atraso * 0.6], [0, 1], { ...clamp, easing: Easing.inOut(Easing.cubic) });
          const vai = interpolate(ms, [SAIDA - 40 + p.atraso * 0.25, SAIDA + 700 + p.atraso * 0.4], [0, 1], { ...clamp, easing: Easing.in(Easing.quad) });
          const x = p.sx + (p.x - p.sx) * chega + (p.ex - p.x) * vai;
          const y = p.sy + (p.y - p.sy) * chega + (p.ey - p.y) * vai;
          const op = interpolate(ms, [T.azul - 700 + p.atraso, T.azul - 500 + p.atraso], [0, 1], clamp) * (1 - vai);
          return <circle key={i} cx={x} cy={y} r={p.r} fill={AZUL} opacity={op * 0.9} />;
        })}
      </svg>
      <div style={{ position: "absolute", left: X0 + 8, top: Y0 - TAM * 0.86 - 104, fontFamily: sans, fontWeight: 900, fontSize: 62, letterSpacing: 6, color: INK, WebkitTextStroke: `9px ${PAPER}`, paintOrder: "stroke", display: "flex", gap: 22 }}>
        {linha("COMO", T.como)}
        {linha("ASSIM", T.assim)}
        <span style={{ fontFamily: playfair, fontStyle: "italic", fontWeight: 800, letterSpacing: 0, fontSize: 76, display: "flex", gap: 18, marginTop: -8 }}>
          {linha("o", T.o)}
          {linha("céu", T.ceu)}
          {linha("é", T.e)}
        </span>
      </div>
      <div style={{ position: "absolute", left: X0 - 4, top: Y0 + 14 }}>
        <Pincel de={T.fimAzul} ate={T.fimAzul + 320} largura={720} id="pincel-c" />
      </div>
    </AbsoluteFill>
  );
};

export const GanchoDirecoes: React.FC<{ direcao: Direcao }> = ({ direcao }) => {
  const ms = useMs();
  const z = interpolate(ms, [0, 6000], [1.14, 1.04], clamp);
  const sobe = interpolate(ms, [T.olha - 100, T.olha + 900], [0, 70], { ...clamp, easing: Easing.inOut(Easing.cubic) });
  const { fps } = useVideoConfig();
  return (
    <AbsoluteFill style={{ backgroundColor: PAPER, overflow: "hidden" }}>
      <AbsoluteFill style={{ scale: `${z}`, translate: `0px ${sobe}px` }}>
        <Img src={staticFile("legenda/ceu-mundo.jpg")} style={{ width: "100%", height: "100%", objectFit: "cover" }} />
      </AbsoluteFill>
      <AbsoluteFill style={{ background: `radial-gradient(ellipse 75% 70% at 60% 40%, transparent 55%, ${PAPER}cc 100%)` }} />
      {direcao === "a" ? <Manchete /> : direcao === "b" ? <Nanquim /> : <Luz />}
      <Audio src={staticFile("legenda/longo-6s.mp3")} />
      <Sequence from={Math.round((SAIDA / 1000) * fps) - 3}>
        <Audio src={staticFile("sfx/whoosh.wav")} volume={0.45} />
      </Sequence>
    </AbsoluteFill>
  );
};
