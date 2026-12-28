# Smallest Complete Change: Reuse Before Writing

Solve the whole task with the least new code: skip, reuse, standard library, installed dependency, then minimum new code. Never cut validation, security or accessibility.

Source method studied 2026-12-28: Ponytail, MIT, https://github.com/DietrichGebert/ponytail. Rewritten in our own words, nothing installed, no upstream text copied.

## Method
1. Read the task and the code it touches first. List every place the change must reach: callers, tests, fixtures, docs.
2. Ladder, first option that fully works: does it need to exist, already in this codebase, standard library or platform feature, installed dependency, one clear line, minimum new code.
3. Never add a dependency for a few lines. Never add options, flexibility or abstraction nobody asked for, name skipped extras in one line.
4. Smallest diff in the right place beats a tiny diff in the wrong place. Finish every part the task needs, including tests your change breaks.
5. Non trivial logic leaves one small test. Deliberate shortcuts carry a comment naming the limit and when to upgrade.
6. Report what was skipped and why, so the owner can insist on the bigger build with eyes open.
## Guardrails
- Lazy about solution size, never about correctness: validation, error handling, security, accessibility and salary or permission gates are never cut.
- Benchmark claims from any skill vendor are their own runs, remeasure on our tasks before quoting.
## Done when
Tests pass, diff is minimal, skipped scope is named, and no new dependency arrived without a reason.
