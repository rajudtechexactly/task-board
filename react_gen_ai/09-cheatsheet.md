# STEP 12 — Interview Cheat Sheet (rapid revision)

> One-glance recall for the day before. Dense by design.

## React
- **Virtual DOM:** in-memory tree → diff (reconciliation) → minimal batched real-DOM updates. Keys = stable identity; never index for dynamic lists.
- **Hooks rules:** top level only, from components/custom hooks only.
- **useState** async/batched → functional updater `setX(p=>p+1)`. **useEffect(fn,deps):** `[]`=mount, `[a]`=on change, none=every render, `return`=cleanup (=componentWillUnmount). **useRef**=mutable, no re-render. **useMemo**=value, **useCallback**=fn ref, **React.memo**=skip re-render on equal props (useCallback needs React.memo to help).
- **Lifecycle→hooks:** didMount=`useEffect(fn,[])`, didUpdate=`useEffect(fn,[dep])`, willUnmount=cleanup.
- **Redux:** store → dispatch(action) → pure reducer → new state → subscribers. **RTK** = modern (createSlice/Immer/RTK Query). Optimize: normalize, memoized selectors (Reselect), minimal selects.
- **Context vs Redux:** Context = DI, re-renders all consumers, small/rare data; Redux = large/frequent, devtools, selectors. Server data → React Query.
- **Perf:** memoization · code-split (`React.lazy`+`Suspense`) · virtualization · stable props · debounce/throttle · state colocation · Profiler.
- **Error boundary:** class, `getDerivedStateFromError`/`componentDidCatch`; misses event handlers/async/SSR.
- **Fiber:** interruptible render phase + sync commit phase → concurrent features.
- **React 18/19:** automatic batching, `useTransition`/`useDeferredValue`, Suspense data, **Server Components**, Actions, `use()`, React Compiler (auto-memo).
- **Controlled** (state+onChange) vs **uncontrolled** (ref/defaultValue).

## JavaScript
- **Closure:** fn + its lexical scope. Loop trap: `var`→shared (3,3,3), `let`→per-iter (0,1,2); fix var with IIFE.
- **Hoisting:** var→undefined; function→full; let/const→TDZ (ReferenceError). **Lexical scope** = where written.
- **Event loop:** sync → drain ALL microtasks (Promise/await) → one macrotask (setTimeout). `new Promise(exec)` executor runs sync.
- **Promises:** all (fail-fast), allSettled (all results), race (first settle), any (first success). async/await = sugar; parallelize with Promise.all.
- **`this`:** method→obj, plain→undefined/global, arrow→lexical (no own this), call/apply(args array)/bind(new fn), new→instance.
- **Prototype:** delegation via `[[Prototype]]`; `instance.__proto__===Ctor.prototype`; class = sugar.
- **Map** (any key, ordered, size) vs Object; **Set** (unique, no coercion); **WeakMap/Set** (weak, GC-able, not iterable).
- **Deep vs shallow:** `{...}`/assign = shallow (nested shared); `structuredClone`/JSON = deep (JSON drops fns/undefined/Dates).
- **Currying:** `a=>b=>c=>a+b+c`. **Modules:** CJS sync/dynamic vs ESM static/tree-shakeable.
- **`??` vs `||`:** `0??10`=0, `0||10`=10. **`?.`** short-circuits null/undefined.
- **Coercion:** `"5"+2="52"`, `"5"-2=3`, `0.1+0.2≠0.3`, `[]==[]`false, `typeof null`="object".
- **GC:** mark-and-sweep from roots; leaks = timers/listeners/closures/detached DOM → clean up in useEffect.
- **Debounce** (run after stop) vs **throttle** (once per interval). In React keep stable (useMemo/useRef).

## GenAI / LLM / RAG
- **RAG pipeline:** ingest→chunk(+overlap+metadata)→embed→vector DB→ [query] embed→hybrid retrieve(BM25+dense)→rerank→assemble prompt→grounded generate w/ citations→stream. Re-embed on change.
- **Fine-tune vs RAG:** RAG=fresh/proprietary/citations; fine-tune=style/format/narrow/latency; often both.
- **PEFT:** LoRA (low-rank adapters), QLoRA (4-bit). SFT, RLHF, distillation.
- **Prompting:** zero-shot / few-shot / chain-of-thought. **Hallucination** ← RAG grounding + low temp + "say IDK" + verify.
- **Embeddings** = semantic vectors; similarity cosine/dot. **Vector DB** (Pinecone/Weaviate/Qdrant/Chroma/FAISS) = ANN (HNSW/IVF).
- **Chunking:** fixed/overlap/recursive/semantic/layout-aware (tables/legal).
- **Sampling:** temperature (randomness), top-p (nucleus), top-k. Low for extraction/RAG, high for creative.
- **Context window:** input+output token cap; "lost in the middle" → rerank to edges, reduce k.
- **Agents:** LLM + tools + memory + loop (ReAct); multi-agent needs step caps/validation to avoid loops.
- **MCP:** standard tool/data protocol, M×N→M+N; client↔servers over JSON-RPC.
- **Frameworks:** LangChain (orchestration), LangGraph (cyclic/stateful agents), LlamaIndex (ingestion/retrieval).
- **Providers:** OpenAI, Azure OpenAI (compliance, no-train), Claude (`claude-opus-4-8`/`claude-sonnet-5`), Gemini, Bedrock.
- **Prod:** rate-limit backoff+jitter, semantic cache, streaming (SSE), monitor latency P50/95/99 + cost + retrieval hit-rate; guardrails (injection/PII/toxicity).
- **Infosys:** Topaz (AI platform), Topaz Fabric (agents), Responsible AI "Scan, Shield, Steer."

## Node / REST / HTTP / Auth
- **HTTP methods:** GET(read) POST(create) PUT(replace) PATCH(update) DELETE. **Status:** 2xx ok, 3xx redirect, 4xx client (400/401/403/404/429), 5xx server.
- **REST:** stateless, resource URIs, proper verbs/status, versioning, pagination.
- **JWT:** access token in memory (short) + refresh in httpOnly+Secure+SameSite cookie; interceptor refreshes on 401; rotate; RBAC on server. localStorage=XSS risk; cookie=CSRF risk (SameSite/CSRF token).
- **Node:** event loop, non-blocking I/O; Express middleware; avoid blocking the loop.
- **DB:** index hot columns; avoid N+1; use transactions; `CREATE INDEX CONCURRENTLY` for big tables.

## Design patterns / OOP
- **SOLID:** Single-responsibility, Open/closed, Liskov, Interface-segregation, Dependency-inversion.
- **GoF:** Singleton, Factory, Observer (pub/sub), Strategy, Decorator, Adapter, Facade.
- **React patterns:** HOC, render props, custom hooks, compound components, container/presentational.
- **OOP:** encapsulation, abstraction, inheritance, polymorphism.

## Testing
- Jest (runner) + RTL (query by role/text, userEvent); test behavior not implementation; MSW for network; pyramid: unit>integration>E2E (Cypress/Playwright); snapshot for UI diffs.

## System design (frontend)
- **RADIO:** Requirements→Architecture→Data→Interface→Optimize. Cover a11y, security, perf, cost.
- Cursor pagination + IntersectionObserver + virtualization; WebSocket provider + reconnect/backoff; error boundaries + retry(backoff+jitter); Module Federation micro-frontends; Web Vitals **LCP/INP/CLS** (INP replaced FID).

## Security
- XSS (escape output, avoid dangerouslySetInnerHTML/DOMPurify, CSP), CSRF (SameSite/token), auth tokens in httpOnly cookies, validate input, HTTPS, least privilege, prompt-injection defense for LLM apps.

## Behavioral (STAR)
Situation→Task→Action→**quantified Result**. Have stories for: conflict, ownership, failure, deadline, prod bug, mentoring, client comm, learning-new-tech (RAG!), code review, perf improvement, ambiguity, risk planning.

## Coding tricks
- Clarify inputs/edge cases first; think aloud; state complexity.
- React: cleanup effects, correct keys, functional updates, loading/error states.
- JS one-liners: `[...s].reverse().join('')`, `arr.reduce((m,x)=>(m[x]=(m[x]||0)+1,m),{})`, `[...new Set(a)]`, `a.flat(Infinity)`.

## Interview-day
Structure > speed. Say *why*, not just *what*. Admit unknowns, then reason. Tie answers to your real projects. For GenAI, always mention cost/latency/safety/eval.
