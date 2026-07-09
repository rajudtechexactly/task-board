# STEP 7 — AI / GenAI System Design

> Structure every answer: **Requirements (functional + non-functional) → Components → Data flow → Trade-offs → Ops (cost/latency/safety/eval).** Name the components on the rubric. RAG shows up in almost every design.

---

## The universal GenAI design checklist (name these)
Ingestion/parsing · chunking · embedding model · vector DB (ANN) · retriever (hybrid) · reranker · query transformation · LLM orchestration (prompt assembly, token budget, streaming) · grounding + citations · caching (prompt/response/embedding) · guardrails (prompt injection, PII, toxicity) · evaluation (faithfulness, context precision/recall) · monitoring (latency P50/95/99, cost, hit-rate) · freshness (re-embed on change) · failure handling (rate limits, fallbacks, graceful degradation) · human-in-the-loop.

---

## 1. Design ChatGPT / an LLM chat service ⭐⭐⭐⭐⭐
- **Requirements:** millions of concurrent users, low-latency multi-turn chat, **response streaming**, conversation memory, safety.
- **Components:** client → load balancer → API gateway (auth, rate limit) → chat service → **inference service / model serving** on GPU clusters → conversation/context store → caching → moderation & safety pipeline → feedback loop (RLHF).
- **Data flow:** user msg → assemble context (history + system prompt, token-budgeted) → moderate input → LLM (streamed via SSE) → moderate output → persist turn → stream to client.
- **Ops/trade-offs:** GPU autoscaling + warm pools (cold-start), KV-cache reuse, batching, **model routing** (cheap model for easy turns), prompt caching, context truncation/summarization for long chats, quotas per user, cost/latency monitoring.

## 2. Design a RAG system ⭐⭐⭐⭐⭐ (the most important)
- **Offline (indexing):** ingest & parse docs → **chunk** (size+overlap+metadata) → **embed** → store vectors+metadata in a **vector DB**.
- **Online (query):** embed query → **hybrid retrieve** (BM25 keyword + dense semantic) top-k → **rerank** (cross-encoder) → assemble prompt (query + context + instructions, token-budgeted) → **LLM generate grounded answer with citations** → stream.
- **Quality:** query transformation (HyDE/expansion), metadata filtering, parent-document retrieval, dedup, "lost in the middle" mitigation (rerank best chunks to edges, reduce k).
- **Eval:** context precision/recall, MRR/NDCG (retrieval); faithfulness, answer relevancy (generation); RAGAS/LLM-judge.
- **Ops:** caching (embedding/prompt/response), async re-embedding on document change (freshness), guardrails, per-tenant token quotas, monitoring.

## 3. Design an AI customer support chatbot ⭐⭐⭐⭐
- NLU (intent + entities) → dialog/context manager → decision engine → response via **RAG over knowledge base** (or slot-filling) → escalate to human on low confidence → log conversations → retrain.
- Metrics: **deflection rate, CSAT, resolution time**, containment. Safety: PII redaction, GDPR, audit. Fallbacks + human handoff.

## 4. Design PDF chat / document Q&A ⭐⭐⭐⭐
- Upload → parse (layout-aware for tables) → chunk (respect headings/tables) → embed → vector store (per-user namespace) → RAG query with **page-cited** answers → stream. Handle scanned PDFs (OCR), large docs (map-reduce summarize), multi-doc retrieval.

## 5. Design an enterprise AI knowledge base ⭐⭐⭐
- Connectors (Confluence/SharePoint/Drive) → incremental ingestion → chunk+embed → vector DB with **RBAC/ACL metadata filtering** (users only retrieve what they're allowed) → hybrid retrieval + rerank → grounded answers with source links → freshness via change-data-capture → audit + guardrails. This is Infosys-style enterprise RAG (tie to **Topaz**).

## 6. Design an AI code assistant (Copilot-style) ⭐⭐⭐
- IDE plugin → context gathering (open files, repo symbols) → retrieval over codebase/wiki/tickets → LLM completion → **streamed inline suggestions**. Agent mode: plan → edit → run tests → validate. Concerns: latency (small fast model + speculative decoding), privacy (no code exfiltration), acceptance-rate metrics.

## 7. Design an AI meeting assistant ⭐⭐⭐
- Audio capture → **ASR/transcription** (Whisper) → **speaker diarization** → summarization LLM → extract **decisions + action items** → push to PM tools. Privacy: on-device/E2E encryption, consent.

## 8. Design an AI resume analyzer ⭐⭐⭐
- Resume parsing (NLP) → skill extraction → job-role matching (embedding similarity) → LLM produces **match score + skill-gap + ATS tips + interview questions**. Guard against bias (Responsible AI), explainability.

## 9. Design an AI interview assistant / knowledge assistant ⭐⭐
- RAG over role/company data + question bank; generate + evaluate answers; memory of the session; streaming; guardrails against leaking answers inappropriately.

## 10. Design an agentic AI system ⭐⭐⭐ (rising 2026)
- **LLM reasons, orchestrator controls, policy governs, sandbox executes.** Components: planner, tool registry (APIs/retrievers/code), short+long-term memory, orchestration loop (ReAct), guardrails, observability/tracing, human-in-the-loop. Prevent infinite loops with step/budget caps + validation between steps; make tools idempotent.

---

## Frequently-asked design sub-questions (with the expected answer)
- **Reduce token cost at scale** → model tiering/routing (cheap vs frontier), prompt/semantic caching, token-aware truncation, smaller/fine-tuned/SLM for narrow tasks.
- **Detect/mitigate hallucination** → RAG grounding + citations, confidence scoring, self-consistency, verification step, human-in-the-loop for high stakes.
- **Fast autocomplete** → small edge model, streaming, warm GPU pools, speculative decoding, caching.
- **Prompt-injection defense** → locked system prompt, input sanitization, layered moderation, least-privilege tools, never execute model output blindly.
- **Monitor production** → latency P50/95/99 + time-to-first-token, token cost anomalies, retrieval hit-rate, guardrail trigger rate, user feedback/thumbs.
- **Fine-tune vs RAG** → default RAG (fresh, explainable, fast to iterate); fine-tune for style/format/narrow specialization or latency; often both.
- **Freshness** → event-driven / scheduled re-embedding on document change; versioned indexes.
- **Data privacy** → self-hosted/Azure OpenAI (no training on your data), PII redaction, data residency, RBAC on retrieval, audit logs (Infosys "Scan, Shield, Steer").

## Cross-cutting scoring cues Infosys rewards
State assumptions, give options with trade-offs, pick a decision and justify it, and cover cost + latency + safety + evaluation — not just the happy path.
