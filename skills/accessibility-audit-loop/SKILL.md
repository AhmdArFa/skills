# Accessibility Audit Loop: Prove the Interface Works for Everyone, State by State

Use this skill before calling any interface done in Ahmed work: VoGist screens, the car parts QR pages, ten agent team panels and landing pages, and client sites. It is based on the approach of axe-core by Deque (MPL-2.0, https://github.com/dequelabs/axe-core), an accessibility testing engine for HTML interfaces, rewritten here in our own words and fitted to Arabic first products. Nothing from upstream is copied and nothing is installed by this skill. Installing axe-core in a project is a separate step that needs Ahmed approval for that project first.

The core rule: accessibility is tested, not eyeballed. A screen that looks clean in a screenshot can still trap a keyboard user, hide its labels from a screen reader, or fail contrast for an older manager in bright light. Test every state, fix at the component level, and keep the test as a gate.

## Why this exists

Ahmed products serve Arabic speaking managers and warehouse staff on phones, often in a hurry, sometimes with weak eyesight or one hand busy. Eye comfort and clarity are already design rules in VoGist. This skill turns that intention into evidence: named checks, pass bars, and a rerun after every fix. It also protects the sale. An executive tool that a finance manager cannot read or tab through is not pilot ready, whatever the model behind it can do.

## Step 1: Inventory the states, not just the pages

List every screen and every state a user can reach: empty, loading, filled, error, success, modal open, menu open, disabled, and permission refused. Accessibility bugs hide in states, not in the happy path screenshot. For each state note the language and direction, Arabic RTL or English LTR, and the device sizes that matter, phone first for warehouse and field use.

## Step 2: Run the automated pass on each state

Where Ahmed has approved it for the project, run axe-core inside the existing test setup at the moment each state becomes visible, the same way functional tests run. Target WCAG 2.2 level AA as the default bar. Record three buckets separately:

1. Violations: definite failures. Each one blocks the release until fixed or explicitly waived by Ahmed with a reason.
2. Incomplete: the engine could not decide, for example text over a photo or a gradient. These are not passes. Each one needs a named manual check in step 3.
3. Passes: evidence the rule held in that state, kept with the run date and page version.

Know the limit and say it plainly: upstream reports automated checks find on average about 57 percent of WCAG issues. A clean automated run is a floor, never a certificate. Never report a screen as accessible from the automated pass alone.

## Step 3: Manual checks the engine cannot do

Walk each state by hand, in this order:

1. Keyboard only: reach every action with Tab, in an order that matches the visual order in RTL and LTR. Focus must always be visible. No keyboard trap in modals or menus, and Escape closes what it opened.
2. Names and labels: every button, icon, input and image has a name a screen reader can announce in the page language. Icon only buttons get an Arabic label, not a file name or an English tooltip.
3. Contrast: body text at least 4.5 to 1 against its background, large text and essential icons at least 3 to 1. Check the light blue and sky tones Ahmed likes on white with numbers, not taste. Muted gray helper text is the usual failure.
4. Zoom and reflow: at 200 percent zoom and on a narrow phone, no clipped buttons, no horizontal scrolling for reading, no overlapping Arabic text.
5. Motion and timing: animation can be reduced, nothing flashes, and no session or message disappears before it can be read.
6. Arabic specifics: the page declares its language and direction, numbers and Latin terms inside Arabic sentences stay in the right order, and error messages say what to fix in plain Arabic next to the field, not only in red color.

## Step 4: Fix at the token and component level

Fix the shared cause, not the single screen. A contrast failure is a color token change. A missing label is a component change. A focus order bug is a layout structure change. Then rerun the automated pass and the manual checks for every state that uses that component, because one fix can break another state. Keep a short log: state, rule, before, fix, after, date.

## Step 5: Keep it as a gate

Once a screen passes, its checks join the project test run so a later design change cannot silently regress it. New screens and new states enter the inventory in step 1 before release, not after a user complains. Report accessibility status with the same honesty as functional status: states tested, violations open, incomplete items and how each was resolved, and what was not tested.

## Apply it to Ahmed work

- VoGist: every role screen, login, answer view, refusal and abstention states, and the admin console. Salary and audit screens included, since a manager who cannot read the numbers cannot trust them. Light mode white, sky and light blue tokens get measured contrast values recorded before the pilot gate.
- Car parts QR: scan, search, entry and inventory states on the warehouse phone, one handed, bright light, large touch targets, labels that survive a cracked screen and gloves.
- Ten agent team: the designer agent produces screens that pass this loop, and the reviewer agent blocks delivery when violations or unresolved incomplete items remain. Landing pages and demo panels included, since they are the first thing a buyer touches.
- Client and freelance sites: run the loop before delivery and include the short log in the handover, so quality is evidence, not a promise.

## Safety and license notes

axe-core is MPL-2.0. Using it as a test dependency is fine for commercial work, but modifying its own files carries file level copyleft duties, so treat it as a tool we run, never code we copy into a product. Paid tiers and hosted services from the vendor are out of scope unless Ahmed approves spending. This skill copies no upstream code or text.

## Output format

Keep it to one short page per release:

1. States tested, with language, direction and sizes.
2. Automated result per state: violations, incomplete, passes, with rule names.
3. Manual checks done and what they found.
4. Fixes made at token or component level, with before and after.
5. Open items, waivers by Ahmed if any, and what remains untested.

If a state cannot be tested, say so plainly and name what access or decision unlocks it. Never call an interface accessible, pilot ready or done on screenshots alone.
