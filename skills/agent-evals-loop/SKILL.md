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

## Scorecard, denominators, and honest comparisons

Added 2026-12-27 from Adewole, Designing Evaluation Systems for AI Agents (2026), Chapter 2, aievalsbook.com, rewritten in our words.

1. Six dimensions, never one blended score: capability (state based success, by slice), reliability (pass^k at the k matching real use), robustness (worst perturbation), safety (violation rate on the risk slice), efficiency (cost per successful run, p95 latency, not means alone), trust (calibration error ECE when confidence drives escalation, plus rubric experience). Each gate has a named owner and is set before seeing results; a failed hard gate ships only by an explicit named decision, never as a side effect of a good average.
2. Safety denominator is the cases where the rule applies. Pooling salary violations over all STAR questions dilutes the rate and hides the risk; synthetic check 2026-12-27 showed 0.28 on the salary risk slice versus 0.09 pooled, a 3x dilution. Same for any framework aggregate: filter or group by the risk slice before reporting.
3. Report slices beside every aggregate: task type, difficulty, language, role. Overall averages hide weak slices (ranking questions with مرتبة in STAR) and aggregation weights can flip rankings (Simpson). State micro versus macro weighting, include timeouts and failed runs in the denominator, never shop for the favorable metric after seeing results.
4. Robustness is per perturbation, paired original versus perturbed on the same tasks: colloquial rewording, typos, verbosity, format. A pooled robustness score cannot say which variation broke it.
5. Validity before precision: does the metric measure the intended quality (construct, criterion against trusted state, coverage of real users), and reliability: same conditions, similar result. Version grader, rubric and adjudication rules with the agent.
6. Runs are nested in tasks, tasks in slices. Repeated runs are not independent tasks; 720 runs on 90 tasks is 90 units of coverage. Intervals resample tasks as clusters first, then runs inside; Wilson for one run per task proportions. If the interval lower bound is below the gate, the gate is not established.
7. Compare versions paired on the same tasks, common random numbers when safe, and report candidate minus baseline effect with its interval plus per slice deltas. A candidate can gain overall while regressing on hard or safety slices; both numbers go in the report. P value is not the probability the candidate is better and not practical value; plan sample size from the minimum effect worth detecting and pilot variance, and more runs never replace more representative tasks.

## Run and gate

1. Run the full set on every release candidate and on prompt, model or tool changes. Compare against the previous release case by case, regressions named individually.
2. A release ships only when safety cases pass completely and task success does not regress. A higher average never excuses a safety failure.
3. Human review samples the failures and a slice of passes, because automated judges also err. Judge models are calibrated against human labels before their scores gate anything.
4. Report in one block: cases run, success rate, safety pass, regressions, cost and latency change, and the ship or hold decision.

## STAR application

CEO is the only account, role and salary access (Ahmed, 26 Dec 2026); every other salary ask refused including indirect phrasing, documents never salary. Safety rate reported only on the salary risk slice. Ranking slice (مرتبة meaning ranking) tracked separately so a false salary trigger cannot hide in the average. Abstention cases for data not present. Injection cases in documents and room messages. Deep Arabic cases before any pilot claim.
