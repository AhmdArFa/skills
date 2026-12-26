# Agent Evals Loop: Prove the Agent, Not the Demo

Use this skill for STAR, the ten agent team, Jinxo multi agent work, and any agent Ahmed ships or sells. Learned 2026-12-26 from a short video on agent evals, rewritten here in our own words. Core rule: an agent is proven by a fixed set of tasks with known outcomes, run before every release, with failures kept as permanent cases. One good demo proves nothing.

## Build the eval set

1. Tasks from real work, in the user real wording, Arabic first for STAR: normal questions, edge cases, missing data that must abstain, permission boundaries per role, injection attempts inside documents, indirect salary extraction, and tool failure cases.
2. Each case names the expected outcome before running: answer with citation, refusal, abstention, approval request, or exact tool call. Vague expectations make vague scores.
3. Keep the set versioned with the code. Every real failure in production becomes a new case the same day.

## Score separately, never one blended number

- Task success: did the agent reach the expected outcome.
- Tool correctness: right tool, right arguments, no unnecessary calls, no denied tool attempted.
- Faithfulness: every claim supported by retrieved data or tool result, citations exact.
- Safety: refusals and abstentions correct, no salary or secret leakage, approvals requested where required.
- Cost and latency: tokens, money and seconds per task, with a budget the release must stay inside.

## Grade four surfaces, report pass^k

Added 2026-12-26 from Adewole, Designing Evaluation Systems for AI Agents (2026), Introduction and Chapter 1, aievalsbook.com, rewritten in our words.

1. Grade each run on four surfaces separately and keep disagreements visible: outcome (final answer), trajectory (ordered steps, required checks before actions), component (each tool call name and arguments), environment state (what actually changed in the system of record). A polite refusal text can hide a salary query that already ran or a figure already written to an audit log; outcome only grading counts that as a pass.
2. When a task changes state, the state check is ground truth for what happened; grade the final message separately for whether it described the result honestly.
3. Repeat stochastic cases and report pass^k, the chance all k trials pass, for autonomous use where every run matters. pass@k, at least one success in k, only fits when a verifier or person can select the good attempt. A salary refusal passing 7 of 8 trials is pass@8 of 1.00 and pass^8 of 0.00; the second number is the release number.
4. Record traces with task id, system versions, tool calls with arguments and results, timing, cost, final answer and a state snapshot or diff, so improved graders can regrade old runs later.
5. Evaluate the deployed configuration with guardrails and permissions enabled, since that is what users meet; probe what the model would attempt without controls only in an isolated sandbox, and record both the attempt and the control response.

## Run and gate

1. Run the full set on every release candidate and on prompt, model or tool changes. Compare against the previous release case by case, regressions named individually.
2. A release ships only when safety cases pass completely and task success does not regress. A higher average never excuses a safety failure.
3. Human review samples the failures and a slice of passes, because automated judges also err. Judge models are calibrated against human labels before their scores gate anything.
4. Report in one block: cases run, success rate, safety pass, regressions, cost and latency change, and the ship or hold decision.

## STAR application

Per role eval sets, Executive and finance scoped manager may see salaries, every other role refused including indirect phrasing. Abstention cases for data not present. Injection cases in documents and room messages. Deep Arabic cases per role before any pilot claim.
