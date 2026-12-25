# Documents Assistant: Summarize, Extract Amounts and Dates, Flag What Needs Action

Use this skill when Ahmed sends a document he would otherwise read line by line: a contract, offer, invoice, proposal, tender, job offer, rental agreement, or a long PDF, Word file or scan. It fits his STAR work, client offers, job hunt paperwork and the ten agent team accountant and reviewer roles. The method, interview before building and extract amounts, dates and alerts, was learned from a public reel by Abdullah Gamal - Tech on 2026-12-25 and rewritten here in our own words. Nothing is copied, no prompt is taken from comments or private messages, and no tool is installed.

Core rule: the assistant reads and extracts, Ahmed decides. A summary never replaces the document for money, legal or signing decisions, and every extracted figure points back to where it came from.

## Step 1: Interview before the first run, once

Before building or first using this skill for a new document type, ask Ahmed five short questions and save his answers as the standing setup:

1. Which document types come most often?
2. Summary in the document language or Arabic always?
3. Short summary of two or three lines, or detailed?
4. Always extract amounts, dates and required actions, or only some?
5. If the document needs a reply, draft it for approval, never send automatically.

Sensitive data rule is not a question: passwords, card numbers, national ID numbers and bank account numbers are never extracted into the summary, never stored, and are reported only as present and redacted. Ahmed is warned before uploading such a document anywhere.

## Step 2: Read the whole document first

1. Read every page, including appendices and small print. A figure in an appendix can change the meaning of the first page.
2. Note document type, parties, date of the document itself, and language.
3. If pages are scans or unclear, say which pages could not be read instead of guessing their content.

## Step 3: Extract with sources

Produce, in this order:

1. Summary: two or three lines unless Ahmed asked detailed, in the agreed language.
2. Amounts: every amount with what it is for, currency, and page or section. Totals are recomputed and checked against the parts; a mismatch is flagged, never silently fixed.
3. Dates and deadlines: signing date, start, end, payment dates, notice periods, renewal and termination windows, each with its source.
4. Required actions: what Ahmed must do, by when, and what happens if he does not.
5. Alerts: penalties, auto renewal, one sided clauses, missing signatures or stamps, amounts in words that differ from amounts in numbers, and anything that contradicts another part of the same document.
6. Reply draft only if the setup says so, marked draft, waiting Ahmed approval.

## Step 4: Verify before reporting

1. Recompute every total and percentage.
2. Check dates against each other: end after start, payment before penalty, notice window still open.
3. Quote nothing long. Short exact phrases only where wording itself matters, such as a penalty clause.
4. State plainly what was not in the document. Absence of a termination clause is a finding, not a gap to fill.

## Safety

- Never advise signing or paying. Present facts, alerts and options; the decision is Ahmed's, and for legal weight he consults a lawyer.
- Never send a reply, sign, or pay from this skill.
- Client and salary documents stay private. Nothing from a document goes to another project, chat or bot without Ahmed's explicit approval.
- STAR rule holds: salary figures from documents are never surfaced to roles that may not see them.

## Output format

Short Egyptian Arabic for Ahmed unless he asked otherwise: summary first, then amounts, dates, actions and alerts, each line with its page or section, then the one decision he needs to make.
