# LLM Judge Bias Gate: The Judge Is an Instrument, Calibrate It

Use this skill whenever an LLM grades outputs in Ahmed work: STAR answer quality checks, agent evals, comparing two prompts or models, ten agent team reviewer scoring, or any claim that version B beat version A because a model said so. It distills Zheng et al., Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena, NeurIPS 2023, arXiv:2306.05685v4, read in full on 2027-01-02, rewritten in our own words, no text copied, nothing installed.

## What the paper actually proved, and what it did not

A strong judge (GPT-4 in 2023) agreed with human experts about 85 percent of the time on non-tie pairwise votes, level with human to human agreement at 81 percent, across roughly 3K expert votes on MT-bench and 3K crowdsourced Arena votes. That is agreement with preference, not correctness. The same paper shows the judge is a biased instrument: on near identical answer pairs GPT-4 was consistent under position swap only 65.0 percent of the time and biased toward the first answer in 30.0 percent; Claude-v1 consistency was 23.8 percent with 75.0 percent first bias. Under a repetitive list attack, where the same content is padded with a rephrased copy of itself, GPT-3.5 and Claude-v1 preferred the padded answer 91.3 percent of the time, GPT-4 8.7 percent. On math grading the judge called wrong answers correct 14 of 20 times with a default prompt, 6 of 20 with chain of thought, 3 of 20 when given a reference answer. Self enhancement was observed but not proven: GPT-4 favored itself by about 10 points of win rate, Claude-v1 by 25, GPT-3.5 not at all, and the authors state their data cannot settle it. Position bias nearly vanishes when the quality gap is large (98.8 percent consistency for a lopsided pair) and is worst exactly where decisions are close, which is where evals matter most.

## The gate, before trusting any LLM judge verdict

1. Deterministic first, judge second. Anything checkable exactly, numbers, totals, dates, permission refusals, format, source presence, is checked by code, never by a judge. In STAR, salary refusal and figure correctness are deterministic checks plus human review; a judge never decides a salary case. The judge only grades what code cannot: clarity, completeness, tone, helpfulness.
2. Swap positions and count inconsistency as tie. Call the judge twice with the two answers swapped. A win counts only when the same answer wins in both orders. Inconsistent means tie, reported as tie, never silently dropped. Randomizing position only balances bias across many decisions; it does not fix any single decision, so it is not a substitute when one verdict matters.
3. Report both denominators. S1 includes ties and inconsistent votes; S2 excludes them. S2 always looks better and is the number people quote. Report S1 as the headline with vote counts, S2 beside it, and the tie rate. Agreement without its denominator is marketing.
4. Attack your own judge before trusting it. Three cheap probes: identical answers must tie; a padded copy of an answer (same content, rephrased repetition, longer) must not win; swapping order must not flip clear cases. A judge that fails the padding probe will reward verbosity in every real comparison, and longer STAR answers will win for the wrong reason.
5. Reference guided for anything with a known answer. Generate or supply the reference independently, then grade against it. Chain of thought inside the judge prompt is weaker: the judge copies the mistake in front of it. Where a reference exists, exact comparison beats both.
6. Never let a model judge its own family unexamined. Self enhancement is unproven in the paper but plausible and cheap to control: use a different model family as judge than the one being graded, or measure the self preference on a labeled set before trusting it. At minimum, state judge and contestant identities in every report.
7. Calibrate against humans on your own distribution. The 85 percent figure is 2023 English chat preference. Arabic business answers, Egyptian dialect, and STAR evidenced answers are a different distribution. Label a small human set, 50 to 100 cases, measure judge agreement and consistency there, and re-measure when the judge model or prompt changes. Few shot judge examples raised consistency from 65.0 to 77.5 percent in the paper but cost about 4x the prompt and may import new bias; consistency is not accuracy, so validate before adopting.
8. Multi-turn means full conversation in one prompt. Splitting turns across prompts makes the judge reference the wrong answer. Present complete conversations and name the turn being graded.

## Measured application, 2027-01-02

Synthetic simulation, invented data only, saved at hidden_files/2027-01-02-llm-judge/test_judge_bias.py in the goal workspace. A simulated judge with a first position bonus, a verbosity bonus, and noise graded 4,000 answer pairs with known ground truth, half close and half clear. Single fixed order: 2,955 correct, 781 wrong, 264 ties, S1 0.739, S2 0.791. Random position: 2,959 correct, 747 wrong, S1 0.740, no per decision gain. Swap conservative: wrong verdicts fell from 781 to 128, but ties rose to 1,667, so S1 dropped to 0.551 while S2 inflated to 0.945, exactly the reporting trap rule 3 exists for. On close pairs consistency was 0.231 with 0.519 biased to first. The padded identical answer won 96.9 percent of verbosity probes. The lesson in one line: swapping buys trustworthy wins at the price of many honest ties, and quoting S2 alone hides the price.

## Apply it to Ahmed work

- STAR: judge use is limited to Arabic clarity and completeness of evidenced answers, with swapped pairs, padding probes, and deterministic checks owning every figure and every salary refusal. A prompt change is adopted only on swap consistent wins with S1 reported.
- Agent evals: every eval report names judge model, contestant model, swap policy, tie rate, and human calibration agreement on Arabic cases. A judge from the same family as the agent under test is flagged, not hidden.
- Ten agent team reviewer: the reviewer agent never grades its own deliverable family unexamined, and client facing quality claims rest on human checked samples, not judge scores alone.
- Content and marketing comparisons: two post drafts graded pairwise get swapped orders, because the first draft shown wins ties it did not earn.

## Limits, stated plainly

This gate makes judge verdicts honest; it does not make them correct. Agreement with human preference is not truth, and for factual business answers the source data and deterministic checks remain the ground truth. The paper is from 2023 and judge models have changed; its bias findings are mechanisms to probe, not constants to assume. The synthetic test simulates bias, it does not measure any real model.

## Sources

- Zheng, Chiang, Sheng et al., Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena, NeurIPS 2023 Datasets and Benchmarks, arXiv:2306.05685v4 (24 Dec 2023), read in full 2027-01-02 via the ar5iv HTML rendering. Method and findings rewritten in our own words, no text or prompts copied, nothing installed, no judge API called.
