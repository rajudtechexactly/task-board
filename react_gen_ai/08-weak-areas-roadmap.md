# STEPS 9 & 10 — Weak-Area Analysis + 7-Day Roadmap

## Step 9 — Profile vs Job Description

**Your profile:** Laravel/PHP · Node/Express · REST APIs · PostgreSQL/MySQL/MongoDB · ReactJS/JS/HTML/CSS/Tailwind · Git · Docker (basic) · AWS (basic) · CI/CD (basic) · Microservices (basic).

**JD (React GenAI Developer):** ReactJS · **Generative AI / AI** · client communication · architecture validation · code reviews · unit testing · technical risk planning · solution design · QA · SDLC · **OOP · Design Patterns · Automated Testing · Data Analytics.**

### Gap map

| JD requirement | Your standing | Priority |
|---|---|---|
| ReactJS (advanced) | **Strong** — solidify Fiber, concurrent (18/19), perf, testing | Med |
| **Generative AI / LLM / RAG / agents** | **Biggest gap** — likely limited hands-on | **HIGH** |
| Prompt engineering / vector DB / embeddings | Gap | **HIGH** |
| GenAI provider APIs (OpenAI/Azure/Claude/Gemini) | Gap | **HIGH** |
| JavaScript deep (closures/event loop/`this`/async) | Likely OK — sharpen output-prediction | Med |
| **Design Patterns / OOP** | Partial (Laravel MVC helps) — name GoF patterns | **HIGH** |
| **Automated / unit testing** (Jest/RTL) | Gap if "basic" | **HIGH** |
| System design (frontend + AI) | Partial — practice structure | Med-High |
| Data Analytics | Minor for this role | Low |
| Client communication / risk planning / code review | Strong (experience) — package into STAR | Med |
| Microservices / AWS / Docker / CI-CD | Basic — enough; know the concepts | Low-Med |

### Verdict — what to prioritize
1. **GenAI end-to-end (RAG especially)** — this is the differentiator and Infosys's core probe. Build one small RAG project you can demo/talk through.
2. **Design patterns + OOP vocabulary** — Singleton, Factory, Observer, Strategy, HOC/render-props (React), plus SOLID.
3. **Automated testing** — Jest + React Testing Library basics.
4. **React internals + JS output-prediction** — polish existing strength.
5. Package your real experience into **STAR stories** (already strong — just rehearse).

### High vs low priority topics
- **HIGH:** RAG pipeline, fine-tune-vs-RAG, prompt techniques, embeddings/vector DB/chunking, temperature/top_p, agentic basics, React perf/hooks/Redux, Context vs Redux, JS closures/event loop/`this`/async, deep-vs-shallow copy, debounce/throttle, design patterns/SOLID, Jest/RTL, JWT/refresh-token design.
- **LOW:** deep DSA (DP/graphs) unless SP/DSE track, advanced AWS, data analytics/ML math, React 19 bleeding-edge internals.

---

## Step 10 — 7-Day Preparation Roadmap

> ~4–5 focused hours/day. Each day: **Theory · Coding · Revision · Mock · Time · Priority.** Adjust to your interview date; if you have fewer days, do Day 1 (GenAI), Day 3 (React), Day 5 (JS), Day 7 (mock).

### Day 1 — GenAI foundations 🔴 (HIGH)
- **Theory (2h):** `03-genai-questions.md` §1–8 — LLMs, transformers/attention, tokenization, embeddings, vector DBs, chunking, RAG, fine-tuning. Learn the RAG pipeline cold.
- **Coding (1.5h):** sketch/build a minimal RAG (chunk → embed → store → retrieve → prompt). Even pseudocode you can explain.
- **Revision (0.5h):** temperature/top_p, hallucination mitigation, fine-tune-vs-RAG one-liners.
- **Mock (0.5h):** self-answer "walk me through a RAG pipeline" out loud.
- **Priority:** HIGHEST.

### Day 2 — GenAI applied + APIs + agents 🔴 (HIGH)
- **Theory (2h):** §9–15 — guardrails/prompt injection, agents/multi-agent, MCP, LangChain/LangGraph/LlamaIndex, provider APIs, function calling, streaming, evaluation. Skim `06-ai-system-design.md`.
- **Coding (1h):** wire an OpenAI/Azure/Claude call with streaming + error handling + a cost/latency note.
- **Revision (0.5h):** Infosys Topaz / Responsible AI ("Scan, Shield, Steer"); Infosys-reported L1/L2 GenAI questions.
- **Mock (0.5h):** "prevent enterprise data leakage" + "reduce inference cost."
- **Priority:** HIGH.

### Day 3 — React deep dive ⭐ (HIGH)
- **Theory (2h):** `01-react-questions.md` — hooks, useEffect↔lifecycle, Redux + optimization, Context vs Redux, Virtual DOM/reconciliation, Fiber, memoization, error boundaries, perf, React 18/19.
- **Coding (1.5h):** `04-coding-problems.md` §A — counter, fetch-list, debounced search, class→hooks, custom hook.
- **Revision (0.5h):** useMemo/useCallback/React.memo differences; controlled vs uncontrolled.
- **Mock (0.5h):** "how do you optimize a React/Redux app?"

### Day 4 — Frontend system design + testing + patterns (Med-High)
- **Theory (2h):** `05-frontend-system-design.md` (RADIO, JWT/refresh, state at scale, pagination/virtualization, micro-frontends, Web Vitals/INP). Design patterns + SOLID + OOP.
- **Coding (1h):** write a Jest + RTL test; write Singleton/Factory/Observer in JS.
- **Revision (0.5h):** testing pyramid; MFE trade-offs.
- **Mock (0.5h):** "design a news feed / infinite scroll."

### Day 5 — JavaScript mastery ⭐ (HIGH)
- **Theory (1.5h):** `02-javascript-questions.md` — closures, hoisting/TDZ, event loop, promises/async, `this`, prototypes, Map/Set, deep-vs-shallow, currying, modules/ES6, memory/GC.
- **Coding (2h):** polyfills (`bind/call`, `Promise.all`, debounce/throttle, deep clone, memoize) + 10 predict-the-output snippets.
- **Revision (0.5h):** the "5+ sources" priority list.
- **Mock (0.5h):** rapid-fire verbal set aloud.

### Day 6 — Backend/full-stack + behavioral + revision (Med)
- **Theory (1.5h):** REST, HTTP methods/status, auth (JWT/refresh), Node/Express + Laravel talking points, PostgreSQL indexing/N+1, microservices basics, Docker/CI-CD concepts.
- **Behavioral (1.5h):** rehearse all 12 STAR stories in `07-behavioral-star.md`; tailor to your projects.
- **Revision (0.5h):** `09-cheatsheet.md`.
- **Mock (0.5h):** "tell me about a production bug you fixed."

### Day 7 — Full mock + gap-fill (HIGH)
- **Mock (2h):** run the live 90-min mock interview (ask me "start the mock interview") — React → JS → GenAI → coding → system design → behavioral.
- **Gap-fill (1.5h):** revisit whatever the mock exposed.
- **Revision (1h):** entire `09-cheatsheet.md` + `10-faq-ranked.md` ⭐⭐⭐⭐⭐ list.
- **Priority:** HIGH. Sleep well before the interview.

### If you have only 2–3 days
Day 1 (GenAI) → Day 3 (React) → Day 5 (JS) + skim the cheat sheet and FAQ; then a mock.
