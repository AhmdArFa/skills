# Agentic Engineering vs Vibe Coding: Ship With an Agent, Stay the Engineer

Use this skill for STAR development, ten agent team builds, and any AI assisted coding Ahmed delivers to a client or employer. Learned 2026-12-26 from a short video contrasting vibe coding with agentic engineering, rewritten here in our own words. Core rule: vibe coding accepts generated code by feel, agentic engineering directs an agent inside specs, tests, permissions and review, and the human stays accountable for the result.

## Vibe coding, where it belongs and where it kills

Prompting until something looks right is fine for a throwaway sketch, a landing page draft or learning a library. It kills in production: untested edges, silent permission holes, secrets in commits, dependencies nobody chose, and code nobody can explain in a client meeting. A demo that runs once is not a product.

## Agentic engineering, the working method

1. Spec first: outcome, constraints, data boundaries, permissions, and what done means, written before the agent writes code.
2. Small steps with verification: one change at a time, tests run after each, real output inspected, screenshots and frames checked for user facing work.
3. Tests as the contract: unit tests for logic, eval cases for model behavior, safety cases that must pass completely, and regression cases from every real failure.
4. Review like a junior pull request: read the diff, check error handling, secrets, licenses and dependency changes, never merge on trust or on a green score alone.
5. Guardrails in code: tool allow approve deny lists, least privilege credentials, secret scanning before commit and push, lockfiles for reproducible installs.
6. Measured release: funnel or eval numbers before and after, rollback plan, and an honest partial report when something is unfinished.

## Ahmed application

STAR changes go through spec, tests, salary and injection evals, and live role retests before any pilot claim. Client deliverables show the real page, video frames, description and package, checked against claims. Speed comes from the loop, not from skipping it.
