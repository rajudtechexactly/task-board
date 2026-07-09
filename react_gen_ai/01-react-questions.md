# STEP 2 — React Interview Questions (Infosys, 2023–2026)

> ⭐ = frequency across 2024–26 sources. Questions tagged **(Infosys-reported)** appeared in real Infosys candidate accounts (GeeksforGeeks, Medium Aug-2025, DEV.to Pune, codetodeploy). Format for high-frequency questions: **Q · Difficulty · Why asked · Ideal answer · Common mistakes · Follow-ups.** Long-tail questions use a compact Q+answer form. Drill the ⭐⭐⭐⭐⭐ set first.

---

## 1. React Basics

### Q1. What is React and why use it? ⭐⭐⭐⭐⭐ *(Infosys-reported)*
- **Difficulty:** Easy
- **Why asked:** Warm-up; checks you can articulate value, not just recite.
- **Ideal answer:** React is a declarative, component-based JS library for building UIs. Key ideas: (1) **declarative** — you describe *what* the UI should look like for a given state and React reconciles the DOM; (2) **component-based** — composable, reusable units; (3) **Virtual DOM** for efficient updates; (4) **unidirectional data flow** for predictability; (5) huge ecosystem (Router, Redux/RTK, Next.js). vs plain JS/jQuery you avoid manual DOM manipulation; vs Angular it's a library (less opinionated) with a gentler core.
- **Common mistakes:** Calling it a "framework"; saying "it's fast because Virtual DOM" without explaining reconciliation.
- **Follow-ups:** Library vs framework? What problem does the Virtual DOM solve?

### Q2. What is JSX and how is it processed? ⭐⭐⭐⭐⭐ *(Infosys-reported)*
- **Difficulty:** Easy
- **Why asked:** Foundational; reveals whether you know the compile step.
- **Ideal answer:** JSX is a syntax extension that looks like HTML but compiles (via Babel) to `React.createElement(type, props, ...children)` calls, which produce plain JS objects (React elements). The browser never sees JSX. It's not required but makes UI declarative and readable. Expressions go in `{}`; `class`→`className`, `for`→`htmlFor`; must return a single root (or Fragment).
- **Common mistakes:** Saying "the browser runs JSX"; forgetting it must have one parent element.
- **Follow-ups:** What does Babel compile JSX to? Why Fragments?

### Q3. Functional vs class components ⭐⭐⭐⭐⭐ *(Infosys-reported)*
- **Difficulty:** Easy
- **Why asked:** Checks you're current (hooks era) and understand the migration.
- **Ideal answer:** Class components use ES6 classes, `this.state`, `this.setState`, and lifecycle methods. Functional components are plain functions that use **Hooks** (`useState`, `useEffect`, etc.) for state and side effects. Functional is the modern default: less boilerplate, easier logic reuse (custom hooks), no `this` confusion, and better with concurrent features. Classes still needed for **error boundaries** (`componentDidCatch`/`getDerivedStateFromError`).
- **Common mistakes:** Saying functional components "can't have state" (pre-hooks thinking).
- **Follow-ups:** When must you still use a class? Convert this class to hooks.

### Q4. Props vs state ⭐⭐⭐⭐⭐ *(Infosys-reported)*
- **Difficulty:** Easy
- **Ideal answer:** **Props** are read-only inputs passed from parent to child (immutable within the child). **State** is component-local, mutable data managed with `useState`/`useReducer`; changing it triggers a re-render. Props flow down; state is owned. "Lifting state up" moves shared state to the closest common ancestor.
- **Common mistakes:** Mutating props; mutating state directly instead of via the setter.
- **Follow-ups:** Can a child change props? How do siblings share state?

### Q5. Keys in lists — why not use the index? ⭐⭐⭐⭐⭐ *(Infosys-reported)*
- **Difficulty:** Easy–Medium
- **Why asked:** Extremely common; distinguishes people who've hit real bugs.
- **Ideal answer:** Keys give list items a stable identity so React's diffing can match elements across renders and avoid re-creating DOM. Use a **stable unique id**. Using the **array index** breaks when the list reorders/inserts/deletes — React reuses the wrong DOM node, causing wrong state in inputs, lost focus, and subtle bugs. Index is only safe for static, never-reordered lists.
- **Common mistakes:** "Index is fine"; using `Math.random()` as key (defeats reconciliation entirely).
- **Follow-ups:** What bug does an index key cause with a controlled input list?

### Q6. How does data flow in React? ⭐⭐⭐ *(Infosys-reported)*
One-way (unidirectional): parent → child via props. Child talks to parent via **callbacks** passed as props. This makes data flow predictable and easier to debug. Siblings share via a lifted parent or Context/store.

### Q7. Synthetic events ⭐⭐⭐⭐ *(Infosys-reported)*
React wraps native events in a cross-browser **SyntheticEvent** with a consistent API. React attaches one delegated listener at the root (React 17+: the root container, not `document`). Benefits: consistency, performance (delegation), pooling (removed in React 17+).

### Q8. HTML5 semantic & void elements ⭐⭐ *(Infosys-reported, Aug 2025)*
Semantic: `<header> <nav> <main> <section> <article> <aside> <footer>` — describe meaning, aid a11y/SEO. Void (self-closing, no children): `<img> <br> <hr> <input> <meta> <link>`. Recent HTML5: `<dialog> <details>/<summary> <datalist> <picture>`.

---

## 2. Hooks

### Q9. What are Hooks? Explain useState & useEffect ⭐⭐⭐⭐⭐ *(Infosys-reported)*
- **Difficulty:** Easy–Medium
- **Why asked:** The core of modern React.
- **Ideal answer:** Hooks let function components use state and lifecycle features. `useState(initial)` returns `[value, setValue]`; calling the setter schedules a re-render (state updates are async/batched — use the functional form `setX(prev => prev+1)` when the new value depends on the old). `useEffect(fn, deps)` runs side effects (data fetch, subscriptions, DOM) *after* render; the dependency array controls when it re-runs; returning a function provides cleanup.
- **Common mistakes:** Reading state immediately after `setState` expecting the new value; missing deps; setting state in render.
- **Follow-ups:** Why functional updater form? What does an empty dep array mean?

### Q10. useEffect and lifecycle methods ⭐⭐⭐⭐⭐ *(Infosys-reported, Aug 2025)*
- **Difficulty:** Medium
- **Why asked:** Directly reported at Infosys ("Explain useEffect with lifecycle method").
- **Ideal answer:** One `useEffect` replaces several class lifecycles depending on deps:
  - `useEffect(fn, [])` → runs once after mount ≈ `componentDidMount`.
  - `useEffect(fn, [a, b])` → after mount + whenever `a`/`b` change ≈ `componentDidUpdate` (conditional).
  - `useEffect(fn)` (no array) → after every render.
  - `return () => {...}` inside → cleanup, runs before the next effect and on unmount ≈ `componentWillUnmount`.
- **Common mistakes:** Thinking it runs before paint (that's `useLayoutEffect`); omitting cleanup for subscriptions/timers → memory leaks.
- **Follow-ups:** How do you replicate `componentWillUnmount`? What runs first, cleanup or the new effect?

### Q11. useEffect dependency array — empty vs none vs with deps ⭐⭐⭐⭐
`[]` = run once after mount. No array = run after every render. `[a,b]` = run when a or b changes (referential comparison via `Object.is`). Missing a used value → stale closures. Objects/functions in deps re-create each render → wrap with `useMemo`/`useCallback` or move inside.

### Q12. Cleanup function & memory leaks ⭐⭐⭐⭐
Return a function from `useEffect` to unsubscribe/clear timers/abort fetches. Runs on unmount and before re-running the effect. Prevents setting state on unmounted components, duplicate listeners, and leaked intervals.

### Q13. useRef ⭐⭐⭐
Returns a mutable `{current}` object that persists across renders **without** causing re-renders. Uses: access DOM nodes (`ref={myRef}`), store mutable values (timer ids, previous values), avoid re-renders for non-visual data.

### Q14. useReducer vs useState ⭐⭐⭐
`useReducer(reducer, initial)` for complex/related state or when next state depends on prior state via actions. Returns `[state, dispatch]`. Preferred over `useState` when you have multiple sub-values or intricate transitions; pairs well with Context for lightweight global state.

### Q15. useContext ⭐⭐⭐
Consumes a Context value without a `<Consumer>`: `const value = useContext(MyContext)`. Avoids prop drilling. Any consumer re-renders when the provider value changes.

### Q16. Rules of Hooks ⭐⭐⭐
(1) Only call hooks at the **top level** — never inside loops, conditions, or nested functions (React relies on stable call order per render). (2) Only call from React function components or custom hooks. Enforced by the ESLint plugin.

### Q17. useMemo vs useCallback ⭐⭐⭐⭐⭐
- **Difficulty:** Medium
- **Ideal answer:** `useMemo(fn, deps)` memoizes a **computed value**; `useCallback(fn, deps)` memoizes a **function reference** (`useCallback(fn, deps)` ≡ `useMemo(() => fn, deps)`). Use them to avoid expensive recomputation or to keep stable references passed to `React.memo` children / effect deps. Don't over-use — memoization has its own cost.
- **Common mistakes:** Wrapping everything; expecting `useCallback` alone to stop child re-renders (child must also be `React.memo`).
- **Follow-ups:** When is `useMemo` NOT worth it?

### Q18. useLayoutEffect vs useEffect ⭐⭐
`useLayoutEffect` fires **synchronously after DOM mutations but before paint** — use for DOM measurements to avoid flicker. `useEffect` runs after paint (non-blocking, default). Overusing `useLayoutEffect` hurts performance.

---

## 3. Lifecycle

### Q19. Class lifecycle methods ⭐⭐⭐⭐ *(Infosys-reported)*
Mounting: `constructor` → `render` → `componentDidMount`. Updating: `render` → `componentDidUpdate`. Unmounting: `componentWillUnmount`. Error: `getDerivedStateFromError`/`componentDidCatch`. Deprecated: `componentWillMount/WillReceiveProps/WillUpdate`.

### Q20. Replicate componentWillUnmount in a function component ⭐⭐⭐ *(Infosys-reported)*
Return a cleanup function from `useEffect(() => { ...; return () => cleanup(); }, [])`. The cleanup runs on unmount. (Reported verbatim at Infosys.)

### Q21. getDerivedStateFromProps / shouldComponentUpdate ⭐⭐
`getDerivedStateFromProps` — rarely needed, syncs state to props before render (static). `shouldComponentUpdate(nextProps, nextState)` — return false to skip re-render (perf); the hooks equivalent is `React.memo`.

---

## 4. Redux

### Q22. What is Redux and how does it work? ⭐⭐⭐⭐⭐ *(Infosys-reported)*
- **Difficulty:** Medium
- **Why asked:** Enterprise apps; Infosys asks it directly.
- **Ideal answer:** Redux is a predictable state container. Single **store** holds global state; UI **dispatches actions** (`{type, payload}`); pure **reducers** `(state, action) => newState` compute the next immutable state; components **subscribe** via selectors (`useSelector`) and dispatch via `useDispatch`. Principles: single source of truth, state is read-only, changes via pure functions. **Redux Toolkit (RTK)** is the modern standard — `createSlice`, `configureStore`, Immer for "mutating" syntax, RTK Query for data fetching.
- **Common mistakes:** Mutating state in reducers (without Immer); putting everything in Redux (server cache belongs in React Query).
- **Follow-ups:** How do you handle async? Redux vs Context?

### Q23. Redux data flow ⭐⭐⭐⭐
UI event → `dispatch(action)` → middleware → reducer(s) produce new state → store notifies subscribers → `useSelector` components re-render. Strictly unidirectional.

### Q24. Middleware — thunk vs saga ⭐⭐⭐⭐
Middleware sits between dispatch and reducer. **redux-thunk** lets action creators return functions for async (simple, most common). **redux-saga** uses generators for complex async flows (cancellation, debouncing, orchestration). RTK ships thunk + RTK Query by default.

### Q25. How would you optimize a Redux app? ⭐⭐⭐⭐ *(Infosys-reported, Aug 2025)*
- **Ideal answer:** Normalize state shape (avoid nesting; `createEntityAdapter`); use **memoized selectors** (Reselect / `createSelector`) so components only re-render on relevant slices; select the minimal data (avoid returning new objects/arrays from selectors); split reducers; use RTK Query for server cache; `React.memo` on connected components; avoid storing derived data.
- **Follow-ups:** Why does a selector returning `{...}` cause extra renders?

### Q26. Redux Toolkit — why over classic Redux? ⭐⭐⭐
Removes boilerplate: `createSlice` auto-generates actions/reducers, Immer allows mutating syntax, `configureStore` wires DevTools + thunk, `createAsyncThunk`/RTK Query for async. Official recommended approach.

### Q27. Managing large/complex state ⭐⭐⭐⭐ *(Infosys-reported)*
Separate **server state** (React Query/RTK Query — caching, revalidation) from **client/UI state** (Redux/Zustand/Context). Normalize entities, colocate local state, use feature slices, memoized selectors.

---

## 5. Context API

### Q28. Context API and use cases ⭐⭐⭐⭐ *(Infosys-reported)*
`createContext` + `<Provider value>` + `useContext`. Good for low-frequency global values: theme, auth user, locale, feature flags. Avoids prop drilling.

### Q29. Context vs Redux ⭐⭐⭐⭐⭐
- **Difficulty:** Medium–Hard
- **Ideal answer:** Context is a **dependency-injection** mechanism (passes a value down), not a state manager — it has no built-in update batching, middleware, devtools, or selector optimization. Every consumer re-renders when the provider value changes. Use Context for small, rarely-changing global data. Use Redux/RTK for large, frequently-updated, cross-cutting state needing devtools, middleware, and fine-grained subscriptions. Many apps: Context for theme/auth + React Query for server data + Zustand/Redux for complex UI state.
- **Common mistakes:** "Context replaces Redux" — ignores re-render/selector concerns.
- **Follow-ups:** How do you stop Context from over-rendering?

### Q30. Prop drilling — how to avoid ⭐⭐⭐⭐
Passing props through many intermediate components that don't use them. Fixes: Context, component composition (`children`/slots), or a state library.

### Q31. Does Context cause re-renders? Optimize it ⭐⭐⭐
Yes — all consumers re-render when the `value` changes (even if a consumer uses only part). Optimize: split into multiple contexts, memoize the `value` object (`useMemo`), or use a selector-based store (Zustand/Redux) for hot state.

### Q32. Sibling communication without Redux ⭐⭐⭐ *(Infosys-reported)*
Lift state to the common parent and pass data down + callbacks up; or use Context; or an event/pub-sub; or a lightweight store.

---

## 6. Performance Optimization

### Q33. Techniques to maximize React performance ⭐⭐⭐⭐⭐ *(Infosys-reported)*
- **Difficulty:** Medium–Hard
- **Ideal answer:** (1) **Memoization** — `React.memo`, `useMemo`, `useCallback` to skip needless work. (2) **Code splitting** — `React.lazy` + `Suspense`, route-based chunks. (3) **List virtualization** — `react-window`/`react-virtualized` for long lists. (4) **Key correctness** to avoid remounts. (5) **Avoid inline object/function props** to memoized children. (6) **Debounce/throttle** expensive handlers. (7) **State colocation** — keep state as local as possible; lift only when needed. (8) Batch updates, use production build, analyze bundle, lazy-load images, use CDN. (9) In React 19, the **React Compiler** auto-memoizes.
- **Common mistakes:** Reaching for `useMemo` before measuring; ignoring re-render sources.
- **Follow-ups:** How do you find what's re-rendering? (React DevTools Profiler.)

### Q34. React.memo ⭐⭐⭐⭐
HOC that memoizes a component — skips re-render if props are shallow-equal. Use for pure presentational components that re-render often with the same props. Pair with `useCallback`/`useMemo` for stable prop references.

### Q35. Prevent unnecessary re-renders ⭐⭐⭐⭐ *(Infosys-reported)*
Identify the cause with the Profiler. Fixes: `React.memo` + stable props, split components, move state down, memoize context value, avoid new object/array literals in JSX, use selectors.

### Q36. Reduce bundle size ⭐⭐⭐ *(Infosys-reported)*
Code splitting + lazy loading, tree-shaking (ES modules), import only what you use (e.g. `lodash-es`/per-method), analyze with `webpack-bundle-analyzer`/`source-map-explorer`, compress (gzip/brotli), dynamic imports, drop heavy deps, `React.lazy` routes.

### Q37. Debounce/throttle in React ⭐⭐⭐ *(Infosys-reported)*
**Debounce** = run after activity stops (search input). **Throttle** = run at most once per interval (scroll/resize). Implement via `lodash.debounce`, or a `useDebounce` custom hook, or `setTimeout` in `useEffect` with cleanup. Keep the debounced function stable (`useMemo`/`useRef`) so it isn't recreated each render.

### Q38. Virtualization / windowing for large lists ⭐⭐⭐ *(Infosys-reported)*
Render only the visible slice of a long list, recycling DOM nodes as you scroll (`react-window`). Combine with cursor pagination/infinite scroll. Bounds DOM size and memory.

---

## 7. Virtual DOM

### Q39. What is the Virtual DOM and how does it work? ⭐⭐⭐⭐⭐ *(Infosys-reported)*
- **Difficulty:** Easy–Medium
- **Ideal answer:** A lightweight in-memory JS representation of the UI tree. On state change React builds a new VDOM tree, **diffs** it against the previous one (reconciliation), computes the minimal set of real-DOM mutations, and **batches** them. Direct DOM manipulation is slow (layout/reflow); batching minimal changes is faster and lets you write declarative code.
- **Common mistakes:** "VDOM is always faster than DOM" — it's about *minimizing/batching* real DOM ops, not magic speed.
- **Follow-ups:** Explain the diffing heuristics; role of keys.

### Q40. Reconciliation & diffing ⭐⭐⭐⭐
React compares trees using heuristics: different element **types** → replace subtree; same type → update props/attributes and recurse; lists compared by **key**. O(n) instead of O(n³) via these assumptions.

### Q41. Virtual DOM vs Real DOM vs Shadow DOM ⭐⭐⭐
Real DOM = actual browser tree (expensive to mutate). Virtual DOM = React's in-memory diffing copy. Shadow DOM = browser encapsulation for Web Components (scoped styles/markup) — unrelated to VDOM.

---

## 8. React Fiber

### Q42. What is React Fiber? ⭐⭐⭐
The reconciliation engine rewritten in React 16. Represents work as a linked-list of "fiber" units that can be **paused, resumed, reprioritized, and aborted**, enabling incremental/interruptible rendering and concurrent features. Two phases: **render/reconcile** (interruptible, no side effects) and **commit** (synchronous DOM mutations).

### Q43. Two phases of Fiber ⭐⭐
Render phase computes changes and can be interrupted; commit phase applies them to the DOM and runs layout effects — always synchronous. This split enables time-slicing and concurrent rendering.

---

## 9. Custom Hooks

### Q44. What is a custom hook and why? ⭐⭐⭐
A function starting with `use` that composes built-in hooks to share **stateful logic** (not markup) between components. Cleaner than HOCs/render props, no wrapper hell.

### Q45. Write a custom hook (useFetch / useDebounce / useLocalStorage) ⭐⭐⭐
```jsx
function useDebounce(value, delay = 500) {
  const [debounced, setDebounced] = useState(value);
  useEffect(() => {
    const id = setTimeout(() => setDebounced(value), delay);
    return () => clearTimeout(id);
  }, [value, delay]);
  return debounced;
}
```
See `04-coding-problems.md` for `useFetch`, custom `useState/useEffect`.

---

## 10. Lazy Loading & Suspense

### Q46. Lazy loading & code splitting ⭐⭐⭐ *(Infosys-reported)*
`const Comp = React.lazy(() => import('./Comp'))` splits the bundle so `Comp` loads on demand; wrap in `<Suspense fallback={<Spinner/>}>`. Route-based splitting is the biggest win. Reduces initial bundle / Time-to-Interactive.

### Q47. Suspense ⭐⭐⭐
Declaratively shows a `fallback` while lazy components (and, in React 18/19, data via compatible libraries and RSC) load. Enables streaming SSR and coordinated loading states.

---

## 11. Memoization

### Q48. Memoization in React ⭐⭐⭐⭐ *(Infosys-reported)*
Caching results to avoid recomputation/re-render: `React.memo` (component), `useMemo` (value), `useCallback` (function). Trade CPU/memory for fewer renders — measure first.

### Q49. React.memo vs useMemo vs useCallback ⭐⭐⭐⭐
`React.memo` = skip component re-render on equal props. `useMemo` = cache a computed value. `useCallback` = cache a function reference. `useCallback` only helps if the child is `React.memo` (or the fn is an effect dep).

### Q50. When NOT to memoize ⭐⭐⭐
Cheap computations, values that change every render, primitive props, or when it adds complexity without a measured win. Memoization isn't free.

---

## 12. Routing

### Q51. React Router — purpose ⭐⭐⭐⭐ *(Infosys-reported)*
Client-side routing for SPAs: map URLs to components without full page reloads. `<BrowserRouter> <Routes> <Route path element>`, `useNavigate`, `useParams`, `<Link>`, nested routes, `<Outlet>`.

### Q52. Protected/nested routes ⭐⭐⭐ *(Infosys-reported)*
Wrap routes in an auth guard component that checks the user and redirects to `/login` (`<Navigate>`) otherwise. Nested routes render children via `<Outlet>`; layout routes share chrome.

### Q53. BrowserRouter vs HashRouter, route params ⭐⭐
BrowserRouter uses the History API (clean URLs, needs server fallback to `index.html`). HashRouter uses `#` (no server config, uglier URLs). Params: `/user/:id` → `useParams().id`.

---

## 13. Forms

### Q54. Handling forms in React ⭐⭐⭐⭐ *(Infosys-reported)*
Controlled inputs bind `value` to state + `onChange`. Manage many fields with one state object or `useReducer`. Validate on change/blur/submit. For complex forms use React Hook Form / Formik (less re-render, built-in validation).

### Q55. Controlled vs uncontrolled ⭐⭐⭐⭐ *(Infosys-reported)*
**Controlled**: React state is the single source of truth (`value` + `onChange`) — predictable, validatable. **Uncontrolled**: the DOM holds the value, read via `ref` (`defaultValue`) — less code, good for simple/file inputs. Prefer controlled for validation.

### Q56. Dynamic/complex forms ⭐⭐⭐ *(Infosys-reported)*
Render fields from a config/state array; add/remove entries by updating the array; validate per-field; use field arrays (RHF) for repeatable groups.

---

## 14. Testing

### Q57. Testing React components ⭐⭐⭐ *(Infosys-reported: "how do you debug/test")*
Jest (runner/assertions) + React Testing Library (render + query by accessible role/text, `userEvent`). Test **behavior**, not implementation. Mock network with MSW. E2E with Cypress/Playwright.

### Q58. Testing an error boundary ⭐⭐
Render a child that throws, assert the fallback UI shows. Wrap with the boundary; use `jest.spyOn(console,'error')` to silence expected logs.

### Q59. Unit vs integration vs snapshot ⭐⭐
Unit = isolated function/component; integration = multiple components together; snapshot = serialize output and diff against a stored snapshot (catch unintended UI changes).

---

## 15. Error Boundaries

### Q60. What are error boundaries? ⭐⭐⭐⭐ *(Infosys-reported)*
- **Difficulty:** Medium
- **Ideal answer:** Class components implementing `static getDerivedStateFromError` (render fallback) and/or `componentDidCatch(error, info)` (log). They catch render/lifecycle errors in their **child tree** and show a fallback instead of crashing the whole app. Place them around risky subtrees (routes, widgets).
- **Common mistakes:** Expecting them to catch event-handler, async, or SSR errors (they don't — use try/catch there).
- **Follow-ups:** Why must they be class components? What do they NOT catch?

### Q61. What error boundaries don't catch ⭐⭐
Event handlers, async code (`setTimeout`/promises), server-side rendering, and errors thrown in the boundary itself. Handle those with try/catch / `.catch`.

---

## 16. Server Components & React 19

### Q62. React Server Components (RSC) ⭐⭐⭐
Components that render on the server, never ship JS to the client, and can fetch data directly (DB/filesystem). Reduce bundle size and enable streaming. Client Components (`"use client"`) handle interactivity. First-class in Next.js App Router; stable in React 19.

### Q63. What's new in React 19? ⭐⭐⭐
Actions + `useActionState`/`useFormStatus` for form/mutation flows, the `use()` hook (read promises/context), stable Server Components & Server Actions, `ref` as a prop (no `forwardRef`), document metadata support, and the **React Compiler** (auto-memoization — fewer manual `useMemo`/`useCallback`).

### Q64. useTransition & useDeferredValue ⭐⭐
Concurrent APIs to keep the UI responsive: `useTransition` marks state updates as non-urgent (show pending state, keep input responsive); `useDeferredValue` defers a fast-changing value so expensive renders don't block typing.

### Q65. Concurrent rendering & automatic batching (React 18) ⭐⭐
React 18 batches multiple state updates (even in promises/timeouts) into one render, and can interrupt/prioritize renders (concurrent features). Opt-in via `createRoot`.

---

## 17. Bonus / patterns (frequently paired at Infosys)

- **Q66. Higher-Order Components (HOC) ⭐⭐⭐⭐ *(Infosys-reported)*** — a function taking a component and returning an enhanced one (`withAuth(Component)`); shares cross-cutting logic. Downsides: wrapper nesting, prop collisions — custom hooks are usually preferred now.
- **Q67. Reusable components ⭐⭐⭐ *(Infosys-reported)*** — composition + `children`/slots, controlled props, sensible defaults, avoid hard-coded logic; extract logic into custom hooks.
- **Q68. Securing a React app (XSS) ⭐⭐ *(Infosys-reported)*** — escape output (React does by default), avoid `dangerouslySetInnerHTML` (sanitize with DOMPurify), use CSP, httpOnly cookies for tokens, validate inputs, HTTPS.
- **Q69. Accessibility ⭐⭐ *(Infosys-reported)*** — semantic HTML, ARIA where needed, keyboard nav, focus management (trap in modals), alt text, color contrast, label form fields.
- **Q70. Conditional rendering ⭐⭐⭐ *(Infosys-reported)*** — `&&`, ternary, early return, or a lookup map; guard against `0 && <X/>` rendering `0`.
- **Q71. "Reuse a React payment feature in a mobile app without rewriting" ⭐⭐ *(Infosys managerial)*** — extract business logic into framework-agnostic modules/hooks; share via a monorepo package; use React Native for UI (or React Native Web / a shared design system); expose a common API layer. Discuss micro-frontend/shared-package strategy.
- **Q72. Challenges faced with React & how you solved them ⭐⭐ *(Infosys-reported)*** — have a real story: e.g. unnecessary re-renders in a dashboard → profiled → memoized selectors + `React.memo` + virtualized the table → cut render time X%.

---

### Highest-yield drill list (do these cold)
Virtual DOM/reconciliation · useEffect↔lifecycle · Redux flow + optimization · Context vs Redux · HOC · useMemo/useCallback/React.memo · controlled vs uncontrolled · keys · error boundaries · lazy loading · performance techniques · custom hooks. These recur across every 2024–26 Infosys source.
