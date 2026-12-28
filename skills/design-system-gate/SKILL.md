# Design System Gate: Tokens Before Screens

Choose style, palette, type and layout from a brief before coding UI, prove contrast and RTL, test with real users. A design database is a draft, never user research.

Source method studied 2026-12-28: UI/UX Pro Max, MIT core, https://github.com/nextlevelbuilder/ui-ux-pro-max-skill. Rewritten in our own words, nothing installed, no upstream text copied.

## Method
1. Brief first: audience, job, device, language direction, brand constraints, forbidden looks. Arabic RTL is a requirement, not a flip at the end.
2. Pick one style direction and say why it fits the job. Reject generic AI look: purple gradients, glass cards everywhere, identical hero.
3. Tokens before screens: color roles, type scale, spacing, radius, shadow, motion. One token set, named by role not by hue.
4. Contrast gate: body text 4.5 to 1, large text 3 to 1, focus visible. Pale helper text fails, fix the token not the page.
5. Layout rules: hierarchy, one primary action per view, states for empty, loading, error, success. Mobile first when users are mobile.
6. Charts: choose by question, zero baseline for bars, direct labels, no dual axis trick.
7. Verify rendered: screenshots desktop and mobile, RTL check, keyboard path, reduced motion. Database output is a hypothesis until a real user task passes.
## Guardrails
- Core MIT does not cover premium brand, logo, slide or icon assets. Check each asset licence.
- Never install skill bundles blind: inspect settings files, MCP servers and scripts first. Broad file access is refused.
- Do not copy brand assets or another product identity. Inspiration is structure, not skin.
## Done when
Tokens, screens, states, contrast numbers and screenshot evidence exist, and the design still reads clearly with motion off.
