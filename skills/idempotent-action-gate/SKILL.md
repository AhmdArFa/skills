# Idempotent Action Gate: Retry the Request, Never Repeat the Effect

Agents retry after timeouts, crashes, replans and duplicate scheduled runs. Without a gate, a retry is a second send, a second application, a second charge. Name the operation, not the attempt: one unique key minted at intent creation, carried by every retry with the same payload, recognized by a ledger or the downstream provider, which returns the first result instead of doing the work again.

Sources studied 2026-12-30, playbook rewritten in our own words, no upstream text or code copied, nothing installed: IETF draft-ietf-httpapi-idempotency-key-header-08, October 2026, a work in progress expiring 25 April 2027 and not an RFC yet, source repo ietf-wg-httpapi/idempotency, 26 stars, license NOASSERTION. Stripe official idempotent requests documentation. A young agent library, frogscooper/once, 0 stars, MIT, was vetted and not adopted, too new to trust with side effects.

## The three failure cases

1. Request never arrived: nothing happened, retry is safe.
2. Work finished, response lost: the effect happened, retry replays the stored result, never re-executes.
3. Work stopped halfway: outcome unknown. Neither blind retry nor a fresh key. Reconcile first, check sent items, the ledger, the provider, the webhook, then decide.

## The gate

1. Classify. Reads and naturally repeatable writes need no key. Creates, sends, charges, publishes and approvals do.
2. Mint once at intent creation. UUID or high entropy string, never personal data such as an email, never guessable like order-1. A low entropy key can be guessed and its stored result read back.
3. Scope compositely: account or tenant, tool or endpoint, and key together. The same key under another account is a different operation and must never replay across tenants.
4. Fingerprint the payload and store the hash beside the key. Same key, different payload is a conflict and a hard stop. This binds human approval to the exact approved payload: change the amount, recipient or text and the approval no longer matches.
5. Claim atomically before executing, unique constraint, in progress state. Exactly one caller wins. Concurrent duplicates wait or get in progress, never run in parallel. Check then act without the atomic claim is a race.
6. Record the outcome. Completed stores the result for replay. Definite failure before the effect releases the key for a corrected retry. Unknown outcome locks the key until reconciled.
7. Retry with the same key and same payload, bounded, with backoff. Never mint a new key around an unresolved outcome. Respect retention: Stripe API v1 keeps keys at least 24 hours and may prune after, so older unresolved operations are reconciled by lookup, not retry.
8. Forward the key downstream where the provider supports it, so the guarantee reaches the system that actually sends or charges.
9. Expire keys on a published schedule, validate key format before lookup, and audit key, tool, fingerprint, state and timestamps without payload secrets.

## Measured, synthetic

Ledger test 2026-12-30, no real send, no network: first call executed once, same key and payload retry replayed the stored result, same key with changed amount conflicted with no execution, same key under another tenant executed separately, unknown outcome blocked the retry pending reconciliation, definite failure released the key and retry executed, 50 concurrent threads on one scope produced 1 execution, 1 executed result and 49 replays. Key hygiene rejected an email address and a short guessable key, accepted a UUID shaped key.

## Limits

This is not exactly once magic. The honest guarantee is execute once, deliver the stored answer many times, inside the retention window, only where every layer honors the key. Tools with no key support and no lookup keep an unknown outcome risk that only reconciliation closes. The IETF document is still a draft, follow each provider documented contract first.
