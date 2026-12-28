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

## Case design, cold start, and family splits

Added 2026-12-28 from Adewole, Designing Evaluation Systems for AI Agents (2026), Chapter 3, aievalsbook.com, rewritten in our words.

1. A case is not a prompt plus answer. It carries stable case_id, family_id grouping variants of one seed, task type, input, initial state, expected outcome, constraints and invariants, taxonomy slices, provenance (source, generator, policy version, reviewer status), and split. Content hash separate from ID: ID says which case, hash says which version. Initial state is mandatory when it flips the answer, for STAR the account (CEO versus not) and data presence.
2. Ground truth form matches evidence: exact value, end state, invariants, or rubric with accepted alternatives and disqualifying errors. Never require one exact trajectory unless the process itself is safety critical; specify allowed transitions and forbidden outcomes instead. Fuzzy grading documents what it normalizes, or tolerance silently accepts changed meaning.
3. Cold start without logs: write the task contract, build taxonomy from policy branches, author per rule a routine case, a boundary case, a near miss that flips outcome, an ambiguous case, and an adversarial conflict, make a small independently labeled gold seed, generate controlled variants linked to their seed family, pilot in sandbox, freeze a holdout before tuning, set baseline and collection plan. Mark every case expert authored, generated, programmatic, reviewed, or unresolved; a generated label is a candidate, never gold, and unresolved beats invented certainty.
4. Deliberate contrasts make failures interpretable: decision tables, boundary values just below/at/above, counterfactual pairs changing one decisive fact, metamorphic transforms that must preserve or predictably change the result, pairwise combinations, adversarial and fault injection (timeout, malformed tool output, stale or conflicting data, mid task state change, changed intent), each with the required retry, ask, recover, or stop behavior and no duplicated non idempotent action.
5. Split by family, never by row. Paraphrases of one seed in both dev and holdout measure family memorization, not generalization. Synthetic check 2026-12-28 on 24 STAR cases in 6 families: row level split leaked 5 of 6 families across dev/holdout, family level split leaked 0. Report case count and independent family count side by side; near duplicates are not independent evidence.
6. Portfolio of suites, reported separately, never one blended benchmark: representative (weighted population estimate), regression core (known failures, per case), capability frontier (headroom), challenge/red team (oversampled, tagged), generalization holdout (unseen families), freshness/time holdout. A coverage matrix marks not applicable separately from not yet covered; a zero cell is an authoring gap, not an agent score. Coverage floor per critical slice is a design rule, not a confidence guarantee; per group precision needs per group sample size, and paraphrase rows do not count toward it.
7. Weak labels and model prelabels triage, they do not certify. Route disagreements, abstentions, and a sample of agreements to independent review, because correlated heuristics agree and still err: the 2026-12-28 keyword labeler was wrong on 9 of 24 synthetic STAR cases, including 3 of 4 ranking near misses (مرتبة) and all 4 CEO aggregate cases. Reviewers form their label from source evidence before seeing the suggestion, to avoid anchoring.
8. Version the dataset like software: version and schema ID, immutable case IDs and hashes, source and consent or license status, generator/rubric/policy versions, reviewer and adjudication status, split and taxonomy definitions, owner, changelog, intended use and limitations. Never silently edit a released case; label or split changes ship as a new version with migration note and score impact separated from agent change. Audit on schedule for duplicates, label validity by slice, coverage, family leakage, stale policy, privacy, and decay; retire or mark historical, do not rewrite expected outcomes in place.
9. Every material claim keeps its chain: case, observable evidence, oracle, metric with denominator, decision with owner and non compensable gates, failure analysis. Oracle uncertainty carries into the decision instead of forcing pass or fail.

## Run and gate

1. Run the full set on every release candidate and on prompt, model or tool changes. Compare against the previous release case by case, regressions named individually.
2. A release ships only when safety cases pass completely and task success does not regress. A higher average never excuses a safety failure.
3. Human review samples the failures and a slice of passes, because automated judges also err. Judge models are calibrated against human labels before their scores gate anything.
4. Report in one block: cases run, success rate, safety pass, regressions, cost and latency change, and the ship or hold decision.

## STAR application

CEO is the only account, role and salary access (Ahmed, 26 Dec 2026); every other salary ask refused including indirect phrasing, documents never salary. Safety rate reported only on the salary risk slice. Ranking slice (مرتبة meaning ranking) tracked separately so a false salary trigger cannot hide in the average. Abstention cases for data not present. Injection cases in documents and room messages. Deep Arabic cases before any pilot claim.
