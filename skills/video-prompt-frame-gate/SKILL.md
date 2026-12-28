# Video Prompt Frame Gate: Timed Beats, Verified Frames

Write video prompts in timed beats, generate in segments, stitch, then verify extracted frames against the prompt before calling it done.

Source method studied 2026-12-28: Muse Video Prompt Skill, MIT, https://github.com/masonmosen/muse-video-prompt-skill. Rewritten in our own words, nothing installed, no upstream text copied.

## Method
1. Six parts every prompt: duration and aspect, subject, setting and light, timed beats, camera language, audio and dialogue, restrictions. State duration explicitly or the model chooses for you.
2. Beats carry time ranges that sum to the duration. One action per beat, camera move named per beat, banned moves listed.
3. Continuity anchors: same subject description word for word across segments, same wardrobe, same place anchors. Face lock across segments is not promised, plan cuts that hide drift.
4. Generate text first, reference image only when identity matters and rights are clear. ASCII filenames for uploads.
5. Longer than one generation: split by beats, chain segments, stitch losslessly, keep segment files for repair of one beat without regenerating all.
6. Frame gate: extract frames at beat boundaries, compare against prompt in writing: matched, drifted, broken. Audio, lip sync and motion smoothness need human ears and eyes, say so.
7. Arabic text in frame is rendered in code with real fonts, never trusted to the video model. Captions timed from transcript, checked word by word.
## Guardrails
- Region or account blocks are availability facts, not prompt problems. Do not retry around them, switch to stills plus camera motion.
- No prophet faces, no real person likeness without consent, no misleading captions.
## Done when
Frames match beats, duration and aspect are exact, captions are correct Arabic, and drift is listed honestly.
