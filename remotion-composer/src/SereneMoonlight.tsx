import React from "react";
import { AbsoluteFill, Easing, interpolate, useCurrentFrame } from "remotion";

const stars = Array.from({ length: 92 }, (_, i) => ({
  x: (i * 137.508 + 43) % 1920,
  y: (i * 83.17 + 28) % 660,
  r: 1.2 + ((i * 7) % 5) * 0.55,
  phase: i * 0.73,
}));

const cloud = (x: number, y: number, scale: number, opacity: number) => (
  <g transform={`translate(${x} ${y}) scale(${scale})`} opacity={opacity} fill="#b9c7f4">
    <ellipse cx="0" cy="18" rx="88" ry="22" />
    <circle cx="-42" cy="4" r="30" />
    <circle cx="0" cy="-8" r="42" />
    <circle cx="42" cy="5" r="29" />
  </g>
);

const firefly = (x: number, y: number, frame: number, phase: number) => {
  const bob = Math.sin(frame / 38 + phase) * 10;
  const glow = 0.35 + (Math.sin(frame / 17 + phase) + 1) * 0.25;
  return (
    <g transform={`translate(${x} ${y + bob})`} opacity={glow}>
      <circle r="13" fill="#ffe7a6" opacity="0.14" />
      <circle r="3.2" fill="#fff2b8" />
    </g>
  );
};

const Bunny = ({ x, y, frame }: { x: number; y: number; frame: number }) => {
  const bob = Math.sin(frame / 42) * 3;
  return (
    <g transform={`translate(${x} ${y + bob})`}>
      <ellipse cx="0" cy="105" rx="63" ry="15" fill="#111a3d" opacity="0.28" />
      <ellipse cx="-24" cy="-31" rx="17" ry="49" fill="#f5e8df" transform="rotate(-13 -24 -31)" />
      <ellipse cx="18" cy="-36" rx="16" ry="52" fill="#f5e8df" transform="rotate(10 18 -36)" />
      <ellipse cx="-23" cy="-32" rx="7" ry="34" fill="#e9b7bd" transform="rotate(-13 -23 -32)" />
      <ellipse cx="18" cy="-38" rx="7" ry="36" fill="#e9b7bd" transform="rotate(10 18 -38)" />
      <ellipse cx="0" cy="34" rx="53" ry="62" fill="#fff5ec" />
      <ellipse cx="-4" cy="63" rx="33" ry="28" fill="#f6e6dd" />
      <circle cx="-17" cy="27" r="4.5" fill="#47394d" />
      <circle cx="17" cy="27" r="4.5" fill="#47394d" />
      <ellipse cx="0" cy="42" rx="5" ry="3.8" fill="#d98e9a" />
      <path d="M-7 49 Q0 56 7 49" fill="none" stroke="#8b6470" strokeWidth="2.5" strokeLinecap="round" />
      <circle cx="-31" cy="43" r="10" fill="#f2b9b7" opacity="0.55" />
      <circle cx="31" cy="43" r="10" fill="#f2b9b7" opacity="0.55" />
      <path d="M-42 80 Q0 100 42 80" fill="none" stroke="#e4c9bd" strokeWidth="4" strokeLinecap="round" />
    </g>
  );
};

const Fox = ({ x, y, frame }: { x: number; y: number; frame: number }) => {
  const bob = Math.sin(frame / 42 + 1.2) * 3;
  return (
    <g transform={`translate(${x} ${y + bob})`}>
      <ellipse cx="0" cy="105" rx="68" ry="15" fill="#111a3d" opacity="0.28" />
      <path d="M-42 5 L-55 -55 Q-17 -48 -5 -18 Z" fill="#d98563" />
      <path d="M42 5 L55 -55 Q17 -48 5 -18 Z" fill="#d98563" />
      <path d="M-42 -1 L-45 -37 L-20 -15 Z" fill="#f7c7a6" />
      <path d="M42 -1 L45 -37 L20 -15 Z" fill="#f7c7a6" />
      <ellipse cx="0" cy="35" rx="55" ry="61" fill="#d98563" />
      <ellipse cx="0" cy="55" rx="37" ry="36" fill="#fff0dc" />
      <ellipse cx="-19" cy="25" rx="5" ry="6" fill="#392e40" />
      <ellipse cx="19" cy="25" rx="5" ry="6" fill="#392e40" />
      <path d="M-8 43 Q0 36 8 43 Q0 53 -8 43" fill="#5a3940" />
      <path d="M-7 51 Q0 57 7 51" fill="none" stroke="#754b4c" strokeWidth="2.5" strokeLinecap="round" />
      <circle cx="-34" cy="43" r="9" fill="#f5b1a2" opacity="0.58" />
      <circle cx="34" cy="43" r="9" fill="#f5b1a2" opacity="0.58" />
      <path d="M38 82 Q88 67 74 24 Q64 7 52 34 Q67 65 35 68" fill="#d98563" stroke="#c87558" strokeWidth="4" />
      <path d="M57 37 Q75 30 74 24 Q64 7 52 34" fill="#fff0dc" />
      <path d="M-37 81 Q0 98 37 81" fill="none" stroke="#b96d54" strokeWidth="4" strokeLinecap="round" />
    </g>
  );
};

export const SereneMoonlight: React.FC = () => {
  const frame = useCurrentFrame();
  const driftA = interpolate(frame, [0, 1800], [-160, 2050], { extrapolateRight: "clamp", easing: Easing.linear });
  const driftB = interpolate(frame, [0, 1800], [1850, -260], { extrapolateRight: "clamp", easing: Easing.linear });
  const moonGlow = 0.2 + (Math.sin(frame / 70) + 1) * 0.035;
  const slowZoom = 1 + interpolate(frame, [0, 1800], [0, 0.025], { extrapolateRight: "clamp" });

  return (
    <AbsoluteFill style={{ backgroundColor: "#111735", overflow: "hidden" }}>
      <svg viewBox="0 0 1920 1080" width="100%" height="100%" preserveAspectRatio="xMidYMid slice">
        <defs>
          <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stopColor="#10142f" />
            <stop offset="52%" stopColor="#27305e" />
            <stop offset="100%" stopColor="#65507a" />
          </linearGradient>
          <radialGradient id="moonlight">
            <stop offset="0%" stopColor="#fff8df" stopOpacity="0.55" />
            <stop offset="100%" stopColor="#c5c8ff" stopOpacity="0" />
          </radialGradient>
          <linearGradient id="moon" x1="0" y1="0" x2="1" y2="1">
            <stop offset="0%" stopColor="#fffbe9" />
            <stop offset="100%" stopColor="#f4dcae" />
          </linearGradient>
          <linearGradient id="hill" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stopColor="#34436b" />
            <stop offset="100%" stopColor="#17213f" />
          </linearGradient>
          <filter id="softGlow"><feGaussianBlur stdDeviation="28" /></filter>
        </defs>
        <rect width="1920" height="1080" fill="url(#sky)" />
        <circle cx="1440" cy="270" r="310" fill="url(#moonlight)" opacity={moonGlow} />
        <g transform={`translate(0 0) scale(${slowZoom})`} transform-origin="960 540">
          {stars.map((s, i) => (
            <circle key={i} cx={s.x} cy={s.y} r={s.r} fill="#fff5d8" opacity={0.35 + (Math.sin(frame / 22 + s.phase) + 1) * 0.3} />
          ))}
          <path d="M160 170 Q480 70 780 165 T1400 135 T1900 170" fill="none" stroke="#9eacd9" strokeOpacity="0.13" strokeWidth="2" />
          <circle cx="1440" cy="270" r="142" fill="#fff2c9" opacity="0.16" filter="url(#softGlow)" />
          <circle cx="1440" cy="270" r="112" fill="url(#moon)" />
          <circle cx="1405" cy="235" r="18" fill="#e6d8b9" opacity="0.32" />
          <circle cx="1481" cy="301" r="25" fill="#e6d8b9" opacity="0.23" />
          <circle cx="1462" cy="211" r="11" fill="#e6d8b9" opacity="0.28" />
          <g>{cloud(driftA, 360, 1.05, 0.42)}{cloud(driftB, 485, 0.72, 0.28)}{cloud(driftA * 0.52 + 550, 235, 0.55, 0.18)}</g>
          <path d="M0 760 Q260 610 520 730 T1030 720 T1510 690 T1920 760 L1920 1080 L0 1080 Z" fill="#222d50" />
          <path d="M0 850 Q330 690 650 830 T1270 800 T1920 830 L1920 1080 L0 1080 Z" fill="url(#hill)" />
          <path d="M0 930 Q330 815 700 900 T1420 875 T1920 920 L1920 1080 L0 1080 Z" fill="#17213d" />
          <path d="M0 1000 Q380 880 770 965 T1520 950 T1920 985" fill="none" stroke="#8190b6" strokeOpacity="0.2" strokeWidth="3" />
          {Array.from({ length: 18 }, (_, i) => (
            <path key={i} d={`M${80 + i * 108} 950 l-12 -42 m12 42 l14 -32`} stroke="#789078" strokeOpacity="0.38" strokeWidth="3" strokeLinecap="round" />
          ))}
          {firefly(310, 760, frame, 0.3)}
          {firefly(480, 850, frame, 1.2)}
          {firefly(1530, 790, frame, 2.1)}
          {firefly(1690, 890, frame, 3.3)}
          {firefly(1240, 720, frame, 4.2)}
          <g transform="translate(0 0)">
            <Bunny x={870} y={820} frame={frame} />
            <Fox x={1030} y={820} frame={frame} />
          </g>
          <path d="M0 0 H1920 V1080 H0 Z" fill="none" stroke="#080d24" strokeOpacity="0.12" strokeWidth="34" />
        </g>
      </svg>
      <AbsoluteFill style={{ justifyContent: "flex-end", alignItems: "center", paddingBottom: 42, pointerEvents: "none" }}>
        <div style={{ color: "rgba(255,244,218,0.72)", fontFamily: "Georgia, serif", fontSize: 22, letterSpacing: 5 }}>
          A LITTLE DREAM UNDER THE MOON
        </div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};
