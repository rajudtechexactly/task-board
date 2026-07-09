# STEP 8 — Behavioral Interview (STAR answers)

> **STAR = Situation · Task · Action · Result.** Below are ready-to-adapt answers written for your profile (Senior SWE, ~4–5 yrs: Laravel/PHP, Node/Express, React, PostgreSQL/MySQL/MongoDB, Docker/AWS/CI-CD basics). Swap in your real project names/numbers. Infosys managerial/HR loves ownership, client communication, and how you handle change/pressure. Keep each answer ~60–90 seconds; **always quantify the Result.**

---

## 1. Conflict (with a teammate)
- **S:** On a React dashboard, a senior colleague wanted to keep all state in Redux; I felt server data belonged in React Query.
- **T:** Reach a decision without stalling the sprint.
- **A:** I set up a 30-min spike comparing both on our real "orders" screen — measured re-renders and boilerplate. I presented data, not opinion, and proposed a hybrid: React Query for server cache, Redux for UI state.
- **R:** Team adopted the hybrid; boilerplate dropped noticeably and stale-data bugs stopped. The colleague and I later co-wrote our state-management guideline.

## 2. Leadership / ownership
- **S:** A payments module was slipping and had no clear owner.
- **T:** Get it delivered on time.
- **A:** I volunteered to own it end-to-end — broke it into tasks, set a daily 10-min sync, wrote the API contract first so frontend/backend could work in parallel, and unblocked two juniors with pairing.
- **R:** Shipped on schedule with zero P1 defects in the first month; I was later made module lead.

## 3. Failure / mistake
- **S:** I pushed a migration that locked a large PostgreSQL table during peak hours.
- **T:** Restore service and prevent recurrence.
- **A:** Rolled back immediately, communicated status to stakeholders, then re-did the migration with a non-blocking `CREATE INDEX CONCURRENTLY` approach off-peak. I added a migration checklist and a staging load test to CI.
- **R:** ~20 min downtime avoided going forward; the checklist caught two risky migrations in the next quarter. Lesson: treat schema changes as production events.

## 4. Meeting a tight deadline / pressure
- **S:** Client moved a demo up by a week.
- **T:** Deliver the core flow without burning the team out.
- **A:** I ruthlessly scoped to the must-have path, cut two nice-to-haves (documented for later), parallelized work via a clear API contract, and used feature flags to hide unfinished parts.
- **R:** Demo went out on time; client approved the direction and the deferred items shipped the next sprint.

## 5. Production bug / critical issue
- **S:** Users reported intermittent 500s on checkout.
- **T:** Find and fix under pressure.
- **A:** Reproduced from logs (Sentry), traced to an unhandled promise rejection in an async payment webhook under high concurrency. Added idempotency keys + retry with backoff, wrote a regression test, and deployed via canary.
- **R:** Error rate dropped from ~2% to <0.1%; added alerting so we catch it before users do.

## 6. Team management / mentoring
- **S:** Two junior devs kept struggling with React re-render bugs.
- **T:** Level them up without me becoming a bottleneck.
- **A:** Ran a 45-min session on the Profiler, `React.memo`, and stable props; created a short internal "performance checklist"; did weekly code reviews focused on teaching, not just approving.
- **R:** Their PRs needed far fewer review cycles; one later led a perf refactor that cut a page's render time ~40%.

## 7. Client communication
- **S:** A client kept requesting scope changes mid-sprint.
- **T:** Keep them happy without derailing delivery.
- **A:** I introduced a lightweight change-log: every request logged with an impact estimate; I walked the client through trade-offs ("this pushes X by 2 days") and let them prioritize.
- **R:** Fewer surprise slippages, higher trust; the client praised the transparency in the retro.

## 8. Learning a new technology (great GenAI story)
- **S:** My team needed a document-Q&A feature but none of us had built with LLMs.
- **T:** Deliver a working RAG POC in two weeks.
- **A:** I self-studied embeddings/RAG, built a pipeline (chunk → embed → vector store → retrieve → grounded generation with citations), and validated retrieval quality before wiring the UI. I documented cost/latency trade-offs for the team.
- **R:** POC answered ~85% of test questions with sources; it became the basis for a client pitch. (Directly relevant to this role.)

## 9. Code review (giving/receiving)
- **S:** A PR introduced a shared mutable module-level cache (memory-leak risk).
- **T:** Get it fixed without discouraging the author.
- **A:** I commented with the *why* (unbounded growth, cross-request leakage), suggested a WeakMap/bounded cache, and paired for 15 min. When I receive tough reviews, I assume good intent and ask for the reasoning.
- **R:** Fix landed same day; we added a lint rule + review guideline for shared state.

## 10. Performance improvement / optimization
- **S:** A React list view with 5k rows froze on scroll.
- **T:** Make it smooth.
- **A:** Profiled it, memoized row components + selectors, virtualized with `react-window`, and debounced the filter input.
- **R:** Scroll jank gone; render time dropped ~40% and time-to-interactive improved noticeably.

## 11. Handling ambiguity / incomplete requirements
- **S:** A feature request said only "add reporting."
- **T:** Ship something useful without over-building.
- **A:** I asked 3 clarifying questions, built a thin vertical slice (one report end-to-end), demoed early, and iterated on feedback rather than guessing.
- **R:** Avoided weeks of wasted work; the slice matched what they actually needed.

## 12. Technical risk planning
- **S:** We planned to move a monolith feature to a microservice.
- **T:** De-risk the migration.
- **A:** I wrote a risk register (data consistency, rollback, latency), used the strangler-fig pattern, shadow-traffic tested, and kept a feature-flag kill switch.
- **R:** Migrated with zero customer-visible incidents; the risk register became our template.

---

## HR / fitment quick hits
- **Why Infosys?** Scale of enterprise GenAI work (Topaz), client exposure, structured growth, and the chance to combine my React + backend strengths with GenAI.
- **Why leave current role?** Growth toward GenAI/architecture and larger-scale problems (frame positively — never trash the employer).
- **Strengths:** full-stack range (React + Node/Laravel + DB), ownership, fast learner (RAG example).
- **Weakness:** tendency to over-optimize early — I now timebox and measure first. (Show self-awareness + a fix.)
- **5-year plan:** grow into a solution architect / GenAI lead.
- **Notice period / CTC:** answer honestly; know your number and the fixed/variable split (see `00-interview-process.md`).

## Delivery tips
Quantify results · own mistakes without blaming · show communication + trade-off thinking · keep it concise · have 2–3 flexible stories you can map to many prompts.
