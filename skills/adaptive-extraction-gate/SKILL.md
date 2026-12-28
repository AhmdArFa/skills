# Adaptive Extraction Gate: Permission, Schema, Drift

Extract structured data from public pages only with permission, robots and terms respected, schema validated, selector drift detected. Stealth bypass is never the method.

Source method studied 2026-12-28: Scrapling, BSD-3-Clause, https://github.com/D4Vinci/Scrapling. Rewritten in our own words, nothing installed, no upstream text copied.

## Method
1. Permission gate first: public page, terms allow it, robots respected, no paywall, login wall or anti bot bypass. If access is refused, stop and use an official API or manual route.
2. Prefer official API, feed or sitemap over scraping. Scrape only the fields the job needs.
3. Schema before selectors: field names, types, required or optional, allowed values. Validate every record at the boundary, report all failures at once.
4. Adaptive selectors with a fallback chain, plus a known answer fixture page. When layout changes, the fixture fails loudly instead of silently returning wrong data.
5. Rate limit, cache, identify honestly, back off on 429. Volume stays near human use for the account or site.
6. Provenance per record: source URL, fetched time, extractor version. Dedupe by stable key, keep raw snapshot only when lawful and needed.
7. Drift check on a schedule: record count, null rate, value ranges versus last good run. A sudden change is a defect until explained.
## Guardrails
- No fingerprint spoofing, CAPTCHA solving, proxy rotation or stealth mode to defeat controls.
- No personal data beyond the stated job, no salary or customer rows in logs or fixtures.
- Library licence permits use, it does not grant rights to site content.
## Done when
Fixture passes, schema report is clean, provenance is stored, and a blocked site produces a clear stop, not a workaround.
