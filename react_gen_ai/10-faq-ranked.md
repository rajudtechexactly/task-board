# STEPS 13 & 14 — Infosys Frequently Asked Questions (ranked)

> Ranked by how often the topic recurs across 2024–26 sources (Glassdoor, GeeksforGeeks, Medium, DEV, LinkedIn, Dataford, InterviewBit, aggregator lists). Source/year/link noted where a specific first-person account exists; ⭐ = frequency band. Use this as your "must-not-miss" list.
>
> **Star key:** ⭐⭐⭐⭐⭐ very frequent · ⭐⭐⭐⭐ common · ⭐⭐⭐ sometimes · ⭐⭐ rare · ⭐ very rare.

## ⭐⭐⭐⭐⭐ Asked very frequently (drill first)

**React**
- Explain `useEffect` and how it maps to lifecycle methods — *Medium (Richa Gautam), Infosys Aug 2025*
- Virtual DOM & reconciliation — *Internshala/GeeksforGeeks Infosys lists*
- Redux: what it is + data flow + how you'd optimize it — *codetodeploy exp; Medium Aug 2025*
- Context API vs Redux — *cross-source*
- Higher-Order Components + advantages — *Medium Aug 2025, codetodeploy exp*
- Props vs state; functional vs class components; keys in lists — *Internshala Infosys*
- Controlled vs uncontrolled components — *Internshala; Cognizant Glassdoor*
- Performance optimization techniques (memo/lazy/virtualize) — *Internshala Infosys*

**JavaScript**
- Closures (verbal + var/let loop) — *Vishal Junghare (Infosys); 6+ sources*
- Hoisting / TDZ — *Vishal Junghare (Infosys)*
- Event loop / call stack / setTimeout-vs-Promise ordering — *Vishal Junghare (Infosys)*
- `this` (arrow vs regular) + call/bind/apply — *deepajarout (Infosys-tagged)*
- Promises vs async/await; Promise.all vs allSettled — *cross-source*
- Deep vs shallow copy (+ nested mutation) — *deepajarout, GfG Infosys*
- Debounce/throttle (+ React search scenario) — *GeeksforGeeks & Richa Gautam (Infosys)*

**GenAI**
- Walk me through a full RAG pipeline — *Dataford (Infosys AI)*
- Fine-tuning vs RAG (and vs prompt engineering) — *Dataford + LinkedIn L1 (Infosys)*
- Zero-shot vs few-shot vs chain-of-thought — *Dataford (Infosys)*
- Temperature vs top_p — when to adjust — *LinkedIn L1 (Infosys)*
- Hallucination + how to mitigate — *cross-source*
- Embeddings + selecting an embedding model; vector DB role — *Dataford (Infosys)*
- Agentic architecture (planning/memory/tools) — *Dataford (Infosys)*

**Coding**
- Build a component that fetches an API and renders a list — *GeeksforGeeks Infosys exp*
- Counter with hooks — *Internshala Infosys*
- Write/refactor Promise syntax; async/await error handling — *Richa Gautam (Infosys)*

**Behavioral/HR**
- Walk me through your most challenging project / a production bug you fixed
- Notice period + CTC expectations

## ⭐⭐⭐⭐ Common

**React:** useMemo/useCallback/React.memo differences · lazy loading & code splitting · error boundaries · custom hooks · Redux middleware (thunk/saga) · managing large state · prevent unnecessary re-renders · reduce bundle size · React Router / protected routes · form handling.
**JavaScript:** prototypal inheritance & `__proto__` vs `prototype` · currying (`sum(1)(2)(3)`) · Map/Set/WeakMap · memory leaks & GC (verbal, Infosys) · event bubbling/capturing & delegation · `==` vs `===` coercion outputs · polyfills (bind/call, Promise.all, map).
**GenAI:** chunking strategies (structured docs) · hybrid/dense vs sparse retrieval + reranking · LoRA/QLoRA/PEFT · prompt injection & guardrails · prevent enterprise-data leakage · manage OpenAI/Azure rate limits · cache LLM responses · streaming responses · latency/cost/accuracy evaluation · OpenAI vs open-source, SLM vs LLM.
**System design:** JWT + refresh-token flow · state management at scale · pagination/infinite scroll + virtualization · frontend architecture.
**Behavioral:** conflict resolution · handling scope/last-minute change · mentoring.

## ⭐⭐⭐ Sometimes

**React:** React Fiber (render vs commit phases) · Suspense for data · Server Components · Shadow vs Virtual DOM · reusing React web logic in mobile (Infosys managerial) · accessibility · securing a React app (XSS).
**JavaScript:** generators (`yield`, `yield*`, two-way `.next`) · closures memory leaks · `??`/`?.` · modules CJS vs ESM + tree-shaking · destructuring/spread/rest gotchas · Symbol/BigInt.
**GenAI:** MCP (rising fast) · LangChain/LangGraph/LlamaIndex differences · function calling vs structured output vs JSON mode · Azure OpenAI vs OpenAI · multi-agent loop/error handling · "lost in the middle" · memory in agents.
**System design:** micro-frontends (Module Federation) · WebSockets/real-time · error handling + API retry (backoff) · CI/CD · testing strategy · Web Vitals (INP).
**AI system design:** Design RAG / PDF chat / support bot / knowledge base.
**Backend:** REST + HTTP methods/status · Node event loop · SQL joins/indexing · Docker/microservices basics.

## ⭐⭐ Rare

- React 19 internals (Actions, `use()`, React Compiler) · useLayoutEffect vs useEffect · getDerivedStateFromProps.
- JS: `parseInt` radix · `setTimeout` vs `setImmediate` · WeakSet vs WeakMap nuances · octal literal outputs.
- GenAI: RLHF/Constitutional AI · GraphRAG · advanced RAG 2.0 · KV cache/quantization · GANs (older DS track).
- Design: Design ChatGPT / code assistant / meeting assistant / resume analyzer (AI-engineer track).
- DSA: DP/graphs (mainly SP/DSE/HackWithInfy online test).

## ⭐ Very rare

- Deep transformer math / positional-encoding variants (RoPE) · advanced MCP security (tool poisoning, rug pulls) · speculative decoding/vLLM internals · Feature-Sliced Design specifics · niche testing (visual regression).

---

## Step 14 — Source template for any question
When you cite/recall a question, note: **Source · Interview Year · Company · Role · Candidate experience · Link.** Strongest Infosys first-person sources:
- GeeksforGeeks — *Infosys React frontend developer experience* (2023) — https://www.geeksforgeeks.org/infosys-interview-experience-for-react-frontend-developer/
- Medium (Richa Gautam) — *React Interview Experience Aug 2025: Infosys* — https://javascript.plainenglish.io/react-interview-experience-august-2025-infosys-51b5cea769fc
- Medium (Vishal Junghare) — *Infosys Full-Stack, Part 6* — https://medium.com/@vishal_13_/what-they-asked-me-real-interview-questions-as-a-full-stack-developer-part-6-infosys-a9e5efe12254
- DEV (Pratiksha Mane) — *Infosys FE React, Pune, 3 yrs* (Feb 2025) — https://dev.to/pratiksha_mane_c980c275ef/infosys-frontend-developer-react-interview-experience-pune-3-years-of-experience-2e67
- LinkedIn (Arunabha Sarkar) — *GenAI Interview Experience at Infosys (L1/L2)* (2025/26)
- Dataford — *Infosys AI Engineer Interview Guide* (2026) — https://dataford.io/interview-guides/infosys/ai-engineer
- GeeksforGeeks — *Infosys Specialist Programmer L2 experience* (2024–25)
- Glassdoor / AmbitionBox — Infosys React Developer / SENIOR SOFTWARE ENGINEER / Gen AI Engineer interview pages (aggregate difficulty + timelines).
