# Lang Tools Map: Which One, For What, and What to Skip

Use this skill for STAR CEO Assistant v2, which runs on LangGraph, the ten agent team, and any agent build Ahmed is asked about in interviews. Learned 2026-12-26 from a TikTok listing all the Lang tools in 30 seconds, checked against the public repositories the same morning, rewritten here in our own words. Only the first three tools come from the LangChain team; the rest share a name prefix, not a vendor.

## The six tools, one line each

1. LangChain: building blocks for agents, model wrappers, tools, retrievers and prompt plumbing in a few lines. MIT, about 151k stars at check 2026-12-26. Use its pieces, do not let its abstractions hide permissions, costs or errors. When a plain function is clearer, write the plain function.
2. LangGraph: runs the agent as a state machine step by step, saves progress with checkpoints, and can pause for human approval and resume. MIT, about 47k stars. This is the right layer for STAR v2: explicit states, approval interrupts before sensitive actions, resumable runs, and a trace of which node decided what.
3. LangSmith: hosted observability from the LangChain team, records traces of every run so failures can be replayed and evaluated. Powerful, but traces leave the building. For STAR customer data and salary adjacent runs, cloud tracing needs explicit client consent and redaction, or it stays off.
4. Langfuse: open source observability in the same role, self hostable, about 39k stars. For STAR this is the safer default: traces, costs and eval scores inside Ahmed or client infrastructure, with salary figures and raw customer questions redacted before logging.
5. Langflow: no code drag and drop agent builder. Good for a quick client demo sketch or teaching, not for production STAR paths where permissions, tests and version control must be code. A flow built by dragging boxes still needs the same evals and guardrails.
6. LangExtract: Google library, Apache-2.0, about 40k stars, extracts structured data from long text and shows where each piece came from in the source. That source grounding fits the documents assistant: amounts, dates and clauses extracted with the exact passage, then recomputed and checked before Ahmed sees them.

## Decision rules

- Orchestration with approvals and resume: LangGraph. Simple one shot model call: plain code, no framework.
- Observability: self hosted Langfuse first for client work, LangSmith only with written consent and redaction, never salary figures or credentials in traces either way.
- Extraction from long documents: LangExtract pattern, structured fields plus source passage, verified by recomputation, assistant reads and Ahmed decides.
- No code builders: demos and teaching only, production stays code with tests.
- Every framework adoption is measured: eval score, latency, cost per run, and failure replay before and after. A framework that only adds abstraction is removed.

## Interview line

LangChain gives parts, LangGraph gives controlled execution with checkpoints and human approval, LangSmith and Langfuse give observability with a cloud versus self host trade off, Langflow is visual prototyping, and LangExtract is grounded structured extraction. Choosing between them is choosing where state, traces and trust live.
