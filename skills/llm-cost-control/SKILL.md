# LLM Cost Control: Budget Per Task, Measured Per Run

Use this skill for STAR pricing, agent builds, and any interview question about controlling AI cost. Learned 2026-12-26 from a short video asking how to control LLM cost, rewritten here in our own words. Core rule: cost is engineered like latency, with a budget per task, measured per run, and a cheaper path tried first.

## The levers, in order of impact

1. Smaller model first: route easy tasks, classification, extraction and short answers to a small or local model, and escalate to a large model only when evals show the small one failing.
2. Prompt caching: stable instructions and tool descriptions first in fixed order, variable content last, so the repeated prefix is billed at cache rates.
3. Shorter context: retrieve fewer and better chunks, rerank before sending, summarize old conversation, and never paste whole documents when a passage answers.
4. Output limits: cap answer length by task, structured outputs instead of prose where a machine reads the result, and no reasoning verbosity the user never sees.
5. Batch and cache results: batch offline jobs, cache repeated identical questions with permission aware keys, and precompute stable reports instead of regenerating them.
6. Local models for volume: customer data paths and high volume simple tasks run locally where quality passes evals, removing per token billing entirely.

## Measurement and guardrails

- Log tokens, cost and latency per task, per role and per client, with salary figures and secrets never in logs.
- Set a budget per task and per day with alerts, and a hard stop that degrades to a cheaper model or abstains instead of overspending silently.
- Report cost per successful task, not cost per call. A cheap model that fails and retries is expensive.
- Pricing for clients is built from measured cost per task plus margin, in SAR for Gulf clients, never guessed.

## Interview line

Control cost by routing to the smallest model that passes evals, caching the stable prompt prefix, sending less context, capping output, batching offline work, and measuring cost per successful task with budgets and hard stops.
