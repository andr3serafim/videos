// Teste 2.3b — Short vertical de 30 s no "Mundo de nanquim", com edição de ritmo viral.
// 4 quadros parados (Nano Banana 3, 2K) + narração oficial (2.1) editada + efeitos sonoros sintetizados por nós.
// Todo movimento, corte, contador, legenda e gráfico é código (Remotion).
import { Audio } from "@remotion/media";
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
import palavras from "./palavras.json";

const { fontFamily: serif } = loadFraunces("normal", { weights: ["800"], subsets: ["latin"] });
const { fontFamily: sans } = loadInter("normal", { weights: ["700", "900"], subsets: ["latin"] });
const { fontFamily: hand } = loadCaveat("normal", { weights: ["700"], subsets: ["latin"] });

const INK = "#1c1f26";
const PAPER = "#f2ece0";
const ANSWER = "#FFD400"; // D33: só na resposta
const W = 1080;
const H = 1920;
const FPS = 30;
const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const f = (s: number) => Math.round(s * FPS);

// ---------- câmera sobre uma imagem (2.5D) ----------
type Keys = { t: number[]; x: number[]; y: number[]; z: number[]; ease?: (n: number) => number };

const useCam = (k: Keys, shake = 0) => {
  const frame = useCurrentFrame();
  const t = frame / FPS;
  const o = { ...clamp, easing: k.ease ?? Easing.inOut(Easing.cubic) };
  const z = interpolate(t, k.t, k.z, o);
  const fx = interpolate(t, k.t, k.x, o);
  const fy = interpolate(t, k.t, k.y, o);
  const sx = (random(`x${Math.floor(frame / 2)}`) - 0.5) * 2 * shake;
  const sy = (random(`y${Math.floor(frame / 2)}`) - 0.5) * 2 * shake;
  const tx = Math.min(0, Math.max(W - W * z, W / 2 - fx * W * z)) + sx;
  const ty = Math.min(0, Math.max(H - H * z, H / 2 - fy * H * z)) + sy;
  return { tx, ty, z };
};

const Shot: React.FC<{
  src: string;
  k: Keys;
  shake?: number;
  heat?: number;
  children?: React.ReactNode;
}> = ({ src, k, shake = 0, heat = 0, children }) => {
  const { tx, ty, z } = useCam(k, shake);
  return (
    <AbsoluteFill style={{ overflow: "hidden", backgroundColor: PAPER }}>
      <div style={{ position: "absolute", width: W, height: H, transformOrigin: "0 0", translate: `${tx}px ${ty}px`, scale: `${z}` }}>
        <div style={{ position: "absolute", inset: 0, filter: heat > 0.5 ? "url(#heat)" : "url(#boil)" }}>
          <Img src={staticFile(src)} style={{ width: W, height: H, display: "block" }} />
        </div>
        {children}
      </div>
    </AbsoluteFill>
  );
};

// ---------- filtros SVG (traço que respira, calor, borrão de chicote) ----------
const Filters: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <svg width={0} height={0} style={{ position: "absolute" }}>
      <filter id="boil" x="-5%" y="-5%" width="110%" height="110%">
        <feTurbulence type="fractalNoise" baseFrequency="0.012 0.03" numOctaves={2} seed={Math.floor(frame / 3)} />
        <feDisplacementMap in="SourceGraphic" scale={2.4} xChannelSelector="R" yChannelSelector="G" />
      </filter>
      <filter id="heat" x="-5%" y="-5%" width="110%" height="110%">
        <feTurbulence type="fractalNoise" baseFrequency="0.004 0.04" numOctaves={2} seed={Math.floor(frame / 2)} />
        <feDisplacementMap in="SourceGraphic" scale={9} xChannelSelector="R" yChannelSelector="G" />
      </filter>
      <filter id="rough">
        <feTurbulence type="fractalNoise" baseFrequency="0.04" numOctaves={2} seed={Math.floor(frame / 4)} />
        <feDisplacementMap in="SourceGraphic" scale={4} />
      </filter>
      <filter id="grain">
        <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves={3} seed={Math.floor(frame / 2)} />
        <feColorMatrix type="saturate" values="0" />
      </filter>
    </svg>
  );
};

// Entrada de cena: chicote (desliza com borrão) ou mergulho (zoom com flash)
const Enter: React.FC<{ kind: "whip" | "dive" | "punch"; children: React.ReactNode }> = ({ kind, children }) => {
  const frame = useCurrentFrame();
  const p = interpolate(frame, [0, 7], [0, 1], { ...clamp, easing: Easing.out(Easing.cubic) });
  if (kind === "whip") {
    return (
      <AbsoluteFill style={{ translate: `0px ${(1 - p) * 900}px`, filter: `blur(${(1 - p) * 26}px)` }}>{children}</AbsoluteFill>
    );
  }
  if (kind === "dive") {
    const flash = interpolate(frame, [0, 3, 10], [1, 0.9, 0], clamp);
    return (
      <AbsoluteFill>
        <AbsoluteFill style={{ scale: `${interpolate(p, [0, 1], [2.2, 1])}`, filter: `blur(${(1 - p) * 18}px)` }}>{children}</AbsoluteFill>
        <AbsoluteFill style={{ backgroundColor: "#fffaf0", opacity: flash }} />
      </AbsoluteFill>
    );
  }
  return <AbsoluteFill style={{ scale: `${interpolate(p, [0, 1], [1.18, 1])}` }}>{children}</AbsoluteFill>;
};

// ---------- peças gráficas ----------
const Ring: React.FC<{ x: number; y: number; r: number; start: number; end: number; label?: string }> = ({ x, y, r, start, end, label }) => {
  const frame = useCurrentFrame();
  const t = frame / FPS - start;
  const draw = interpolate(t, [0, 0.45], [1, 0], { ...clamp, easing: Easing.out(Easing.cubic) });
  const op = interpolate(t, [0, 0.05, end - start - 0.2, end - start], [0, 1, 1, 0], clamp);
  const cx = x * W;
  const cy = y * H;
  return (
    <svg viewBox={`0 0 ${W} ${H}`} style={{ position: "absolute", inset: 0, width: W, height: H, filter: "url(#rough)", opacity: op }}>
      <path
        d={`M ${cx - r * 0.7} ${cy - r} C ${cx + r * 0.4} ${cy - r * 1.4}, ${cx + r * 1.2} ${cy - r * 0.4}, ${cx + r * 0.8} ${cy + r * 0.7}
            C ${cx + r * 0.4} ${cy + r * 1.4}, ${cx - r * 1.1} ${cy + r * 1.1}, ${cx - r} ${cy + r * 0.1}
            C ${cx - r} ${cy - r * 0.8}, ${cx - r * 0.2} ${cy - r * 1.2}, ${cx + r * 0.3} ${cy - r * 1.1}`}
        fill="none" stroke={INK} strokeWidth={6} strokeLinecap="round" pathLength={1} strokeDasharray={1} strokeDashoffset={draw}
      />
      {label ? (
        <text x={cx - r * 2.3} y={cy - r * 0.9} fontFamily={hand} fontSize={84} fill={INK}
          opacity={interpolate(t, [0.3, 0.5], [0, 1], clamp)} transform={`rotate(-8 ${cx - r * 2.3} ${cy - r * 0.9})`}>
          {label}
        </text>
      ) : null}
    </svg>
  );
};

// Contador grande (35 °C, 18.038, 2,5 milhões)
const Counter: React.FC<{ from: number; to: number; dur: number; fmt: (n: number) => string; label: string; top: number; answer?: boolean }> = ({
  from, to, dur, fmt, label, top, answer,
}) => {
  const frame = useCurrentFrame();
  const slam = interpolate(frame, [0, 6], [1.6, 1], { ...clamp, easing: Easing.out(Easing.back(2)) });
  const op = interpolate(frame, [0, 3], [0, 1], clamp);
  const n = interpolate(frame, [0, dur * FPS], [from, to], { ...clamp, easing: Easing.out(Easing.cubic) });
  return (
    <AbsoluteFill style={{ alignItems: "center", top, opacity: op }}>
      <div style={{ scale: `${slam}`, rotate: "-2deg", background: PAPER, border: `6px solid ${INK}`, boxShadow: `14px 14px 0 ${INK}`, padding: "18px 44px 24px", textAlign: "center" }}>
        <div style={{ fontFamily: serif, fontWeight: 800, fontSize: 190, lineHeight: 1, color: answer ? ANSWER : INK, WebkitTextStroke: answer ? `6px ${INK}` : undefined, paintOrder: "stroke" }}>
          {fmt(n)}
        </div>
        <div style={{ fontFamily: sans, fontWeight: 900, fontSize: 52, letterSpacing: 4, color: INK, marginTop: 8 }}>{label}</div>
      </div>
    </AbsoluteFill>
  );
};

const nf = (n: number) => Math.round(n).toLocaleString("pt-BR");

// Átomos desenhados por código: vibram com o calor e se afastam
const Lattice: React.FC = () => {
  const frame = useCurrentFrame();
  const t = frame / FPS; // local, cena começa em 12.55 s
  const amp = interpolate(t, [0, 2.4, 4.5], [3, 16, 24], clamp);
  const gap = interpolate(t, [4.6, 5.8], [165, 225], { ...clamp, easing: Easing.inOut(Easing.cubic) });
  const heat = interpolate(t, [0, 3.5], [0.15, 1], clamp);
  const cols = 4;
  const rows = 5;
  const ox = W / 2 - ((cols - 1) * gap) / 2;
  const oy = 700 - ((rows - 1) * gap) / 2;
  const pos = (c: number, r: number) => {
    const jx = Math.sin(frame * 1.9 + c * 3.1 + r * 1.7) * amp + (random(`a${c}${r}${frame}`) - 0.5) * amp * 0.5;
    const jy = Math.cos(frame * 2.3 + c * 1.3 + r * 2.9) * amp + (random(`b${c}${r}${frame}`) - 0.5) * amp * 0.5;
    return { x: ox + c * gap + jx, y: oy + r * gap + jy };
  };
  const arrows = interpolate(t, [4.7, 5.0], [0, 1], clamp);
  const a = pos(1, 2);
  const b = pos(2, 2);
  return (
    <AbsoluteFill>
      <svg viewBox={`0 0 ${W} ${H}`} style={{ position: "absolute", inset: 0, filter: "url(#rough)" }}>
        <defs>
          <pattern id="hatch" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
            <line x1="0" y1="0" x2="0" y2="10" stroke={INK} strokeWidth="2.2" />
          </pattern>
          <radialGradient id="ball" cx="35%" cy="30%">
            <stop offset="0%" stopColor="#fbf7ee" />
            <stop offset="100%" stopColor="#b9b4aa" />
          </radialGradient>
        </defs>
        {Array.from({ length: cols * rows }).map((_, i) => {
          const c = i % cols;
          const r = Math.floor(i / cols);
          const p = pos(c, r);
          const right = c < cols - 1 ? pos(c + 1, r) : null;
          const down = r < rows - 1 ? pos(c, r + 1) : null;
          return (
            <g key={`l${i}`}>
              {right ? <line x1={p.x} y1={p.y} x2={right.x} y2={right.y} stroke={INK} strokeWidth={5} opacity={0.55} /> : null}
              {down ? <line x1={p.x} y1={p.y} x2={down.x} y2={down.y} stroke={INK} strokeWidth={5} opacity={0.55} /> : null}
            </g>
          );
        })}
        {Array.from({ length: cols * rows }).map((_, i) => {
          const c = i % cols;
          const r = Math.floor(i / cols);
          const p = pos(c, r);
          return (
            <g key={`a${i}`}>
              <circle cx={p.x} cy={p.y} r={44} fill="url(#ball)" stroke={INK} strokeWidth={5} />
              <path d={`M ${p.x - 30} ${p.y + 22} A 50 50 0 0 0 ${p.x + 40} ${p.y + 20}`} fill="none" stroke="url(#hatch)" strokeWidth={18} opacity={0.6} />
              {amp > 8 ? (
                <>
                  <path d={`M ${p.x - 70} ${p.y - 30} q -12 30 0 60`} fill="none" stroke={INK} strokeWidth={4} />
                  <path d={`M ${p.x + 70} ${p.y - 30} q 12 30 0 60`} fill="none" stroke={INK} strokeWidth={4} />
                </>
              ) : null}
            </g>
          );
        })}
        {/* resposta: o espaço entre os átomos cresce (amarelo) */}
        <g opacity={arrows}>
          <line x1={a.x + 52} y1={a.y} x2={b.x - 52} y2={b.y} stroke={INK} strokeWidth={26} strokeLinecap="round" />
          <line x1={a.x + 52} y1={a.y} x2={b.x - 52} y2={b.y} stroke={ANSWER} strokeWidth={16} strokeLinecap="round" />
          <path d={`M ${a.x + 80} ${a.y - 22} L ${a.x + 58} ${a.y} L ${a.x + 80} ${a.y + 22}`} fill="none" stroke={ANSWER} strokeWidth={10} />
          <path d={`M ${b.x - 80} ${b.y - 22} L ${b.x - 58} ${b.y} L ${b.x - 80} ${b.y + 22}`} fill="none" stroke={ANSWER} strokeWidth={10} />
        </g>
      </svg>
      {/* termômetro lateral "CALOR" */}
      <div style={{ position: "absolute", left: 70, top: 360, width: 44, height: 900, border: `5px solid ${INK}`, borderRadius: 30, background: PAPER, overflow: "hidden" }}>
        <div style={{ position: "absolute", bottom: 0, width: "100%", height: `${heat * 100}%`, background: INK }} />
      </div>
      <div style={{ position: "absolute", left: 40, top: 1290, fontFamily: sans, fontWeight: 900, fontSize: 34, letterSpacing: 3, color: INK }}>CALOR</div>
    </AbsoluteFill>
  );
};

// Brilho da resposta no topo da torre + colchete "+ alguns mm"
const TipAnswer: React.FC = () => {
  const frame = useCurrentFrame();
  const t = frame / FPS;
  const g = interpolate(t, [0.1, 0.6], [0, 1], clamp) * (0.8 + 0.2 * Math.sin(t * 9));
  const grow = interpolate(t, [0.3, 1.2], [0, 1], { ...clamp, easing: Easing.out(Easing.cubic) });
  const tipX = 0.39 * W;
  const tipY = 0.05 * H;
  return (
    <>
      <div style={{ position: "absolute", left: tipX - 170, top: tipY - 120, width: 340, height: 340, borderRadius: "50%", background: `radial-gradient(circle, ${ANSWER} 0%, rgba(255,212,0,0.45) 30%, rgba(255,212,0,0) 68%)`, mixBlendMode: "multiply", opacity: g }} />
      <div style={{ position: "absolute", left: tipX - 110, top: tipY - 80, width: 220, height: 220, borderRadius: "50%", background: `radial-gradient(circle, rgba(255,240,170,0.9) 0%, rgba(255,212,0,0) 60%)`, mixBlendMode: "screen", opacity: g }} />
      <svg viewBox={`0 0 ${W} ${H}`} style={{ position: "absolute", inset: 0, width: W, height: H }}>
        <g opacity={grow}>
          <line x1={tipX - 40} y1={tipY + 300} x2={tipX - 40} y2={tipY + 300 - 170 * grow} stroke={INK} strokeWidth={18} strokeLinecap="round" />
          <line x1={tipX - 40} y1={tipY + 300} x2={tipX - 40} y2={tipY + 300 - 170 * grow} stroke={ANSWER} strokeWidth={10} strokeLinecap="round" />
          <path d={`M ${tipX - 66} ${tipY + 326 - 170 * grow} L ${tipX - 40} ${tipY + 300 - 170 * grow} L ${tipX - 14} ${tipY + 326 - 170 * grow}`} fill="none" stroke={INK} strokeWidth={10} strokeLinecap="round" />
          <text x={tipX - 75} y={tipY + 230} textAnchor="end" fontFamily={hand} fontSize={70} fill={INK} stroke={PAPER} strokeWidth={10} paintOrder="stroke" transform={`rotate(-6 ${tipX - 75} ${tipY + 230})`}>
            + alguns mm
          </text>
        </g>
      </svg>
    </>
  );
};

// ---------- legenda palavra por palavra ----------
type Word = { text: string; startMs: number; endMs: number };
const WORDS = palavras as Word[];
const pages: Word[][] = (() => {
  const out: Word[][] = [];
  let cur: Word[] = [];
  WORDS.forEach((w, i) => {
    cur.push(w);
    const next = WORDS[i + 1];
    const endsPhrase = /[.,?!]$/.test(w.text);
    const gap = next ? next.startMs - w.endMs : 999;
    if (cur.length >= 3 || endsPhrase || gap > 250) {
      out.push(cur);
      cur = [];
    }
  });
  if (cur.length) out.push(cur);
  return out;
})();
const ANSWER_WORDS = ["milímetros", "alta"];
const HIDE: [number, number][] = [
  [0, 3.3],
  [20.35, 25.7],
  [25.7, 26.6],
];

const Captions: React.FC = () => {
  const frame = useCurrentFrame();
  const ms = (frame / FPS) * 1000;
  if (HIDE.some(([a, b]) => ms >= a * 1000 && ms < b * 1000)) return null;
  const page = pages.find((p, i) => {
    const end = pages[i + 1] ? pages[i + 1][0].startMs : p[p.length - 1].endMs + 600;
    return ms >= p[0].startMs - 60 && ms < end - 60;
  });
  if (!page) return null;
  const pin = interpolate(ms, [page[0].startMs - 60, page[0].startMs + 60], [0.85, 1], clamp);
  const final = page[0].startMs > 26500;
  return (
    <AbsoluteFill style={{ top: 1190, alignItems: "center" }}>
      <div style={{ display: "flex", flexWrap: "wrap", justifyContent: "center", gap: "6px 18px", maxWidth: 900, scale: `${pin}` }}>
        {page.map((w) => {
          const active = ms >= w.startMs - 40 && ms < w.endMs;
          const clean = w.text.replace(/[.,?!]/g, "").toLowerCase();
          const ans = final && ANSWER_WORDS.includes(clean);
          return (
            <span
              key={w.startMs}
              style={{
                fontFamily: sans,
                fontWeight: 900,
                fontSize: 92,
                lineHeight: 1.15,
                textTransform: "uppercase",
                padding: "0 14px",
                color: ans ? ANSWER : active ? PAPER : INK,
                background: active && !ans ? INK : "transparent",
                WebkitTextStroke: ans || !active ? `14px ${ans ? INK : PAPER}` : undefined,
                paintOrder: "stroke",
                rotate: active ? "-2deg" : "0deg",
                scale: active ? "1.08" : "1",
              }}
            >
              {w.text.replace(/[.,]$/, "")}
            </span>
          );
        })}
      </div>
    </AbsoluteFill>
  );
};

// ---------- gancho ----------
const Hook: React.FC = () => {
  const frame = useCurrentFrame();
  const ms = (frame / FPS) * 1000;
  const hookWords = WORDS.slice(0, 10);
  const out = interpolate(frame, [f(3.05), f(3.35)], [1, 0], clamp);
  return (
    <AbsoluteFill style={{ top: 330, alignItems: "center", opacity: out }}>
      <div style={{ fontFamily: sans, fontWeight: 900, fontSize: 54, letterSpacing: 8, color: PAPER, background: INK, padding: "8px 26px", rotate: "-2deg", marginBottom: 26 }}>
        COMO ASSIM?!
      </div>
      <div style={{ display: "flex", flexWrap: "wrap", justifyContent: "center", gap: "0 22px", maxWidth: 960 }}>
        {hookWords.slice(2).map((w) => {
          const p = interpolate(ms, [w.startMs - 80, w.startMs + 90], [0, 1], { ...clamp, easing: Easing.out(Easing.back(2.2)) });
          return (
            <span key={w.startMs} style={{ fontFamily: serif, fontWeight: 800, fontSize: 118, lineHeight: 1.02, color: INK, WebkitTextStroke: `16px ${PAPER}`, paintOrder: "stroke", opacity: p, scale: `${interpolate(p, [0, 1], [1.6, 1])}` }}>
              {w.text}
            </span>
          );
        })}
      </div>
    </AbsoluteFill>
  );
};

const Resultado: React.FC = () => {
  const frame = useCurrentFrame();
  const s = interpolate(frame, [0, 5], [2.2, 1], { ...clamp, easing: Easing.out(Easing.back(1.8)) });
  return (
    <AbsoluteFill style={{ backgroundColor: PAPER, justifyContent: "center", alignItems: "center" }}>
      <div style={{ fontFamily: serif, fontWeight: 800, fontSize: 150, color: INK, scale: `${s}`, rotate: "-3deg" }}>Resultado?</div>
    </AbsoluteFill>
  );
};

const Progress: React.FC = () => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  return (
    <div style={{ position: "absolute", left: 0, top: 0, height: 14, width: `${(frame / (durationInFrames - 1)) * 100}%`, background: INK }} />
  );
};

const Montage: React.FC = () => {
  // "Agora multiplica isso…": cortes rápidos no ritmo da batida (a cada 0,5 s)
  const frame = useCurrentFrame();
  const t = frame / FPS;
  const cuts = [
    { src: "s4-rebites.jpg", x: 0.5, y: 0.5, z: 1.05, dz: 0.15 },
    { src: "s4-rebites.jpg", x: 0.3, y: 0.3, z: 1.9, dz: 0.2 },
    { src: "s2-topo.jpg", x: 0.3, y: 0.75, z: 1.6, dz: 0.2 },
    { src: "s4-rebites.jpg", x: 0.7, y: 0.65, z: 1.7, dz: -0.2 },
    { src: "s1-torre.jpg", x: 0.3, y: 0.6, z: 1.9, dz: 0.2 },
    { src: "s4-rebites.jpg", x: 0.55, y: 0.4, z: 1.3, dz: 0.25 },
    { src: "s2-topo.jpg", x: 0.8, y: 0.35, z: 1.8, dz: -0.2 },
    { src: "s4-rebites.jpg", x: 0.4, y: 0.8, z: 2.0, dz: 0.2 },
  ];
  const seg = 0.875; // 7 s / 8 cortes
  const i = Math.min(cuts.length - 1, Math.floor(t / seg));
  const c = cuts[i];
  return (
    <Sequence from={Math.round(i * seg * FPS)} key={i} layout="none">
      <Enter kind="punch">
        <Shot src={c.src} k={{ t: [0, seg], x: [c.x, c.x], y: [c.y, c.y], z: [c.z, c.z + c.dz], ease: Easing.linear }} />
      </Enter>
    </Sequence>
  );
};

// ---------- composição ----------
export const ShortEiffel: React.FC = () => {
  const frame = useCurrentFrame();
  const t = frame / FPS;
  // trilha: baixa sob a voz, some em "Resultado?" e volta
  const music = interpolate(t, [0, 25.6, 25.75, 26.55, 26.7, 29.4, 30], [0.2, 0.2, 0, 0, 0.26, 0.26, 0], clamp);
  return (
    <AbsoluteFill style={{ backgroundColor: PAPER }}>
      <Filters />

      {/* 1. Gancho: a torre vista de baixo, puxada a partir do topo */}
      <Sequence name="1 Gancho" durationInFrames={f(3.35)}>
        <Shot src="s1-torre.jpg" k={{ t: [0, 0.8, 3.35], x: [0.39, 0.5, 0.5], y: [0.1, 0.5, 0.47], z: [2.3, 1.06, 1.16], ease: Easing.out(Easing.exp) }} />
      </Sequence>

      {/* 2. "Imagine que você encolheu… no topo da torre, num dia de 35 graus" */}
      <Sequence name="2 Topo" from={f(3.35)} durationInFrames={f(7.25)}>
        <Enter kind="whip">
          <Shot
            src="s2-topo.jpg"
            heat={1}
            k={{ t: [0, 2.3, 2.43, 3.6, 3.7, 4.95, 5.05, 7.25], x: [0.5, 0.5, 0.5, 0.5, 0.55, 0.55, 0.5, 0.5], y: [0.45, 0.5, 0.51, 0.51, 0.22, 0.28, 0.4, 0.42], z: [1.0, 1.35, 1.8, 1.9, 1.45, 1.35, 1.25, 1.12] }}
          >
            <Ring x={0.5} y={0.505} r={80} start={0.6} end={2.5} label="você" />
          </Shot>
        </Enter>
        <Sequence from={f(4.99)} durationInFrames={f(2.26)} layout="none">
          <Counter from={20} to={35} dur={0.9} fmt={(n) => `${Math.round(n)}°C`} label="NUM DIA DE VERÃO" top={430} />
        </Sequence>
      </Sequence>

      {/* 3. Mergulho no átomo: "Tudo à sua volta está tremendo" */}
      <Sequence name="3 Átomos" from={f(10.6)} durationInFrames={f(1.95)}>
        <Enter kind="dive">
          <Shot src="s3-atomos.jpg" shake={14} k={{ t: [0, 1.95], x: [0.5, 0.5], y: [0.5, 0.5], z: [1.25, 1.45] }} />
        </Enter>
      </Sequence>

      {/* 4. Explicação em gráfico: agitam → ocupam mais espaço */}
      <Sequence name="4 Gráfico" from={f(12.55)} durationInFrames={f(6.2)}>
        <Enter kind="whip">
          <AbsoluteFill style={{ backgroundColor: PAPER }}>
            <AbsoluteFill style={{ opacity: 0.18 }}>
              <Shot src="s3-atomos.jpg" k={{ t: [0, 6.2], x: [0.5, 0.5], y: [0.5, 0.5], z: [1.6, 1.3] }} />
            </AbsoluteFill>
            <Lattice />
          </AbsoluteFill>
        </Enter>
      </Sequence>

      {/* 5. Multiplica: montagem rápida + contadores */}
      <Sequence name="5 Montagem" from={f(18.75)} durationInFrames={f(7.0)}>
        <Montage />
        <AbsoluteFill style={{ justifyContent: "center", alignItems: "center", opacity: interpolate(frame, [f(18.75), f(18.85), f(19.9), f(20.2)], [0, 1, 1, 0], clamp) }}>
          <div style={{ fontFamily: serif, fontWeight: 800, fontSize: 520, color: INK, WebkitTextStroke: `20px ${PAPER}`, paintOrder: "stroke", lineHeight: 1 }}>×</div>
        </AbsoluteFill>
        <Sequence from={f(1.65)} durationInFrames={f(2.75)} layout="none">
          <Counter from={0} to={18038} dur={1.2} fmt={nf} label="PEÇAS DE METAL" top={560} />
        </Sequence>
        <Sequence from={f(4.5)} durationInFrames={f(2.5)} layout="none">
          <Counter from={0} to={2.5} dur={1.1} fmt={(n) => `${n.toFixed(1).replace(".", ",")} mi`} label="DE REBITES" top={560} />
        </Sequence>
      </Sequence>

      {/* 6. Pausa dramática */}
      <Sequence name="6 Resultado" from={f(25.75)} durationInFrames={f(0.85)}>
        <Resultado />
      </Sequence>

      {/* 7. Resposta: volta à torre (fecha em loop com o começo) */}
      <Sequence name="7 Resposta" from={f(26.6)} durationInFrames={f(3.4)}>
        <Enter kind="punch">
          <Shot src="s1-torre.jpg" k={{ t: [0, 3.4], x: [0.4, 0.4], y: [0.3, 0.22], z: [1.15, 1.32] }}>
            <TipAnswer />
          </Shot>
        </Enter>
      </Sequence>

      {/* camadas fixas */}
      <AbsoluteFill style={{ background: "radial-gradient(ellipse at center, rgba(0,0,0,0) 55%, rgba(20,22,28,0.35) 100%)" }} />
      <AbsoluteFill style={{ filter: "url(#grain)", opacity: 0.07, mixBlendMode: "multiply", background: "#888" }} />
      <Sequence name="Gancho (texto)" durationInFrames={f(3.4)}>
        <Hook />
      </Sequence>
      <Captions />
      <Progress />

      {/* áudio */}
      <Audio name="Narração" src={staticFile("narracao-30s.wav")} />
      <Audio name="Trilha (sintetizada)" src={staticFile("sfx/trilha.wav")} volume={music} />
      <Sequence name="sfx" layout="none">
        <Audio src={staticFile("sfx/impacto.wav")} volume={0.9} />
        <Audio src={staticFile("sfx/whoosh.wav")} from={f(3.3)} volume={0.7} />
        <Audio src={staticFile("sfx/pop.wav")} from={f(4.0)} volume={0.6} />
        <Audio src={staticFile("sfx/pop.wav")} from={f(5.75)} volume={0.6} />
        <Audio src={staticFile("sfx/whoosh.wav")} from={f(7.0)} volume={0.5} />
        <Audio src={staticFile("sfx/impacto.wav")} from={f(8.34)} volume={0.7} />
        {[0, 1, 2, 3, 4, 5, 6, 7].map((i) => (
          <Audio key={`t1${i}`} src={staticFile("sfx/tique.wav")} from={f(8.4) + i * 3} volume={0.35} />
        ))}
        <Audio src={staticFile("sfx/whoosh.wav")} from={f(10.55)} volume={0.8} />
        <Audio src={staticFile("sfx/impacto.wav")} from={f(10.62)} volume={0.9} />
        <Audio src={staticFile("sfx/whoosh.wav")} from={f(12.5)} volume={0.6} />
        <Audio src={staticFile("sfx/pop.wav")} from={f(17.3)} volume={0.7} />
        <Audio src={staticFile("sfx/impacto.wav")} from={f(18.75)} volume={0.8} />
        {[0, 1, 2, 3, 4, 5, 6, 7].map((i) => (
          <Audio key={`w${i}`} src={staticFile("sfx/whoosh.wav")} from={f(18.75 + i * 0.875) - 3} volume={0.3} />
        ))}
        {[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11].map((i) => (
          <Audio key={`t2${i}`} src={staticFile("sfx/tique.wav")} from={f(20.4) + i * 3} volume={0.3} />
        ))}
        {[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10].map((i) => (
          <Audio key={`t3${i}`} src={staticFile("sfx/tique.wav")} from={f(23.25) + i * 3} volume={0.3} />
        ))}
        <Audio src={staticFile("sfx/riser.wav")} from={f(23.55)} volume={0.45} />
        <Audio src={staticFile("sfx/impacto.wav")} from={f(25.75)} volume={1} />
        <Audio src={staticFile("sfx/impacto.wav")} from={f(26.6)} volume={0.8} />
        <Audio src={staticFile("sfx/brilho.wav")} from={f(26.7)} volume={0.6} />
      </Sequence>
    </AbsoluteFill>
  );
};
