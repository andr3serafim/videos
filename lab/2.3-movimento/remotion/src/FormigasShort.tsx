// Short "Como a formiga soube?" (~65 s, 9:16) no estilo da bíblia visual (D36/D37, nanquim nível 2).
// 14 quadros parados (Nano Banana 3, 2K) + narração oficial (ElevenLabs, voz D32) + trilha e efeitos sintetizados por nós.
// Todo movimento, corte, legenda, gráfico e todo amarelo (o sinal químico) é código (Remotion).
// Roteiro e fatos checados: lab/2.3-movimento/formigas/roteiro.md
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
import palavras from "./formigas-palavras.json";

const { fontFamily: serif } = loadFraunces("normal", { weights: ["800"], subsets: ["latin"] });
const { fontFamily: sans } = loadInter("normal", { weights: ["700", "900"], subsets: ["latin"] });
const { fontFamily: hand } = loadCaveat("normal", { weights: ["700"], subsets: ["latin"] });

const INK = "#1c1f26";
const PAPER = "#f2ece0";
const SIGNAL = "#FFD400"; // D33: amarelo só na resposta — aqui, só o sinal químico
const W = 1080;
const H = 1920;
const FPS = 30;
const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const f = (s: number) => Math.round(s * FPS);
const img = (n: string) => `formigas/${n}.jpg`;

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

const Shot: React.FC<{ src: string; k: Keys; shake?: number; look?: string; children?: React.ReactNode }> = ({
  src, k, shake = 0, look, children,
}) => {
  const { tx, ty, z } = useCam(k, shake);
  return (
    <AbsoluteFill style={{ overflow: "hidden", backgroundColor: PAPER }}>
      <div style={{ position: "absolute", width: W, height: H, transformOrigin: "0 0", translate: `${tx}px ${ty}px`, scale: `${z}` }}>
        <div style={{ position: "absolute", inset: 0, filter: look ?? "url(#boil)" }}>
          <Img src={staticFile(src)} style={{ width: W, height: H, display: "block" }} />
        </div>
        {children}
      </div>
    </AbsoluteFill>
  );
};

const Filters: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <svg width={0} height={0} style={{ position: "absolute" }}>
      <filter id="boil" x="-5%" y="-5%" width="110%" height="110%">
        <feTurbulence type="fractalNoise" baseFrequency="0.012 0.03" numOctaves={2} seed={Math.floor(frame / 3)} />
        <feDisplacementMap in="SourceGraphic" scale={2.2} xChannelSelector="R" yChannelSelector="G" />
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

const Enter: React.FC<{ kind: "whip" | "dive" | "punch" | "cut"; children: React.ReactNode }> = ({ kind, children }) => {
  const frame = useCurrentFrame();
  const p = interpolate(frame, [0, 7], [0, 1], { ...clamp, easing: Easing.out(Easing.cubic) });
  if (kind === "cut") return <>{children}</>;
  if (kind === "whip") {
    return <AbsoluteFill style={{ translate: `${(1 - p) * 120}px 0px`, scale: `${1 + (1 - p) * 0.25}`, filter: `blur(${(1 - p) * 22}px)` }}>{children}</AbsoluteFill>;
  }
  if (kind === "dive") {
    const flash = interpolate(frame, [0, 3, 10], [1, 0.85, 0], clamp);
    return (
      <AbsoluteFill>
        <AbsoluteFill style={{ scale: `${interpolate(p, [0, 1], [2.0, 1])}`, filter: `blur(${(1 - p) * 16}px)` }}>{children}</AbsoluteFill>
        <AbsoluteFill style={{ backgroundColor: "#fffaf0", opacity: flash }} />
      </AbsoluteFill>
    );
  }
  return <AbsoluteFill style={{ scale: `${interpolate(p, [0, 1], [1.15, 1])}` }}>{children}</AbsoluteFill>;
};

// ---------- peças gráficas (coordenadas da imagem, 0–1) ----------
const Ring: React.FC<{ x: number; y: number; r: number; start: number; end: number; label?: string; side?: "l" | "r" }> = ({
  x, y, r, start, end, label, side = "l",
}) => {
  const frame = useCurrentFrame();
  const t = frame / FPS - start;
  const draw = interpolate(t, [0, 0.4], [1, 0], { ...clamp, easing: Easing.out(Easing.cubic) });
  const op = interpolate(t, [0, 0.05, end - start - 0.2, end - start], [0, 1, 1, 0], clamp);
  const cx = x * W;
  const cy = y * H;
  const lx = side === "l" ? cx - r * 1.15 : cx + r * 1.15;
  return (
    <svg viewBox={`0 0 ${W} ${H}`} style={{ position: "absolute", inset: 0, width: W, height: H, filter: "url(#rough)", opacity: op, overflow: "visible" }}>
      <path
        d={`M ${cx - r * 0.7} ${cy - r} C ${cx + r * 0.4} ${cy - r * 1.4}, ${cx + r * 1.2} ${cy - r * 0.4}, ${cx + r * 0.8} ${cy + r * 0.7}
            C ${cx + r * 0.4} ${cy + r * 1.4}, ${cx - r * 1.1} ${cy + r * 1.1}, ${cx - r} ${cy + r * 0.1}
            C ${cx - r} ${cy - r * 0.8}, ${cx - r * 0.2} ${cy - r * 1.2}, ${cx + r * 0.3} ${cy - r * 1.1}`}
        fill="none" stroke={INK} strokeWidth={5} strokeLinecap="round" pathLength={1} strokeDasharray={1} strokeDashoffset={draw}
      />
      {label ? (
        <text x={lx} y={cy - r * 0.95} textAnchor={side === "l" ? "end" : "start"} fontFamily={hand} fontSize={64} fill={INK}
          stroke={PAPER} strokeWidth={9} paintOrder="stroke"
          opacity={interpolate(t, [0.25, 0.45], [0, 1], clamp)} transform={`rotate(-7 ${lx} ${cy - r * 0.95})`}>
          {label}
        </text>
      ) : null}
    </svg>
  );
};

// Rótulo à mão com seta (coordenadas da imagem)
const Note: React.FC<{ x: number; y: number; tx: number; ty: number; start: number; end: number; text: string; size?: number }> = ({
  x, y, tx, ty, start, end, text, size = 66,
}) => {
  const frame = useCurrentFrame();
  const t = frame / FPS - start;
  const draw = interpolate(t, [0, 0.35], [1, 0], { ...clamp, easing: Easing.out(Easing.cubic) });
  const op = interpolate(t, [0, 0.05, end - start - 0.2, end - start], [0, 1, 1, 0], clamp);
  const ax = x * W, ay = y * H, bx = tx * W, by = ty * H;
  const mx = (ax + bx) / 2 + (by - ay) * 0.2;
  const my = (ay + by) / 2 - (bx - ax) * 0.2;
  const ang = Math.atan2(by - my, bx - mx);
  return (
    <svg viewBox={`0 0 ${W} ${H}`} style={{ position: "absolute", inset: 0, width: W, height: H, filter: "url(#rough)", opacity: op, overflow: "visible" }}>
      <path d={`M ${ax} ${ay} Q ${mx} ${my} ${bx} ${by}`} fill="none" stroke={INK} strokeWidth={5} strokeLinecap="round" pathLength={1} strokeDasharray={1} strokeDashoffset={draw} />
      <path
        d={`M ${bx - 26 * Math.cos(ang - 0.5)} ${by - 26 * Math.sin(ang - 0.5)} L ${bx} ${by} L ${bx - 26 * Math.cos(ang + 0.5)} ${by - 26 * Math.sin(ang + 0.5)}`}
        fill="none" stroke={INK} strokeWidth={5} strokeLinecap="round" opacity={draw < 0.05 ? 1 : 0}
      />
      <text x={ax} y={ay - 14} textAnchor="middle" fontFamily={hand} fontSize={size} fill={INK} stroke={PAPER} strokeWidth={9} paintOrder="stroke"
        transform={`rotate(-6 ${ax} ${ay})`}>
        {text}
      </text>
    </svg>
  );
};

// Fios de cheiro em nanquim cinza (o "mundo de sinais químicos"), sem amarelo
const Wisps: React.FC<{ from: [number, number][]; start: number; len?: number; to?: [number, number] }> = ({ from, start, len = 0.12, to }) => {
  const frame = useCurrentFrame();
  const t = frame / FPS - start;
  const op = interpolate(t, [0, 0.4], [0, 0.75], clamp);
  return (
    <svg viewBox={`0 0 ${W} ${H}`} style={{ position: "absolute", inset: 0, width: W, height: H, opacity: op, overflow: "visible" }}>
      {from.map(([x, y], i) => {
        const ax = x * W;
        const ay = y * H;
        const bx = to ? to[0] * W : ax + Math.sin(i * 2.1) * 80;
        const by = to ? to[1] * H : ay - len * H;
        const w = Math.sin(frame / 9 + i) * 40;
        const d = `M ${ax} ${ay} C ${ax + 60 + w} ${ay - 90}, ${bx - 60 - w} ${by + 90}, ${bx} ${by}`;
        return (
          <g key={i}>
            <path d={d} fill="none" stroke="#3a404c" strokeWidth={5} strokeLinecap="round" strokeDasharray="14 22" strokeDashoffset={-frame * 3 - i * 17} opacity={0.8} />
            <path d={d} fill="none" stroke="#8a909c" strokeWidth={10} strokeLinecap="round" opacity={0.18} />
          </g>
        );
      })}
    </svg>
  );
};

// Aura do sinal "estou viva" (amarelo, por baixo da formiga: multiply)
const Aura: React.FC<{ x: number; y: number; r: number; level: number }> = ({ x, y, r, level }) => {
  const frame = useCurrentFrame();
  if (level <= 0.001) return null;
  const pulse = 0.85 + 0.15 * Math.sin(frame / 5);
  return (
    <div
      style={{
        position: "absolute", left: x * W - r, top: y * H - r * 0.75, width: r * 2, height: r * 1.5, borderRadius: "50%",
        background: `radial-gradient(ellipse, rgba(255,212,0,0.95) 0%, rgba(255,212,0,0.55) 38%, rgba(255,212,0,0) 70%)`,
        mixBlendMode: "multiply", opacity: level * pulse,
      }}
    />
  );
};

// Trilha de cheiro amarela (multiply: o chão fica amarelo, as formigas continuam escuras)
const Trail: React.FC<{ pts: [number, number][]; start: number; dur: number; width: number; dashedTail?: [number, number][] }> = ({
  pts, start, dur, width, dashedTail,
}) => {
  const frame = useCurrentFrame();
  const t = frame / FPS - start;
  const p = interpolate(t, [0, dur], [0, 1], { ...clamp, easing: Easing.inOut(Easing.quad) });
  const toPath = (a: [number, number][]) =>
    a.map(([x, y], i) => {
      if (i === 0) return `M ${x * W} ${y * H}`;
      const [px, py] = a[i - 1];
      const cx = ((px + x) / 2) * W;
      const cy = ((py + y) / 2) * H;
      return `Q ${px * W} ${py * H} ${cx} ${cy} L ${x * W} ${y * H}`;
    }).join(" ");
  const d = toPath(pts);
  const tailOp = interpolate(t, [dur, dur + 0.4], [0, 0.7], clamp);
  return (
    <svg viewBox={`0 0 ${W} ${H}`} style={{ position: "absolute", inset: 0, width: W, height: H, overflow: "visible" }}>
      <path d={d} fill="none" stroke={SIGNAL} strokeWidth={width * 2.2} strokeLinecap="round" strokeLinejoin="round" opacity={0.35}
        pathLength={1} strokeDasharray={1} strokeDashoffset={1 - p} style={{ mixBlendMode: "multiply" }} />
      <path d={d} fill="none" stroke={SIGNAL} strokeWidth={width} strokeLinecap="round" strokeLinejoin="round" opacity={0.95}
        pathLength={1} strokeDasharray={1} strokeDashoffset={1 - p} style={{ mixBlendMode: "multiply" }} />
      {dashedTail ? (
        <path d={toPath(dashedTail)} fill="none" stroke={INK} strokeWidth={5} strokeDasharray="4 18" strokeLinecap="round" opacity={tailOp} />
      ) : null}
    </svg>
  );
};

// ---------- peças de tela ----------
// Medidor "sinal de vida" + relógio (o sinal é amarelo; relógio e moldura em nanquim)
const SignalMeter: React.FC<{ level: number; clock: string; clockP: number; op: number }> = ({ level, clock, clockP, op }) => {
  const ang = clockP * Math.PI * 2 - Math.PI / 2;
  return (
    <AbsoluteFill style={{ top: 250, alignItems: "center", opacity: op }}>
      <div style={{ display: "flex", alignItems: "center", gap: 34, background: PAPER, border: `6px solid ${INK}`, boxShadow: `12px 12px 0 ${INK}`, padding: "22px 34px", rotate: "-1.5deg" }}>
        <svg width={150} height={150} viewBox="0 0 150 150">
          <circle cx={75} cy={75} r={64} fill={PAPER} stroke={INK} strokeWidth={7} />
          {Array.from({ length: 12 }).map((_, i) => (
            <line key={i} x1={75 + 52 * Math.cos((i / 12) * Math.PI * 2)} y1={75 + 52 * Math.sin((i / 12) * Math.PI * 2)}
              x2={75 + 60 * Math.cos((i / 12) * Math.PI * 2)} y2={75 + 60 * Math.sin((i / 12) * Math.PI * 2)} stroke={INK} strokeWidth={4} />
          ))}
          <line x1={75} y1={75} x2={75 + 48 * Math.cos(ang)} y2={75 + 48 * Math.sin(ang)} stroke={INK} strokeWidth={7} strokeLinecap="round" />
          <circle cx={75} cy={75} r={7} fill={INK} />
        </svg>
        <div>
          <div style={{ fontFamily: sans, fontWeight: 900, fontSize: 40, letterSpacing: 3, color: INK }}>SINAL DE VIDA</div>
          <div style={{ width: 470, height: 54, border: `6px solid ${INK}`, marginTop: 10, background: PAPER, position: "relative" }}>
            <div style={{ position: "absolute", left: 0, top: 0, bottom: 0, width: `${level * 100}%`, background: SIGNAL, borderRight: level > 0.01 ? `5px solid ${INK}` : "none" }} />
          </div>
          <div style={{ fontFamily: hand, fontWeight: 700, fontSize: 62, color: INK, marginTop: 4, height: 70 }}>{clock}</div>
        </div>
      </div>
    </AbsoluteFill>
  );
};

// Ciclo "mais formigas → mais cheiro → mais formigas"
const LoopDiagram: React.FC = () => {
  const frame = useCurrentFrame();
  const t = frame / FPS; // local: começa em 53.72 s
  const a = interpolate(t, [0, 0.25], [0, 1], clamp);
  const b = interpolate(t, [1.48, 1.73], [0, 1], clamp);
  const arrows = interpolate(t, [0.4, 1.4], [0, 1], clamp);
  const arrows2 = interpolate(t, [2.0, 2.76], [0, 1], clamp);
  const spin = t < 2.76 ? 0 : (t - 2.76) * 90;
  const slam = t < 2.76 ? 1 : interpolate(t, [2.76, 2.96], [1.25, 1], { ...clamp, easing: Easing.out(Easing.back(2)) });
  const box = (txt: string, sig: boolean, op: number, x: number, y: number) => (
    <div style={{ position: "absolute", left: x, top: y, translate: "-50% -50%", opacity: op, scale: `${interpolate(op, [0, 1], [1.15, 1])}`, background: sig ? SIGNAL : PAPER, border: `6px solid ${INK}`, boxShadow: `10px 10px 0 ${INK}`, padding: "10px 26px", fontFamily: sans, fontWeight: 900, fontSize: 58, color: INK, whiteSpace: "nowrap" }}>
      {txt}
    </div>
  );
  const cx = W / 2, cy = 640, r = 250;
  return (
    <AbsoluteFill style={{ scale: `${slam}` }}>
      <svg viewBox={`0 0 ${W} ${H}`} style={{ position: "absolute", inset: 0, filter: "url(#rough)" }}>
        <defs>
          <marker id="seta" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="3.2" markerHeight="3.2" orient="auto">
            <path d="M 0 0 L 10 5 L 0 10 z" fill={INK} />
          </marker>
        </defs>
        <g transform={`rotate(${spin} ${cx} ${cy})`}>
          <path d={`M ${cx + r * 0.42} ${cy - r * 0.9} A ${r} ${r} 0 0 1 ${cx + r * 0.42} ${cy + r * 0.9}`} fill="none" stroke={INK} strokeWidth={12}
            pathLength={1} strokeDasharray={1} strokeDashoffset={1 - arrows} strokeLinecap="round" markerEnd={arrows > 0.97 ? "url(#seta)" : undefined} />
          <path d={`M ${cx - r * 0.42} ${cy + r * 0.9} A ${r} ${r} 0 0 1 ${cx - r * 0.42} ${cy - r * 0.9}`} fill="none" stroke={INK} strokeWidth={12}
            pathLength={1} strokeDasharray={1} strokeDashoffset={1 - arrows2} strokeLinecap="round" markerEnd={arrows2 > 0.97 ? "url(#seta)" : undefined} />
        </g>
      </svg>
      {box("+ FORMIGAS", false, a, cx, cy - r)}
      {box("+ CHEIRO", true, b, cx, cy + r)}
    </AbsoluteFill>
  );
};

const SpeciesTag: React.FC<{ end: number }> = ({ end }) => {
  const frame = useCurrentFrame();
  const t = frame / FPS;
  const op = interpolate(t, [0, 0.15, end - 0.25, end], [0, 1, 1, 0], clamp);
  return (
    <AbsoluteFill style={{ top: 270, alignItems: "center", opacity: op }}>
      <div style={{ background: PAPER, border: `5px solid ${INK}`, boxShadow: `10px 10px 0 ${INK}`, padding: "8px 30px 14px", rotate: "2deg", textAlign: "center", scale: `${interpolate(t, [0, 0.2], [1.12, 1], clamp)}` }}>
        <div style={{ fontFamily: hand, fontWeight: 700, fontSize: 84, color: INK, lineHeight: 1 }}>formiga-argentina</div>
        <div style={{ fontFamily: serif, fontStyle: "italic", fontSize: 38, color: INK, opacity: 0.75 }}>Linepithema humile</div>
      </div>
    </AbsoluteFill>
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
    const long = cur.reduce((n, x) => n + x.text.length, 0) > 12;
    if (cur.length >= 3 || endsPhrase || gap > 250 || long) {
      out.push(cur);
      cur = [];
    }
  });
  if (cur.length) out.push(cur);
  return out;
})();
// Sem legenda: na pergunta em tela cheia e na frase final (o texto grande já está na tela)
const HIDE: [number, number][] = [
  [6.55, 8.25],
  [59.8, 66],
];
const CAP_TOP = 1180;
const CAP_MAX = 60; // D46: era 92; a legenda grande tirava a atenção do vídeo
const fitSize = (ws: Word[], largura = 880, max = CAP_MAX) =>
  Math.min(max, ...ws.map((w) => (largura - 28) / (w.text.replace(/[.,]$/, "").length * 0.7)));

// Teste 2.4 (área segura): por padrão, a legenda fica como no Short aprovado (topo 1180, até 940 px de largura).
type LegendaProps = { capTop?: number; capLargura?: number; capMax?: number };

const Captions: React.FC<LegendaProps> = ({ capTop = CAP_TOP, capLargura, capMax }) => {
  const frame = useCurrentFrame();
  const ms = (frame / FPS) * 1000;
  if (HIDE.some(([a, b]) => ms >= a * 1000 && ms < b * 1000)) return null;
  const page = pages.find((p, i) => {
    const end = pages[i + 1] ? pages[i + 1][0].startMs : p[p.length - 1].endMs + 600;
    return ms >= p[0].startMs - 60 && ms < end - 60;
  });
  if (!page) return null;
  const pin = interpolate(ms, [page[0].startMs - 60, page[0].startMs + 60], [0.85, 1], clamp);
  const fs = fitSize(page, capLargura ?? 880, capMax);
  return (
    <AbsoluteFill style={{ top: capTop, alignItems: "center" }}>
      <div style={{ display: "flex", flexWrap: "wrap", justifyContent: "center", gap: "6px 18px", maxWidth: capLargura ?? 940, scale: `${pin}` }}>
        {page.map((w) => {
          const active = ms >= w.startMs - 40 && ms < w.endMs;
          return (
            <span
              key={w.startMs}
              style={{
                fontFamily: sans, fontWeight: 900, fontSize: fs, lineHeight: 1.15, textTransform: "uppercase", padding: "0 14px",
                color: active ? PAPER : INK,
                background: active ? INK : "transparent",
                WebkitTextStroke: !active ? `14px ${PAPER}` : undefined,
                paintOrder: "stroke",
                rotate: active ? "-2deg" : "0deg",
                scale: active ? "1.06" : "1",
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

// ---------- textos grandes ----------
const HookTag: React.FC = () => {
  const frame = useCurrentFrame();
  const inn = interpolate(frame, [0, 7], [1.12, 1], { ...clamp, easing: Easing.out(Easing.back(0.9)) }); // D45: quique leve
  const out = interpolate(frame, [f(3.3), f(3.6)], [1, 0], clamp);
  return (
    <AbsoluteFill style={{ top: 300, alignItems: "center", opacity: out }}>
      <div style={{ fontFamily: sans, fontWeight: 900, fontSize: 66, letterSpacing: 8, color: PAPER, background: INK, padding: "10px 30px", rotate: "-2deg", scale: `${inn}` }}>
        COMO ASSIM?!
      </div>
    </AbsoluteFill>
  );
};

// "Como assim ela soube?" em tela cheia (6.64–8.28 s)
const BigQuestion: React.FC = () => {
  const frame = useCurrentFrame();
  const ms = (frame / FPS) * 1000 + 6640;
  const word = (txt: string, at: number, size: number, tag = false) => {
    const p = interpolate(ms, [at - 80, at + 120], [0, 1], { ...clamp, easing: Easing.out(Easing.back(0.9)) }); // D45
    return (
      <span style={{
        fontFamily: tag ? sans : serif, fontWeight: tag ? 900 : 800, fontSize: size, lineHeight: 1.02,
        color: tag ? PAPER : INK, background: tag ? INK : "transparent", padding: tag ? "6px 22px" : 0,
        letterSpacing: tag ? 6 : 0, WebkitTextStroke: tag ? undefined : `16px ${PAPER}`, paintOrder: "stroke",
        opacity: p, scale: `${interpolate(p, [0, 1], [1.15, 1])}`, display: "inline-block",
      }}>
        {txt}
      </span>
    );
  };
  return (
    <AbsoluteFill style={{ justifyContent: "center", alignItems: "center", gap: 24 }}>
      <div style={{ display: "flex", gap: 22, rotate: "-2deg" }}>
        {word("COMO", 6640, 76, true)}
        {word("ASSIM", 7000, 76, true)}
      </div>
      <div style={{ display: "flex", gap: 30 }}>
        {word("ela", 7140, 190)}
        {word("soube?", 7480, 190)}
      </div>
    </AbsoluteFill>
  );
};

// Frase final (59.88 s →): "Ela não sente a morte. / Sente a falta da vida."
const Ending: React.FC = () => {
  const frame = useCurrentFrame();
  const t = frame / FPS; // local, 0 = 59.88 s
  const l1 = interpolate(t, [0, 0.25], [0, 1], { ...clamp, easing: Easing.out(Easing.cubic) });
  const l2 = interpolate(t, [1.68, 1.98], [0, 1], { ...clamp, easing: Easing.out(Easing.back(0.9)) }); // D45
  const vida = interpolate(t, [2.65, 2.9], [0, 1], clamp);
  const out = interpolate(t, [4.65, 5.1], [1, 0], clamp);
  const line = { fontFamily: serif, fontWeight: 800, color: INK, WebkitTextStroke: `16px ${PAPER}`, paintOrder: "stroke", lineHeight: 1.05, textAlign: "center" } as const;
  return (
    <AbsoluteFill style={{ top: 230, alignItems: "center", opacity: out }}>
      <div style={{ ...line, fontSize: 92, opacity: l1, translate: `0px ${(1 - l1) * 30}px` }}>Ela não sente a morte.</div>
      <div style={{ ...line, fontSize: 112, marginTop: 26, opacity: l2, scale: `${interpolate(l2, [0, 1], [1.15, 1])}` }}>
        Sente a falta
        <br />
        da{" "}
        <span style={{ color: vida > 0.5 ? SIGNAL : INK, WebkitTextStroke: `16px ${vida > 0.5 ? INK : PAPER}`, paintOrder: "stroke" }}>vida.</span>
      </div>
    </AbsoluteFill>
  );
};

const Progress: React.FC = () => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  return <div style={{ position: "absolute", left: 0, top: 0, height: 14, width: `${(frame / (durationInFrames - 1)) * 100}%`, background: INK }} />;
};

// ---------- trajetos nas imagens (0–1) ----------
// q13: a fila de formigas, do buraco na parede até a frente
const FILA: [number, number][] = [
  [0.385, 0.217], [0.6, 0.243], [0.46, 0.275], [0.33, 0.307], [0.375, 0.34], [0.5, 0.358], [0.646, 0.387],
  [0.75, 0.416], [0.79, 0.463], [0.8, 0.51], [0.77, 0.574], [0.667, 0.639], [0.54, 0.715], [0.46, 0.762], [0.25, 0.85],
];
// q12: do cristal de açúcar até a batedora; depois, o caminho até o ninho
const VOLTA: [number, number][] = [[0.33, 0.82], [0.46, 0.79], [0.57, 0.73], [0.63, 0.67]];
const NINHO: [number, number][] = [[0.57, 0.55], [0.55, 0.38], [0.52, 0.26], [0.5, 0.185]];

// ---------- composição ----------
export const FormigasShort: React.FC<LegendaProps> = ({ capTop, capLargura, capMax }) => {
  const frame = useCurrentFrame();
  const t = frame / FPS;
  const music = interpolate(t, [0, 6.6, 6.65, 8.2, 8.3, 62.9, 63.3, 64.6, 65], [0.17, 0.17, 0.04, 0.04, 0.17, 0.17, 0.26, 0.26, 0], clamp);

  // nível do sinal de vida (23.12 → 31.88 s)
  const lvl = interpolate(t, [23.12, 24.62, 26.24, 26.9, 29.02, 29.7, 30.4], [1, 1, 0.8, 0.45, 0.38, 0.04, 0], { ...clamp, easing: Easing.inOut(Easing.cubic) });
  const clock = t < 26.24 ? "agora" : t < 29.02 ? "10 min" : "40 min";
  const clockP = interpolate(t, [23.12, 26.24, 26.9, 29.02, 29.7], [0, 0, 10 / 60, 10 / 60, 40 / 60], { ...clamp, easing: Easing.out(Easing.cubic) });
  const meterOp = interpolate(t, [23.12, 23.4, 31.6, 31.88], [0, 1, 1, 0], clamp);

  return (
    <AbsoluteFill style={{ backgroundColor: PAPER }}>
      <Filters />

      {/* 1. Gancho: a formiga morta na mesa */}
      <Sequence name="01 Morta" durationInFrames={f(3.64)}>
        <Shot src={img("q01")} k={{ t: [0, 3.64], x: [0.46, 0.46], y: [0.64, 0.62], z: [1.35, 1.5], ease: Easing.out(Easing.quad) }}>
          <Ring x={0.4} y={0.62} r={230} start={1.25} end={3.6} />
        </Shot>
      </Sequence>

      {/* 2. "Poucos minutos depois, outra apareceu" — chicote até a outra */}
      <Sequence name="02 Outra" from={f(3.64)} durationInFrames={f(1.34)}>
        <Shot src={img("q01")} k={{ t: [0, 0.3, 1.34], x: [0.46, 0.75, 0.76], y: [0.62, 0.45, 0.44], z: [1.5, 2.1, 2.25], ease: Easing.out(Easing.cubic) }}>
          <Ring x={0.77} y={0.43} r={120} start={0.25} end={1.34} label="outra" />
        </Shot>
      </Sequence>

      {/* 3. "...e veio buscar o corpo" */}
      <Sequence name="03 Carrega" from={f(4.98)} durationInFrames={f(1.66)}>
        <Enter kind="whip">
          <Shot src={img("q15")} k={{ t: [0, 1.66], x: [0.45, 0.47], y: [0.62, 0.62], z: [1.3, 1.5] }} />
        </Enter>
      </Sequence>

      {/* 4. "Como assim ela soube?" */}
      <Sequence name="04 Pergunta" from={f(6.64)} durationInFrames={f(1.64)}>
        <Enter kind="punch">
          <Shot src={img("q15")} look="blur(10px) brightness(0.82) saturate(0.6)" k={{ t: [0, 1.64], x: [0.55, 0.55], y: [0.6, 0.6], z: [2.2, 2.4] }} />
        </Enter>
        <BigQuestion />
      </Sequence>

      {/* 5. "Imagine que você encolheu até o tamanho dela" */}
      <Sequence name="05 Encolheu" from={f(8.28)} durationInFrames={f(2.76)}>
        <Enter kind="dive">
          <Shot src={img("q03")} k={{ t: [0, 1.6, 2.76], x: [0.34, 0.5, 0.5], y: [0.74, 0.5, 0.48], z: [2.6, 1.08, 1.14], ease: Easing.inOut(Easing.cubic) }}>
            <Ring x={0.335} y={0.77} r={70} start={0.15} end={2.7} label="você" />
          </Shot>
        </Enter>
      </Sequence>

      {/* 6. "Aqui embaixo, o mundo é feito de sinais químicos" */}
      <Sequence name="06 Sinais" from={f(11.04)} durationInFrames={f(3.0)}>
        <Enter kind="whip">
          <Shot src={img("q04")} k={{ t: [0, 1.7, 1.78, 3.0], x: [0.5, 0.5, 0.3, 0.32], y: [0.4, 0.38, 0.34, 0.33], z: [1.12, 1.25, 1.9, 2.0] }}>
            <Wisps from={[[0.25, 0.27], [0.58, 0.26], [0.77, 0.29], [0.23, 0.36], [0.75, 0.45], [0.31, 0.52]]} start={0.6} len={0.11} />
          </Shot>
        </Enter>
      </Sequence>

      {/* 7. "e o nariz da formiga fica nas antenas" */}
      <Sequence name="07 Antenas" from={f(14.04)} durationInFrames={f(2.72)}>
        <Enter kind="whip">
          <Shot src={img("q05")} k={{ t: [0, 1.2, 2.72], x: [0.55, 0.5, 0.48], y: [0.55, 0.34, 0.32], z: [1.1, 1.3, 1.38] }}>
            <Wisps from={[[0.05, 0.12], [0.95, 0.1], [0.1, 0.3], [0.92, 0.28]]} start={0.9} to={[0.5, 0.25]} />
            <Note x={0.3} y={0.13} tx={0.27} ty={0.25} start={1.24} end={2.72} text="nariz!" size={74} />
            <Note x={0.78} y={0.13} tx={0.75} ty={0.22} start={1.5} end={2.72} text="nariz!" size={74} />
          </Shot>
        </Enter>
      </Sequence>

      {/* 8. Formiga-argentina: "toda operária viva carrega um sinal: estou viva" */}
      <Sequence name="08 Estou viva" from={f(16.76)} durationInFrames={f(6.36)}>
        <Enter kind="whip">
          <Shot src={img("q06")} k={{ t: [0, 1.36, 1.42, 5.06, 5.12, 6.36], x: [0.5, 0.5, 0.5, 0.5, 0.48, 0.48], y: [0.5, 0.52, 0.57, 0.57, 0.6, 0.6], z: [1.05, 1.12, 1.45, 1.52, 1.75, 1.85] }}>
            <Aura x={0.53} y={0.57} r={420} level={interpolate(frame, [f(19.38), f(20.4)], [0, 1], clamp)} />
            <Note x={0.5} y={0.42} tx={0.43} ty={0.54} start={5.1} end={6.36} text={"“estou viva”"} size={86} />
          </Shot>
        </Enter>
        <SpeciesTag end={2.6} />
      </Sequence>

      {/* 9. "Quando ela morre, esse sinal começa a sumir na hora" */}
      <Sequence name="09 Morre" from={f(23.12)} durationInFrames={f(3.12)}>
        <Enter kind="whip">
          <Shot src={img("q07")} k={{ t: [0, 3.12], x: [0.55, 0.55], y: [0.52, 0.55], z: [1.05, 1.22] }}>
            <Aura x={0.53} y={0.57} r={430} level={lvl} />
          </Shot>
        </Enter>
      </Sequence>

      {/* 10. "Em dez minutos, cai para menos da metade" */}
      <Sequence name="10 Dez min" from={f(26.24)} durationInFrames={f(2.78)}>
        <Shot src={img("q01")} k={{ t: [0, 2.78], x: [0.42, 0.42], y: [0.66, 0.65], z: [1.75, 1.9] }}>
          <Aura x={0.42} y={0.62} r={360} level={lvl} />
        </Shot>
      </Sequence>

      {/* 11. "Em quarenta, já nem aparece nos testes" */}
      <Sequence name="11 Quarenta" from={f(29.02)} durationInFrames={f(2.86)}>
        <Shot src={img("q07")} k={{ t: [0, 2.86], x: [0.53, 0.53], y: [0.6, 0.58], z: [1.65, 1.8] }}>
          <Aura x={0.53} y={0.57} r={430} level={lvl} />
        </Shot>
      </Sequence>

      {/* 12. "Sem o sinal da vida, o corpo vira lixo" */}
      <Sequence name="12 Lixo" from={f(31.88)} durationInFrames={f(2.5)}>
        <Enter kind="punch">
          <Shot src={img("q01")} k={{ t: [0, 2.5], x: [0.55, 0.55], y: [0.55, 0.53], z: [1.08, 1.22] }}>
            <Note x={0.26} y={0.45} tx={0.32} ty={0.57} start={1.96} end={2.5} text="lixo" size={96} />
          </Shot>
        </Enter>
      </Sequence>

      {/* 13. "e a colônia leva embora" */}
      <Sequence name="13 Leva" from={f(34.38)} durationInFrames={f(0.74)}>
        <Enter kind="whip">
          <Shot src={img("q15")} k={{ t: [0, 0.74], x: [0.5, 0.52], y: [0.6, 0.6], z: [1.1, 1.2] }} />
        </Enter>
      </Sequence>
      <Sequence name="13b Monte" from={f(35.12)} durationInFrames={f(1.02)}>
        <Enter kind="punch">
          <Shot src={img("q09")} k={{ t: [0, 1.02], x: [0.3, 0.3], y: [0.62, 0.62], z: [1.3, 1.45] }} />
        </Enter>
      </Sequence>

      {/* 14. "E a barata morta? E o doce no canto?" */}
      <Sequence name="14 Barata" from={f(36.14)} durationInFrames={f(1.26)}>
        <Enter kind="whip">
          <Shot src={img("q10")} k={{ t: [0, 1.26], x: [0.7, 0.7], y: [0.44, 0.44], z: [2.1, 2.3] }} />
        </Enter>
      </Sequence>
      <Sequence name="14b Doce" from={f(37.4)} durationInFrames={f(1.48)}>
        <Enter kind="whip">
          <Shot src={img("q11")} k={{ t: [0, 1.48], x: [0.3, 0.32], y: [0.7, 0.7], z: [2.0, 2.2] }} />
        </Enter>
      </Sequence>

      {/* 15. "Ninguém avisa de longe" */}
      <Sequence name="15 Ninguém" from={f(38.88)} durationInFrames={f(1.92)}>
        <Enter kind="punch">
          <Shot src={img("q10")} k={{ t: [0, 1.92], x: [0.6, 0.5], y: [0.5, 0.5], z: [1.6, 1.0], ease: Easing.out(Easing.cubic) }} />
        </Enter>
      </Sequence>

      {/* 16. "Em muitas espécies, batedoras vivem explorando por aí" */}
      <Sequence name="16 Explorando" from={f(40.8)} durationInFrames={f(1.1)}>
        <Enter kind="whip">
          <Shot src={img("q02")} k={{ t: [0, 1.1], x: [0.4, 0.5], y: [0.55, 0.52], z: [1.4, 1.5] }} />
        </Enter>
      </Sequence>
      <Sequence name="16b Batedora" from={f(41.9)} durationInFrames={f(2.4)}>
        <Enter kind="punch">
          <Shot src={img("q04")} k={{ t: [0, 2.4], x: [0.72, 0.68], y: [0.3, 0.28], z: [1.9, 1.75] }}>
            <Ring x={0.77} y={0.27} r={105} start={0.1} end={2.4} label="batedora" />
          </Shot>
        </Enter>
      </Sequence>

      {/* 17. "Quando uma acha comida" */}
      <Sequence name="17 Acha" from={f(44.3)} durationInFrames={f(1.5)}>
        <Enter kind="whip">
          <Shot src={img("q11")} k={{ t: [0, 1.5], x: [0.5, 0.45], y: [0.62, 0.64], z: [1.15, 1.35] }} />
        </Enter>
      </Sequence>

      {/* 18. "volta para casa deixando uma trilha de cheiro no chão" */}
      <Sequence name="18 Trilha" from={f(45.8)} durationInFrames={f(3.12)}>
        <Enter kind="whip">
          <Shot src={img("q12")} k={{ t: [0, 3.12], x: [0.52, 0.52], y: [0.7, 0.66], z: [1.15, 1.25] }}>
            <Trail pts={VOLTA} start={0.3} dur={1.6} width={22} dashedTail={NINHO} />
            <Note x={0.33} y={0.64} tx={0.42} ty={0.78} start={1.5} end={3.12} text="trilha de cheiro" size={70} />
          </Shot>
        </Enter>
      </Sequence>

      {/* 19. "As outras seguem a trilha… e reforçam o rastro na volta" */}
      <Sequence name="19 Fila" from={f(48.92)} durationInFrames={f(4.8)}>
        <Enter kind="whip">
          <Shot src={img("q13")} k={{ t: [0, 2.9, 2.96, 4.8], x: [0.55, 0.55, 0.6, 0.6], y: [0.5, 0.48, 0.45, 0.43], z: [1.05, 1.15, 1.45, 1.5] }}>
            <Trail pts={FILA} start={0.0} dur={1.2} width={interpolate(frame, [f(51.86), f(52.5)], [14, 34], clamp)} />
          </Shot>
        </Enter>
      </Sequence>

      {/* 20. "Quanto mais formigas, mais forte o cheiro. E mais formigas vêm." */}
      <Sequence name="20 Ciclo" from={f(53.72)} durationInFrames={f(4.42)}>
        <Enter kind="punch">
          <Shot src={img("q14")} look="url(#boil) brightness(0.92)" k={{ t: [0, 2.7, 2.76, 4.42], x: [0.5, 0.5, 0.52, 0.52], y: [0.6, 0.58, 0.5, 0.5], z: [1.3, 1.2, 1.55, 1.65] }} />
        </Enter>
        <LoopDiagram />
      </Sequence>

      {/* 21. "Pelo menos na formiga-argentina..." */}
      <Sequence name="21 Argentina" from={f(58.14)} durationInFrames={f(1.74)}>
        <Enter kind="whip">
          <Shot src={img("q06")} k={{ t: [0, 1.74], x: [0.48, 0.48], y: [0.6, 0.6], z: [1.6, 1.75] }}>
            <Aura x={0.53} y={0.57} r={420} level={0.6} />
          </Shot>
        </Enter>
        <SpeciesTag end={1.74} />
      </Sequence>

      {/* 22. "...ela não sente a morte. Sente a falta da vida." — volta ao primeiro quadro (loop) */}
      <Sequence name="22 Final" from={f(59.88)} durationInFrames={f(65) - f(59.88)}>
        <Enter kind="punch">
          <Shot src={img("q01")} k={{ t: [0, 5.12], x: [0.5, 0.46], y: [0.5, 0.64], z: [1.08, 1.35], ease: Easing.inOut(Easing.sin) }} />
        </Enter>
        <Ending />
      </Sequence>

      {/* camadas fixas */}
      <AbsoluteFill style={{ background: "radial-gradient(ellipse at center, rgba(0,0,0,0) 55%, rgba(20,22,28,0.33) 100%)" }} />
      <AbsoluteFill style={{ filter: "url(#grain)", opacity: 0.07, mixBlendMode: "multiply", background: "#888" }} />
      <SignalMeter level={lvl} clock={clock} clockP={clockP} op={meterOp} />
      <Sequence name="Gancho (texto)" durationInFrames={f(3.64)}>
        <HookTag />
      </Sequence>
      <Captions capTop={capTop} capLargura={capLargura} capMax={capMax} />
      <Progress />

      {/* áudio */}
      <Audio name="Narração" src={staticFile("formigas/narracao.mp3")} />
      <Audio name="Trilha (sintetizada)" src={staticFile("formigas/ambiente.wav")} volume={music} />
      <Sequence name="sfx" layout="none">
        <Audio src={staticFile("sfx/impacto.wav")} volume={0.49} />
        <Audio src={staticFile("sfx/pop.wav")} from={f(1.25)} volume={0.5} />
        <Audio src={staticFile("sfx/whoosh.wav")} from={f(3.55)} volume={0.6} />
        <Audio src={staticFile("sfx/pop.wav")} from={f(3.9)} volume={0.5} />
        <Audio src={staticFile("sfx/whoosh.wav")} from={f(4.9)} volume={0.55} />
        <Audio src={staticFile("sfx/impacto.wav")} from={f(6.64)} volume={0.59} />
        <Audio src={staticFile("sfx/pop.wav")} from={f(7.14)} volume={0.45} />
        <Audio src={staticFile("sfx/pop.wav")} from={f(7.48)} volume={0.55} />
        <Audio src={staticFile("sfx/whoosh.wav")} from={f(8.2)} volume={0.75} />
        <Audio src={staticFile("sfx/pop.wav")} from={f(8.45)} volume={0.45} />
        <Audio src={staticFile("sfx/whoosh.wav")} from={f(10.97)} volume={0.5} />
        <Audio src={staticFile("sfx/whoosh.wav")} from={f(12.75)} volume={0.35} />
        <Audio src={staticFile("sfx/whoosh.wav")} from={f(13.97)} volume={0.5} />
        <Audio src={staticFile("sfx/pop.wav")} from={f(15.28)} volume={0.5} />
        <Audio src={staticFile("sfx/whoosh.wav")} from={f(16.69)} volume={0.5} />
        <Audio src={staticFile("sfx/pop.wav")} from={f(16.8)} volume={0.4} />
        <Audio src={staticFile("sfx/brilho.wav")} from={f(19.38)} volume={0.4} />
        <Audio src={staticFile("sfx/brilho.wav")} from={f(21.86)} volume={0.55} />
        <Audio src={staticFile("sfx/whoosh.wav")} from={f(23.05)} volume={0.5} />
        {Array.from({ length: 10 }).map((_, i) => (
          <Audio key={`t1${i}`} src={staticFile("sfx/tique.wav")} from={f(26.24) + i * 2} volume={0.3} />
        ))}
        {Array.from({ length: 12 }).map((_, i) => (
          <Audio key={`t2${i}`} src={staticFile("sfx/tique.wav")} from={f(29.02) + i * 2} volume={0.3} />
        ))}
        <Audio src={staticFile("sfx/impacto.wav")} from={f(31.88)} volume={0.39} />
        <Audio src={staticFile("sfx/pop.wav")} from={f(33.84)} volume={0.55} />
        <Audio src={staticFile("sfx/whoosh.wav")} from={f(34.31)} volume={0.5} />
        <Audio src={staticFile("sfx/whoosh.wav")} from={f(35.05)} volume={0.4} />
        <Audio src={staticFile("sfx/impacto.wav")} from={f(36.14)} volume={0.42} />
        <Audio src={staticFile("sfx/whoosh.wav")} from={f(37.33)} volume={0.5} />
        <Audio src={staticFile("sfx/whoosh.wav")} from={f(38.81)} volume={0.4} />
        <Audio src={staticFile("sfx/whoosh.wav")} from={f(40.73)} volume={0.5} />
        <Audio src={staticFile("sfx/pop.wav")} from={f(42.0)} volume={0.5} />
        <Audio src={staticFile("sfx/whoosh.wav")} from={f(44.23)} volume={0.5} />
        <Audio src={staticFile("sfx/whoosh.wav")} from={f(45.73)} volume={0.5} />
        <Audio src={staticFile("sfx/brilho.wav")} from={f(46.1)} volume={0.45} />
        <Audio src={staticFile("sfx/whoosh.wav")} from={f(48.85)} volume={0.5} />
        <Audio src={staticFile("sfx/brilho.wav")} from={f(51.86)} volume={0.5} />
        <Audio src={staticFile("sfx/impacto.wav")} from={f(53.72)} volume={0.42} />
        <Audio src={staticFile("sfx/pop.wav")} from={f(55.2)} volume={0.5} />
        <Audio src={staticFile("sfx/riser.wav")} from={f(54.3)} volume={0.35} />
        <Audio src={staticFile("sfx/impacto.wav")} from={f(56.48)} volume={0.52} />
        <Audio src={staticFile("sfx/whoosh.wav")} from={f(58.07)} volume={0.5} />
        <Audio src={staticFile("sfx/impacto.wav")} from={f(59.88)} volume={0.35} />
        <Audio src={staticFile("sfx/brilho.wav")} from={f(62.5)} volume={0.55} />
      </Sequence>
    </AbsoluteFill>
  );
};
