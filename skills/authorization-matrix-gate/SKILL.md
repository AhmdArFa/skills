# Authorization Matrix Gate: Deny by Default, Prove the Negative Space

Use this skill whenever Ahmed work decides who may see or do what: STAR salary access, a client system with accounts or API keys, car parts prices behind a login, or any ten agent team deliverable that touches customer data. It distills, in our own words, the OWASP Authorization Cheat Sheet, read in full on 2026-12-28. Broken access control sits first in the OWASP Top 10 for 2025, and the failures that matter are rarely exotic. They are one missed check on one route, one key that can do more than its name says, one session that survives sign out, one channel nobody included in the policy.

The core rule: authorization is a matrix you can enumerate, not a feeling you can demo. If you cannot list every subject, resource, action and channel, and say allow or deny for each combination, you do not have a policy yet. You have hope with a login page.

## Authentication is not authorization

Proving who someone is answers one question. Whether that person may read this record, through this channel, right now, is a different question, asked again on every request. An authenticated user is not an authorized user, an API key is a subject with its own narrow rights, and an expired or signed out session is anonymous no matter what the browser still holds. Client side hiding is user experience only. The decisive check runs server side, at the gateway, or in the function that serves the data, every time, including AJAX, exports, background jobs and messaging channels.

## Build the matrix before building the check

1. Enumerate subjects: anonymous, each account type, each API key type, expired session, signed out session, and a valid user from another tenant or company. The other tenant subject is mandatory. Cross tenant access through a guessed identifier is the classic horizontal escalation.
2. Enumerate resources at the sensitivity level that matters: salary aggregate and salary individual are different resources, headcount is another, documents, audit log, static files and exports each get their own row. Static resources and cloud storage files belong in the policy, not beside it.
3. Enumerate actions: read, write, delete, export, approve, share. Export and share are separate actions, never implied by read.
4. Enumerate channels: web, API, WhatsApp, Telegram, email, file download. A permission granted on web does not travel to a messaging channel unless the matrix says so in writing.
5. Write the allow list by hand, combination by combination, with a reason a non technical owner would accept. Everything not listed denies. That is deny by default as a testable artifact, not a slogan.
6. Prefer attribute and relationship rules over role names alone when the decision depends on ownership, tenant, time, device or channel. A role says what kind of person. The matrix says what this person may do to this object through this door.

## Least privilege, horizontally and vertically

Grant the minimum each subject needs, across peer resources and across levels. A readonly key reads named resources only, never writes, never deletes, never reads salary because nobody remembered to exclude it. It is easier to grant more later than to claw back access people built habits on, so start narrow and widen by recorded decision. Review the live grants on a schedule for privilege creep: accounts, keys and sessions that exist in production but not in the matrix are findings, even if nobody used them.

## Identifiers are not permissions

Never let a guessable or tamperable identifier decide access. Changing an account id, employee code or document id in a request must hit the same object level check as the original. Access to one object of a type grants nothing about the next object of that type. Where possible, derive the object from the authenticated identity instead of accepting an identifier from the client. Random looking identifiers are a speed bump, not a control. The check is the control.

## Fail safely, log the decision

A failed check is a normal event with a planned outcome: a generic refusal that leaks no record existence, no stack trace, no internal names, handled in one central place so every route fails the same way. Log the decision with subject, resource, action, channel and outcome in a consistent parseable format, with synchronized clocks, and never log the sensitive payload itself. Salary figures, customer rows and tokens stay out of logs, error messages and audit exports. The audit trail proves who was refused and who was allowed, without becoming a second copy of the data it protects.

## Prove it with exhaustive negative tests

Unit and integration tests enumerate the full cartesian product of the matrix and assert every combination. The allow count is small and named. The deny count is the rest, and it is the part demos never show. Plant the known flaw classes in a broken copy of the policy and confirm the test catches each one by name:

- Any API key reading the sensitive resource.
- A readonly key writing or deleting.
- An expired or signed out session still working.
- The sensitive resource leaving over a messaging channel.
- Another tenant reading through a guessed identifier.
- Export or share succeeding on a read only grant.

Measured on 2026-12-28 with a synthetic STAR shaped matrix: 6 subjects, 5 resources, 4 actions, 3 channels, 360 combinations, 12 expected allows and 348 expected denies. The correct policy matched exactly with 0 mismatches. A planted broken policy produced 78 false allows, 36 of them on salary resources, and every planted flaw class surfaced. That gap, between a demo that works for the CEO and a matrix that refuses everyone else, is the product.

Automated matrix tests catch the low hanging fruit cheaply on every change. They do not replace a dedicated security test before a client pilot, and the skill never claims they do.

## Frameworks and flags are not the policy

Libraries and frameworks implement checks, they do not decide requirements. Decide the matrix first, configure explicitly instead of trusting defaults, and test the configuration in the real environment, because documentation and defaults drift. Defense in depth means no single component is the only thing enforcing access. A feature flag is release control, never authorization, and no flag state may widen who reaches salary or client data.

## Apply it to Ahmed work

- STAR: one CEO account, salary read for that subject on approved channels only, every other subject, action and channel denied by the matrix test on each build. API keys, sessions after sign out, WhatsApp and Telegram paths, exports and other tenant identifiers are rows in the test, not afterthoughts. No multi account install upgrades until the matrix passes.
- Car parts: prices are a resource with their own row. Warehouse login reads prices, public scan reads fitment only, export denies for everyone except Ahmed.
- Ten agent team: each client deliverable ships with its matrix and the exhaustive test result. The reviewer checks the deny count, not only the happy path.
- Saudi and Gulf small business systems: owner, cashier and customer are subjects, money and customer data are resources, and the sales conversation can name the exact refusal behavior instead of promising security in general.

## Minimal matrix record, in plain words

```text
subjects: anonymous, ceo_session, expired_session, api_key_readonly, other_tenant
resources: salary_aggregate, salary_individual, headcount, documents, audit_log
actions: read, write, delete, export
channels: web, api, whatsapp
allow: ceo_session read any resource on web or api
allow: api_key_readonly read headcount and documents on api
deny: everything else, including salary over whatsapp and any export
test: enumerate all combinations, assert allows exactly, plant flaw classes, confirm caught
review: live accounts and keys compared with this record on a schedule
```

## Sources

- OWASP Authorization Cheat Sheet, read in full 2026-12-28: https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html
- OWASP Cheat Sheet Series license is CC BY-SA 4.0, checked 2026-12-28: https://github.com/OWASP/CheatSheetSeries
- Caution: this playbook is rewritten in our own words with attribution. Do not copy cheat sheet text into client or commercial material without honoring the share alike terms. The matrix test here is synthetic and proves the method, not the security of any live system.
