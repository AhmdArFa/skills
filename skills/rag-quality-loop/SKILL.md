# RAG Quality Loop: Six Skills, Each Proven by a Measurement

Use this skill for STAR retrieval, the documents assistant, NotebookLM style work, and interview preparation. Learned 2026-12-25 from a reel listing six RAG skills with six proof projects, rewritten here in our own words and tested on a small Arabic policy document the same night. Core rule: retrieval quality is measured on questions with known answers, never judged by how good one answer looked.

## The six skills and how each is proven

1. Chunking. Compare strategies on the same documents and the same question set: fixed size windows with overlap, paragraph or heading based, sentence based. Measure how often the chunk holding the answer ranks first. Small test 2026-12-25 on a five policy Arabic document with five known answer questions: fixed 20 words hit 3 of 5, fixed 40 hit 3 of 5, fixed 80 hit 5 of 5, paragraph hit 5 of 5, sentence hit 5 of 5. Lesson: on structured policy text, respecting document structure beats blind windows, and too small chunks cut the answer away from its context. Re-run on real client shaped documents before choosing for STAR, a five question toy set proves the method, not the final size.
2. Metadata filtering. Every chunk carries department, date, document type, source file and permission scope. Filter before ranking, so a user never retrieves a chunk outside their role. For STAR this is a security boundary, not a relevance trick: salary content never enters document retrieval at all.
3. Reranking. Retrieve wide, then rerank narrow, and keep a before and after comparison on the question set. A reranker that does not move the known answer up on measured questions is cost without benefit.
4. Citations. Every claim in the answer links to the exact passage supporting it, with document and section. A claim with no passage is removed or the system abstains. This is STAR evidenced answers rule.
5. Hybrid search. Keyword matching catches exact names, codes and numbers that semantic search blurs; semantic catches wording differences. Combine both, then measure each alone against the combination on the same questions.
6. RAG evaluation. Three separate scores, never one blended number: retrieval quality, did the right passage come back; answer relevance, did the answer address the question; faithfulness, is every claim supported by the retrieved text. Track them per release on a fixed question set with known answers, and add every real failure as a new case.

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
