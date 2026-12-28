# Voice Agent Phone Gate: A Number Is an Identity, Not a Feature

Use this skill whenever Ahmed work gives an AI agent a real phone number or voice channel: a STAR CEO assistant that calls for approval, a booking or receptionist agent, or any AgentPhone, Twilio, Telnyx or SIP evaluation. It distills, in our own words, the AgentPhone model vetted 2026-12-28 (skills and MCP repos MIT in README, hosted service proprietary) and standard telephony practice. The core rule: a phone number is a public identity that spends money, receives private speech, and can be abused. It is provisioned like a credential, never like a demo toy.

## Facts checked 2026-12-28, reverify before use

- AgentPhone numbers are US and Canada at 3 USD per month, UK at 6 USD on enabled accounts. No Egyptian number. Outbound SMS reaches many countries, that is not an Egyptian identity.
- Voice is 0.13 USD per minute with your own agent over webhook, 0.22 hosted, billed per second. SMS 0.02 per segment, recording 5 USD per month, 5 USD starting credit, then a card auto recharges.
- US texting needs 10DLC registration, about 25 USD once for sole proprietor or standard brand.
- Privacy posture claimed: SOC 2 Type II, encryption at rest and in transit, customer data not used to train shared models. Data processed in the US and other countries, telephony metadata kept up to 24 months, no region choice published. Claims are vendor claims until the report is read under NDA.
- The GitHub skills plugin declares MIT in its README with no separate LICENSE file in the checked revision. Treat redistribution as unverified, rewrite methods in our own words, install nothing by default.

## The gate before any number exists

1. Purpose in one sentence: who calls whom, for what decision, and what happens if nobody answers. Approval callback, booking, and receptionist are different risk classes.
2. Identity check: whose number is it, which country, and will the other side trust or even answer a foreign number. An Egyptian CEO or client seeing a US number is a trust and cost problem, not a detail.
3. Consent and law: recording notice, calling hours, opt out, and local telecom rules are settled before the first call. No cold call automation, no verification code harvesting, no impersonating a human. The agent says it is an AI at the start.
4. Money cap: prepaid balance, auto recharge off or capped, per call and per day minute limits, kill switch that detaches the number. An agent that can buy numbers and call can drain a card in a loop.
5. Data path: where audio, transcripts and metadata live, retention, training use, subprocessors, export and deletion. Salary and client confidential data never travel over a hosted voice model. For STAR, the local model answers over webhook or the call carries no sensitive content at all.
6. Abuse path: prompt injection through speech, a caller talking the agent into actions, and the agent calling the wrong person. Voice input is untrusted input with a billing meter attached.

## Architecture choices

- Webhook mode with our own model keeps reasoning and data on our side, the vendor handles telephony and speech. Hosted mode is faster to demo and sends the whole conversation to the vendor model. For STAR and any salary adjacent work, webhook plus local model is the only acceptable shape, and even then the transcript transits the vendor.
- Approval callback pattern: the agent works, parks at a decision, calls the one verified owner number, states the decision in one breath, accepts approve, reject or later, logs the answer with time and transcript, and never retries more than the agreed count.
- Every call is an auditable event: number, direction, start, duration, cost, transcript reference, decision taken. No log, no call.
- Fallback is a message, not silence. If the call fails, the same decision request lands in chat or WhatsApp with the same wording.

## STAR application

STAR v2 already has chat, memory, pulse and scheduling. A voice approval callback is a connector, not a rewrite: pulse detects a decision point, the approval tool parks it, the phone gate calls the CEO, the answer returns to the same approval record. Salary answers by voice are refused by design, the CEO identity on a phone call is a number, not a verified account, and anyone holding the phone would hear the figure. Voice is for approve or reject and for spoken summaries with no salary, no client secrets.

Pilot order: first a local voice note loop with no telephony cost, then one foreign number test with Ahmed own phone and a hard cap, then Egyptian number options through a local provider or SIP trunk evaluation before any client sees it.

## Refusals

No signup, card, number purchase or real call without Ahmed explicit approval naming the provider and cap. No verification code numbers. No recording without notice. No hosted model for confidential content. No number in Ahmed name for client work without a written owner and exit plan for the number.
