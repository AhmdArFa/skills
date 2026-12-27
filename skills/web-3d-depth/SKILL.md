# Web 3D Depth: Impressive Without Hurting the Page

Learned 2026-12-27 from a public 3D-websites reel (Ngoc Phan) plus public
Three.js, React Three Fiber, and GSAP ScrollTrigger guidance. Original
method, no proprietary framework copied, creator not contacted.

## Core rule
Content first in semantic HTML. 3D is a progressive enhancement layer,
never the only carrier of meaning, navigation, or calls to action.

## Choose the lightest tool that earns it
1. CSS 3D transforms + pointer tilt: cards, hero portrait, depth layers.
   Zero bundle cost, best default for portfolios and landing pages.
2. Canvas 2D particles: ambient depth when WebGL is overkill.
3. Three.js: real scenes, product viewers, spatial data. Lazy-load after
   first paint, cap pixel ratio at 2 (1.5 mobile), few draw calls,
   InstancedMesh for repeats, no postprocessing on mobile by default.
4. React Three Fiber: only inside an existing React app; mutate refs in
   useFrame, never setState per frame.
5. GSAP ScrollTrigger: scroll reveals and scrubbed camera moves; animate
   transform and opacity only, once:true for reveals.

## Performance budget
- Static poster or CSS fallback renders first; swap 3D in without layout shift.
- Check before loading heavy scenes: prefers-reduced-motion, Save-Data,
  low cores or memory, missing WebGL. Any fail keeps the fallback.
- Pause rendering off-screen (IntersectionObserver) and on hidden tab.
- Compress models (Draco or Meshopt) and textures (KTX2); dispose GPU
  resources on unmount.
- Measure LCP, INP, CLS and sustained frame rate on a real phone, not
  only the first frame.

## Accessibility and RTL
- Decorative canvas: aria-hidden, pointer-events none, never captures scroll.
- prefers-reduced-motion: no tilt, parallax, rotation, or scrub; content
  visible in final state, short opacity fade at most.
- Keyboard and touch never depend on hover; contrast checked against the
  brightest animation frame.
- RTL: mirror tilt direction logic by reading direction, keep text layers
  flat (translateZ only, no rotateY on text containers).

## Applied 2026-12-27
Ahmed portfolio: CSS 3D tilt on hero portrait and project cards, layered
glow parallax, scroll reveal via IntersectionObserver, all gated by
prefers-reduced-motion and fine-pointer checks, no new dependency.
