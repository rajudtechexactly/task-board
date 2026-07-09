# STEP 4 — GenAI / LLM Interview Questions (Infosys, 2024–2026)

> The differentiator for this role. 🔴 = asked in almost every GenAI interview. **RAG, fine-tune-vs-RAG, prompt techniques, hallucination, agentic architecture, embeddings/vector-DB/chunking, and temperature/top_p** are the Infosys core. Know **Infosys Topaz** (AI platform), **Topaz Fabric** (agents), and the **Responsible AI Suite — "Scan, Shield, Steer."** Verbatim-Infosys items tagged.

---

## 1. LLM fundamentals 🔴

**What is a Large Language Model / Generative AI?** A neural network (usually a Transformer) trained on massive text to predict the next token; it *generates* new content rather than only classifying. Generative AI = models that produce novel text/image/audio/code.

- **Traditional AI vs GenAI:** discriminative (predict a label) vs generative (produce content).
- **GenAI vs Agentic AI:** GenAI responds to a prompt; **Agentic AI** plans multi-step tasks, calls tools, keeps memory, and acts toward a goal.
- **Encoder-only** (BERT — understanding/embeddings), **decoder-only** (GPT/Llama/Claude — generation), **encoder-decoder** (T5 — translation/summarization).
- **Pre-training vs fine-tuning:** self-supervised next-token prediction on broad data vs adapting a pre-trained model to a narrow task/domain.
- **Reasoning models** think step-by-step (chain-of-thought) before answering — better on math/logic, higher latency/cost.
- **KV cache** stores attention keys/values so each new token doesn't recompute the whole sequence (speeds inference, uses memory). **Quantization** (FP16→INT8/INT4) shrinks model size and speeds inference with small accuracy loss.

---

## 2. Transformers & attention 🔴

**Transformer** (Vaswani 2017, "Attention Is All You Need"): stacks of self-attention + feed-forward layers with residual connections and layer norm. Replaced RNNs because attention is **parallelizable** (no sequential bottleneck) and captures long-range dependencies.

**Self-attention:** each token creates Query, Key, Value vectors; attention weight = softmax(Q·Kᵀ/√d) tells how much each token attends to others; output = weighted sum of Values. **Multi-head attention** runs several attention computations in parallel to capture different relationship types. **Positional encodings** (sinusoidal / RoPE / relative) inject word order since attention is order-agnostic. **Cross-attention** (decoder→encoder) lets generation attend to input.

---

## 3. Tokenization, context window, temperature/top-p 🔴

- **Tokenization** splits text into tokens (subwords) via BPE/WordPiece; rare words split into pieces. Cost and limits are measured in tokens (~4 chars/token in English). **Affects app design:** long prompts + history + retrieved context must fit the context window and drive cost.
- **Context window** = max tokens (input+output) a model handles in one call. Trade-offs: bigger = more context but higher cost/latency and the **"lost in the middle"** problem (models attend less to mid-context). *(Infosys asks "how do token limits impact GenAI application design?")*
- **Temperature** scales randomness (0 = deterministic/factual, ~0.7–1.0 = creative). **Top-p (nucleus)** samples from the smallest set of tokens whose cumulative probability ≥ p. **Top-k** samples from the k most likely tokens. *(Infosys: "temperature vs top_p — when to adjust?")* → low temp for extraction/classification/RAG answers; higher for brainstorming/copywriting. Usually tune one of temperature/top-p, not both.

---

## 4. Embeddings & vector databases 🔴

**Embeddings** map text to dense vectors where semantic similarity ≈ geometric closeness (cosine/dot/Euclidean). Used for semantic search, RAG retrieval, clustering, dedup. **Choosing a model:** domain fit (general vs code/legal/biomed), dimensionality vs cost, max sequence length, MTEB benchmark, multilingual needs. *(Infosys: "how do you select the right embedding model for a domain?")*

**Vector database** (Pinecone, Weaviate, Qdrant, Milvus, Chroma, FAISS) stores embeddings + metadata and does **approximate nearest-neighbor (ANN)** search (HNSW / IVF) for sub-linear similarity search at scale, with metadata filtering. It's the retrieval backbone of RAG.

- **Pinecone** (managed, serverless), **Weaviate** (hybrid+modules), **Qdrant** (fast, Rust, great filtering), **Chroma** (lightweight/local), **FAISS** (library, self-hosted).

---

## 5. Chunking 🟠

Splitting documents so each chunk fits retrieval + context. Strategies: **fixed-size** (simple), **fixed + overlap** (preserves boundary context), **recursive** (split by structure: sections→paragraphs→sentences), **semantic** (group by meaning), **document-aware** (respect tables/headings). Trade-off: too large loses retrieval precision + wastes tokens; too small loses context. *(Infosys: "optimize chunking for structured docs like financial tables / legal PDFs")* → layout-aware parsing, keep tables/rows intact, attach section/heading metadata, larger overlap for legal cross-refs.

---

## 6. RAG 🔴 (single highest-frequency Infosys topic)

**What & why:** Retrieval-Augmented Generation grounds an LLM in external, current, proprietary data — fetch relevant chunks and put them in the prompt so the model answers from evidence instead of parametric memory. Reduces hallucination, adds freshness, enables citations, avoids retraining. *("A core component of almost every AI solution built at Infosys.")*

**Full pipeline (know this cold — Infosys: "walk me through a RAG pipeline"):**
1. **Ingest & parse** documents (PDF/HTML → clean text + structure).
2. **Chunk** (size + overlap + metadata).
3. **Embed** chunks with an embedding model.
4. **Store** vectors + metadata in a vector DB.
5. **Query time:** embed the user query → **retrieve** top-k (semantic + optionally keyword = **hybrid**) → **rerank** (cross-encoder) → **assemble prompt** (query + retrieved context + instructions).
6. **Generate** with the LLM, **grounded with citations**, streamed to the user.
7. **Evaluate & monitor** (see below); **re-embed** on document change (freshness).

**Advanced RAG:** query transformation (HyDE, expansion, multi-query), parent-document / small-to-big retrieval, hybrid + reranking, metadata filtering, agentic/adaptive retrieval, GraphRAG. **"Lost in the middle":** rerank so the best chunks sit at the start/end, reduce k, compress context.

**Evaluating RAG:** retrieval — **context precision/recall**, MRR, NDCG, Recall@k; generation — **faithfulness/groundedness**, answer relevancy, correctness. Tooling: RAGAS, TruLens, LLM-as-judge.

**Fine-tune vs RAG** *(Infosys 🔴):* use **RAG** for knowledge that changes, needs citations/freshness, or is proprietary; use **fine-tuning** for style/format/behavior, a narrow specialized task, latency-sensitive deployment, or when you can't fit context. Often **both**: fine-tune for format + RAG for facts.

---

## 7. Fine-tuning 🔴

- **Full fine-tuning** updates all weights (expensive). **PEFT** (parameter-efficient) updates a small subset:
- **LoRA** injects low-rank adapter matrices — train ~1% of params, cheap, swappable. **QLoRA** = LoRA on a 4-bit quantized base → fine-tune large models on one GPU.
- **SFT** (supervised fine-tuning) on labeled examples. **RLHF** (reinforcement learning from human feedback) aligns to human preference via a reward model; **Constitutional AI / DPO** are alternatives. **Distillation** trains a small model to mimic a large one (cheaper inference).

---

## 8. Prompt engineering & hallucination 🔴

- **Zero-shot** (instruction only), **few-shot** (examples in prompt), **chain-of-thought** (elicit step-by-step reasoning). *(Infosys 🔴: differences and when to use each)* → zero-shot for simple tasks, few-shot to steer format/edge cases, CoT for reasoning/math.
- **System vs user prompt:** system sets role/rules/guardrails; user carries the task.
- **Hallucination:** confident but wrong/unsupported output. Mitigate with **RAG grounding + citations**, lower temperature, "say 'I don't know' if unsupported," self-consistency, verification/critic step, structured outputs, and human-in-the-loop for high stakes.

---

## 9. Guardrails, prompt injection & responsible AI 🟠 *(Infosys — tie to Topaz Responsible AI)*

- **Prompt injection:** malicious input overrides instructions (direct) or hides in retrieved/tool data (indirect). Defenses: strong system prompt separation, input/output filtering, allow-lists, least-privilege tools, don't execute model output blindly, sandboxing.
- **Guardrails:** input/output moderation (toxicity, PII, NSFW), schema validation, topical limits, output classifiers (e.g., NeMo Guardrails, Guardrails AI).
- **Prevent enterprise data leakage** *(Infosys 🟠):* private/self-hosted or Azure OpenAI (no training on your data), PII redaction before sending to the model, data residency, RBAC on retrieval, audit logging. Frame with Infosys **"Scan, Shield, Steer."**

---

## 10. AI agents & multi-agent 🔴

**Agent = reasoning LLM + tools + memory + orchestration loop.** It plans, selects tools, acts, observes results, and iterates toward a goal. **ReAct** interleaves Reason + Act. *(Infosys 🔴: "architecture of an agentic system — planning, memory, tool execution.")*

**Components:** planner/LLM, tool registry (functions/APIs/retrievers), short- + long-term memory, orchestration loop, guardrails/policy, observability.

**Multi-agent:** specialized agents coordinated by a supervisor/hierarchical/sequential pattern. *(Infosys 🟠: infinite loops / compounding errors)* → step/iteration caps, budgets, validation between steps, human-in-the-loop checkpoints, tracing, and idempotent tools.

---

## 11. MCP (Model Context Protocol) 🟠 (fastest-rising topic)

An open standard that lets LLM apps connect to tools/data via a uniform protocol — turns **M×N** custom integrations into **M+N**. An MCP **client** (in the app) talks to MCP **servers** (expose tools/resources/prompts) over JSON-RPC (stdio or Streamable HTTP). Differs from ad-hoc function calling by standardizing discovery + invocation across vendors. Security concerns: tool poisoning (indirect injection), tool-name shadowing, over-broad scopes, multi-tenant leakage — validate servers, scope credentials, human-approve sensitive actions.

---

## 12. Frameworks: LangChain / LangGraph / LlamaIndex 🟠

- **LangChain** — building blocks (prompts, chains, memory, tools, agents, retrievers) to compose LLM apps; great for orchestration and quick RAG/agent assembly.
- **LangGraph** — graph/state-machine for agents with **branches, cycles, and shared state** → enables self-correction/reflection and controllable multi-agent flows (vs linear chains).
- **LlamaIndex** — data-framework specialized for **ingestion + indexing + retrieval** (connectors, node parsers, query engines); strongest for RAG data plumbing.
- **Together:** LlamaIndex for ingestion/retrieval, LangChain/LangGraph for orchestration/agents.

---

## 13. Provider APIs & model comparison 🟠

- **OpenAI API** (GPT family), **Azure OpenAI** (same models + enterprise compliance, private networking, data residency — **no training on your data**; preferred for regulated clients), **Anthropic Claude API**, **Google Gemini API**, **AWS Bedrock** (multi-model gateway).
- **Production concerns** *(Infosys L1 🔴):* manage **rate limits** (exponential backoff + jitter, request queuing, quotas), **cache** LLM responses (semantic/prompt cache) to cut cost/latency, **log & monitor** failures (retries, fallbacks, alerting on latency/error/cost), and **stream** responses (SSE/token-by-token) for perceived latency.
- **Model selection** *(Infosys 🟠):* OpenAI/managed vs open-source (control, cost, data privacy, on-prem); **SLM vs LLM** — small models for narrow, high-volume, low-latency, cost/privacy-sensitive tasks (ties to Infosys Topaz SLM strategy), large models for broad reasoning. Choose on accuracy, latency, cost/token, context window, data-privacy, and multimodality.

> **Claude API note (accurate as of 2026):** current models include **Claude Opus 4.8** (`claude-opus-4-8`), **Sonnet 5** (`claude-sonnet-5`), **Haiku 4.5** (`claude-haiku-4-5`), all via the Messages API (`/v1/messages`); features include tool use, streaming, prompt caching, structured outputs, and adaptive thinking. Don't quote outdated model names in the interview.

---

## 14. Function calling, structured output, JSON mode 🟠

- **Function calling / tools** — the model returns a structured request to invoke a function you defined (name + JSON args); your code runs it and feeds the result back. Powers agents and API integration.
- **Structured Outputs** — schema-guaranteed JSON (the model's output is constrained to your JSON schema).
- **JSON mode** — forces valid JSON but **not** a specific schema. Prefer Structured Outputs when you need a guaranteed shape.

---

## 15. Streaming & production evaluation 🟠

- **Streaming:** tokens sent as generated (SSE/WebSocket) → lower perceived latency, real-time UX, ability to cancel. *(Infosys: "explain how streaming works.")*
- **Evaluate a production LLM pipeline** *(Infosys 🟠):* **latency** (P50/P95/P99, time-to-first-token), **cost** (tokens × price, cache hit rate), **accuracy/quality** (task metrics, LLM-as-judge, human eval), plus retrieval hit-rate, guardrail trigger rate, and user feedback loops. Define **KPIs** tied to business value (deflection rate, resolution time, CSAT, ROI).

---

## 16. Infosys-reported verbatim questions (drill these)
L1 (Applied AI): fine-tune vs prompt engineering · token limits on app design · manage OpenAI/Azure rate limits · log/monitor LLM failures · temperature vs top_p · cache LLM responses for cost · how streaming works.
L2 (Consulting): design RFP-analysis automation · prevent enterprise-data leakage · KPIs for GenAI success · OpenAI vs open-source · SLM vs LLM · reduce inference cost · risks in regulated industries · explain ROI to non-technical stakeholders.
Core: explain agentic architecture (planning/memory/tools) · handle infinite loops in multi-agent · zero/few/CoT · fine-tune vs RAG · latency/cost/accuracy eval · walk a full RAG pipeline · optimize chunking for financial/legal docs · embeddings + model selection · dense vs sparse + hybrid search · "lost in the middle."

> **How to answer any GenAI question (the format Infosys rewards):** Definition → Architecture/how it works → Real example → Production considerations (cost/latency/safety) → Trade-off/why-this-choice. Always defend *why*, not just *what*.
