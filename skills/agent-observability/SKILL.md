# Agent Observability: Traces You Can Trust, Content You Must Protect

Use this skill for STAR production readiness, the ten agent team, and closing Ahmed and TU production observability gap. Learned 2026-12-26 from the OpenTelemetry GenAI semantic conventions status checked December 2026, rewritten here in our own words. Core rule: every agent run leaves a trace that explains what happened, with content off by default and salary and secrets never recorded.

## What to record

1. Spans per operation: model inference, embeddings, retrieval, tool execution, agent invocation and planning, named with the operation and model or agent, one span per logical call including retries.
2. Attributes: operation name, provider, request model, temperature and limits, response finish reason, input and output token counts including cache read and write, latency and time to first chunk.
3. Metrics: duration histograms per operation, token usage histograms, agent inference and tool call counts, error rates. Metrics stay at full volume even when traces are sampled.
4. Evaluation results as events linked to the trace, so a bad answer can be replayed with its eval verdict attached.

## Stability warning, checked December 2026

The GenAI conventions moved to their own repository, first standalone release v0.1.0 in November 2026, and every gen_ai attribute is still marked Development with breaking changes between releases. Pin the convention version, wrap attribute names in one module, and expect renames. Do not build client dashboards directly on raw attribute names.

## Privacy rules

- Message content capture is off by default and opt in per deployment with client consent.
- Salary figures, credentials, national IDs and raw customer questions never enter spans, events or logs. Redact before export, scan again at the collector.
- Self hosted backend first for client work, Langfuse class tools reading OpenTelemetry traces inside Ahmed or client infrastructure.
- Retention and access named in writing: who can read traces, for how long, and how a client requests deletion.

## Use the traces

Weekly review of slowest and most expensive traces, failed tool calls, abstentions and refusals, and drift in token cost per successful task. Every production incident becomes an eval case. Observability without a review habit is storage cost.
