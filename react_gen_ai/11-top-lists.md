# STEP 15 — Top Question Lists (with concise answers)

> Comprehensive enumerated banks. Each has a tight answer; deep treatment lives in files 01–06. HR list intentionally **skipped** per request. Work top-down.

---

# TOP 100 REACT QUESTIONS

1. **What is React?** Declarative, component-based UI library using a Virtual DOM and one-way data flow.
2. **JSX?** HTML-like syntax compiled by Babel to `React.createElement` calls (plain JS objects).
3. **Component types?** Functional (hooks) and class; functional is the modern default.
4. **Props vs state?** Props = read-only inputs from parent; state = local mutable data triggering re-render.
5. **Keys?** Stable identity for list diffing; never use index for dynamic lists.
6. **One-way data flow?** Data flows parent→child via props; child→parent via callbacks.
7. **Synthetic events?** Cross-browser wrapper over native events with delegated listeners.
8. **Fragments?** Group children without extra DOM (`<>...</>`).
9. **Conditional rendering?** `&&`, ternary, early return; beware `0 && <X/>`.
10. **Lifting state up?** Move shared state to nearest common ancestor.
11. **What are hooks?** Functions letting function components use state/lifecycle.
12. **useState?** Returns `[value,setter]`; updates are async/batched; use functional updater.
13. **useEffect?** Runs side effects after render; deps control frequency; return = cleanup.
14. **Dependency array?** `[]`=mount, `[a]`=on change, none=every render.
15. **Cleanup function?** Runs on unmount/before re-run; prevents leaks.
16. **useRef?** Mutable `{current}` persisting across renders without re-render; DOM access.
17. **useReducer?** State via reducer+dispatch; for complex/related state.
18. **useContext?** Consume context value; avoids prop drilling.
19. **useMemo?** Memoize a computed value.
20. **useCallback?** Memoize a function reference (needs React.memo to help).
21. **useLayoutEffect?** Sync effect before paint; for DOM measurement.
22. **useTransition?** Mark updates non-urgent to keep UI responsive.
23. **useDeferredValue?** Defer a fast-changing value.
24. **Rules of hooks?** Top level only; components/custom hooks only.
25. **Custom hook?** Reusable function (`use…`) composing hooks to share logic.
26. **useImperativeHandle?** Customize ref exposed by a component (with forwardRef).
27. **useId?** Stable unique ids for a11y/SSR.
28. **Lifecycle (class)?** constructor→render→didMount; update→didUpdate; unmount→willUnmount.
29. **didMount in hooks?** `useEffect(fn,[])`.
30. **willUnmount in hooks?** cleanup return in `useEffect`.
31. **shouldComponentUpdate?** Skip re-render; hooks equivalent React.memo.
32. **getDerivedStateFromError?** Set fallback state in error boundary.
33. **PureComponent?** Class with shallow prop/state comparison.
34. **Redux?** Predictable state container: store/actions/reducers/dispatch.
35. **Redux flow?** dispatch→middleware→reducer→new state→subscribers.
36. **Reducers pure?** Yes — no mutation/side effects; return new state.
37. **Middleware?** Thunk (async fns) / saga (generators); intercept dispatch.
38. **Redux Toolkit?** createSlice/configureStore/Immer/RTK Query — less boilerplate.
39. **RTK Query?** Data fetching + caching in Redux.
40. **Optimize Redux?** Normalize, memoized selectors (Reselect), minimal selects.
41. **createAsyncThunk?** Async action lifecycle (pending/fulfilled/rejected).
42. **Context API?** Provider+useContext for global low-frequency data.
43. **Context vs Redux?** Context = DI (re-renders consumers); Redux = scalable + devtools + selectors.
44. **Prop drilling?** Passing props through intermediates; fix with Context/composition.
45. **Context re-render?** All consumers re-render on value change; split/memoize value.
46. **Sibling communication?** Lift state, Context, or store.
47. **Virtual DOM?** In-memory tree diffed to compute minimal real-DOM updates.
48. **Reconciliation?** Diff algorithm: type change→replace; same→update; lists by key.
49. **Diffing complexity?** O(n) via heuristics.
50. **Real vs Virtual vs Shadow DOM?** Browser tree vs React copy vs Web-Component encapsulation.
51. **React Fiber?** Rewritten reconciler enabling interruptible/prioritized rendering.
52. **Fiber phases?** Render (interruptible) + commit (sync).
53. **Concurrent rendering?** Interrupt/prioritize renders (React 18).
54. **Automatic batching?** Multiple state updates → one render (React 18).
55. **React.memo?** Skip re-render on shallow-equal props.
56. **Memoization?** Cache to avoid recompute/re-render; measure first.
57. **memo vs useMemo vs useCallback?** Component vs value vs function ref.
58. **When not to memoize?** Cheap work / values changing each render.
59. **Prevent re-renders?** Memo + stable props, split components, move state down.
60. **Reduce bundle size?** Code split, tree-shake, lazy load, analyze.
61. **Code splitting?** `React.lazy(()=>import())` + Suspense.
62. **Suspense?** Fallback UI while lazy/data loads; streaming SSR.
63. **Lazy loading?** Load components/routes on demand.
64. **Virtualization?** Render only visible list items (react-window).
65. **Debounce/throttle in React?** Stable fn (useMemo/useRef) or useEffect+cleanup.
66. **React Router?** Client-side routing (Routes/Route/Link/useNavigate/useParams).
67. **Nested routes?** `<Outlet>` renders child routes.
68. **Protected routes?** Guard component checks auth, else `<Navigate>`.
69. **BrowserRouter vs HashRouter?** History API (needs server fallback) vs `#`.
70. **Programmatic navigation?** `useNavigate()`.
71. **Controlled component?** value+onChange, state is source of truth.
72. **Uncontrolled component?** DOM holds value, read via ref/defaultValue.
73. **Form libraries?** React Hook Form/Formik — fewer re-renders, validation.
74. **Dynamic forms?** Render fields from state/config array; field arrays.
75. **Error boundary?** Class catching child render errors → fallback.
76. **Error boundary limits?** Misses events/async/SSR.
77. **Testing components?** Jest + RTL (query by role/text, userEvent).
78. **Snapshot testing?** Serialize output, diff against stored snapshot.
79. **Testing async?** `waitFor`, mock fetch (MSW).
80. **HOC?** Function returning enhanced component (`withAuth`).
81. **Render props?** Share logic via a function child.
82. **Compound components?** Related components sharing implicit state (Tabs).
83. **Server Components?** Render on server, zero client JS, direct data fetch.
84. **React 19 features?** Actions, `use()`, stable RSC, ref-as-prop, React Compiler.
85. **React Compiler?** Auto-memoization — less manual useMemo/useCallback.
86. **Actions/useActionState?** Manage form/mutation pending/error/result.
87. **useFormStatus?** Read parent form submission state.
88. **StrictMode?** Dev-only double-invoke to surface side-effect bugs.
89. **Portals?** Render children into a different DOM node (modals).
90. **Refs forwarding?** `forwardRef` (or ref-as-prop in 19).
91. **Reusable components?** Composition + children + controlled props.
92. **Securing React (XSS)?** Auto-escaping; avoid dangerouslySetInnerHTML/DOMPurify; CSP.
93. **Accessibility?** Semantic HTML, ARIA, keyboard, focus trap, labels.
94. **SSR vs CSR?** Server-rendered HTML (SEO/first paint) vs client-rendered.
95. **Hydration?** Attach React to server-rendered HTML.
96. **Next.js benefits?** SSR/SSG/RSC/routing/image optimization.
97. **Key mistakes with useEffect?** Missing deps, no cleanup, setting state in render.
98. **State colocation?** Keep state as local as possible.
99. **Prop types / TS?** Type props for safety.
100. **Reuse React logic in mobile?** Extract framework-agnostic hooks/logic; React Native/RN Web/shared package.

---

# TOP 100 JAVASCRIPT QUESTIONS

1. **var/let/const?** function vs block scope; const no reassign.
2. **Hoisting?** Declarations registered first; var→undefined, let/const→TDZ.
3. **TDZ?** Zone before let/const init where access throws.
4. **Closure?** Function + its lexical scope; remembers outer vars.
5. **var loop trap?** Shared i (3,3,3); let→0,1,2; fix var with IIFE.
6. **Lexical scope?** Scope by where code is written.
7. **Scope chain?** Lookup walks outward to global.
8. **Execution context?** Env of running code (global/function).
9. **Call stack?** LIFO stack of execution contexts.
10. **Event loop?** Sync → drain microtasks → one macrotask.
11. **Microtask vs macrotask?** Promise/await/queueMicrotask vs setTimeout/IO.
12. **setTimeout(…,0)?** Runs after sync + microtasks, not immediately.
13. **Promise?** Object for eventual result; pending→fulfilled/rejected.
14. **then/catch/finally?** Success/error/always handlers.
15. **Promise.all?** All values; fail-fast.
16. **Promise.allSettled?** All results with status.
17. **Promise.race?** First to settle.
18. **Promise.any?** First fulfilled; else AggregateError.
19. **async/await?** Sugar over promises; await pauses; try/catch.
20. **Parallel awaits?** Use Promise.all for independent calls.
21. **Callback hell?** Nested callbacks; fix with promises/async.
22. **this (method)?** The object before the dot.
23. **this (plain call)?** undefined (strict)/global.
24. **this (arrow)?** Lexical — no own this.
25. **call/apply?** Invoke with explicit this (args list vs array).
26. **bind?** New function with bound this.
27. **new binding?** this = new instance.
28. **Prototype?** Object instances delegate to.
29. **Prototypal inheritance?** Delegation via prototype chain.
30. **__proto__ vs prototype?** Instance link vs constructor's blueprint.
31. **Object.create?** New object with given prototype.
32. **hasOwnProperty?** Own vs inherited property.
33. **class?** Syntactic sugar over prototypes.
34. **Map?** Any-key, ordered, size, iterable.
35. **Set?** Unique values, no coercion.
36. **WeakMap?** Object keys, weak refs, GC-able, not iterable.
37. **WeakSet?** Weak object collection.
38. **Map vs Object?** Map for frequent add/remove, non-string keys.
39. **Symbol?** Unique immutable key.
40. **BigInt?** Arbitrary-precision int (`n`).
41. **Shallow copy?** Top-level copy; nested shared (`{...}`).
42. **Deep copy?** Independent copy (structuredClone/JSON).
43. **JSON clone caveats?** Drops functions/undefined/Dates/Symbols.
44. **Currying?** f(a)(b)(c) via closures.
45. **Partial application?** Fix some args upfront.
46. **Higher-order function?** Takes/returns a function.
47. **map vs forEach?** Returns new array vs side-effect only.
48. **filter/reduce?** Select / accumulate.
49. **CommonJS vs ESM?** require sync/dynamic vs import static/tree-shakeable.
50. **Tree-shaking?** Drop unused ESM exports.
51. **Default vs named export?** One default vs many named.
52. **Destructuring?** Extract from arrays/objects.
53. **Spread vs rest?** Expand vs collect.
54. **Rest must be last?** Yes (else SyntaxError).
55. **?? vs ||?** Nullish vs falsy fallback.
56. **?. optional chaining?** Short-circuit null/undefined.
57. **Template literals?** Interpolation + multiline.
58. **Default params?** Trigger only on undefined.
59. **Arrow vs regular?** No own this/arguments, not constructable.
60. **IIFE?** Immediately-invoked function for scope isolation.
61. **Generators?** `function*`+yield; pausable iterators.
62. **yield*?** Delegate to another iterable.
63. **Two-way next(arg)?** Feed value into paused yield.
64. **Iterators/iterables?** `[Symbol.iterator]` + next().
65. **for…of vs for…in?** Values (iterables) vs keys (enumerable).
66. **== vs ===?** Coercion vs strict.
67. **typeof null?** "object" (bug).
68. **NaN checks?** `Number.isNaN`; NaN !== NaN.
69. **0.1+0.2?** ≠0.3 (float).
70. **Coercion rules?** + concatenates with string; - coerces to number.
71. **Truthy/falsy?** Falsy: 0,'',null,undefined,NaN,false.
72. **null vs undefined?** Intentional empty vs uninitialized.
73. **Pass by value/reference?** Primitives by value, objects by reference.
74. **Immutability?** Avoid mutation; spread/structuredClone.
75. **Pure function?** Same input→same output, no side effects.
76. **Debounce?** Run after activity stops.
77. **Throttle?** Run at most once per interval.
78. **Memoize?** Cache results by args.
79. **Event bubbling/capturing?** Down (capture) then up (bubble).
80. **Event delegation?** One parent listener via target.
81. **stopPropagation/preventDefault?** Halt travel / cancel default.
82. **DOM vs BOM?** Document tree vs browser (window) objects.
83. **innerHTML vs textContent?** Parsed HTML (XSS) vs raw text.
84. **NodeList vs HTMLCollection?** Static vs live.
85. **querySelector vs getElementById?** CSS selector vs id.
86. **Memory leaks?** Timers/listeners/closures/detached DOM.
87. **Garbage collection?** Mark-and-sweep from roots.
88. **WeakMap for caching?** Doesn't prevent GC.
89. **Debounce in React fix?** Stable ref (useMemo/useRef).
90. **Promisify?** Wrap callback API in a Promise.
91. **fetch vs XHR?** Promise-based vs older callback.
92. **CORS?** Browser cross-origin policy; server sets headers.
93. **localStorage vs sessionStorage vs cookies?** Persistent vs tab vs sent-with-requests.
94. **JSON.parse/stringify?** Serialize/deserialize.
95. **Array methods (slice/splice)?** Copy vs mutate.
96. **Object.freeze?** Shallow immutability.
97. **Optional catch binding?** `catch {}` without param.
98. **Nullish assignment (??=)?** Assign if null/undefined.
99. **Strict mode?** `'use strict'` — safer semantics.
100. **Polyfills?** Reimplement bind/call/Promise.all/map/debounce (see §04-B).

---

# TOP 100 GENAI QUESTIONS

1. **What is Generative AI?** Models that generate new content by predicting tokens.
2. **LLM?** Transformer trained on huge text for next-token prediction.
3. **Traditional vs GenAI?** Discriminative vs generative.
4. **GenAI vs Agentic AI?** Respond vs plan+act with tools/memory.
5. **Transformer?** Attention + FFN stacks; parallelizable.
6. **Why replace RNNs?** Parallelism + long-range dependencies.
7. **Self-attention?** Q·K→weights→weighted sum of V.
8. **Multi-head attention?** Parallel attention capturing different relations.
9. **Positional encoding?** Inject word order (sinusoidal/RoPE).
10. **Encoder vs decoder?** Understand (BERT) vs generate (GPT/Claude).
11. **Pre-training?** Self-supervised next-token on broad data.
12. **Fine-tuning?** Adapt pre-trained model to task/domain.
13. **Tokenization?** Split text to subword tokens (BPE/WordPiece).
14. **Context window?** Max tokens per call (input+output).
15. **Token limits impact?** Prompt+history+context must fit; drives cost.
16. **Temperature?** Randomness (0 deterministic).
17. **Top-p?** Nucleus sampling by cumulative probability.
18. **Top-k?** Sample from k most likely.
19. **When adjust temp/top_p?** Low for extraction/RAG, high for creative.
20. **Embeddings?** Semantic vectors; similarity by cosine/dot.
21. **Select embedding model?** Domain fit, dims, seq length, MTEB, cost.
22. **Vector database?** Stores vectors+metadata; ANN search.
23. **ANN indexes?** HNSW/IVF for sub-linear search.
24. **Pinecone/Weaviate/Qdrant/Chroma/FAISS?** Managed vs hybrid vs fast-filter vs local vs library.
25. **Chunking?** Split docs for retrieval; size+overlap+metadata.
26. **Chunk size trade-off?** Too big loses precision; too small loses context.
27. **Chunk structured docs?** Layout-aware, keep tables, section metadata.
28. **Semantic search?** Meaning-based via embeddings.
29. **Keyword vs semantic?** Exact terms vs meaning.
30. **Hybrid search?** BM25 + dense; best of both.
31. **Dense vs sparse retrieval?** Embeddings vs term-frequency.
32. **Reranking?** Cross-encoder reorders top-k for relevance.
33. **RAG?** Ground LLM in retrieved external data.
34. **Why RAG?** Freshness, proprietary data, citations, less hallucination, no retrain.
35. **RAG pipeline?** ingest→chunk→embed→store→retrieve→rerank→generate.
36. **RAG vs fine-tune?** Fresh/cited vs style/narrow; often both.
37. **Advanced RAG?** HyDE, multi-query, parent-doc, GraphRAG, agentic.
38. **Lost in the middle?** Models ignore mid-context; rerank to edges.
39. **Evaluate RAG?** Context precision/recall, faithfulness, answer relevancy.
40. **RAGAS?** RAG evaluation framework.
41. **Query transformation?** Rewrite/expand query (HyDE).
42. **Metadata filtering?** Restrict retrieval by attributes/ACL.
43. **Freshness?** Re-embed on doc change.
44. **Hallucination?** Confident wrong output.
45. **Mitigate hallucination?** RAG grounding, low temp, "say IDK", verify.
46. **Detect hallucination?** Grounding checks, citations, self-consistency.
47. **Prompt engineering?** Craft inputs to steer output.
48. **Zero-shot?** Instruction only.
49. **Few-shot?** Examples in prompt.
50. **Chain-of-thought?** Elicit step-by-step reasoning.
51. **System vs user prompt?** Rules/role vs task.
52. **Full fine-tuning?** Update all weights (expensive).
53. **PEFT?** Parameter-efficient tuning (LoRA family).
54. **LoRA?** Low-rank adapters; train ~1%.
55. **QLoRA?** LoRA on 4-bit quantized base.
56. **SFT?** Supervised fine-tuning on labeled data.
57. **RLHF?** Align to human preference via reward model.
58. **Constitutional AI/DPO?** RLHF alternatives.
59. **Distillation?** Small model mimics large.
60. **Quantization?** Lower precision for speed/size.
61. **KV cache?** Reuse attention KV for faster inference.
62. **AI agent?** LLM + tools + memory + loop toward a goal.
63. **Agent components?** Planner, tools, memory, orchestration, guardrails.
64. **ReAct?** Reason + Act interleaved.
65. **Planning vs reactive agents?** Multi-step plan vs step-by-step.
66. **Multi-agent?** Specialized agents + coordinator.
67. **Avoid infinite loops?** Step/budget caps, validation, HITL.
68. **Agent memory?** Short-term (context) + long-term (vector store).
69. **Memory poisoning?** Malicious stored memory; validate/scope.
70. **MCP?** Standard protocol for tools/data; M×N→M+N.
71. **MCP vs function calling?** Standardized cross-vendor discovery.
72. **MCP transport?** stdio vs Streamable HTTP.
73. **LangChain?** LLM app orchestration blocks.
74. **LangGraph?** Cyclic/stateful agent graphs.
75. **LlamaIndex?** Ingestion/indexing/retrieval framework.
76. **LangChain vs LlamaIndex?** Orchestration vs RAG data plumbing.
77. **Function calling?** Model returns structured tool request.
78. **Structured outputs?** Schema-guaranteed JSON.
79. **JSON mode?** Valid JSON, not schema-guaranteed.
80. **Streaming?** Token-by-token (SSE); lower perceived latency.
81. **OpenAI API?** GPT models via API.
82. **Azure OpenAI?** Same models + compliance, no training on your data.
83. **Claude API?** Anthropic Messages API (`claude-opus-4-8`/`sonnet-5`); tool use, caching, thinking.
84. **Gemini API?** Google; large context, multimodal.
85. **AWS Bedrock?** Multi-model gateway.
86. **Model selection?** Accuracy/latency/cost/context/privacy/multimodal.
87. **SLM vs LLM?** Small for narrow/high-volume/private; large for broad reasoning.
88. **Open-source vs proprietary?** Control/cost/privacy vs quality/ease.
89. **Manage rate limits?** Backoff+jitter, queue, quotas.
90. **Cache LLM responses?** Semantic/prompt cache to cut cost/latency.
91. **Monitor LLM in prod?** Latency P50/95/99, cost, error, hit-rate.
92. **Reduce inference cost?** Model routing, caching, smaller models, truncation.
93. **Prompt injection?** Malicious input overrides instructions.
94. **Prevent injection?** Separation, filtering, least-privilege tools.
95. **Guardrails?** Input/output moderation (PII/toxicity/schema).
96. **Prevent data leakage?** Self-host/Azure, PII redaction, RBAC, audit.
97. **Responsible AI?** Bias/privacy/transparency (Infosys "Scan, Shield, Steer").
98. **Multimodal models?** Text+image+audio.
99. **Evaluate LLM output?** Task metrics, LLM-as-judge, human eval.
100. **KPIs for GenAI success?** Deflection, resolution, CSAT, ROI, accuracy.

---

# TOP 50 SYSTEM DESIGN QUESTIONS

**Frontend (1–30)**
1. Design a news feed (cursor pagination + virtualization + real-time).
2. Design infinite scroll (IntersectionObserver + windowing).
3. Design a chat app (WebSocket provider + reconnect + ordering).
4. Design autocomplete/typeahead (debounce + cache + abort).
5. Design a data table (sort/filter/paginate/virtualize).
6. Design an image carousel (lazy load + preload neighbors).
7. Design a modal system (portal + focus trap + a11y).
8. Design a design system/component library (tokens + composition).
9. Frontend architecture (feature-sliced + boundaries).
10. State management at scale (server vs UI state).
11. Caching & data fetching (SWR, dedup, optimistic).
12. Auth: JWT + refresh token flow (memory + httpOnly cookie).
13. Authorization/RBAC on the frontend (guards + server checks).
14. Error handling + retry (boundaries + backoff+jitter).
15. Performance optimization (code-split, memo, virtualize, Web Vitals).
16. Core Web Vitals (LCP/INP/CLS; INP replaced FID).
17. Code splitting strategy (route + component).
18. Micro-frontends (Module Federation + shared singletons).
19. CI/CD for frontend (preview deploys, canary, flags).
20. Testing strategy (pyramid, MSW, E2E).
21. Accessibility architecture (semantic, keyboard, focus).
22. Internationalization (i18n lazy-loaded locales).
23. Offline support (service worker + cache).
24. Real-time collaboration (CRDT/OT basics).
25. File upload (chunked + resumable + progress).
26. Notifications (WebSocket/SSE + toast queue).
27. Theming (CSS variables + Context, avoid over-render).
28. SEO for SPA (SSR/SSG/RSC, meta).
29. Analytics/observability (event batching, Sentry).
30. Rendering strategy (CSR vs SSR vs SSG vs RSC).

**Backend/full-stack (31–50)**
31. Design a REST API (resources, verbs, versioning, pagination).
32. Rate limiting (token bucket).
33. Caching layers (CDN/Redis/app).
34. DB indexing & query optimization (avoid N+1).
35. SQL vs NoSQL trade-offs.
36. Auth service (sessions vs JWT, OAuth2).
37. File storage (S3 + signed URLs).
38. Message queue / async jobs (idempotency).
39. Microservices vs monolith (strangler-fig migration).
40. API gateway responsibilities.
41. Horizontal scaling + load balancing.
42. Database sharding/replication basics.
43. Idempotency & retries (keys, backoff).
44. Webhooks (signing, retries, ordering).
45. Search (inverted index / Elasticsearch).
46. Logging/monitoring/alerting (P50/95/99).
47. CI/CD pipeline + blue-green.
48. Docker + container basics.
49. Security (OWASP, XSS/CSRF/SQLi, secrets).
50. Consistency vs availability (CAP) trade-offs.

---

# TOP 30 CODING QUESTIONS

**React (1–8)**
1. Counter with hooks. 2. Fetch + render list (loading/error/cleanup). 3. Debounced search. 4. Class→hooks conversion. 5. Custom `useFetch`/`useDebounce`. 6. Todo CRUD. 7. `withAuth` HOC. 8. Controlled datalist/autocomplete.

**JS polyfills (9–18)**
9. debounce. 10. throttle. 11. bind/call/apply. 12. Array.map/filter/reduce. 13. Promise.all. 14. memoize. 15. flatten. 16. deep clone. 17. curry (`sum(1)(2)(3)`). 18. EventEmitter.

**Predict output (19–22)**
19. Event-loop ordering. 20. var/let loop closure. 21. Hoisting/TDZ. 22. `this` in forEach / arrow method.

**Array/string/async (23–30)**
23. char frequency. 24. reverse/palindrome. 25. anagram. 26. second largest. 27. find duplicates. 28. array rotation. 29. promise chain→async/await. 30. shallow vs deep copy (produce both).

*(All solutions in `04-coding-problems.md`.)*

---

# TOP 20 AI SYSTEM DESIGN QUESTIONS

1. Design ChatGPT (streaming, GPU serving, memory, moderation).
2. Design a RAG system (chunk→embed→hybrid retrieve→rerank→grounded generate).
3. Design an AI customer support bot (NLU + RAG KB + human handoff).
4. Design a PDF chat / doc Q&A (layout-aware parse, page citations).
5. Design an enterprise knowledge base (connectors + RBAC retrieval + freshness).
6. Design an AI code assistant (repo retrieval + streamed completions + agent mode).
7. Design an AI meeting assistant (ASR + diarization + summary + action items).
8. Design an AI resume analyzer (parse + skill match + gap + ATS).
9. Design an AI interview assistant (RAG + session memory + eval).
10. Design an agentic system (planner + tools + policy + sandbox + loop caps).
11. Design a semantic search engine (embeddings + ANN + hybrid + rerank).
12. Design a recommendation system with LLMs (embeddings + reranking).
13. Reduce token cost at scale (routing + caching + truncation + SLM).
14. Detect/mitigate hallucination (grounding + citations + verification).
15. Prompt-injection defense (locked prompt + moderation + least-privilege).
16. Multi-tenant RAG isolation (namespaces + ACL metadata).
17. Evaluate a production LLM pipeline (faithfulness + latency + cost).
18. Monitor/observability for GenAI (traces, token/cost, hit-rate, guardrail rate).
19. Fine-tune vs RAG decision framework.
20. Data privacy/compliance for enterprise GenAI (self-host/Azure, PII, audit — Topaz Responsible AI).

*(Full rubrics in `06-ai-system-design.md`.)*
