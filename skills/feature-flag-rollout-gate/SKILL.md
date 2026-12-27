# Feature Flag Rollout Gate: Ship Dark, Ramp With Guardrails, Delete on Schedule

Use this skill whenever Ahmed work releases a risky or unfinished change to real users: a STAR v2 capability reaching a pilot client, a ten agent team deliverable going live for one customer, a car parts PWA update, or a smart clothing design release. It distills, in our own words, the flag lifecycle in the official GrowthBook agent skills (MIT) and standard progressive delivery practice. The core rule: deploying code and releasing a feature are two separate events. Code ships dark behind a named, owned flag with a safe default, exposure widens in measured rings, a tested kill switch can stop it without a deploy, and the flag dies on a date set at birth.

This skill is the release partner of riskiest_assumption_first and product_analytics_loop. The assumption skill decides what is worth testing, the analytics skill measures where users drop, and this gate controls who sees the change while the measurement happens.

## Classify the flag before creating it

Every flag gets a type at creation, because type decides lifetime, owner and who may flip it:

- Release: hides unfinished or unreleased work. Lives days to weeks. Engineering owns it, deletion is part of done.
- Experiment: splits users to learn. Lives exactly as long as the test. Product owns the decision it feeds.
- Ops: kill switch or load shed for a risky dependency. Long lived by design, documented in the runbook, tested on a schedule.
- Permission: entitlement or plan gating. Long lived product configuration, reviewed like pricing, never a shortcut around authorization.

A flag with no type, no owner or no sunset date is refused at creation. Orphan flags become permanent branches, and permanent branches become bugs nobody dares to touch.

## Creation gate

1. Collision check first: search existing flags by name, tag and owner before creating a near duplicate. Two flags controlling one behavior is an incident waiting for a date.
2. Name it for the behavior and context, for example star.feedback_buttons.enabled, never new_ui or test2. The name is what an on call human reads at 3am.
3. Ship disabled everywhere. A new flag starts off in every environment, with the safe default equal to the old, known good behavior. If the flag service is unreachable, users get the old behavior, not an error and not the new feature.
4. Record owner, purpose, type, safe default, environments, and the removal date or condition in the same change that creates the flag.
5. Changes go through a draft, review, publish path. Nobody edits a live flag directly from a chat message. The draft shows the exact rule diff, a second pair of eyes approves production changes, and publish is a separate, logged step. Revert to the prior revision must be one action, tested before it is needed.

## Targeting and sticky assignment

- Bucket deterministically from the flag key plus a stable targeting key such as account or company id. The same user lands in the same variant on every request, and stays in the cohort as coverage ramps up. Random per request assignment destroys both user experience and experiment validity.
- Evaluate once per request and pass the result down. A flag flipping mid request produces half old, half new behavior that no log can explain.
- Targeting conditions name segments explicitly: internal, pilot client, plan, country, app version. A rule nobody can read aloud is a rule nobody can audit.
- Prerequisites are explicit dependencies, not hidden ifs. Before toggling, trace the dependency graph: what this flag needs, what depends on it, and which experiments or holdouts reference it. Toggling a prerequisite off must have a known blast radius.

## Ramp rings with precommitted abort criteria

Exposure widens in rings, and each ring is gated on metrics, not on optimism:

1. Internal and test accounts.
2. One pilot client or opt in group.
3. Small percentage, then wider steps such as 5, 25, 50, 100 percent, holding at each step long enough to see real traffic, including a daily cycle where the product has one.
4. Done means the flag and the old code path are removed, not merely left at 100 percent.

Before the first ring, write down the guardrail metrics and the abort line: error rate, p95 latency, the one business metric the feature should move, and the value at which the ramp pauses or rolls back automatically. Criteria invented after seeing the numbers are not criteria. Ramp during hours when the people who can fix it are awake. A manual approval gate between rings is the default for client facing work, automatic advance only where guardrail monitoring and auto rollback are actually wired and tested.

## Kill switch discipline

Every risky path gets an ops flag before it needs one: external API integrations, LLM calls, background jobs that can saturate a queue, anything touching money or personal data. A kill switch is easy to find, named in the runbook with what flipping it does, effective in seconds without a deploy, observable when triggered, and independent of the component that might break. Test the off path as seriously as the on path, on a schedule. A kill switch that has never been flipped is a hypothesis. Both branches of every flag are exercised by tests, parameterized by flag state where the suite allows it.

## Experiment rules when the flag splits users

- Design before launch: hypothesis, variations, one primary metric, guardrail metrics, and a sample size or duration estimate, written as a launchable spec. Check past learnings first so a stopped experiment is not rerun under a new name.
- Launch is a checklist, not a button: flag prepared, assignment verified sticky, instrumentation firing, approval recorded. A failed checklist item stops the launch, it does not get noted and ignored.
- Read results with a sample ratio mismatch check, effect size with confidence interval, and guardrails beside the primary metric. Statistical significance alone is not the decision, and a guardrail breach vetoes a primary win.
- Stop with a disposition: winner rolled out through the ramp, loser removed, flag cleaned up, and the learning recorded where the next design will find it.

## Staleness audit and cleanup

Audit flags on a schedule by owner, environment state and age. A release flag at 100 percent for 30 days, a flag with no evaluations, or a flag past its sunset date is cleanup work with an owner and a date. Cleanup is two step: archive, verify nothing breaks and no code path still reads it, then delete, inlining the surviving branch at every code site first. Deleting a flag that code still evaluates turns the safe default into silent product behavior.

## Safety boundaries that flags never cross

- A flag is release control, never authorization. Permission checks, role gates and salary rules in STAR are enforced in code on every request, independent of any flag state. No flag, experiment or targeting rule may widen who can see salary figures or client data, and a flag default must fail closed for anything sensitive.
- Toggling a production flag is a production change: named approver, logged who, when, why and prior value, announced where the team watches. An agent proposes the draft, a human approves the publish, unless Ahmed has explicitly granted a narrower standing rule for that flag.
- Flag service credentials are secrets: stored in the approved vault or a locked down config file, never in chat, code, logs or skill text. Read only audit first, write access scoped per environment.
- Targeting context carries the minimum identifiers needed for assignment. Customer rows, salary figures and personal data never enter flag rules, evaluation logs or experiment exports.

## Apply it to Ahmed work

- STAR v2: new CEO assistant capabilities ship dark, ramp to Ahmed, then to one pilot, with guardrails on answer latency, abstention rate and refusal correctness. Undecided surfaces such as feedback buttons and the visible technical trace are experiment flags with a decision date, not permanent options. The salary gate is not a flag and never becomes one.
- Ten agent team: each client facing agent capability ramps per client, with the reviewer role checking the draft diff before publish and the kill switch named in the client runbook.
- Car parts PWA and Sheta Store: updates ramp to the warehouse device or a small shopper slice first, with order and scan success as guardrails, before everyone sees them.
- Smart clothing: a purchased design release is a permission plus release flag pair, design visible only to buyers, ramped by garment batch, with offline behavior as the safe default.

## Minimal flag record, in plain words

```text
flag: star.feedback_buttons.enabled
type: experiment
owner: Ahmed
purpose: decide if feedback buttons improve answer quality signals
safe_default: off (current answer only surface)
targeting: pilot accounts, sticky by company id
ramp: internal, pilot, 25 percent, decision, cleanup
guardrails: error rate, p95 latency, abstention rate, abort lines written before launch
kill_switch: ops.star.feedback_off, tested monthly
sunset: decision date plus 14 days, then archive, verify, delete
```

## Sources

- GrowthBook official agent skills, MIT, checked 2026-12-27, 33 stars, last commit 2026-12-03: https://github.com/growthbook/skills
- GrowthBook platform, open source feature flags and experimentation: https://github.com/growthbook/growthbook
- Caution: the skills repo is young and rolling, with no version tags, and its workflows call the GrowthBook REST API with a personal access token through a bundled helper. Nothing was installed here and no token was created. The lifecycle method was rewritten as this original playbook, vendor neutral, so it works with a config file, an internal service or any flag provider. Re-verify upstream behavior before any real adoption.
