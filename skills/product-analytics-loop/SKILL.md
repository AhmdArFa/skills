# Product Analytics Loop: Measure Where Users Drop, Then Fix One Thing

Use this skill for STAR, the car parts system, any landing page or product Ahmed ships, and the ten agent team researcher and reviewer roles. It is based on PostHog product analytics and Firecrawl web extraction, learned 2026-12-25 from their public documentation and pricing pages, rewritten here in our own words. Nothing is installed, no account is created, and no key is requested without Ahmed approval. Prices and free allowances below were read 2026-12-25 and must be rechecked before any signup or payment.

Core rule: measure the drop before fixing anything. One funnel, one biggest drop, one fix, then measure again. Analytics shows where users stop; it never fixes the product by itself.

## PostHog, what it gives and what it costs

PostHog combines product analytics, session replay, feature flags and experiments, error tracking and surveys in one tool, open source, cloud or self hosted. Free tier read 2026-12-25, no card: 1 million analytics events a month, 5,000 session recordings, 1 million feature flag requests, 100,000 error exceptions, 1,500 survey responses, one project, one year retention. Above the allowance it is usage priced, and identified user events cost extra, so anonymous events are cheaper. Self hosting the free version needs a real server and has no support guarantee.

## Step 1: Name the funnel in Ahmed words

1. Write the five steps a user must pass, for STAR for example: open, sign in, ask first question, get an evidenced answer, ask a second question.
2. One event per step, named plainly, with role and surface as properties. Never put salary figures, question text with customer data, passwords or national IDs in event properties.
3. Decide the success metric and the decision rule before collecting: what drop size triggers a fix, and what improvement counts as working.

## Step 2: Read the drop, then watch it

1. Build the funnel and find the step with the biggest percentage drop, not the biggest count.
2. Open session replays only for that step. Mask inputs and customer data in replay settings before recording real users, and get the client consent position clear for a customer deployment.
3. Check error tracking for the same step and time window. A drop with errors is a bug, a drop without errors is confusion or missing value.

## Step 3: Fix one thing, behind a flag when risky

1. One change per cycle, tied to the observed drop, with the expected movement written down first.
2. Risky or client visible changes go behind a feature flag with a small rollout, so they can be switched off without a deploy.
3. Re-measure the same funnel after enough users pass. Report moved, not moved, or not enough data. Never claim a win from a handful of sessions.

## Firecrawl, when it earns its place

Firecrawl turns web pages into clean markdown or structured JSON, with scrape, crawl, map and search, including a branding extract with colors and identity. Free tier read 2026-12-25: 1,000 credits a month, one credit per page, JSON extraction four extra credits per page. The core is AGPL-3.0 and self hostable, with cloud only features missing in self host. Use it for competitor and branding research in marketing work and for feeding public documentation into RAG, respecting site terms and robots, low volume, public pages only. Our built in search and browser already cover ordinary reading, so Firecrawl is for repeated structured extraction, not a default.

## Safety

- No analytics on a customer system without the customer knowing. STAR salary and customer data rules outrank measurement: no salary figures, no raw questions, no documents in events or replays.
- Session replay masks inputs by default in our setup, and replays are reviewed for the named drop only.
- Broad connector hubs that link every app with one grant are not adopted. Each integration gets its own scoped access Ahmed approves.
- Free tiers first. Any paid plan, card, or key creation needs Ahmed approval with the exact price read that day.

## Output format

One short block: funnel steps, biggest drop with numbers, what replays and errors showed, the one fix, expected movement, and the recheck date.
