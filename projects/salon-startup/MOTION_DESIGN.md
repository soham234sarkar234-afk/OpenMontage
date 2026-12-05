# Salon explainer motion-design plan

This production uses the official Remotion + React Three Fiber integration and a curated motion-design plan informed by the MIT-licensed Opus Motion Library:
https://github.com/GovinduSasanka/opus-motion-library

Selected motion families and local mapping:
- stamp-slam / blur-in-title: punchy chapter title reveals.
- number-counter: animated rupee totals and revenue calculations.
- step-process-numbered: location research and AI-use-case sequences.
- iso-bar-chart: customer-volume and monthly-cost comparisons.
- book-open-3d and Three.js 3D motions: dimensional scene staging and camera language.
- Short motivated transitions; avoid repeating a single transition mechanically.

Implementation:
- remotion-composer/src/Salon3D.tsx provides deterministic 3D scenes using @remotion/three.
- Motion is driven by Remotion frame numbers, not wall-clock timers.
- Scenes change by chapter: salon interior, storefront street, neighborhood map, finance columns, phone UI and demand radar.
- English on-screen text; Hindi voiceover.

Compatibility note: the Opus package currently targets React 19 / Remotion 4.0.532+, while this project is on React 18 / Remotion 4.0.484. Directly importing its packaged components would risk a dependency conflict, so the local scene implementation uses the compatible official Remotion Three bridge and follows the selected motion patterns. The Opus source itself is not vendored.

Attribution: Opus Motion Library code is MIT licensed. Check its third-party notices before copying any assets. Remotion has separate licensing terms; review them before commercial scale-up.
