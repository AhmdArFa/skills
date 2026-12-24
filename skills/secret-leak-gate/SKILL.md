# Secret Leak Gate: No Secret Reaches a Commit, a Push, or a Report

Use this skill before every commit, push, sync, package, or handover in Ahmed work: STAR, the car parts system, the ten agent team, client code, and this skills repo itself. It is based on the approach of Gitleaks (MIT, https://github.com/gitleaks/gitleaks), a scanner that detects passwords, API keys and tokens in git history, working trees, files and stdin using pattern rules plus entropy checks, rewritten here in our own words. Nothing from upstream is copied and nothing is installed by this skill. Installing Gitleaks in a project, or adding it as a pre-commit hook or CI step, is a separate step that needs Ahmed approval for that project first.

The core rule: a secret that reached git history is leaked, even if the next commit deletes it. Deleting the line is not a fix. Rotating the secret is the fix, and history cleanup is only housekeeping after rotation.

## Why this exists

Ahmed work touches real credentials: database and model endpoints for STAR, deployment secrets for the car parts system, GitHub and social accounts, and client systems. Agents make this worse, not better, because an agent can paste a value from a config file into code, a test fixture, a log, or a report without noticing. This gate makes the check mechanical and repeatable instead of relying on memory or eyesight.

## Step 1: Scan three surfaces, not one

1. Working tree and staged changes: what is about to be committed. This is the pre-commit moment, the cheapest place to stop a leak.
2. Full git history: every past commit, not just the current files. Old secrets hide in history after the file is cleaned. Scan a range when a full scan is too slow, and say which range was covered.
3. Files outside git that are about to leave the machine: archives, exports, reports, screenshots of config, and pasted logs. A secret in a report is a leak with extra steps.

Where Ahmed has approved it for the project, Gitleaks covers these as git, dir and stdin modes. Where it is not approved or not installed, do the same three surfaces by hand with pattern searches for key headers, token prefixes, password assignments and connection strings, and say plainly that the manual pass is weaker than a real scanner.

## Step 2: Redact before you look, and before you report

Findings output is itself a leak channel. Always run and report with redaction on, so logs, CI output and chat summaries show the rule, file and line, never the value. Never paste a found secret into a report, a commit message, an issue, or a message to Ahmed. Name it by type and location only, for example: database password, config file, line 12.

## Step 3: Triage every finding into exactly one bucket

1. Real secret: stop. Do not commit, do not push. Rotate or revoke it first, then remove it from code, then decide about history cleanup. If it was already pushed anywhere, rotation is urgent and Ahmed hears about it the same day, with what was exposed, where, and whether rotation is done.
2. False positive: a test fixture, an example value, a public identifier. Allowlist it narrowly, by fingerprint or exact path and rule, never by disabling a whole rule or a whole folder. Write one line next to the allowlist entry saying why it is safe.
3. Baseline debt: old findings in a long history that cannot all be fixed today. Record them in a baseline so new findings still block, and keep a dated list of the debt with owners. A baseline is a debt ledger, not a pardon. Real secrets inside a baseline still get rotated.

Never silence a finding by renaming a variable, splitting a string, or encoding the value. That hides the secret from the scanner and keeps the leak.

## Step 4: Keep secrets out by design

1. Real values live in environment variables or the approved secret store, never in code, fixtures, docs, or screenshots.
2. Example files carry obvious placeholders with no real prefix shape, so they neither leak nor train people to ignore warnings.
3. The ignore file covers local env files, key files and credential exports before the first commit of a project, not after the first scare.
4. Custom rules only for our own token shapes, added on top of defaults, tested with a planted fake value that must be caught and a clean file that must pass.

## Step 5: Keep it as a gate

Once a repo passes, the scan joins its normal check run: pre-commit where approved, and a history scan before any push that Ahmed approves, any public release, and any client handover. Report the result with scope honesty: surfaces scanned, range covered, findings by bucket, rotations done or pending, and what was not scanned. A clean scan means no known pattern matched. It never proves no secret exists, because a scanner only finds shapes it knows.

## Apply it to Ahmed work

- STAR: scan before every sync or push Ahmed approves, including the local batch waiting for approval. Salary data and client credentials get the same treatment: neither appears in code, fixtures, logs or reports.
- Car parts system: deployment secrets such as app password and session secret stay in the platform secret store. The catalog and price data are private too, so exports get the step 1 third surface check before they move.
- Ten agent team: the reviewer agent runs this gate on every deliverable, and no agent output ships with a credential, token or private key in it. Agent prompts and tool configs are scanned like code, because agents paste values into both.
- Skills repo and public repos: history scan before push, redacted output only, allowlist entries justified in one line each.
- Client and freelance handovers: scan the exact archive being sent, not just the repo it came from.

## Safety and license notes

The Gitleaks CLI is MIT licensed and free for commercial use. Two cautions matter. First, upstream declares the project feature complete, with future releases as security patches only and the maintainer focus moved to a successor project, so treat it as a stable tool to pin and recheck, not a fast moving one, and re-evaluate the successor before standardizing long term. Second, the official GitHub Action is a separate product under its own license terms, with a license key requirement for organizations, so prefer running the MIT CLI directly in our own checks unless Ahmed approves the Action terms for a specific repo. This skill copies no upstream code or text and installs nothing.

## Output format

Keep it short, one block per repo or handover:

1. Surfaces scanned and history range covered, with date.
2. Findings by bucket: real, false positive with allowlist reason, baseline debt.
3. Rotations done, rotations pending, and who owns each.
4. What was not scanned, and what approval or access unlocks it.

If a real secret was pushed anywhere, that fact leads the report, not the clean parts. Never call a repo clean on a working tree scan alone.
