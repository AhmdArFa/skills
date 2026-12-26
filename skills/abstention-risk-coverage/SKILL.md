# Abstention Risk Coverage: Answer Only When the Evidence Earns It

Use this skill for STAR evidenced answers, the documents assistant, and any agent that must say it does not know instead of inventing. Learned 2026-12-26 from the complete SelectiveNet paper by Geifman and El-Yaniv (ICML 2019, arXiv:1901.09192), read in full, rewritten here in our own words and tested the same morning on synthetic Arabic company questions. Core rule: abstention is a measured tradeoff, not a feeling. Every answer threshold is chosen on calibration data, frozen, and then judged on separate test data by two numbers together, coverage and selective risk.

## The model

1. A selective system is a pair: a predictor that produces the answer, and a selection gate that decides answer or abstain for each question. The gate is part of the product, not an afterthought prompt line.
2. Coverage is the share of questions answered. Selective risk is the error rate among answered questions only. Reporting accuracy over all questions hides the tradeoff, and reporting coverage alone rewards reckless answering.
3. The whole profile is the risk coverage curve: selective risk at each coverage level. Two systems are compared curve against curve, or at the same coverage, never one number against another at different coverage.
4. Choose the operating point from the cost of error. A wrong salary adjacent answer, a wrong contract amount, or a wrong medical detail costs far more than an abstention, so those domains run at low target risk and accept lower coverage. A brainstorming assistant can run the other way.
5. Calibrate on data the threshold did not tune on. Set the threshold as a percentile of the confidence signal on a calibration set for a target coverage, or as the loosest threshold whose calibration selective risk stays under a target. Then freeze it and measure once on a test set. A threshold tuned and reported on the same questions is fiction.
6. Expect calibration to drift. In the paper, target coverage and realized test coverage differed for every method, and post training percentile calibration on an independent validation set was needed to land near the target. Recalibrate per client corpus, per role, and after any model, prompt, chunking or embedding change.

## Confidence signals, weakest to strongest

1. Retrieval score alone, such as top passage similarity. Cheap and useful, but it measures topical closeness, not whether the passage contains the asked detail.
2. Margin between the top passage and the runner up. Helps when two topics compete, still blind to missing details inside the right topic.
3. Answerability check: does the retrieved passage actually contain the type of detail asked, a number, a date, a name, a condition. This is the signal that catches near miss questions.
4. Agreement across independent routes, keyword and semantic retrieval pointing at the same passage, or a second model confirming the citation supports the claim.
5. Permission and policy gates in code, before confidence is even considered. For STAR, salary questions outside the two authorized roles are refused by rule, including indirect phrasing. No confidence score can open a closed permission gate, and documents never carry salary content into retrieval.

## Measured test, 2026-12-26, synthetic and labeled toy

Setup: 12 synthetic Arabic company policy passages, 52 questions in four groups, clear in scope, Egyptian dialect reworded in scope, out of scope with no answer in the corpus, and near miss questions that share words with a passage but ask an absent detail. TF-IDF cosine retriever written for the test. Even questions calibrated, odd questions tested, 26 each. Answering counts correct only when the top passage is the known source. Answering a must abstain question is always an error.

Results on the test half:

1. Answer always: coverage 1.00, selective risk 0.538. More than half of answers wrong, driven by the 8 must abstain questions and dialect rewordings that keyword retrieval missed.
2. Risk coverage curve by retrieval score: coverage 0.88 risk 0.478, coverage 0.69 risk 0.333, coverage 0.50 risk 0.154. Abstaining on the weakest half cut the error rate by about two thirds. The tradeoff is real and steep.
3. Threshold calibrated for target coverage 0.60: realized test coverage 0.58, selective risk 0.200, and 5 of 8 must abstain questions correctly refused. Calibration landed close to target coverage, as the paper predicts with percentile calibration.
4. Threshold calibrated for a strict 0.05 risk target on only 26 calibration questions overfit badly: calibration risk 0.000, test risk 0.167 at coverage 0.23. Small calibration sets produce confident thresholds that do not survive contact with new questions. Use hundreds of calibration questions before promising a risk number to a client.
5. Light Arabic normalization and stemming improved the predictor itself: answer always selective risk fell from 0.538 to 0.423. Improving the predictor moves the whole curve, while threshold tuning only slides along it.
6. The hardest failure was a near miss with high lexical overlap, a question about a special government client discount scored 0.358 against the sales discount passage and passed even strict thresholds, while the passage says nothing about government clients. Retrieval confidence cannot see a missing detail. STAR needs the answerability check, claim by claim against the cited passage, before any threshold is trusted.

Toy limits: synthetic passages, one keyword retriever, 52 questions, no LLM answer generation scored. The numbers prove the method and expose the near miss failure mode. They are not production quality and must never be quoted to a client as STAR accuracy.

## Working order for STAR or any client corpus

1. Build the question set first, Arabic first, per role: clear, dialect reworded, out of scope, near miss, indirect salary extraction, and injection inside documents. Each case names the expected passage or must abstain before running.
2. Split calibration and test before touching any threshold. Keep the test set frozen across releases, and add every real failure as a new case in the next calibration set, never silently into the frozen test.
3. Record the baseline curve for the current predictor. Then improve the predictor, normalization, hybrid search, reranking, and only then recalibrate the gate. Compare curves, not single points.
4. Pick the operating point with the client cost of error stated in writing: target selective risk first for high cost domains, coverage second. Report both numbers together in every release note.
5. Layer the gates in order: permission in code, answerability against the citation, confidence threshold, then answer with citation. An abstention names the domains available and what would be needed, so the user can rephrase or supply the missing document.
6. Log every abstention with its signal values and question class. A rising abstention rate on clear questions means the corpus or retriever regressed. A falling rate on near miss questions means the gate is leaking. Both are release blockers until explained.

## Safety

1. Calibration and test sets use synthetic or client approved questions. Never copy customer salary or personal rows into an evaluation set.
2. A risk number without its coverage, set size and date is not a claim, it is marketing. Always report the three together.
3. Abstention never reveals why a permission gate closed beyond the approved refusal wording, and audit logs record refusals without figures.
