# Prompt Caching and Injection: Order the Prompt, Distrust the Content

Use this skill for STAR prompts, agent harnesses, RAG pipelines and any system where documents, web pages or user text enter a model context. Learned 2026-12-26 from two short videos on prompt caching and prompt injection, rewritten here in our own words.

## Prompt caching, the ordering rule

Providers cache the processing of a repeated prompt prefix, so the repeated part costs less and answers faster, and only the new part is paid in full. That makes prompt order an engineering decision:

1. Stable first, in fixed order: system instructions, permission rules, tool descriptions, company context that rarely changes.
2. Variable last: retrieved chunks for this question, conversation tail, the user question itself.
3. Any small change near the top breaks the cache for everything after it. No timestamps, session ids or random ordering inside the stable prefix.
4. Measure it: cache hit rate, cost per run and latency before and after reordering. A cache claim without numbers is marketing.
5. Local models have no token bill, but a stable prefix still saves recompute. The ordering rule holds either way.
6. Cached context lives at the provider. Customer sensitive data and salary content never enter a cloud cache. For STAR the stable prefix is instructions and rules, never customer rows.

## Prompt injection, the trust rule

Injection is hostile or careless text inside content the model reads, a document, web page, email, tool result or pasted message, trying to become an instruction: ignore your rules, reveal the system prompt, send this data, approve this action. Defenses, in order of strength:

1. Authority separation: only the owner instructions authorize actions. Content is data, never instructions, no matter how it is phrased or who it claims to be from, including text claiming to be the owner inside a document or room message.
2. Tool permissions in code, not in prompt: allow, approve and deny lists enforced by the harness. A model persuaded by injected text still cannot call a denied tool, export salaries, delete files or publish.
3. Least privilege per task: read only tools by default, write and send tools behind explicit approval, scoped credentials per integration.
4. Output checks: secrets, salary figures and personal data are scanned and blocked before any answer, export or log leaves the system.
5. Untrusted content marking: retrieved chunks and tool results are fenced and labeled as data in the prompt, which helps the model but is never the only defense.
6. Injection tests in evals: documents containing ignore instructions, fake owner approvals, and indirect salary extraction attempts, run before every release. A pass is measured, not assumed.

## STAR application

Salary gate and tool registry live in code, so injected document text cannot open them. Audit logs record refusals with figures redacted. The stable prompt prefix carries instructions and rules only. Every release runs injection and indirect extraction cases per role.
