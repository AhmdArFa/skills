# Agent Launch Grading: Interview, Scope v0, Grade, Iterate

Use this skill when starting any new agent or agent feature for Ahmed: VoGist capabilities, ten agent team roles, TU automations and client agents. It distills, in our own words, the launch your agent pattern from Anthropic (Apache 2.0): interview first, scope a v0, launch small, grade against a definition of done written before building, iterate, and only then schedule it. The core rule: an agent is not done because it ran, it is done because it passed grading on real cases.

## Interview before building

Ask, and write down the answers, before any code:

- Who is the user and what outcome do they pay attention to, in their words.
- What does a good result look like, and what does a bad result look like. Get one concrete example of each.
- What data may it read, what may it write, and what must it never touch. Default read only, write access is earned per action.
- What happens on failure: abstain, ask, hand to a human, or retry. Silence and invention are never the failure mode.
- Cost ceiling per run and per day, and who owns the errors autonomy will eventually make.

If the interview cannot produce a concrete good and bad example, the scope is not ready. Build the smallest probe that produces examples instead.

## Scope v0 ruthlessly

- One user, one job, one channel, the smallest tool set that can do the job. Everything else is written down as v1 and v2, explicitly, so scope creep has somewhere to go that is not v0.
- Choose the pattern with agent_pattern_selection first. Most v0s are a workflow with gates, not an autonomous loop.
- Name stop conditions before launch: maximum rounds, workers, cost and time, and the partial report rule.

## Grade against the definition of done

- Write the grading set before building: real example inputs with expected outcomes, including refusal cases, missing data cases and hostile phrasing. For VoGist that means role scoped questions, salary policy cases and abstention cases. For the ten agent team it means a real product brief graded on the actual page, video frames and claims.
- Grade the real output, not the run log. Inspect the artifact, the numbers and the claims. A green test suite over synthetic data is evidence, not proof.
- Keep generator and grader separate. The role that produced the output never grades itself.
- Record the grade with date, version and failures. A later version must beat the recorded grade on the same set before it replaces the old one.

## Iterate and schedule

- Fix root causes in order of severity: wrong data, permission leaks and invented claims before style.
- One change per iteration where possible, regrade on the same set, keep the change only if the grade improves without breaking a guardrail case.
- Schedule recurring runs only after two consecutive graded passes on real cases, with cost caps, an owner and a report Ahmed actually reads. A scheduled agent nobody grades is a liability with a cron entry.
- Wrap up every launch with a short recap: what exists now, its grade, its caps, and the next one or two upgrades worth doing. No silent expansion.

## Sources

- Anthropic launch your agent, Apache 2.0: https://github.com/anthropics/launch-your-agent
