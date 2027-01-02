# Explainer Scene Gate: Programmatic Animation That Proves One Idea at a Time

Use this skill whenever Ahmed work needs an explanatory animation built from code instead of a template: a quantum or AI concept for Quantum Computing بالعربي or Data Science بالعربي, a STAR mechanism explained to a client, a chart that must move honestly, a ten agent team video editor deliverable. It distills ManimCommunity/manim, the community animation engine for explanatory math videos, vetted at source on 2027-01-02, method rewritten in our own words, nothing installed, no code or text copied. Manim is not installed here, and its dependency stack is heavy, so this gate governs the scene plan and the render checks before any install decision.

## The failure this gate exists for

Explainer videos fail in ways a static slide cannot. Everything appears at once, so nothing is followed. Objects vanish and reappear, so the viewer loses the thread of what changed. Narration and picture drift apart, so the voice explains a frame that already left. A bar chart animates from a truncated axis, so growth looks ten times bigger than it is. Arabic text renders disconnected or reversed and nobody notices until publish. And a full quality render burns an hour to reveal a typo visible in the first preview frame.

Measured on a synthetic scene plan, 2027-01-02: a clean three beat plan, 16 seconds matched to narration, one idea per beat, boxes inside a 9 by 16 frame with no overlap, axis from zero, produced 0 findings. A broken one beat plan produced 8 named findings: timing drift 6.0 against 16.0 seconds of narration, on screen text at 6.7 words per second, 3 ideas in one beat, two boxes off frame, overlapping boxes, an unflagged truncated axis starting at 90, and an object vanishing with no transform or fade. A 16 second scene at 60 frames per second is 960 frames, and the final 1080 by 1920 render carries about 5.06 times the pixels of a 480 by 854 preview, which is why preview first is a rule, not a preference.

## The gate, before rendering anything final

1. Storyboard in beats, one idea per beat. Each beat names the single thing the viewer should understand when it ends, its duration, and the narration line it carries. Total beat duration matches the narration length within half a second. If a beat needs two ideas, it is two beats.
2. Continuity is explicit. Every object that leaves does so by a named transform into the next state or a fade, never a silent disappearance. Prefer transform style continuity, where the same shape or equation morphs, over cut and replace, because the morph is the explanation. List orphans in the plan check.
3. Text on screen is a label, not a paragraph. Keep on screen words low enough to read inside the beat, as a working ceiling about 3 words per second of beat duration, and let narration carry the sentences. Equations appear term by term as they are spoken about, not whole.
4. Arabic is tested first, in the first preview frame. Arabic shaping and right to left order must be verified with a real Arabic string in the chosen font before building the scene around it. If the text engine disconnects letters, the fix is a different text path or pre rendered text as image or SVG, decided before scene work, never after the final render. Numbers, Latin terms, and Arabic in one line get their own check, since mixed direction is where order breaks.
5. Data honesty survives animation. Axes start at zero for bars or the truncation is flagged on screen. Animated counters land on the exact sourced figure, intermediate frames never imply a value that was not measured, and a growth animation uses the real scale, not an eased exaggeration. STAR figures in an explainer obey the same rules as STAR answers: sourced, current, no salary, no invented numbers.
6. Geometry is checked in the plan, not by eye after render. Every element has a bounding box inside the frame with margin for platform safe zones, no unintended overlaps, and vertical 9 by 16 is configured from the start for reels rather than cropped from a wide render, since cropping cuts labels first.
7. Render in rings. Low quality preview, extract frames at each beat boundary, and inspect them as stills: text shaped correctly, nothing off frame, the beat idea readable in one glance. Only then medium, then final quality. A defect found at final quality means the preview ring was skipped.
8. Dependencies are a decision, not a surprise. Manim needs Python plus system pieces such as ffmpeg and a text stack, and formula rendering needs a LaTeX installation. Nothing gets installed on Ahmed machine without his approval, versions get pinned when it is, and scenes stay in version control as code so any frame can be rebuilt. Fonts used in a client video need a license that allows it.
9. Voice sync is measured, not assumed. Beat boundaries are set from the actual narration timings, word level where captions exist, and the finished video gets one full watch at normal speed checking that picture and voice name the same thing at the same moment.

## Measured application, 2027-01-02

Synthetic fixture, invented plan only, saved at hidden_files/2027-01-02-manim/test_explainer_gate.py in the goal workspace. Clean three beat plan: 0 findings. Broken plan: 8 findings covering timing drift, text density, multiple ideas, off frame boxes, overlap, unflagged truncated axis, and an orphan object. Frame math: 960 frames for 16 seconds at 60 frames per second, final render about 5.06 times preview pixels. All assertions passed. No Manim installation and no render were run, so this proves the plan gate, not render output.

## Apply it to Ahmed work

- Quantum Computing بالعربي and Data Science بالعربي: superposition, entanglement, and Grover style explainers are exactly the one idea per beat, morph continuity format. The honest limits rule from the QAOA gate applies on screen too, no advantage claim in animation that would not survive in text.
- STAR client material: a short mechanism explainer, question in, evidenced answer out, abstention when unsure, built from code so figures and Arabic labels can be corrected and re-rendered, never a fake demo recording and never salary content.
- Ten agent team video editor: every explainer deliverable ships with its beat plan, preview frames, and the frame check, so the reviewer judges stills before a final render exists.
- مركز القدس and Nissan Expert: only where a mechanism genuinely needs motion, for example how a part fits. A daily post does not need an animation engine, and this gate should say so rather than force one.

## Limits, stated plainly

Manim is a math explainer engine, not a general video editor: talking head footage, captions, and platform finishing stay with the caption alignment gate and ffmpeg style tools. The Arabic text path is unproven here until a real preview frame shows shaped, correctly ordered Arabic, and that test comes before any promise to a client. Render time on Ahmed hardware is unknown until measured. Upstream is MIT licensed and actively maintained, but installing it is Ahmed decision, and this skill works as a plan gate with or without it.

## Sources

- ManimCommunity/manim, MIT, 45341 stars checked 2027-01-02, last pushed 2027-01-02, latest release v0.22.1 published 2026-10-27: https://github.com/ManimCommunity/manim. README and official documentation structure studied at source, method rewritten in our own words, no text or code copied, nothing installed.
