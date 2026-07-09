# STEP 6 — Frontend / React System Design

> Answer with the **RADIO** framework: **R**equirements → **A**rchitecture/high-level → **D**ata model → **I**nterface/API → **O**ptimizations & deep-dive. Always address a11y, security, performance, and cost explicitly. Infosys leans practical (React fundamentals + a design discussion) rather than whiteboard-heavy, but senior/enterprise roles get the topics below.

---

## 1. Frontend architecture & folder structure
- Separate by **feature**, not by file-type: `features/auth`, `features/cart`, each with its own components/hooks/api/state. Shared code in `shared/` or `common/`.
- **Feature-Sliced Design (FSD)** is the trending 2025 pattern (layers: app → pages → widgets → features → entities → shared).
- Layer boundaries: **UI / presentation** vs **business logic (hooks/services)** vs **data (api/store)**. *"Architecture is about boundaries, not folders."*
- Keep components dumb; put logic in custom hooks; centralize API calls in a service layer.

## 2. State management at scale
- **Separate server state from UI state.** Server state (async, cacheable, shared) → **React Query / TanStack Query / RTK Query / SWR** (caching, dedup, background refetch, retries). Global UI state (theme, modal, wizard) → **Zustand / Jotai / Redux / Context**.
- Use **selectors** to scope re-renders. Colocate local state; lift only when shared.
- Don't dump server responses into Redux — let the query cache own them.

## 3. Caching & data fetching
- Cache keys per query; **stale-while-revalidate** (serve cache, refetch in background); freshness windows (`staleTime`/`cacheTime`).
- Avoid request **waterfalls** (parallelize / prefetch on hover/route). **Optimistic updates** with rollback on error. Dedup in-flight requests.

## 4. Pagination & infinite scroll
- **Cursor-based** pagination (not offset) for feeds/chat — stable under inserts. `useInfiniteQuery` + **IntersectionObserver** sentinel to load more.
- **Virtualize** long lists (`react-window`) and drop off-screen pages to bound memory. Dedupe items, prefetch next page.

## 5. WebSockets / real-time
- A `WebSocketProvider` (Context) owns one connection; push updates into the query cache (`queryClient.setQueryData`).
- Handle **reconnection with backoff**, message ordering/sequence numbers, heartbeats, optimistic send + ack, and offline queueing. Prompt: "Design a web chat app."

## 6. Authentication & authorization — JWT + refresh tokens ⭐ (very common)
- **Access token in memory** (short-lived, e.g. 15 min); **refresh token in an httpOnly + Secure + SameSite cookie** (not localStorage → XSS-safe).
- **Axios interceptors** attach the access token and, on **401**, call `/refresh` to silently rotate, then retry the original request; `withCredentials:true` for the cookie.
- **Token rotation** (new refresh each use), logout invalidation, and **RBAC/ABAC** for authorization (route guards + server checks — never trust the client).
- Discuss the trade-off: localStorage → XSS risk; httpOnly cookie → CSRF risk (mitigate with SameSite + CSRF token).

## 7. Error handling & API retry
- **Error boundaries** isolate component crashes → fallback UI. **Retry with exponential backoff + jitter** for network/timeout/5xx; **don't retry** 4xx/business errors.
- Graceful degradation, skeletons, offline cache, user-friendly messages, and centralized error logging (Sentry).

## 8. Code splitting & performance (Web Vitals)
- Route- and component-level `React.lazy` + `Suspense`; dynamic `import()`; tree-shaking; memoization; virtualization; image optimization; CDN; preconnect/preload.
- **Core Web Vitals: LCP, INP (replaced FID in March 2024), CLS.** Mentioning FID as current signals you're outdated — say **INP**.
- Measure with Lighthouse + React DevTools Profiler; ship the production build.

## 9. Micro frontends ⭐ (senior/enterprise)
- **Module Federation** (Webpack/Vite) is the de-facto standard: independent build/deploy per team, runtime remote loading, shared singleton deps (React), a shared design system.
- Trade-offs: version skew, bundle duplication, cross-MFE communication (events/shared store), and governance overhead. Use when multiple teams own parts of one app; avoid for small apps.

## 10. CI/CD & deployment
- Build pipeline → preview deploys per PR → automated tests/lint → **canary / blue-green** rollout → CDN + cache invalidation → feature flags for safe releases and rollback. Environment config via env vars.

## 11. Testing strategy
- **Pyramid:** many unit (Jest + RTL), fewer integration, few E2E (Cypress/Playwright). Test **behavior** (query by role/text), not implementation. Mock network with **MSW**. Add visual regression for design-critical UIs.

## 12. Accessibility (on the rubric)
- Semantic HTML, ARIA where needed, full **keyboard navigation**, **focus management/trap in modals**, screen-reader labels, color contrast, `alt` text. Frame it architecturally: *"many a11y issues are architectural."*

## 13. React 18/19 in design answers
- Concurrent rendering, `Suspense` for data + streaming SSR, **Server Components** (less client JS), `useTransition`/`useDeferredValue` for responsiveness, React Compiler auto-memoization.

---

## Worked mini-example — "Design a scalable news feed"
- **R:** infinite scroll, likes/comments, real-time, offline, a11y, millions of users.
- **A:** feature-sliced app; `FeedPage` → virtualized list of `PostCard`; `WebSocketProvider` for live updates; service layer + React Query for data.
- **D:** normalized posts by id; cursor cursors per feed; optimistic like state.
- **I:** `GET /feed?cursor=`, `POST /posts/:id/like`, WS `post.updated`.
- **O:** cursor pagination + IntersectionObserver + `react-window`; image lazy-load + CDN; optimistic likes with rollback; code-split routes; error boundaries + backoff; INP/LCP budgets; keyboard + SR support.

## Reported Infosys prompts
- Handle API requests in frontend code · lazy-loading & code splitting · debounce the app · data flow between components · build+render a component · fetch child→parent with hooks · class lifecycle + `componentWillUnmount` cleanup · **managerial:** "reuse React web payment feature in a mobile app without rewriting" (shared logic/hooks + React Native/RN Web + micro-frontend thinking) · "client requests a last-minute change during UAT — how do you handle it?"
