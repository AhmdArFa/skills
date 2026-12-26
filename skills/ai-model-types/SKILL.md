# AI Model Types: Pick the Right Model for the Job

Use this skill for STAR model choices, interview answers, and any build where Ahmed must choose a model type instead of defaulting to the biggest LLM. Learned 2026-12-26 from a short video on AI model types, rewritten here in our own words. Core rule: the cheapest model that passes the eval set wins. Model choice is measured, never by reputation.

## The types that matter in practice

1. Large language models: general reasoning, writing, tool use and agents. Cost and latency scale with size, and Arabic quality varies sharply between models, so Arabic eval cases decide, not English benchmarks.
2. Small language models: fast, cheap, local friendly, good for classification, routing, extraction and short answers inside a harness. STAR local Qwen class models live here. A small model with good retrieval and guardrails beats a big model guessing.
3. Embedding models: turn text into vectors for semantic search and RAG. Judged by retrieval hits on known answer questions, Arabic first, never by leaderboard alone.
4. Vision models: read images, documents, OCR and screens. For National ID OCR and document intelligence, measure field level accuracy per field, not overall impression.
5. Speech models: transcription and voice generation. Judged by Arabic dialect accuracy and latency, with human review for names and numbers.
6. Classical machine learning: regression, trees and forecasting on structured data. For sales, inventory and churn numbers, a gradient boosting model with clean features usually beats an LLM and explains itself better.
7. Multimodal models: text, image and audio in one model. Useful when the task truly crosses modalities, wasteful when one modality suffices.

## Selection method

1. Name the task and the failure cost. A wrong salary figure and a wrong marketing headline are different risks.
2. Build a small eval set in the user real wording, Arabic first, with known answers.
3. Try the smallest and cheapest candidate first, local before cloud for customer data, and move up only when evals fail.
4. Record accuracy, latency, cost per task and privacy boundary for each candidate. The decision is a table of measurements, not an opinion.
5. Re-run the same set when a new model appears. Switching needs a measured win, not a launch announcement.

## STAR mapping

Retrieval with embedding model measured on Arabic questions, answers from a local model inside permission and salary gates, deterministic code for numbers, vision only where documents need it, and classical models for structured forecasts. No cloud model for salary or customer sensitive paths without recorded client consent.
