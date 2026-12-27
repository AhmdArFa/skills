# RAG Quality Loop: Six Skills, Each Proven by a Measurement

Use this skill for STAR retrieval, the documents assistant, NotebookLM style work, and interview preparation. Learned 2026-12-25 from a reel listing six RAG skills with six proof projects, rewritten here in our own words and tested on a small Arabic policy document the same night. Core rule: retrieval quality is measured on questions with known answers, never judged by how good one answer looked.

## The six skills and how each is proven

1. Chunking. Compare strategies on the same documents and the same question set: fixed size windows with overlap, paragraph or heading based, sentence based. Measure how often the chunk holding the answer ranks first. Small test 2026-12-25 on a five policy Arabic document with five known answer questions: fixed 20 words hit 3 of 5, fixed 40 hit 3 of 5, fixed 80 hit 5 of 5, paragraph hit 5 of 5, sentence hit 5 of 5. Lesson: on structured policy text, respecting document structure beats blind windows, and too small chunks cut the answer away from its context. Re-run on real client shaped documents before choosing for STAR, a five question toy set proves the method, not the final size.
2. Metadata filtering. Every chunk carries department, date, document type, source file and permission scope. Filter before ranking, so a user never retrieves a chunk outside their role. For STAR this is a security boundary, not a relevance trick: salary content never enters document retrieval at all.
3. Reranking. Retrieve wide, then rerank narrow, and keep a before and after comparison on the question set. A reranker that does not move the known answer up on measured questions is cost without benefit.
4. Citations. Every claim in the answer links to the exact passage supporting it, with document and section. A claim with no passage is removed or the system abstains. This is STAR evidenced answers rule.
5. Hybrid search. Keyword matching catches exact names, codes and numbers that semantic search blurs; semantic catches wording differences. Combine both, then measure each alone against the combination on the same questions. Default fusion is Reciprocal Rank Fusion, next section.
6. RAG evaluation. Three separate scores, never one blended number: retrieval quality, did the right passage come back; answer relevance, did the answer address the question; faithfulness, is every claim supported by the retrieved text. Track them per release on a fixed question set with known answers, and add every real failure as a new case.

## Hybrid fusion with Reciprocal Rank Fusion

Learned 2026-12-27 from Cormack, Clarke and Buettcher, Reciprocal Rank Fusion outperforms Condorcet and individual Rank Learning Methods, SIGIR 2009, two pages, authors copy read in full. RRF scores a document as the sum over rankings of 1 divided by (k plus rank), rank starting at 1, k fixed at 60 from a pilot and never retuned. It uses ranks only, so scores from different retrievers never need calibration, needs no training data, and each ranking can be summed one system at a time. In the paper, fusing many comparable systems, RRF beat Condorcet Fuse, CombMNZ and the best individual system by 4 to 5 percent MAP on average across TREC sets, and beat every individual learning to rank method on LETOR 3 (MAP 0.6051 against best individual 0.5846), with k near optimal on a broad plateau, not a sharp peak. Exceptions stay in the record: CombMNZ edged RRF on TREC 3 and LETOR 3, and a human in the loop run beat it on TREC 9.

Rules for STAR hybrid retrieval:

1. Fuse ranks, never raw scores, unless a measured comparison on the question set says otherwise. BM25 scores and cosine similarities are not on one scale.
2. Start k at 60. Sweep k only on the fixed question set, and expect a plateau; a sharp optimum on a small set is overfitting, the same lesson as abstention calibration.
3. Cut each candidate list before fusion: top N or a positive score floor. A document absent from a list contributes zero; a document returned with a zero or noise score still earns rank credit and pollutes the fusion.
4. Equal weight is a choice, not a law. RRF in the paper fused many systems of comparable strength. When one retriever is far stronger, equal weight fusion can dilute it below its solo score, so always report each retriever alone next to the fusion and keep fusion only when it wins or protects a query kind the strong retriever misses, such as exact codes.
5. Count votes honestly: three variants of one lexical retriever against one semantic retriever is a three to one lexical vote, whatever the formula.
6. Fusion never bypasses permission filtering. Filter by role before ranking and fusion, salary content never enters document retrieval.

Measured 2026-12-27 on synthetic data, labeled toy: 24 Arabic company passages, 24 known answer questions (exact, morphology, paraphrase, code), lexical token overlap against character trigram cosine. Lexical alone MRR 0.769, Recall at 1 18 of 24. Fuzzy alone MRR 0.951, Recall at 1 22 of 24, Recall at 3 24 of 24. RRF at k 0, 10 and 60 identical: MRR 0.924, Recall at 1 21 of 24, so fusion diluted the stronger retriever here and k did not matter on this set. Weighting the weak lexical list double made it worse, MRR 0.896. Before the candidate cutoff fix, zero score documents earning rank credit held RRF Recall at 3 at 0.875; after positive score cutoff it reached 1.000. Lesson kept: fusion is a measured decision per corpus, and the cutoff rule is not optional.

## Working order for a new corpus

1. Build the question set first: at least twenty questions with known answers and the passage that proves each, in the users real wording, Arabic first for STAR.
2. Baseline: paragraph or heading chunks, hybrid search, citations on. Record the three scores.
3. Change one variable at a time: chunking, then reranking, then embedding or keyword weights. Keep a change only when the scores move.
4. Abstention test: questions whose answer is not in the corpus must return no answer, with available domains named. A fluent invented answer is the worst failure.
5. Permission test: the same question asked by each role returns only what that role may see, salary questions refused outside the two authorized roles including indirect phrasing.

## Safety

- Client documents stay in the client boundary. Evaluation sets use synthetic or approved documents, never copied customer salary or personal data.
- Scores from a toy set are labeled toy. Never present them as production quality.
- Citations quote short exact phrases only where wording matters.

## Output format

One block: corpus and question count, chunking winner with hits, hybrid versus each alone, reranking movement, the three evaluation scores, abstention and permission test results, and the one change kept or rejected.
