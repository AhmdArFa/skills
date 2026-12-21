# Skill Authoring and Eval: Write It, Test It, Earn Adoption

Use this skill in the daily skills round and whenever a new custom skill is written for Ahmed. It distills, in our own words, Anthropic skill creator patterns and prompt engineering tutorial techniques (Apache 2.0 and course material), plus the Agent Skills specification. The core rule: a skill is adopted only after it changes behavior measurably on real tasks, not because it reads well.

## Anatomy of a skill that works

- Front matter or opening line states when to use it, in the words a router would match: task, trigger and boundary. A skill that cannot say when it applies will never be loaded at the right moment.
- Body is procedure, not essay: ordered steps, decision questions, gates and stop conditions. Background theory earns its place only where it changes a decision.
- Examples are concrete and local: Ahmed campaigns, VoGist roles, ten agent deliverables. Generic examples produce generic behavior.
- Guardrails are explicit: what needs approval, what is never allowed, what to report when data is missing. Silence on a boundary means the model will improvise one.
- Sources and license are named at the end. Original wording always, upstream text is never copied into our skills.

## Prompt techniques that survive contact

- Structure beats length: role, task, context, constraints, output shape, in that order. Most prompt failures are missing constraints or missing output shape, not missing adjectives.
- Show one good example and one bad example with the reason. Contrast teaches faster than description.
- Ask for the reasoning checkpoint before the answer where errors are expensive: classification, eligibility, money and permissions get an explicit check step.
- Name the failure mode you are defending against in the instruction itself, for example abstain when data is absent, never invent a price, report partial as partial.

## Eval before adoption

- Write three to five real test tasks the skill should change, with expected behavior, before adopting it. Include one case where the skill should not trigger.
- Run the tasks with and without the skill where practical. Adopt only if behavior improves on the target cases without breaking the non trigger case.
- Check license and safety before merging anything upstream inspired: permissive license or original rewrite, no unreviewed install scripts, no paid key requirement hidden in the flow, no credential handling.
- Catalog every studied item in AhmdArFa/skills with status adopted, optional, studied or rejected with reason. Unclear or restricted licenses are catalogued with a warning and never merged.
- Revisit adopted skills when a run fails in their area. A skill that did not prevent its target failure gets revised or retired, not defended.

## Sources

- Anthropic skills repository and skill creator, Apache 2.0: https://github.com/anthropics/skills
- Anthropic prompt engineering interactive tutorial: https://github.com/anthropics/prompt-eng-interactive-tutorial
- Agent Skills specification: https://agentskills.io
