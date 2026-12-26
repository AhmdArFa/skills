# Agent Pattern Selection: Workflow Before Autonomy

Use this skill when Ahmed studies crewAI courses, builds the ten agent team, or designs STAR multi step work. Learned 2026-12-26 alongside Ahmed from the DeepLearning.AI crewAI short courses outline, rewritten here in our own words. Core rule: a fixed workflow with named steps beats autonomous agents until the task truly needs judgment at runtime.

## Patterns in order of control

1. Single agent with tools: one model, tool list, permission gate. Right for STAR question answering and most business Q and A.
2. Sequential crew: named agents with role goal and backstory, tasks with expected output, each output feeding the next. Right for research then write then edit, and support triage then draft.
3. Parallel crews: independent tasks at once, merged by code. Right for comparing sources or generating variants.
4. Hierarchical crew: a manager agent delegates and reviews workers. More cost and failure surface, use only when task decomposition itself needs judgment.
5. Flows: deterministic code orchestrating crews with start listen router steps, state saved between steps. Right when business rules decide branching, not the model.

## Design rules from the courses, applied our way

- Role goal backstory per agent, task description with expected output format, tools assigned per agent not shared by default.
- Memory short term long term and shared only where the task needs it, with salary and customer data permission scoped.
- Guardrails on task outputs, human feedback training loop, and performance tests with metrics before calling a crew production.
- Different models per agent by task difficulty, small local model for extraction and classification, larger only where evals demand.
- Integrate internal systems through tools with allow approve deny permissions, never direct database writes from an agent.

## Ahmed mapping

Ten agent team is sequential and hierarchical crews plus flows for publishing approvals. STAR stays single agent with tools and deterministic salary path. CrewAI is a study and prototype tool, production choice still measured against LangGraph state and checkpoints for STAR v2.
