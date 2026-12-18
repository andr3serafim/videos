// Teste 2.3 — "Mundo de nanquim" em movimento, feito só com código (Remotion).
// Uma imagem estática (Nano Banana, rodada 4) + narração oficial já gravada (teste 2.1).
// Tudo o que se move aqui é código: câmera, "line boil", calor, brilho, anotações e textos.
import { Audio } from "@remotion/media";
import { noiseDisplacement } from "@remotion/effects/noise-displacement";
import { loadFont as loadFraunces } from "@remotion/google-fonts/Fraunces";
import { loadFont as loadInter } from "@remotion/google-fonts/Inter";
import { loadFont as loadCaveat } from "@remotion/google-fonts/Caveat";
import React from "react";
import {
  AbsoluteFill,
  Easing,
  Img,
  interpolate,
  random,
  Sequence,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";

const { fontFamily: serif } = loadFraunces("normal", { weights: ["600", "800"], subsets: ["latin"] });
const { fontFamily: sans } = loadInter("normal", { weights: ["500", "700"], subsets: ["latin"] });
const { fontFamily: hand } = loadCaveat("normal", { weights: ["700"], subsets: ["latin"] });

const INK = "#1c1f26";
const PAPER = "#f2ece0";
const ANSWER = "#FFD400"; // D33: a única cor de destaque, só na resposta
const W = 1920;
const H = 1080;
const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const ease = Easing.inOut(Easing.cubic);

// Pontos da imagem (0–1), medidos em eiffel-mundo.jpg
const FIGURE = { x: 0.636, y: 0.35 }; // figura + pino
const JOINT = { x: 0.378, y: 0.665 }; // junta amarela (a resposta)

// Câmera: segundos → foco (x, y) e zoom
const CAM_T = [0, 3, 3.6, 6.5, 10.0, 10.9, 12.6, 15];
const CAM_X = [0.5, 0.52, 0.52, 0.63, 0.62, 0.4, 0.38, 0.38];
const CAM_Y = [0.5, 0.47, 0.47, 0.4, 0.42, 0.64, 0.66, 0.66];
const CAM_Z = [1.05, 1.15, 1.15, 1.8, 1.95, 1.55, 1.85, 1.95];

const useCamera = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;
  const opts = { ...clamp, easing: ease };
  const z = interpolate(t, CAM_T, CAM_Z, opts);
  const fx = interpolate(t, CAM_T, CAM_X, opts);
  const fy = interpolate(t, CAM_T, CAM_Y, opts);
  // tremor em "Tudo à sua volta está tremendo"
  const shakeAmt = interpolate(t, [10.8, 11.2, 12.6, 13.0], [0, 5, 5, 0], clamp);
  const sx = (random(`sx${Math.floor(frame / 2)}`) - 0.5) * 2 * shakeAmt;
  const sy = (random(`sy${Math.floor(frame / 2)}`) - 0.5) * 2 * shakeAmt;
  const tx = Math.min(0, Math.max(W - W * z, W / 2 - fx * W * z)) + sx;
  const ty = Math.min(0, Math.max(H - H * z, H / 2 - fy * H * z)) + sy;
  return { z, tx, ty, t };
};

// Filtro SVG: "line boil" (o traço respira como desenho animado à mão) + calor
const InkFilters: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;
  const boil = interpolate(t, [0, 8, 9, 10.9, 12.6, 13], [2.2, 2.2, 3, 4.5, 4.5, 2.5], clamp);
  return (
    <svg width={0} height={0} style={{ position: "absolute" }}>
      <filter id="boil" x="-5%" y="-5%" width="110%" height="110%">
        <feTurbulence type="fractalNoise" baseFrequency="0.012 0.03" numOctaves={2} seed={Math.floor(frame / 3)} />
        <feDisplacementMap in="SourceGraphic" scale={boil} xChannelSelector="R" yChannelSelector="G" />
      </filter>
      <filter id="grain">
        <feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves={3} seed={Math.floor(frame / 2)} />
        <feColorMatrix type="saturate" values="0" />
      </filter>
      <filter id="rough">
        <feTurbulence type="fractalNoise" baseFrequency="0.04" numOctaves={2} seed={Math.floor(frame / 4)} />
        <feDisplacementMap in="SourceGraphic" scale={3} />
      </filter>
    </svg>
  );
};

// Anotações a nanquim desenhadas por código, no espaço da imagem (andam com a câmera)
const Annotations: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;
  const ring = interpolate(t, [4.2, 5.0], [1, 0], { ...clamp, easing: Easing.out(Easing.cubic) });
  const ringOp = interpolate(t, [4.2, 4.3, 10.2, 10.6], [0, 1, 1, 0], clamp);
  const word = interpolate(t, [4.8, 5.2, 10.2, 10.6], [0, 1, 1, 0], clamp);
  const thermo = interpolate(t, [8.2, 8.7], [0, 1], { ...clamp, easing: Easing.out(Easing.back(1.6)) });
  const thermoOp = interpolate(t, [8.2, 8.4, 10.2, 10.6], [0, 1, 1, 0], clamp);
  const mercury = interpolate(t, [8.4, 9.6], [0, 1], { ...clamp, easing: Easing.out(Easing.cubic) });
  const cx = FIGURE.x * W;
  const cy = FIGURE.y * H;
  return (
    <svg viewBox={`0 0 ${W} ${H}`} style={{ position: "absolute", inset: 0, width: W, height: H, filter: "url(#rough)" }}>
      {/* círculo feito à mão em volta da figura */}
      <path
        d={`M ${cx - 70} ${cy - 105} C ${cx + 40} ${cy - 150}, ${cx + 120} ${cy - 40}, ${cx + 80} ${cy + 70}
            C ${cx + 40} ${cy + 150}, ${cx - 110} ${cy + 120}, ${cx - 105} ${cy + 10}
            C ${cx - 100} ${cy - 80}, ${cx - 20} ${cy - 130}, ${cx + 30} ${cy - 118}`}
        fill="none"
        stroke={INK}
        strokeWidth={4}
        strokeLinecap="round"
        pathLength={1}
        strokeDasharray={1}
        strokeDashoffset={ring}
        opacity={ringOp}
      />
      <text x={cx - 250} y={cy - 95} fontFamily={hand} fontSize={62} fill={INK} opacity={word} transform={`rotate(-6 ${cx - 250} ${cy - 95})`}>
        você
      </text>
      {/* termômetro: "num dia de 35 graus" */}
      <g opacity={thermoOp} transform={`translate(${cx + 175} ${cy + 40}) scale(${thermo})`}>
        <rect x={-14} y={-120} width={28} height={130} rx={14} fill={PAPER} stroke={INK} strokeWidth={4} />
        <circle cx={0} cy={22} r={24} fill={INK} />
        <rect x={-6} y={10 - 120 * mercury} width={12} height={120 * mercury} fill={INK} />
        {[-100, -75, -50, -25].map((y) => (
          <line key={y} x1={14} x2={26} y1={y} y2={y} stroke={INK} strokeWidth={3} />
        ))}
        <text x={40} y={-30} fontFamily={hand} fontSize={72} fill={INK}>
          35 °C
        </text>
      </g>
    </svg>
  );
};

// Brilho da resposta (junta amarela), só ele usa a cor de destaque
const AnswerGlow: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;
  const base = interpolate(t, [0, 10.6, 11.2, 15], [0.15, 0.2, 0.55, 0.65], clamp);
  const pulse = base * (0.75 + 0.25 * Math.sin(t * Math.PI * 2 * 1.3));
  return (
    <div
      style={{
        position: "absolute",
        left: JOINT.x * W - 260,
        top: JOINT.y * H - 260,
        width: 520,
        height: 520,
        borderRadius: "50%",
        background: `radial-gradient(circle, ${ANSWER} 0%, rgba(255,212,0,0.35) 35%, rgba(255,212,0,0) 70%)`,
        mixBlendMode: "screen",
        opacity: pulse,
      }}
    />
  );
};

// Raios de luz e névoa passando devagar (profundidade sem ter camadas)
const Haze: React.FC = () => {
  const frame = useCurrentFrame();
  const x = interpolate(frame, [0, 450], [-300, 200]);
  return (
    <AbsoluteFill
      style={{
        background: `linear-gradient(115deg, rgba(255,250,235,0) 30%, rgba(255,250,235,0.22) 45%, rgba(255,250,235,0) 60%)`,
        translate: `${x}px 0px`,
        mixBlendMode: "screen",
      }}
    />
  );
};

const World: React.FC = () => {
  const frame = useCurrentFrame();
  const { z, tx, ty, t } = useCamera();
  const heat = interpolate(t, [8.2, 9.5, 10.9, 12.6, 13.2], [0, 3, 7, 7, 0], clamp);
  return (
    <AbsoluteFill style={{ backgroundColor: PAPER, overflow: "hidden" }}>
      <div
        style={{
          position: "absolute",
          width: W,
          height: H,
          transformOrigin: "0 0",
          translate: `${tx}px ${ty}px`,
          scale: `${z}`,
        }}
      >
        <div style={{ position: "absolute", inset: 0, filter: "url(#boil)" }}>
          <Img
            src={staticFile("eiffel-mundo.jpg")}
            style={{ width: W, height: H, display: "block" }}
            effects={[
              noiseDisplacement({
                center: [JOINT.x, JOINT.y],
                radius: 0.9,
                strength: heat,
                seed: Math.floor(frame / 2) + 1,
                grainSize: 70,
                feather: 0.6,
                biasDirection: 270,
                biasAmount: 0.4,
                disabled: heat < 0.5,
              }),
            ]}
          />
        </div>
        <AnswerGlow />
        <Annotations />
      </div>
      <Haze />
      {/* vinheta e grão de papel */}
      <AbsoluteFill style={{ background: "radial-gradient(ellipse at center, rgba(0,0,0,0) 55%, rgba(20,22,28,0.38) 100%)" }} />
      <AbsoluteFill style={{ filter: "url(#grain)", opacity: 0.07, mixBlendMode: "multiply", background: "#888" }} />
    </AbsoluteFill>
  );
};

// Gancho: a pergunta "como assim…?" em texto nos 3 primeiros segundos (DNA)
const Hook: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const lines = [["Como", "assim", "a", "Torre", "Eiffel"], ["fica", "mais", "alta", "no", "verão?!"]];
  const out = interpolate(frame, [2.9 * fps, 3.4 * fps], [1, 0], clamp);
  let i = 0;
  return (
    <div
      style={{
        position: "absolute",
        left: 110,
        top: 120,
        padding: "34px 48px 40px",
        background: PAPER,
        border: `4px solid ${INK}`,
        boxShadow: `10px 10px 0 ${INK}`,
        rotate: "-1.2deg",
        opacity: out,
        translate: `0px ${interpolate(out, [0, 1], [-30, 0])}px`,
      }}
    >
      {lines.map((ln, li) => (
        <div key={li} style={{ display: "flex", gap: 22, fontFamily: serif, fontWeight: 800, fontSize: 92, lineHeight: 1.08, color: INK }}>
          {ln.map((w) => {
            const start = 0.05 * fps + i++ * 0.24 * fps;
            const p = interpolate(frame, [start, start + 8], [0, 1], { ...clamp, easing: Easing.out(Easing.cubic) });
            return (
              <span key={w} style={{ opacity: p, translate: `0px ${(1 - p) * 24}px` }}>
                {w}
              </span>
            );
          })}
        </div>
      ))}
    </div>
  );
};

const LevelChip: React.FC = () => {
  const frame = useCurrentFrame();
  const p = interpolate(frame, [0, 12], [0, 1], { ...clamp, easing: Easing.out(Easing.cubic) });
  return (
    <div
      style={{
        position: "absolute",
        left: 90,
        top: 80,
        padding: "12px 22px",
        background: PAPER,
        border: `3px solid ${INK}`,
        fontFamily: sans,
        fontWeight: 700,
        fontSize: 28,
        letterSpacing: 3,
        color: INK,
        opacity: p,
        translate: `${(1 - p) * -40}px 0px`,
      }}
    >
      NÍVEL 1 · DO ZERO
    </div>
  );
};

const Caption: React.FC<{ text: string }> = ({ text }) => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const op = interpolate(frame, [0, 5, durationInFrames - 4, durationInFrames], [0, 1, 1, 0], clamp);
  return (
    <AbsoluteFill style={{ justifyContent: "flex-end", alignItems: "center", paddingBottom: 100 }}>
      <div
        style={{
          fontFamily: sans,
          fontWeight: 700,
          fontSize: 50,
          color: INK,
          background: "rgba(242,236,224,0.92)",
          padding: "12px 30px",
          borderRadius: 6,
          opacity: op,
        }}
      >
        {text}
      </div>
    </AbsoluteFill>
  );
};

const EndCard: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const r = interpolate(frame, [0, 0.6 * fps], [0, 1400], { ...clamp, easing: Easing.inOut(Easing.cubic) });
  const txt = interpolate(frame, [0.5 * fps, 0.9 * fps], [0, 1], clamp);
  return (
    <AbsoluteFill
      style={{
        background: PAPER,
        clipPath: `circle(${r}px at ${W * 0.5}px ${H * 0.55}px)`,
        justifyContent: "center",
        alignItems: "center",
      }}
    >
      <div style={{ opacity: txt, textAlign: "center", color: INK }}>
        <div style={{ fontFamily: serif, fontWeight: 800, fontSize: 150, lineHeight: 1 }}>Como Assim?</div>
        <div style={{ fontFamily: sans, fontWeight: 500, fontSize: 42, marginTop: 28 }}>
          O mundo é complicado. Entender não precisa ser.
        </div>
      </div>
    </AbsoluteFill>
  );
};

export const NanquimEiffel: React.FC = () => {
  const { fps } = useVideoConfig();
  const frame = useCurrentFrame();
  return (
    <AbsoluteFill style={{ backgroundColor: PAPER }}>
      <InkFilters />
      <World />
      <Sequence name="Gancho" durationInFrames={Math.round(3.5 * fps)}>
        <Hook />
      </Sequence>
      <Sequence name="Nível" from={Math.round(3.6 * fps)} durationInFrames={Math.round(9.4 * fps)}>
        <LevelChip />
      </Sequence>
      <Sequence name="Legenda 1" from={Math.round(3.6 * fps)} durationInFrames={Math.round(1.4 * fps)}>
        <Caption text="Imagine que você encolheu" />
      </Sequence>
      <Sequence name="Legenda 2" from={Math.round(5.05 * fps)} durationInFrames={Math.round(1.95 * fps)}>
        <Caption text="até o tamanho de um átomo de ferro," />
      </Sequence>
      <Sequence name="Legenda 3" from={Math.round(7.1 * fps)} durationInFrames={Math.round(1.05 * fps)}>
        <Caption text="lá no topo da torre," />
      </Sequence>
      <Sequence name="Legenda 4" from={Math.round(8.15 * fps)} durationInFrames={Math.round(2.3 * fps)}>
        <Caption text="num dia de 35 graus." />
      </Sequence>
      <Sequence name="Legenda 5" from={Math.round(10.9 * fps)} durationInFrames={Math.round(1.8 * fps)}>
        <Caption text="Tudo à sua volta está tremendo." />
      </Sequence>
      <Sequence name="Encerramento" from={Math.round(13.2 * fps)}>
        <EndCard />
      </Sequence>
      <Audio
        name="Narração (voz oficial, teste 2.1)"
        src={staticFile("narracao.mp3")}
        durationInFrames={Math.round(13.1 * fps)}
        volume={interpolate(frame, [12.65 * fps, 13.1 * fps], [1, 0], clamp)}
      />
    </AbsoluteFill>
  );
};
