# TS Walk-in Drive — Senior Node.js + React.js Developer
## Complete Interview Preparation Guide

**Candidate:** Raju — Senior Software Engineer (4 yrs)
**Role:** Senior Node.js + React.js Developer
**Drive date:** 4th July 2026
**Prepared:** 3rd July 2026

> **How to use this guide tonight:** Don't try to read everything. Do this in order:
> 1. Skim the **Interview Format & Strategy** section (5 min) so you know what's coming.
> 2. Read every **High** probability question out loud and say the answer in your own words.
> 3. Practice the **Coding Round** problems on paper/whiteboard — TS often makes you write code without an IDE.
> 4. Rehearse the **HR answers** so they sound natural, not memorized.
> 5. Do the **60-minute Mock Interview** at the end as a dress rehearsal.
>
> Each question is tagged with a **Probability (Low/Medium/High)** of appearing in a TS drive, based on repeatedly-reported interview experiences (Glassdoor, AmbitionBox, GeeksforGeeks, Reddit, InterviewBit).

---

## Table of Contents

1. [TS Walk-in Interview Format & Strategy](#format)
2. [Node.js](#nodejs)
3. [Express.js](#expressjs)
4. [React.js](#reactjs)
5. [MongoDB](#mongodb)
6. [PostgreSQL](#postgresql)
7. [MySQL](#mysql)
8. [Senior-Level: System Design, Scalability & Production](#senior)
9. [Coding Round](#coding)
10. [HR + Managerial Round](#hr)
11. [60-Minute Mock Interview](#mock)
12. [Final Night-Before Checklist](#checklist)

---

## 🔥 Highest-Probability Topics — Study These First

These **44 questions are rated `🔥 High`** — they appeared repeatedly across TS interview experiences. If you only have limited time, master these. Every `🔥 High` rating is also flagged inline next to its question so they stand out as you scroll. **⭐ / ⭐⭐** = most-reported within this list (nail these absolutely).

**Node.js**
- ⭐ Q6 — Event loop & its phases *(most-asked Node question)*
- Q7 — Ordering: nextTick vs Promise vs setImmediate vs setTimeout
- Q8 — Callbacks vs Promises vs async/await; callback hell
- Q1 — Node single-threaded & where it fits • Q12 — libuv & thread pool
- Q2 — sync vs async / blocking vs non-blocking • Q3 — package.json / lock
- Q17 — Scenario: debugging a production latency spike

**Express.js**
- ⭐ Q22 — Middleware & `next()` *(very frequently asked)*
- ⭐ Q25 — JWT auth & the three token parts
- ⭐ Q28 — Central error handling • ⭐ Q30 — Securing a Node/Express API

**React.js**
- ⭐⭐ Q37 — `useEffect` dependency array (no array / empty / with deps)
- ⭐⭐ Q38 — `useMemo` vs `useCallback` (with example)
- ⭐⭐ Q44 — Diagnosing & fixing slow re-renders
- ⭐ Q34 — Virtual DOM • ⭐ Q33 — state vs props • ⭐ Q43 — Redux flow
- Q32 — What is React / JSX

**Databases (Mongo / SQL / Postgres / MySQL)**
- ⭐⭐ Q58 — 2nd → Nth highest salary query *(THE most-reported TS SQL query)*
- ⭐ Q51 — Why MongoDB over relational • ⭐ Q57 — SQL join types
- ⭐ Q59 — Indexes (clustered vs non-clustered) • ⭐ Q60 — Optimize a slow query
- ⭐ Q68 — Normalization 1NF/2NF/3NF • ⭐ Q66 — DELETE vs TRUNCATE vs DROP • ⭐ Q67 — WHERE vs HAVING

**Senior / System Design**
- ⭐ Q71 — REST API design • ⭐ Q72 — Scaling Node (horizontal/vertical + caching)
- ⭐ Q76 — Production incident debugging walkthrough

**Coding (be ready to write on paper)**
- ⭐ Q83 — Two Sum (O(n)) • ⭐ Q85 — Reverse string/sentence • ⭐ Q86 — Palindrome
- Q79 — Closures (var vs let) • Q80 — this/hoisting/coercion traps • Q95 — Customers with no orders (LEFT JOIN)

**HR / Managerial**
- ⭐ Q98 — Tell me about yourself • ⭐ Q99 — Explain your project architecture
- ⭐ Q100 — Biggest production issue (STAR) • ⭐ Q101 — Why leaving • ⭐ Q102 — Why TS
- ⭐ Q106 — Salary expectations • Q105 — Notice period/relocation • Q107 — Rapid-fire HR

> **The absolute top 10 (if you have one hour):** Q6, Q37, Q38, Q44, Q58, Q22, Q25, Q34, Q99, Q100.

---
<a name="format"></a>
## 1. TS Walk-in Interview Format & Strategy

### Typical structure for an experienced (3–5 yr) walk-in drive
Based on repeatedly reported experiences (AmbitionBox, Glassdoor, Reddit r/developersIndia), a TS walk-in for experienced full-stack developers usually runs **2–3 rounds in a single day**:

| Round | Name | Duration | What it covers |
|-------|------|----------|----------------|
| 1 | **Technical Round 1** | 30–45 min | Core JS/Node/React fundamentals, your projects, live coding on paper or a shared editor. This is the deepest technical filter. |
| 2 | **Technical Round 2 / Managerial (TR)** | 30–45 min | Deeper system design, architecture of *your* project, scalability, "why did you choose X", production debugging, some managerial/behavioral. |
| 3 | **HR Round** | 15–20 min | Fitment, notice period, salary, relocation, background verification formalities. |

> Note: For walk-ins, rounds 1 and 2 are sometimes merged, and shortlisted candidates are often given an offer/feedback the same day. Panels are usually **1–2 interviewers per round**.

### What TS interviewers actually optimize for
- **Fundamentals over frameworks.** They test *why* things work (event loop, closures, virtual DOM), not just *how* to use them.
- **Your own project.** Expect 10–15 minutes drilling into a project on your resume: architecture, your specific contribution, hard bugs, why you made each choice. **Know your resume cold.**
- **Communication & clarity.** They value candidates who explain trade-offs calmly. TS is a services company — client-facing clarity matters.
- **Honesty.** Saying "I haven't used that in production, but here's my understanding…" scores better than bluffing. Interviewers probe follow-ups and catch bluffs fast.

### Strategy tips
1. **Structure every answer:** definition → how it works → small example → trade-off/when to use. This one habit makes you sound senior.
2. **Lead with the headline, then elaborate.** Don't ramble toward the point.
3. **Tie answers to your experience** ("In my project we used X because…"). It converts theory into credibility.
4. **On coding: think out loud.** State the brute force, then optimize. Mention time/space complexity unprompted.
5. **It's okay to pause.** "Let me think for a second" is fine. Silence beats a wrong confident answer.
6. **Ask one clarifying question** on design/coding problems before diving in — it signals seniority.

### Documents to carry (walk-in logistics)
Updated resume (2–3 copies), photo ID, passport-size photos, all education & experience certificates, latest 3 months' payslips, releasing/relieving letter or resignation proof if available. Reach the venue early — walk-ins have long queues.

---
<a name="nodejs"></a>
## 2. Node.js  *(Highest Priority)*

### — Basic —

---
**Q1. What is Node.js and why is it single-threaded? Where is it a good/bad fit?**

**Answer:** Node.js is a runtime that lets you run JavaScript outside the browser, built on Chrome's V8 engine. It uses an **event-driven, non-blocking I/O model**. The JavaScript execution itself runs on a **single main thread**, but I/O operations (file, network, DB) are offloaded to the system / libuv's thread pool and handled asynchronously via callbacks. This lets one thread handle thousands of concurrent connections efficiently.

**Good fit:** I/O-heavy, real-time apps — REST/GraphQL APIs, chat, streaming, microservices, dashboards.
**Bad fit:** CPU-heavy work (video encoding, heavy computation) — it blocks the single thread and stalls all other requests.

**Explanation:** "Single-threaded" refers to *your JS code* running on one call stack; concurrency comes from the event loop + libuv delegating I/O. This is why Node scales for I/O but chokes on CPU-bound tasks.

**Possible Follow-ups:** How do you handle CPU-bound work in Node? (worker_threads / child_process / offload to a queue). Is Node *truly* single-threaded? (No — libuv has a thread pool, default 4 threads.)
**Difficulty:** Basic • **Probability: 🔥 High**

---
**Q2. What is the difference between synchronous and asynchronous / blocking and non-blocking code?**

**Answer:** **Blocking (synchronous)** code halts execution until the operation completes — the next line waits (e.g. `fs.readFileSync`). **Non-blocking (asynchronous)** code initiates the operation and continues; you're notified later via a callback, promise, or `await` (e.g. `fs.readFile`). Node favors non-blocking so the single thread is never idle waiting on I/O.

**Explanation:** In a server handling many requests, one blocking call (like a sync file read) freezes *every* concurrent user. Non-blocking I/O keeps the event loop free to serve others.

**Possible Follow-ups:** Give an example where a sync method is acceptable. (Startup/config reads before the server accepts traffic.)
**Difficulty:** Basic • **Probability: 🔥 High**

---
**Q3. What is `package.json`? Difference between `dependencies` and `devDependencies`? What does `package-lock.json` do?**

**Answer:** `package.json` is the project manifest — metadata, scripts, and dependency declarations. **`dependencies`** are needed at runtime in production (express, mongoose). **`devDependencies`** are only needed during development/build (nodemon, jest, eslint) and are skipped with `npm install --production`. **`package-lock.json`** locks the exact resolved version of every dependency (and its transitive tree) so installs are reproducible across machines.

**Possible Follow-ups:** What does the `^` vs `~` in a version mean? (`^1.2.3` allows minor/patch up to <2.0.0; `~1.2.3` allows patch only up to <1.3.0.) Difference between `npm install` and `npm ci`? (`npm ci` does a clean, lockfile-exact install — used in CI.)
**Difficulty:** Basic • **Probability: 🔥 High**

---
**Q4. What are modules in Node? Difference between CommonJS and ES Modules?**

**Answer:** A module is a self-contained file with its own scope. **CommonJS** (Node's traditional system) uses `require()` and `module.exports`; it loads **synchronously** and resolves at runtime. **ES Modules (ESM)** use `import`/`export`, are the JS standard, support **static analysis / tree-shaking**, and load asynchronously. You enable ESM via `"type": "module"` in package.json or the `.mjs` extension.

**Explanation:** CJS `require` is dynamic (you can call it conditionally); ESM `import` is hoisted and static, which enables better bundler optimization.

**Possible Follow-ups:** Can you mix them? (Yes, with care — you can `import` a CJS module, but named exports may need default-import interop.) What is `module.exports` vs `exports`? (`exports` is just a reference to `module.exports`; reassigning `exports` breaks the link.)
**Difficulty:** Basic • **Probability: Medium**

---
**Q5. What is npm? What is the difference between global and local packages?**

**Answer:** npm is Node's package manager and registry. **Local** packages install into the project's `node_modules` and are used by that project (via require/import). **Global** packages (`npm i -g`) install system-wide and are meant for CLI tools you run in the terminal (nodemon, pm2, create-react-app). Best practice: keep project dependencies local for reproducibility; only install CLIs globally.

**Possible Follow-ups:** What is `npx`? (Runs a package binary without installing it globally.)
**Difficulty:** Basic • **Probability: Medium**

---
### — Intermediate —

---
**Q6. Explain the Node.js Event Loop and its phases. ⭐ (Most-asked Node question)**

**Answer:** The event loop is the mechanism that lets single-threaded Node perform non-blocking I/O by offloading operations and processing their callbacks in phases. libuv runs the loop; each full cycle passes through these phases in order:

1. **Timers** — executes `setTimeout` / `setInterval` callbacks whose time has elapsed.
2. **Pending callbacks** — executes some deferred system-level callbacks (e.g. certain TCP errors).
3. **Idle/prepare** — internal use.
4. **Poll** — retrieves new I/O events and executes their callbacks (the main phase where most I/O callbacks run); may block here waiting for I/O.
5. **Check** — executes `setImmediate` callbacks.
6. **Close callbacks** — executes close events (e.g. `socket.on('close')`).

**Between every phase (and between each callback)**, Node drains two microtask queues: **`process.nextTick`** callbacks first, then **Promise** (`.then`/`await`) callbacks. Microtasks always run before the loop moves on — which is why they can starve the loop if abused.

**Explanation:** Understanding the phases explains ordering puzzles and why a heavy synchronous callback blocks everything.

**Possible Follow-ups:** See Q7 (nextTick vs setImmediate). What happens if a callback runs an infinite loop? (Blocks the entire event loop — no other request is served.)
**Difficulty:** Intermediate • **Probability: 🔥 High**

---
**Q7. Output ordering: `process.nextTick` vs `Promise.then` vs `setImmediate` vs `setTimeout`.**

**Answer:** Priority order within a tick: **`process.nextTick`** (highest) → **Promise microtasks** → then macrotasks. Among macrotasks, `setTimeout(…,0)` (timers phase) generally runs before `setImmediate` (check phase) when called from the main module, though that specific ordering is non-deterministic outside an I/O cycle. Inside an I/O callback, **`setImmediate` always fires before `setTimeout`**.

```js
console.log('1: start');
setTimeout(() => console.log('2: setTimeout'), 0);
setImmediate(() => console.log('3: setImmediate'));
Promise.resolve().then(() => console.log('4: promise'));
process.nextTick(() => console.log('5: nextTick'));
console.log('6: end');
// Output: 1, 6, 5, 4, 2, 3  (sync first, then nextTick, then promise, then timers/immediate)
```

**Explanation:** `nextTick` and promises are **microtasks** drained before the loop continues; `setTimeout`/`setImmediate` are **macrotasks** tied to loop phases.

**Possible Follow-ups:** Why can overusing `process.nextTick` be dangerous? (It can starve the I/O/poll phase — recursive nextTick never lets the loop advance.)
**Difficulty:** Intermediate/Advanced • **Probability: 🔥 High**

---
**Q8. Callbacks vs Promises vs async/await. What is callback hell and how do you avoid it?**

**Answer:** All three handle asynchronous results.
- **Callbacks:** a function passed to run on completion. Nesting many leads to **"callback hell"** — deeply indented, hard-to-read, hard-to-error-handle "pyramid of doom."
- **Promises:** an object representing a future value (`pending → fulfilled/rejected`). Chain with `.then()`/`.catch()`, flattening nesting.
- **async/await:** syntactic sugar over promises — write async code that reads synchronously; use `try/catch` for errors.

Avoid callback hell by using promises/async-await, named functions, and modularization.

```js
// async/await
async function getUser(id) {
  try {
    const user = await db.findUser(id);
    const orders = await db.findOrders(user.id);
    return { user, orders };
  } catch (err) {
    logger.error(err);
    throw err;
  }
}
```

**Possible Follow-ups:** Difference between `Promise.all`, `allSettled`, `race`, `any`? (all = fail-fast on first reject; allSettled = waits for all, never rejects; race = first to settle; any = first to fulfill.) How do you run async tasks in parallel vs sequence with await? (Sequence: await one by one. Parallel: `await Promise.all([...])`.)
**Difficulty:** Intermediate • **Probability: 🔥 High**

---
**Q9. What are Streams in Node.js? What are the types and why use them?**

**Answer:** Streams process data in **chunks** rather than loading it all into memory. Four types: **Readable** (fs.createReadStream), **Writable** (fs.createWriteStream), **Duplex** (both — a TCP socket), and **Transform** (modify while passing through — gzip/zlib). They're memory-efficient and enable processing to start before all data arrives.

```js
// Copy a huge file without loading it fully into memory
fs.createReadStream('big.csv')
  .pipe(zlib.createGzip())      // Transform
  .pipe(fs.createWriteStream('big.csv.gz'));
```

**Explanation:** Reading a 2 GB file with `readFile` buffers 2 GB in RAM; a stream reads ~64 KB chunks. `.pipe()` also handles **backpressure** automatically — slowing the source if the destination can't keep up.

**Possible Follow-ups:** What is backpressure? (When a writable can't consume as fast as the readable produces; pipe pauses the source.) What are the flowing vs paused modes of a readable stream?
**Difficulty:** Intermediate/Advanced • **Probability: Medium**

---
**Q10. What is the Buffer class and when do you use it?**

**Answer:** A `Buffer` is a fixed-length chunk of **raw binary data** outside the V8 heap. Node uses it for binary streams — files, TCP, image/crypto data — since JS strings can't natively represent binary. You get Buffers from streams, file reads, and network sockets.

**Possible Follow-ups:** Difference between Buffer and a normal array? (Buffer is raw bytes, fixed size, memory-efficient for binary.)
**Difficulty:** Intermediate • **Probability: Low**

---
**Q11. What are global objects in Node? (`__dirname`, `__filename`, `process`, `global`)**

**Answer:** Objects available in every module without `require`. **`process`** — info & control over the current process (env vars via `process.env`, `argv`, `process.exit()`, event hooks). **`__dirname`/`__filename`** — absolute path of the current directory/file (CJS only). **`global`** — the global namespace (like `window` in browsers). **`Buffer`**, `setTimeout`, `setImmediate` are also global.

**Possible Follow-ups:** How do you read environment variables? (`process.env.VAR`, typically loaded with `dotenv`.) Why avoid putting things on `global`?
**Difficulty:** Basic/Intermediate • **Probability: Medium**

---
### — Advanced —

---
**Q12. How does Node handle concurrency if it's single-threaded? Explain libuv and the thread pool.**

**Answer:** JS runs on one thread, but concurrency comes from **libuv**, the C library underneath Node. libuv provides the event loop and a **thread pool (default 4 threads, tunable via `UV_THREADPOOL_SIZE`)**. Async operations that the OS can't do non-blocking natively — file system ops, DNS lookups, crypto (`pbkdf2`), zlib compression — are handed to this thread pool. Network I/O uses the OS's native async mechanisms (epoll/kqueue/IOCP) directly, not the pool. Completed operations push their callbacks back onto the event loop.

**Explanation:** This is the key senior insight: "single-threaded" is about *JS execution*, not the whole runtime. CPU-bound JS still blocks — for that you need `worker_threads`.

**Possible Follow-ups:** What is `worker_threads` and when do you use it? (True JS threads for CPU-bound work, sharing memory via SharedArrayBuffer.) Difference between `worker_threads` and `cluster`?
**Difficulty:** Advanced • **Probability: 🔥 High**

---
**Q13. What is the `cluster` module? How do you scale Node across CPU cores?**

**Answer:** A single Node process uses one core. The **`cluster`** module forks multiple worker processes (typically one per CPU core) that **share the same server port** — the master distributes incoming connections among them (round-robin). This scales a Node app across all cores. In production, **PM2** is commonly used to manage clustering, restarts, and zero-downtime reloads without writing cluster code manually.

```js
const cluster = require('cluster');
const os = require('os');
if (cluster.isPrimary) {
  os.cpus().forEach(() => cluster.fork());
} else {
  require('./server'); // each worker runs the app
}
```

**Explanation:** Workers are separate processes with separate memory — so shared state (sessions, in-memory cache) must move to Redis/DB.

**Possible Follow-ups:** cluster vs worker_threads? (cluster = multiple processes for I/O scaling; worker_threads = threads in one process for CPU tasks.) How do you keep sessions consistent across workers? (External store like Redis.)
**Difficulty:** Advanced • **Probability: Medium/High**

---
**Q14. How do you handle CPU-intensive tasks without blocking the event loop?**

**Answer:** Options, in order of preference:
1. **`worker_threads`** — run the heavy computation on a separate thread; communicate via message passing.
2. **`child_process` / `fork`** — spawn a separate process for the task.
3. **Offload to a job queue** (Bull/BullMQ + Redis) — the API stays responsive; a separate worker processes jobs.
4. **Break the work into chunks** with `setImmediate` so the loop can breathe between chunks.
5. **Move it out of Node entirely** — a dedicated service in Go/Rust/Python, or a managed service.

**Explanation:** Any long synchronous computation on the main thread blocks *all* requests. The senior answer is to get it off the event loop.

**Possible Follow-ups:** How would you architect image/video processing in a Node app? (Upload → enqueue job → worker processes → notify.)
**Difficulty:** Advanced • **Probability: Medium**

---
**Q15. How do you handle errors globally in Node? What are `uncaughtException` and `unhandledRejection`?**

**Answer:** Layered approach:
- Wrap async code in `try/catch`; handle promise rejections with `.catch` or try/catch around `await`.
- In Express, use a centralized **error-handling middleware** (4-arg signature).
- As a **last-resort safety net**, listen to `process.on('uncaughtException')` and `process.on('unhandledRejection')` — **log the error and gracefully shut down/restart** (via PM2). Do NOT keep the process running after an uncaughtException; the app may be in a corrupt state.

```js
process.on('unhandledRejection', (reason) => {
  logger.error('Unhandled Rejection', reason);
});
process.on('uncaughtException', (err) => {
  logger.error('Uncaught Exception', err);
  process.exit(1); // let PM2/orchestrator restart cleanly
});
```

**Possible Follow-ups:** Why should you exit on uncaughtException? What's a graceful shutdown? (Stop accepting new requests, finish in-flight ones, close DB connections, then exit.)
**Difficulty:** Advanced • **Probability: Medium/High**

---
**Q16. What is the difference between `spawn`, `exec`, `execFile`, and `fork` in `child_process`?**

**Answer:** All create child processes. **`spawn`** — streams stdout/stderr, best for large output / long-running commands, no shell by default. **`exec`** — buffers the entire output and passes it to a callback, runs in a shell (good for short commands, but buffer-limited). **`execFile`** — like exec but runs a file directly without a shell (safer, no shell-injection). **`fork`** — a special case of spawn for launching **another Node script** with an IPC channel for message passing between parent and child.

**Possible Follow-ups:** Which is safest against command injection? (`execFile`/`spawn` without `shell:true` and with arg arrays.)
**Difficulty:** Advanced • **Probability: Low/Medium**

---
### — Scenario-based —

---
**Q17. Scenario: Your Node API's response times suddenly spiked in production. How do you debug it?**

**Answer:** Systematic approach:
1. **Check metrics/APM** (New Relic, Datadog, or PM2 metrics) — which endpoints, when did it start, correlate with a deploy.
2. **Event loop lag** — measure with `perf_hooks` / `event-loop-lag`. High lag = something blocking the loop (a sync call, heavy JSON, a tight loop).
3. **Database** — slow queries? Missing index? Connection pool exhausted? Check DB slow-query logs.
4. **Memory** — is it a memory leak causing GC thrash? Check heap growth, take heap snapshots.
5. **External dependencies** — a slow third-party API/downstream service without a timeout.
6. **Traffic** — a spike, an N+1 query pattern, or a hot loop.
7. **Reproduce & profile** with `node --prof` or clinic.js (`clinic doctor`).

**Explanation:** This shows a structured production-debugging mindset — exactly what "senior" means to TS.

**Possible Follow-ups:** How do you detect a memory leak? What's an N+1 query and how do you fix it? (Batch/eager-load — `populate`/`JOIN`/`IN` instead of a query per item.)
**Difficulty:** Scenario • **Probability: 🔥 High**

---
**Q18. Scenario: How do you prevent a slow/failing downstream service from taking down your Node API?**

**Answer:** Apply resilience patterns:
- **Timeouts** on every external call (never wait indefinitely).
- **Retries with exponential backoff + jitter** for transient failures (bounded).
- **Circuit breaker** (e.g. `opossum`) — after N failures, "open" the circuit and fail fast instead of piling up requests.
- **Bulkheads / connection limits** so one dependency can't exhaust all resources.
- **Graceful degradation / fallback** — serve cached or default data when the dependency is down.

**Possible Follow-ups:** Explain the circuit breaker states. (Closed → Open → Half-open.)
**Difficulty:** Scenario/Advanced • **Probability: Medium**

---
**Q19. Scenario: You need to handle 10,000 concurrent requests. How does Node cope, and what do you tune?**

**Answer:** Node handles high concurrency well for I/O-bound work because of the event loop. To scale: **cluster/PM2** across all cores, put it behind a **load balancer (Nginx)**, use **connection pooling** for the DB, add **caching (Redis)** for hot reads, keep handlers non-blocking (no sync/CPU work on the main thread), tune `UV_THREADPOOL_SIZE` if doing lots of crypto/fs, and scale **horizontally** (more instances) behind the LB. Make the app **stateless** so any instance can serve any request.

**Possible Follow-ups:** What makes an app horizontally scalable? (Statelessness — externalize sessions/cache.)
**Difficulty:** Scenario • **Probability: Medium/High**

---
### — Coding Questions (Node/JS) —
*(Full JS/DSA coding problems are in [Section 9](#coding). These are Node-flavored.)*

---
**Q20. Write a function to read a file asynchronously and handle errors (callback + promise version).**

**Answer:**
```js
const fs = require('fs');
const fsp = require('fs/promises');

// Promise / async-await version (preferred)
async function readConfig(path) {
  try {
    const data = await fsp.readFile(path, 'utf-8');
    return JSON.parse(data);
  } catch (err) {
    if (err.code === 'ENOENT') throw new Error('Config not found');
    throw err;
  }
}
```
**Explanation:** Shows async error handling and specific error-code checking (`ENOENT`).
**Difficulty:** Basic • **Probability: Medium**

---
**Q21. Build a minimal HTTP server without Express and explain it.**

**Answer:**
```js
const http = require('http');
const server = http.createServer((req, res) => {
  if (req.url === '/health' && req.method === 'GET') {
    res.writeHead(200, { 'Content-Type': 'application/json' });
    return res.end(JSON.stringify({ status: 'ok' }));
  }
  res.writeHead(404);
  res.end('Not Found');
});
server.listen(3000, () => console.log('Listening on 3000'));
```
**Explanation:** Demonstrates you understand what Express abstracts — the raw `http` module, req/res, routing by url/method.
**Difficulty:** Basic/Intermediate • **Probability: Medium**

---
<a name="expressjs"></a>
## 3. Express.js

### — Middleware —

---
**Q22. What is middleware in Express? Explain the role of `next()`. ⭐ (Very frequently asked)**

**Answer:** Middleware are functions that execute **during the request-response cycle**, with access to the **request (`req`), response (`res`), and the `next` function**. They run in the order they're registered and can: execute code, modify req/res, end the cycle (send a response), or call **`next()`** to pass control to the next middleware. If a middleware neither responds nor calls `next()`, the request **hangs**.

```js
app.use((req, res, next) => {
  req.requestTime = Date.now();
  console.log(`${req.method} ${req.url}`);
  next(); // pass control onward
});
```

Types: **application-level** (`app.use`), **router-level** (`router.use`), **built-in** (`express.json()`, `express.static`), **third-party** (cors, helmet, morgan), and **error-handling** (4 args).

**Explanation:** Middleware is the backbone of Express — auth, logging, body parsing, validation, and error handling are all middleware. `next()` is what chains them.

**Possible Follow-ups:** What happens if you don't call `next()`? How do you pass an error to error middleware? (`next(err)`.) Order matters — why? (Middleware runs top-to-bottom; auth must come before protected routes.)
**Difficulty:** Basic/Intermediate • **Probability: 🔥 High**

---
**Q23. What's the difference between `app.use()` and `app.get()/app.post()`?**

**Answer:** `app.use()` mounts **middleware** that runs for **all HTTP methods** and matches a path **prefix** (`/api` matches `/api/users`). `app.get()`, `app.post()` etc. are **route handlers** bound to a **specific HTTP method and exact path**. `app.use()` is for cross-cutting concerns; the verb methods define your actual API endpoints.

**Possible Follow-ups:** What is `express.Router()`? (A modular, mountable set of routes/middleware — used to split routes into files.)
**Difficulty:** Basic • **Probability: Medium**

---
**Q24. What is the order of middleware execution, and how do you write middleware that runs only for certain routes?**

**Answer:** Middleware executes **in the order registered**, top to bottom. To scope it: pass a path (`app.use('/admin', authMiddleware)`) or attach it directly to a route (`app.get('/profile', auth, handler)`). Route-specific middleware only runs for that route.

**Possible Follow-ups:** Where should body-parsing middleware go? (Before routes that read `req.body`.)
**Difficulty:** Intermediate • **Probability: Medium**

---
### — Authentication —

---
**Q25. How do you implement authentication with JWT? Explain the three parts of a JWT. ⭐**

**Answer:** **JWT (JSON Web Token)** is a compact, signed token for **stateless authentication**. It has three dot-separated Base64URL parts:
1. **Header** — token type and signing algorithm (`{"alg":"HS256","typ":"JWT"}`).
2. **Payload** — claims (userId, role, `iat`, `exp`). *Not encrypted — never put secrets/passwords here.*
3. **Signature** — `HMACSHA256(base64(header) + "." + base64(payload), secret)` — verifies integrity and that it wasn't tampered with.

Flow: user logs in → server verifies credentials → signs a JWT with a secret → client stores it (httpOnly cookie or memory) → client sends it in `Authorization: Bearer <token>` → auth middleware verifies the signature and attaches `req.user`.

```js
// Sign
const token = jwt.sign({ userId: user.id, role: user.role }, process.env.JWT_SECRET, { expiresIn: '15m' });

// Verify (middleware)
function auth(req, res, next) {
  const token = req.headers.authorization?.split(' ')[1];
  if (!token) return res.status(401).json({ error: 'No token' });
  try {
    req.user = jwt.verify(token, process.env.JWT_SECRET);
    next();
  } catch {
    return res.status(401).json({ error: 'Invalid/expired token' });
  }
}
```

**Explanation:** JWT is stateless — the server doesn't store sessions; it just verifies the signature. This scales horizontally (any instance can verify).

**Possible Follow-ups:** JWT vs session-based auth? (Session = server stores state, needs shared store when scaled; JWT = stateless.) How do you handle logout / token revocation with JWT? (Short expiry + refresh tokens; a blacklist/denylist in Redis for revocation.) What are access vs refresh tokens? Where should you store the token — localStorage or cookie? (httpOnly, Secure, SameSite cookie to mitigate XSS.)
**Difficulty:** Intermediate/Advanced • **Probability: 🔥 High**

---
**Q26. What is the difference between authentication and authorization?**

**Answer:** **Authentication** = verifying *who you are* (login, credentials, token validation). **Authorization** = verifying *what you're allowed to do* (roles/permissions — can this user access this resource?). Authentication comes first; authorization gates specific actions (e.g. RBAC middleware checking `req.user.role === 'admin'`).

**Possible Follow-ups:** How do you implement role-based access control? (Middleware checking the role claim.)
**Difficulty:** Basic • **Probability: Medium**

---
**Q27. How do you securely store passwords?**

**Answer:** Never store plaintext or a simple hash. Use a **slow, salted, adaptive hashing algorithm — bcrypt** (or Argon2/scrypt). bcrypt automatically generates a per-password **salt** (preventing rainbow-table attacks) and has a tunable **cost factor** (making brute force expensive).

```js
const hash = await bcrypt.hash(password, 12);      // on signup
const ok   = await bcrypt.compare(password, hash); // on login
```

**Possible Follow-ups:** Why not MD5/SHA-256? (Too fast → brute-forceable; no built-in salt.) What is a salt?
**Difficulty:** Intermediate • **Probability: Medium/High**

---
### — Error Handling —

---
**Q28. How do you handle errors centrally in Express? ⭐**

**Answer:** Use a **centralized error-handling middleware** — identified by its **four arguments `(err, req, res, next)`** — registered **last**, after all routes. Route handlers pass errors to it via `next(err)` (in async handlers, catch and forward, or use an async wrapper). This keeps error logic in one place instead of scattered try/catch responses.

```js
// async wrapper avoids repetitive try/catch
const wrap = fn => (req, res, next) => Promise.resolve(fn(req, res, next)).catch(next);

app.get('/users/:id', wrap(async (req, res) => {
  const user = await User.findById(req.params.id);
  if (!user) throw new AppError('User not found', 404);
  res.json(user);
}));

// central error handler (registered last)
app.use((err, req, res, next) => {
  logger.error(err);
  res.status(err.statusCode || 500).json({ error: err.message || 'Internal Server Error' });
});
```

**Explanation:** The 4-argument signature is how Express recognizes an error handler. Centralizing means consistent error responses and logging.

**Possible Follow-ups:** How do you handle async errors in Express 4? (try/catch + next, or a wrapper; Express 5 auto-forwards rejected promises.) How do you build a custom error class?
**Difficulty:** Intermediate • **Probability: 🔥 High**

---
**Q29. How do you handle 404s and validation errors?**

**Answer:** **404:** a catch-all middleware after all routes (`app.use((req,res) => res.status(404).json({error:'Not found'}))`). **Validation:** validate input with **Joi** or **express-validator** before hitting business logic; on failure return `400` with the field errors. Never trust client input.

**Possible Follow-ups:** Where does the 404 handler go relative to routes? (After all routes, before the error handler.)
**Difficulty:** Basic/Intermediate • **Probability: Medium**

---
### — Security —

---
**Q30. How do you secure an Express/Node API? Name the top measures. ⭐**

**Answer:** Defense in depth:
- **Helmet** — sets secure HTTP headers (CSP, HSTS, X-Frame-Options, etc.).
- **Input validation & sanitization** — Joi/express-validator; reject malformed input.
- **Prevent injection** — parameterized queries / ORM (SQL injection); sanitize against NoSQL injection (`$` operators) and XSS.
- **HTTPS/TLS** everywhere; secure, httpOnly, SameSite cookies.
- **Rate limiting** (`express-rate-limit`) and slow-down to stop brute force / DoS.
- **CORS** configured to an allowlist of origins, not `*`.
- **Auth** — strong hashing (bcrypt), short-lived JWTs, refresh tokens.
- **Secrets in env vars** (never in code/git); use a secrets manager.
- **Don't leak stack traces** in production error responses.
- **Keep dependencies patched** (`npm audit`, Dependabot).

**Explanation:** This maps to the OWASP Top 10 — injection, broken auth, security misconfiguration, etc.

**Possible Follow-ups:** How do you prevent SQL injection? (Parameterized queries / prepared statements — never string-concatenate user input.) What is CSRF and how do you defend against it? (SameSite cookies, CSRF tokens.) What is XSS?
**Difficulty:** Intermediate/Advanced • **Probability: 🔥 High**

---
**Q31. What is CORS and how do you handle it in Express?**

**Answer:** **CORS (Cross-Origin Resource Sharing)** is a browser security mechanism that blocks web pages from making requests to a different origin (domain/port/protocol) unless the server explicitly allows it via response headers (`Access-Control-Allow-Origin`, etc.). In Express, use the **`cors`** middleware and configure an **allowlist of trusted origins** (not `*` for authenticated APIs).

```js
app.use(cors({ origin: ['https://app.mycompany.com'], credentials: true }));
```

**Possible Follow-ups:** What is a preflight request? (An `OPTIONS` request the browser sends before non-simple cross-origin requests.) Why is `origin: '*'` with `credentials: true` disallowed?
**Difficulty:** Intermediate • **Probability: Medium**

---
<a name="reactjs"></a>
## 4. React.js  *(Highest Priority)*

### — Basic —

---
**Q32. What is React and what problem does it solve? What is JSX?**

**Answer:** React is a **declarative, component-based JavaScript library** for building user interfaces (especially SPAs). You describe *what* the UI should look like for a given state, and React efficiently updates the DOM when state changes — via a **Virtual DOM**. Key ideas: **components** (reusable UI pieces), **unidirectional data flow**, and **declarative** rendering. **JSX** is a syntax extension that lets you write HTML-like markup in JavaScript; it compiles (via Babel) to `React.createElement()` calls.

**Explanation:** Declarative + Virtual DOM means you don't manually manipulate the DOM; you update state and React reconciles the changes.

**Possible Follow-ups:** Is React a library or framework? (Library.) What is Babel's role? (Transpiles JSX and modern JS to browser-compatible JS.) Can you use React without JSX? (Yes — write `React.createElement` directly.)
**Difficulty:** Basic • **Probability: 🔥 High**

---
**Q33. What is the difference between state and props? ⭐ (Very frequently asked)**

**Answer:** **Props** (properties) are **read-only** data passed *from a parent to a child* component — like function arguments. The child cannot modify them (immutable, one-way). **State** is data **owned and managed within** a component that can change over time (via `useState`/`setState`); a state change triggers a re-render. In short: props = passed in & immutable; state = internal & mutable.

| | Props | State |
|--|-------|-------|
| Mutability | Immutable (read-only) | Mutable (via setter) |
| Owner | Parent | The component itself |
| Purpose | Configure/pass data down | Track changing data |

**Possible Follow-ups:** Can a child change props? (No — it can call a callback passed via props to ask the parent to change.) What is "lifting state up"? (Moving shared state to the closest common ancestor.) What is prop drilling and how do you avoid it? (Passing props through many layers; solve with Context or a state library.)
**Difficulty:** Basic • **Probability: 🔥 High**

---
**Q34. What is the Virtual DOM and how does it work? ⭐ (Very frequently asked)**

**Answer:** The **Virtual DOM (VDOM)** is a lightweight **in-memory JavaScript representation** of the real DOM. When state changes, React builds a **new** virtual DOM tree, **diffs** it against the previous one (a process called **reconciliation**), computes the **minimal set of changes**, and applies only those to the **real DOM** in a batched update. Direct real-DOM manipulation is slow; the VDOM minimizes costly DOM operations.

**Explanation:** The real DOM is expensive to update (layout/reflow/repaint). Diffing cheap JS objects and batching the minimal real-DOM changes is what makes React fast.

**Possible Follow-ups:** See Q39 (reconciliation & keys). Is the Virtual DOM always faster? (Not always — for tiny apps the overhead can exceed the benefit; it shines at scale.) Difference between Virtual DOM and Shadow DOM? (Unrelated — Shadow DOM is a browser encapsulation feature for web components.)
**Difficulty:** Basic/Intermediate • **Probability: 🔥 High**

---
**Q35. What is the difference between functional and class components?**

**Answer:** **Class components** use ES6 classes, extend `React.Component`, hold state via `this.state`, and use lifecycle methods (`componentDidMount`, etc.). **Functional components** are plain functions that (since React 16.8) use **Hooks** (`useState`, `useEffect`) for state and side effects. Functional components are now the standard — they're simpler, less boilerplate, easier to test, and encourage reusable logic via custom hooks.

**Possible Follow-ups:** Why did hooks replace classes? (Avoid `this` confusion, share stateful logic without HOCs/render props, cleaner code.) What lifecycle does `useEffect` replace? (componentDidMount + componentDidUpdate + componentWillUnmount, depending on deps.)
**Difficulty:** Basic • **Probability: Medium/High**

---
**Q36. What is the difference between controlled and uncontrolled components? ⭐**

**Answer:** In a **controlled component**, form data is handled by **React state** — the input's `value` is bound to state and updated via `onChange`. React is the "single source of truth." In an **uncontrolled component**, the DOM itself holds the form data, and you read it via a **`ref`** (`useRef`) when needed. Controlled is preferred for validation, conditional logic, and instant feedback; uncontrolled is simpler for basic forms or integrating non-React code.

```jsx
// Controlled
const [name, setName] = useState('');
<input value={name} onChange={e => setName(e.target.value)} />

// Uncontrolled
const ref = useRef();
<input ref={ref} />; // read ref.current.value on submit
```

**Possible Follow-ups:** When would you use uncontrolled? (File inputs, quick forms, integrating with non-React libs.) Which is better for validation? (Controlled.)
**Difficulty:** Intermediate • **Probability: Medium/High**

---
### — Hooks —

---
**Q37. What is `useEffect`? Explain the dependency array — no array vs empty array vs with dependencies. ⭐⭐ (Most-asked React question)**

**Answer:** `useEffect` runs **side effects** in functional components — data fetching, subscriptions, timers, manual DOM updates — after render. Its behavior depends on the **dependency array** (second argument):

| Dependencies | When the effect runs |
|--------------|----------------------|
| **No array** — `useEffect(fn)` | After **every** render. (Rarely what you want — can cause loops.) |
| **Empty array** — `useEffect(fn, [])` | **Once**, after the initial mount only. (Good for one-time setup / initial fetch.) |
| **With deps** — `useEffect(fn, [a, b])` | On mount **and** whenever `a` or `b` changes. |

The optional **returned function is a cleanup** — it runs before the effect re-runs and on unmount (clear timers, unsubscribe, abort requests).

```jsx
useEffect(() => {
  const id = setInterval(tick, 1000);
  return () => clearInterval(id); // cleanup on unmount / before re-run
}, []); // run once
```

**Explanation:** Getting the dependency array right is the #1 source of React bugs (stale closures, infinite loops, missing updates). Missing a dependency → stale data; including a changing object/function → infinite re-runs (fix with `useMemo`/`useCallback`).

**Possible Follow-ups:** Why does an empty array run once? What causes an infinite loop in useEffect? (Updating a state that's in the dep array, or a non-memoized object/function dependency.) How do you cancel a fetch on unmount? (AbortController in the cleanup.) `useEffect` vs `useLayoutEffect`? (useLayoutEffect fires synchronously *before* the browser paints — use for DOM measurements to avoid flicker; useEffect fires after paint.)
**Difficulty:** Intermediate • **Probability: 🔥 High**

---
**Q38. What is the difference between `useMemo` and `useCallback`? Give a real example. ⭐⭐ (Very frequently asked)**

**Answer:** Both **memoize** to avoid unnecessary recomputation/re-creation between renders, based on a dependency array.
- **`useMemo(fn, deps)`** memoizes a **computed value** — it re-runs `fn` only when `deps` change. Use for expensive calculations.
- **`useCallback(fn, deps)`** memoizes a **function reference** — returns the same function identity until `deps` change. Use to keep a stable callback so memoized children don't re-render. `useCallback(fn, deps)` is equivalent to `useMemo(() => fn, deps)`.

```jsx
// useMemo: don't recompute an expensive filter on every render
const visibleItems = useMemo(
  () => items.filter(i => i.price > threshold),
  [items, threshold]
);

// useCallback: stable handler so <ExpensiveChild> (wrapped in React.memo) won't re-render
const handleClick = useCallback((id) => setSelected(id), []);
```

**Explanation:** `useMemo` returns a **value**; `useCallback` returns a **function**. They matter for performance: without stable references, `React.memo` children re-render needlessly because a new function/object is created each render.

**Possible Follow-ups:** When should you NOT use them? (When the computation is cheap — memoization itself has overhead; premature use hurts readability.) How do they relate to `React.memo`? (React.memo memoizes the component; useCallback/useMemo keep its props stable so the memoization actually holds.)
**Difficulty:** Intermediate/Advanced • **Probability: 🔥 High**

---
**Q39. What is the role of the `key` prop in lists, and how does reconciliation use it? ⭐**

**Answer:** During **reconciliation**, React diffs the old and new element trees. For lists, the **`key`** is a stable, unique identifier that tells React **which items changed, were added, or removed**, so it can reuse/reorder existing DOM nodes instead of recreating them. Without stable keys (or using the **array index** as key), React can mis-match elements on reorder/insert — causing wrong state, lost input focus, and performance loss.

**Explanation:** Keys let React's diffing be O(n) and correct. Use a stable id (e.g. `item.id`), **not** the array index for dynamic/reorderable lists.

**Possible Follow-ups:** Why is using index as a key bad? (On insert/reorder/delete, indexes shift and React reuses the wrong nodes/state.) How does React's diffing algorithm work? (Heuristic O(n): compares element type; different type → rebuild subtree; same type → update props; lists matched by key.)
**Difficulty:** Intermediate • **Probability: Medium/High**

---
**Q40. What is `useRef` and what are its use cases?**

**Answer:** `useRef` returns a **mutable object** (`{ current: ... }`) that **persists across renders** and, crucially, **does not trigger a re-render when changed**. Two main uses: (1) **accessing DOM elements** directly (focus an input, measure size, integrate a third-party lib); (2) **storing mutable values** that shouldn't cause re-renders (a timer/interval id, a previous value, a mutable counter).

```jsx
const inputRef = useRef(null);
useEffect(() => inputRef.current.focus(), []); // autofocus on mount
<input ref={inputRef} />
```

**Possible Follow-ups:** Difference between `useRef` and `useState`? (State re-renders on change; ref doesn't.) Can useRef hold non-DOM values? (Yes.)
**Difficulty:** Intermediate • **Probability: Medium**

---
**Q41. What are the Rules of Hooks? What is a custom hook?**

**Answer:** **Rules:** (1) Only call hooks at the **top level** — never inside loops, conditions, or nested functions (React relies on **call order** to track hook state). (2) Only call hooks from **React function components or other custom hooks**. A **custom hook** is a reusable function starting with `use` that composes built-in hooks to extract and share **stateful logic** (e.g. `useFetch`, `useDebounce`, `useLocalStorage`) — without changing the component hierarchy (unlike HOCs/render props).

```jsx
function useFetch(url) {
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(true);
  useEffect(() => {
    let active = true;
    fetch(url).then(r => r.json()).then(d => active && (setData(d), setLoading(false)));
    return () => { active = false; };
  }, [url]);
  return { data, loading };
}
```

**Possible Follow-ups:** Why can't hooks be conditional? (React tracks hooks by their call order per render; conditionals break that order.)
**Difficulty:** Intermediate • **Probability: Medium**

---
**Q42. What is the Context API and when do you use it over Redux?**

**Answer:** **Context** provides a way to pass data through the component tree **without prop drilling** — a `Provider` supplies a value and any descendant reads it via `useContext`. Use it for **low-frequency global data**: theme, current user, locale, auth status. Use **Redux** (or Zustand/Recoil) for **complex, high-frequency, or large-scale** state with many updates, middleware, devtools, and predictable flows. Context isn't a full state manager — frequent context value changes re-render all consumers.

**Possible Follow-ups:** What's a downside of Context? (All consumers re-render when the value changes; can split contexts or memoize to mitigate.) Context vs Redux trade-offs?
**Difficulty:** Intermediate • **Probability: Medium**

---
### — State Management —

---
**Q43. Explain the Redux flow / data flow. Have you used Redux Toolkit? ⭐**

**Answer:** Redux is a **predictable, centralized state container** built on three principles: **single source of truth** (one store), **state is read-only** (change only by dispatching actions), and **changes via pure reducers**. Flow:

**UI dispatches an `action`** (a `{type, payload}` object) → **reducer** (a pure function `(state, action) => newState`) computes the next state → the **store** updates → **subscribed components** re-render with the new state.

**Redux Toolkit (RTK)** is the modern, official, recommended way — it drastically reduces boilerplate: `configureStore`, `createSlice` (auto-generates actions + reducers and lets you write "mutating" logic safely via Immer), and `createAsyncThunk` / **RTK Query** for async/data-fetching.

```js
const counterSlice = createSlice({
  name: 'counter',
  initialState: { value: 0 },
  reducers: {
    increment: (state) => { state.value += 1; },       // Immer makes this safe
    addBy: (state, action) => { state.value += action.payload; },
  },
});
export const { increment, addBy } = counterSlice.actions;
```

**Explanation:** The one-way, action→reducer→store flow makes state changes traceable and debuggable (time-travel devtools). Middleware (thunk/saga) handles async side effects.

**Possible Follow-ups:** What is middleware in Redux? (Intercepts dispatched actions — thunk for async, logging, etc.) Redux Thunk vs Saga? (Thunk = functions returning async logic, simpler; Saga = generator-based, for complex flows.) Why must reducers be pure? (Predictability, no side effects, enables time-travel debugging.) How do you structure slices in a large app? (Feature-based folders, one slice per domain.)
**Difficulty:** Intermediate/Advanced • **Probability: 🔥 High**

---
### — Performance Optimization —

---
**Q44. A React component renders too slowly / a page re-renders too much. What causes it and how do you optimize? ⭐⭐ (Very frequently asked)**

**Answer:** Common causes and fixes:
1. **Unnecessary re-renders** → wrap pure components in **`React.memo`**; memoize props with **`useMemo`/`useCallback`** so references stay stable.
2. **Expensive computations on every render** → **`useMemo`**.
3. **New object/array/function literals as props** each render → memoize them.
4. **Large lists** → **virtualization/windowing** (react-window / react-virtualized) to render only visible rows.
5. **Large bundle / slow initial load** → **code splitting** with `React.lazy` + `Suspense`, route-based lazy loading.
6. **Index as key on dynamic lists** → use stable keys.
7. **State placed too high** → colocate state so fewer components re-render; split contexts.
8. **Unmemoized context value** → memoize the provider value.
9. **Measure first** → React DevTools **Profiler** to find what actually re-renders and why.

**Explanation:** The senior move is *measure, then optimize*. Name the tool (Profiler) and don't over-memoize.

**Possible Follow-ups:** How does `React.memo` work? (Shallow-compares props; skips re-render if unchanged.) How do you optimize a list of 10,000 rows? (Windowing/virtualization + pagination.) What is code splitting? Difference between `React.memo`, `useMemo`, `useCallback`? (Component / value / function memoization respectively.)
**Difficulty:** Intermediate/Advanced • **Probability: 🔥 High**

---
**Q45. What are lazy loading and code splitting in React? How do you implement them?**

**Answer:** **Code splitting** breaks the bundle into smaller chunks loaded **on demand** instead of one huge file, improving initial load time. **Lazy loading** defers loading a component until it's needed. In React: **`React.lazy(() => import('./Comp'))`** dynamically imports a component, wrapped in **`<Suspense fallback={...}>`** to show a loader while it loads. Commonly done **per route**.

```jsx
const Dashboard = React.lazy(() => import('./Dashboard'));
<Suspense fallback={<Spinner />}>
  <Dashboard />
</Suspense>
```

**Possible Follow-ups:** What does `Suspense` do? (Shows a fallback while the lazy chunk loads.) How do you lazy-load routes? (Wrap route elements in lazy + Suspense.)
**Difficulty:** Intermediate • **Probability: Medium**

---
### — Advanced —

---
**Q46. What is reconciliation and the React Fiber architecture?**

**Answer:** **Reconciliation** is React's process of updating the DOM by **diffing** the new element tree against the previous one and applying minimal changes. **Fiber** (React 16+) is the reimplemented reconciliation engine that makes rendering **incremental and interruptible** — it splits work into small units, can **pause, prioritize, and resume** rendering, so high-priority updates (like user input) aren't blocked by large renders. This underpins **concurrent features** (transitions, Suspense).

**Possible Follow-ups:** What is the diffing heuristic? (Different element type → rebuild subtree; same type → update; lists by key.) What are concurrent features / `useTransition`? (Mark non-urgent updates so urgent ones stay responsive.)
**Difficulty:** Advanced • **Probability: Low/Medium**

---
**Q47. What are Error Boundaries?**

**Answer:** An **Error Boundary** is a component that **catches JavaScript errors in its child component tree** during rendering, in lifecycle methods, and in constructors — and displays a **fallback UI** instead of crashing the whole app. Implemented as a class component with `static getDerivedStateFromError()` and `componentDidCatch()`. Note: they do **not** catch errors in event handlers, async code, or SSR — handle those with try/catch.

**Possible Follow-ups:** Why aren't there hook-based error boundaries yet? Where do you place them? (Around routes/widgets so one failing section doesn't take down the page.)
**Difficulty:** Advanced • **Probability: Low/Medium**

---
**Q48. How do you handle API calls in React? Where should data fetching go?**

**Answer:** Fetch in a **`useEffect`** (or on an event) using `fetch`/`axios`; store results in state; handle **loading, error, and success** states; **clean up** (AbortController) on unmount to avoid setting state on an unmounted component. For anything non-trivial, prefer a **data-fetching library** — **React Query (TanStack Query)** or **RTK Query** — which handle caching, deduplication, retries, background refetch, and stale-while-revalidate out of the box.

```jsx
useEffect(() => {
  const controller = new AbortController();
  axios.get('/api/users', { signal: controller.signal })
    .then(res => setUsers(res.data))
    .catch(err => { if (!axios.isCancel(err)) setError(err); });
  return () => controller.abort();
}, []);
```

**Possible Follow-ups:** How do you handle retries / caching? (React Query.) How do you avoid a race condition when the param changes fast? (Abort the previous request / ignore stale responses.) How do you show loading/error UI?
**Difficulty:** Intermediate • **Probability: Medium/High**

---
### — System Design (Frontend) —

---
**Q49. Scenario: Design the frontend for a loan-management dashboard — login/auth, three data sections (user details, loan details, repayment info), and navigation to an "unsecured loan types" page. How do you structure it? (Reported TS scenario)**

**Answer:** Structure the answer around **routing, auth, data fetching, state, and componentization**:
- **Routing:** `react-router` with a **protected route** wrapper that checks auth (JWT in httpOnly cookie / memory) and redirects to `/login` if unauthenticated. Routes: `/login`, `/dashboard`, `/loan-types/unsecured`.
- **Auth:** on login, call the auth API, store the token, keep user in Context (or Redux). Attach the token via an **axios interceptor**; handle 401 → redirect to login.
- **Dashboard layout:** a container that renders three sections as independent components — `<UserDetails>`, `<LoanDetails>`, `<RepaymentInfo>` — each fetching its own data (parallel requests, independent loading/error states). Use **React Query** for caching and to avoid refetch storms.
- **Navigation:** a button/link routing to the unsecured-loan-types page (lazy-loaded).
- **Cross-cutting:** loading skeletons, error boundaries per section, memoized lists, and a shared API layer.

**Explanation:** They want to see you decompose into components, secure routes, fetch data cleanly, and manage state — the anatomy of a real SPA.

**Possible Follow-ups:** How do you protect routes? How do you handle token expiry/refresh? How would you make it work offline? (Service worker + cache + IndexedDB + sync on reconnect.)
**Difficulty:** System Design • **Probability: Medium**

---
**Q50. How would you make a React app work offline?**

**Answer:** Use a **Service Worker** (via Workbox / a PWA setup) to cache the app shell and assets (cache-first), cache API responses (stale-while-revalidate), store user-generated data in **IndexedDB**, queue mutations made while offline and **sync** them when connectivity returns (Background Sync), and reflect **online/offline status** in the UI (`navigator.onLine` + events). Make it a **PWA** with a manifest for installability.

**Possible Follow-ups:** What is a service worker? What is stale-while-revalidate? How do you resolve conflicts on sync?
**Difficulty:** Advanced/System Design • **Probability: Low**

---
<a name="mongodb"></a>
## 5. MongoDB  *(High Priority)*

> **Reality check from interview experiences:** TS mostly asks MongoDB when it's on your resume (MERN). The most-reported questions are **"Why MongoDB over MySQL/relational?"**, **CRUD commands**, and **the aggregation pipeline**. Know these cold.

---
**Q51. What is MongoDB? Why choose it over a relational database like MySQL? ⭐ (Most-reported TS Mongo question)**

**Answer:** MongoDB is a **NoSQL, document-oriented database** that stores data as flexible **BSON documents** (JSON-like) in **collections**, instead of rows in tables. Choose it when:
- Your data is **semi-structured / evolving** — a flexible schema means no migrations to add fields.
- You want **horizontal scalability** via built-in **sharding**.
- Your access pattern reads/writes **whole documents/aggregates** (e.g. a user with embedded profile & settings) — no joins needed.
- Rapid development where the data model maps naturally to JSON objects (great for MERN).

Choose **relational** when you need **multi-row ACID transactions**, complex joins, and strong relational integrity (finance, inventory).

**Explanation:** It's a trade-off, not "better." The senior answer names the *use case*, not "MongoDB is faster."

**Possible Follow-ups:** Is MongoDB ACID-compliant? (Single-document ops are atomic; multi-document ACID transactions supported since v4.0.) What is BSON? (Binary JSON — adds types like Date, ObjectId, binary.) SQL vs NoSQL trade-offs?
**Difficulty:** Basic/Intermediate • **Probability: 🔥 High**

---
**Q52. Explain the MongoDB aggregation pipeline. ⭐**

**Answer:** The aggregation pipeline processes documents through a **sequence of stages**, each transforming the stream and passing results to the next — like a data-processing assembly line. Common stages:
- **`$match`** — filter documents (put early to use indexes and reduce the working set).
- **`$group`** — group by a key and compute aggregates (`$sum`, `$avg`, `$count`, `$max`).
- **`$project`** — reshape documents (include/exclude/compute fields).
- **`$sort`**, **`$limit`**, **`$skip`** — order and paginate.
- **`$lookup`** — left-outer **join** to another collection.
- **`$unwind`** — deconstruct an array field into multiple documents.

```js
// Total revenue per status for orders over $100
db.orders.aggregate([
  { $match: { amount: { $gt: 100 } } },
  { $group: { _id: "$status", total: { $sum: "$amount" }, count: { $sum: 1 } } },
  { $sort: { total: -1 } }
]);
```

**Explanation:** `$match` and `$sort` early can leverage indexes; ordering stages well is a performance skill.

**Possible Follow-ups:** What does `$lookup` do? (Joins collections.) `$group` vs `$project`? Difference between aggregation and `find()`? (Aggregation transforms/computes; find just queries/filters.) Why put `$match` first?
**Difficulty:** Intermediate/Advanced • **Probability: Medium/High**

---
**Q53. How does indexing work in MongoDB? What types of indexes exist?**

**Answer:** An index is a data structure (**B-tree**) storing a sorted subset of fields so queries can locate documents without a full **collection scan (`COLLSCAN`)**. Every collection has a default index on `_id`. Types: **single-field**, **compound** (multiple fields — order matters, follow the **ESR rule: Equality, Sort, Range**), **multikey** (on array fields), **text** (search), **geospatial**, **hashed** (for sharding), and **TTL** (auto-expire documents after a time — great for sessions/logs). Use **`explain("executionStats")`** to verify an index is used (`IXSCAN` vs `COLLSCAN`).

**Possible Follow-ups:** Downsides of indexes? (Slower writes, more storage.) What is a covered query? (All requested fields are in the index — no document fetch.) What is a TTL index? What is the ESR rule for compound indexes?
**Difficulty:** Intermediate/Advanced • **Probability: Medium**

---
**Q54. Does MongoDB support transactions? Explain.**

**Answer:** Yes. **Single-document** writes are **always atomic** (a document updates fully or not at all) — and because MongoDB favors embedding, many operations that would need a transaction in SQL are single-document here. Since **v4.0**, MongoDB also supports **multi-document ACID transactions** (across documents/collections, and across shards since 4.2) via sessions. Use them sparingly — they carry overhead; prefer a schema (embedding) that keeps related data in one document when possible.

```js
const session = client.startSession();
try {
  session.startTransaction();
  await accounts.updateOne({ _id: a }, { $inc: { balance: -100 } }, { session });
  await accounts.updateOne({ _id: b }, { $inc: { balance:  100 } }, { session });
  await session.commitTransaction();
} catch (e) { await session.abortTransaction(); throw e; }
finally { session.endSession(); }
```

**Possible Follow-ups:** When do you actually need a transaction in Mongo? (Multi-document invariants like fund transfers.) What is Write Concern? (Acknowledgment level — how many nodes must confirm a write, e.g. `w:"majority"`.)
**Difficulty:** Advanced • **Probability: Medium**

---
**Q55. Embedding vs Referencing — how do you design a MongoDB schema?**

**Answer:** The core modeling decision:
- **Embed** (nested sub-documents) when data is **accessed together**, has a **one-to-few** relationship, and doesn't grow unbounded — e.g. a user's addresses inside the user document. Pros: single read, no joins. Cons: document size limit (16 MB), duplication.
- **Reference** (store an ObjectId pointing to another collection, join via `$lookup`/`populate`) when data is **large, shared, or one-to-many/many-to-many**, or grows unbounded — e.g. blog posts referencing an author, orders referencing products. Pros: no duplication, bounded size. Cons: extra query/join.

**Rule of thumb:** *"Data that is accessed together should be stored together."* Model around your **query patterns**, not around normalization.

**Possible Follow-ups:** What's the document size limit? (16 MB.) How do you handle a one-to-many where "many" is huge? (Reference, or the subset/bucket pattern.) What is the `populate` method in Mongoose? (Replaces a referenced ObjectId with the actual document.)
**Difficulty:** Intermediate/Advanced • **Probability: Medium**

---
**Q56. How do you optimize MongoDB performance / a slow query?**

**Answer:**
- **Index** the fields used in query filters, sorts, and joins; verify with **`.explain()`** (aim for `IXSCAN`, not `COLLSCAN`).
- **Project** only needed fields to reduce payload; use **covered queries**.
- Put **`$match`/`$sort` early** in aggregation pipelines to shrink the working set and use indexes.
- **Schema design** — embed to avoid joins for hot read paths.
- **Pagination** — prefer range-based (`_id > lastId`) over large `skip()` (skip scans skipped docs).
- **Connection pooling**, appropriate **read preference**, and **sharding** for horizontal scale on huge datasets.
- Watch the **working set fits in RAM**; monitor with the profiler.

**Possible Follow-ups:** Why is `skip()` slow for deep pagination? What is the aggregation `$match` placement optimization? How does sharding distribute data? (By shard key across shards.)
**Difficulty:** Advanced • **Probability: Medium**

---
<a name="postgresql"></a>
## 6. PostgreSQL  *(High Priority)*

> **Reality check:** TS asks mostly **engine-agnostic SQL/DBMS** even for Postgres roles — joins, indexes, normalization, ACID, and the **Nth-highest-salary query**. Postgres-specific topics (JSONB, MVCC, partitioning) appear for stronger candidates and are worth knowing to stand out.

---
**Q57. What are the types of JOINs in SQL? Explain with examples. ⭐**

**Answer:** JOINs combine rows from two tables based on a related column:
- **INNER JOIN** — only rows with a match in **both** tables.
- **LEFT (OUTER) JOIN** — **all** rows from the left table + matched rows from the right (NULLs where no match).
- **RIGHT (OUTER) JOIN** — all rows from the right + matches from the left.
- **FULL (OUTER) JOIN** — all rows from both, matched where possible, NULLs elsewhere.
- **CROSS JOIN** — Cartesian product (every combination).
- **SELF JOIN** — a table joined to itself (e.g. employee → manager).

```sql
-- All customers and their orders (customers with no orders still appear)
SELECT c.name, o.id
FROM customers c
LEFT JOIN orders o ON o.customer_id = c.id;
```

**Explanation:** The classic follow-up is *"find customers with NO orders"* → `LEFT JOIN ... WHERE o.id IS NULL`.

**Possible Follow-ups:** Difference between INNER and LEFT JOIN? Find rows in A not in B? (LEFT JOIN + IS NULL, or `NOT EXISTS`.) What's a self join? What is a cross join?
**Difficulty:** Basic/Intermediate • **Probability: 🔥 High**

---
**Q58. Write a query to find the 2nd (and Nth) highest salary. ⭐⭐ (THE most-reported TS SQL query — expect the 2nd → 3rd → Nth chain)**

**Answer:** Know **multiple methods** — interviewers escalate to "now do the Nth" and "do it without LIMIT."

```sql
-- Method 1: Subquery (2nd highest) — works in any SQL
SELECT MAX(salary) FROM employees
WHERE salary < (SELECT MAX(salary) FROM employees);

-- Method 2: LIMIT/OFFSET (Postgres/MySQL) — Nth highest = OFFSET N-1
SELECT DISTINCT salary FROM employees
ORDER BY salary DESC
LIMIT 1 OFFSET 1;          -- 2nd highest (OFFSET 2 → 3rd, etc.)

-- Method 3: Window function DENSE_RANK — best, handles ties, generalizes to Nth
SELECT salary FROM (
  SELECT salary, DENSE_RANK() OVER (ORDER BY salary DESC) AS rnk
  FROM employees
) t
WHERE rnk = 2;             -- change 2 to N for Nth highest
```

**Explanation:** `DENSE_RANK` is the senior answer — it correctly handles duplicate salaries (ties get the same rank) and generalizes to any N. Mention **why** you'd pick `DENSE_RANK` over `RANK` (RANK skips numbers after ties) or `ROW_NUMBER` (arbitrary among ties).

**Possible Follow-ups:** Difference between `RANK`, `DENSE_RANK`, `ROW_NUMBER`? What if there are duplicate salaries? Find the 2nd highest **per department**? (`PARTITION BY department` in the window.)
**Difficulty:** Intermediate • **Probability: 🔥 High**

---
**Q59. What is an index? Clustered vs non-clustered? When should you NOT index? ⭐**

**Answer:** An **index** is a data structure (usually a **B-tree**) that speeds up reads by letting the DB find rows without scanning the whole table — at the cost of **slower writes** (indexes must be maintained) and **extra storage**.
- **Clustered index** — determines the **physical order** of rows in the table; one per table (in Postgres the heap isn't clustered by default, but a PK provides similar identity; SQL Server/MySQL-InnoDB store the table *as* the clustered index/PK).
- **Non-clustered / secondary index** — a separate structure pointing to the rows; many allowed.

**Don't index** columns with low selectivity (e.g. a boolean), tiny tables, or write-heavy columns rarely queried.

```sql
CREATE INDEX idx_orders_customer ON orders(customer_id);
```

**Explanation:** Indexes are a read/write trade-off. Use `EXPLAIN ANALYZE` to confirm the planner actually uses your index.

**Possible Follow-ups:** What is a composite/covering index? What is column order in a composite index? (Left-most prefix rule.) Why can too many indexes hurt? What is a partial index? (Postgres: index only rows matching a condition.)
**Difficulty:** Intermediate • **Probability: 🔥 High**

---
**Q60. How do you identify and optimize a slow SQL query? ⭐ (Reported: "how to identify and improve poor SQL queries?")**

**Answer:** Systematic tuning:
1. **`EXPLAIN (ANALYZE, BUFFERS)`** — read the plan; look for **Seq Scan** on big tables, high-cost nodes, bad row estimates, and expensive sorts.
2. **Add/adjust indexes** on columns in `WHERE`, `JOIN`, `ORDER BY`, `GROUP BY`; ensure they're **selective** and match query shape (composite order).
3. **Avoid `SELECT *`** — fetch only needed columns (enables covered index-only scans).
4. **Fix N+1 patterns** — join or batch instead of many round-trips.
5. **Sargable predicates** — avoid wrapping indexed columns in functions (`WHERE date(col)=...` defeats the index).
6. **Update statistics** (`ANALYZE`) so the planner estimates correctly.
7. **Pagination** — keyset pagination over large `OFFSET`.
8. **Partition** very large tables; **cache** hot results.

**Possible Follow-ups:** What is a "sargable" query? What does a Seq Scan vs Index Scan mean? What is a covering / index-only scan? Why does `WHERE UPPER(name)=...` skip the index?
**Difficulty:** Intermediate/Advanced • **Probability: 🔥 High**

---
**Q61. Explain ACID properties and transaction isolation levels.**

**Answer:** **ACID** guarantees reliable transactions:
- **Atomicity** — all operations succeed or none do (rollback on failure).
- **Consistency** — a transaction moves the DB from one valid state to another (constraints hold).
- **Isolation** — concurrent transactions don't corrupt each other; controlled by **isolation levels**.
- **Durability** — once committed, changes survive crashes (written to disk/WAL).

**Isolation levels** (weak → strong) and the anomalies they prevent: **Read Uncommitted** (allows dirty reads), **Read Committed** (Postgres default — no dirty reads), **Repeatable Read** (no non-repeatable reads), **Serializable** (no phantom reads — full isolation).

```sql
BEGIN;
UPDATE accounts SET balance = balance - 100 WHERE id = 1;
UPDATE accounts SET balance = balance + 100 WHERE id = 2;
COMMIT;   -- both apply atomically, or ROLLBACK
```

**Possible Follow-ups:** Explain dirty read / non-repeatable read / phantom read. What's Postgres' default isolation? (Read Committed.) What is MVCC? (Multi-Version Concurrency Control — readers see a snapshot and don't block writers; Postgres keeps row versions.)
**Difficulty:** Intermediate/Advanced • **Probability: Medium/High**

---
**Q62. What is database locking? Optimistic vs pessimistic locking? What is a deadlock?**

**Answer:** **Locking** controls concurrent access to prevent conflicts. **Pessimistic locking** locks the row/table up front (`SELECT ... FOR UPDATE`) so others wait — safe but reduces concurrency. **Optimistic locking** doesn't lock; it checks a **version/timestamp** column at write time and retries if the row changed — better for low-contention, high-concurrency workloads. A **deadlock** is when two transactions each hold a lock the other needs, waiting forever; the DB detects it and aborts one. Avoid by acquiring locks in a **consistent order** and keeping transactions short.

**Possible Follow-ups:** What is `SELECT ... FOR UPDATE`? How does Postgres MVCC reduce locking? (Readers don't block writers.) Row-level vs table-level locks?
**Difficulty:** Advanced • **Probability: Medium**

---
**Q63. What is JSONB in PostgreSQL and when do you use it? (Postgres-specific edge)**

**Answer:** **JSONB** stores JSON in a **decomposed binary format** — slower to insert than `json` but **much faster to query**, and it supports **indexing (GIN indexes)** and rich operators (`->`, `->>`, `@>` containment). Use it for **semi-structured / flexible** data (settings, metadata, event payloads) where columns would be sparse — giving you "NoSQL flexibility inside a relational DB." Prefer regular columns for well-structured, frequently-queried, relational data.

```sql
SELECT * FROM events WHERE data @> '{"type":"login"}';   -- uses a GIN index
CREATE INDEX idx_events_data ON events USING GIN (data);
```

**Possible Follow-ups:** `json` vs `jsonb`? (json = raw text, preserves order/whitespace; jsonb = binary, indexable, faster reads.) How do you index JSONB? (GIN.)
**Difficulty:** Advanced • **Probability: Low/Medium**

---
**Q64. What is table partitioning and when is it useful? (Postgres-specific edge)**

**Answer:** **Partitioning** splits one large logical table into smaller physical pieces (partitions) by a key — **range** (e.g. by date), **list** (by category), or **hash**. Queries that filter on the partition key hit only relevant partitions (**partition pruning**), improving performance and making maintenance (dropping old data) cheap — e.g. drop last year's partition instead of a massive `DELETE`. Useful for very large, time-series, or archival tables.

**Possible Follow-ups:** Partitioning vs sharding? (Partitioning = within one DB instance; sharding = across servers.) What is partition pruning? What's a good partition key? (High-cardinality column used in most query filters, e.g. created_at.)
**Difficulty:** Advanced • **Probability: Low**

---
<a name="mysql"></a>
## 7. MySQL

> Most SQL concepts above (JOINs, indexes, ACID, Nth-highest-salary, query optimization) apply to MySQL too. These add MySQL-specific angles.

---
**Q65. What is the difference between InnoDB and MyISAM storage engines?**

**Answer:** **InnoDB** (the default) supports **ACID transactions, row-level locking, foreign keys, and crash recovery** — best for concurrent read/write OLTP workloads. **MyISAM** is older, uses **table-level locking**, has **no transactions or foreign keys**, but was historically fast for read-heavy/`COUNT(*)` workloads. Modern apps should use **InnoDB** almost always.

**Possible Follow-ups:** Why is row-level locking better for concurrency? Why does InnoDB matter for a transactional app?
**Difficulty:** Intermediate • **Probability: Medium**

---
**Q66. Difference between DELETE, TRUNCATE, and DROP. ⭐ (Frequently asked)**

**Answer:**
| | DELETE | TRUNCATE | DROP |
|--|--------|----------|------|
| Type | DML | DDL | DDL |
| Removes | Selected rows (with `WHERE`) | **All** rows | The **entire table** (structure + data) |
| WHERE clause | Yes | No | No |
| Rollback | Yes (transactional) | Generally no (auto-commits) | No |
| Speed | Slower (row-by-row, logged) | Faster (deallocates pages) | Fast |
| Resets AUTO_INCREMENT | No | Yes | N/A |

**Explanation:** DELETE = remove specific rows, reversible; TRUNCATE = wipe all rows fast; DROP = delete the whole table object.

**Possible Follow-ups:** Which can be rolled back? Which resets the auto-increment counter? Which fires triggers? (DELETE does; TRUNCATE doesn't.)
**Difficulty:** Basic • **Probability: 🔥 High**

---
**Q67. Difference between WHERE and HAVING. ⭐**

**Answer:** **`WHERE`** filters **individual rows before** grouping/aggregation and **cannot** use aggregate functions. **`HAVING`** filters **groups after** `GROUP BY` and **can** use aggregates. Order of evaluation: `WHERE → GROUP BY → HAVING → SELECT → ORDER BY`.

```sql
SELECT department, COUNT(*) AS cnt
FROM employees
WHERE active = 1            -- filter rows first
GROUP BY department
HAVING COUNT(*) > 10;       -- filter groups after aggregation
```

**Possible Follow-ups:** Can you use HAVING without GROUP BY? (Yes, treating the whole set as one group.) Why can't WHERE use aggregates? (Rows aren't grouped yet.)
**Difficulty:** Basic/Intermediate • **Probability: 🔥 High**

---
**Q68. What is normalization? Explain 1NF, 2NF, 3NF (and when to denormalize). ⭐ (Very frequently asked / "non-negotiable")**

**Answer:** **Normalization** organizes data to **reduce redundancy** and avoid update/insert/delete anomalies by splitting data into related tables.
- **1NF** — atomic (indivisible) values, no repeating groups; each cell holds one value.
- **2NF** — 1NF + no **partial dependency** (every non-key column depends on the *whole* composite primary key).
- **3NF** — 2NF + no **transitive dependency** (non-key columns depend only on the key, not on other non-key columns).
- **BCNF** — a stricter 3NF (every determinant is a candidate key).

**Denormalization** deliberately adds redundancy (e.g. storing a computed total or duplicating a name) to **speed up reads** in read-heavy systems — trading write complexity/consistency for read performance.

**Explanation:** Mnemonic: *"the key, the whole key, and nothing but the key"* = 1NF/2NF/3NF.

**Possible Follow-ups:** Give an example of a transitive dependency. When would you denormalize? (Reporting/analytics, read-heavy paths.) What anomalies does normalization prevent?
**Difficulty:** Intermediate • **Probability: 🔥 High**

---
**Q69. What are stored procedures and triggers? How do they differ from functions?**

**Answer:** A **stored procedure** is precompiled SQL stored in the DB, invoked with `CALL` — used to encapsulate business logic, reduce network round-trips, and centralize logic; it can have IN/OUT params and side effects but isn't used inside a query. A **function** returns a single value and **can be used within a query** (e.g. `SELECT my_func(col)`); it typically shouldn't modify data. A **trigger** is procedural code that **fires automatically** on a table event (`BEFORE/AFTER INSERT/UPDATE/DELETE`) — used for auditing, enforcing rules, or maintaining derived data.

```sql
CREATE PROCEDURE get_dept_count(IN dept VARCHAR(50))
BEGIN
  SELECT COUNT(*) FROM employees WHERE department = dept;
END;
```

**Possible Follow-ups:** Procedure vs function — key differences? (Function returns a value & is usable in queries; procedure is called and can have OUT params/side effects.) Downsides of triggers? (Hidden logic, harder to debug, performance surprises.) What is a cursor?
**Difficulty:** Intermediate • **Probability: Medium**

---
**Q70. What is the difference between UNION and UNION ALL?**

**Answer:** Both combine the result sets of two queries (which must have compatible columns). **`UNION`** removes **duplicate** rows (which requires a sort/hash — slower). **`UNION ALL`** keeps **all** rows including duplicates (faster, no dedup step). Use `UNION ALL` when you know there are no duplicates or don't care — it's more efficient.

**Possible Follow-ups:** Which is faster and why? Difference between UNION and JOIN? (UNION stacks rows vertically; JOIN combines columns horizontally.)
**Difficulty:** Basic • **Probability: Medium**

---
<a name="senior"></a>
## 8. Senior-Level: System Design, Scalability & Production

> With 4 years of experience, expect the interviewer to move from "define X" to "how would you build/scale/debug X." Structure design answers as: **clarify requirements → high-level components → data model → scaling → trade-offs.**

---
**Q71. Design a REST API for a large-scale application. What are REST best practices? ⭐**

**Answer:** REST (Representational State Transfer) principles + practices:
- **Resource-based URLs, nouns not verbs:** `/users/123/orders`, not `/getUserOrders`.
- **Correct HTTP methods:** GET (read, safe/idempotent), POST (create), PUT (full update, idempotent), PATCH (partial update), DELETE (idempotent).
- **Correct status codes:** 200/201/204, 400 (bad request), 401 (unauthenticated), 403 (unauthorized), 404, 409 (conflict), 422 (validation), 429 (rate limit), 500.
- **Statelessness** — no server-side session state; each request carries its auth (token).
- **Versioning** — `/api/v1/...` so you can evolve without breaking clients.
- **Pagination, filtering, sorting** — `?page=2&limit=20&sort=-createdAt`.
- **Consistent JSON envelopes & error format;** HATEOAS where useful.
- **Idempotency keys** for safe retries on POST (payments).
- **Security** — auth (JWT/OAuth2), rate limiting, input validation, HTTPS.
- **Documentation** — OpenAPI/Swagger.

**Possible Follow-ups:** PUT vs PATCH? What makes an operation idempotent? REST vs GraphQL? (GraphQL: client picks fields, one endpoint, avoids over/under-fetching; REST: simpler, cacheable.) How do you version an API without breaking clients?
**Difficulty:** Intermediate/Advanced • **Probability: 🔥 High**

---
**Q72. How do you scale a Node.js application? Explain horizontal vs vertical scaling and where caching fits. ⭐**

**Answer:** **Vertical scaling** = a bigger machine (more CPU/RAM) — simple but has a ceiling and a single point of failure. **Horizontal scaling** = more instances behind a **load balancer** — the scalable, resilient approach. To scale a Node app:
1. **Stateless app instances** → externalize sessions/cache to **Redis** so any instance serves any request.
2. **Cluster/PM2** to use all cores per machine; **load balancer (Nginx/ALB)** across machines.
3. **Caching layers** — CDN for static assets; **Redis** for hot data/query results (cache-aside); HTTP caching headers.
4. **Database scaling** — read **replicas** for read-heavy load, **connection pooling**, indexing, **sharding/partitioning** for huge data.
5. **Async processing** — offload slow work to a **message queue** (RabbitMQ/Kafka/BullMQ) processed by workers.
6. **Auto-scaling** on metrics; monitoring/alerting.

**Explanation:** The keystone is **statelessness** — it's what makes horizontal scaling possible.

**Possible Follow-ups:** What is cache-aside vs write-through? How do you handle cache invalidation? (TTLs, event-based invalidation — "one of the two hard problems.") How do you keep sessions consistent across instances? (Redis.)
**Difficulty:** Advanced/System Design • **Probability: 🔥 High**

---
**Q73. Design a notification system for thousands/millions of users. (Reported TS design scenario)**

**Answer:** Clarify: channels (push/email/SMS/in-app), real-time vs batch, delivery guarantees.
- **Producer** (app) publishes notification events to a **message queue** (Kafka/RabbitMQ) — decouples generation from delivery and absorbs spikes.
- **Worker/consumer** services pull events and dispatch via channel-specific providers (FCM/APNs for push, SES/SendGrid for email, Twilio for SMS). Scale workers horizontally.
- **Fan-out** — for a broadcast, expand to per-user messages; use user preferences to filter channels.
- **Real-time in-app** — WebSockets / Server-Sent Events, or a pub/sub (Redis) to push to connected clients.
- **Reliability** — retries with backoff, dead-letter queue for failures, idempotency to avoid duplicates, rate limiting per provider.
- **Storage** — a notifications table/collection for history & read/unread status; template service.
- **Observability** — delivery metrics, bounce handling.

**Explanation:** The queue is the heart — it decouples, buffers spikes, and enables independent scaling & retries.

**Possible Follow-ups:** How do you guarantee at-least-once vs exactly-once delivery? How do you avoid sending duplicates? (Idempotency keys / dedup.) How do you handle a provider outage? (DLQ + retry + fallback channel.)
**Difficulty:** System Design • **Probability: Medium**

---
**Q74. What are microservices? Pros/cons vs monolith? How do services communicate? ⭐**

**Answer:** **Microservices** decompose an app into small, independently deployable services, each owning a business capability and (ideally) its own database. **Monolith** = one deployable unit.

**Microservices pros:** independent deployment/scaling, tech flexibility per service, fault isolation, team autonomy. **Cons:** distributed-system complexity — network latency, data consistency across services, harder debugging/testing, operational overhead (need CI/CD, containers, observability).

**Communication:** **Synchronous** — REST/gRPC over HTTP (request/response). **Asynchronous** — message queues / event streaming (Kafka, RabbitMQ) for decoupling and resilience. A **cross-service query** often needs an **API gateway** (single entry, routing, auth, rate limiting) and **service discovery**.

**Explanation:** "Start monolith, extract services when scale/teams demand it" is the pragmatic senior stance — microservices trade simplicity for scalability.

**Possible Follow-ups:** How do you handle a transaction across services? (Saga pattern — choreography/orchestration with compensating actions; avoid distributed 2PC.) What is an API gateway? How do you handle data consistency? (Eventual consistency, events, outbox pattern.) How do you trace a request across services? (Correlation IDs, distributed tracing — Jaeger/OpenTelemetry.)
**Difficulty:** Advanced/System Design • **Probability: Medium/High**

---
**Q75. How do you implement caching? Explain cache strategies and invalidation.**

**Answer:** Caching stores frequently-accessed data in fast storage (memory/**Redis**/CDN) to cut latency and DB load.
- **Cache-aside (lazy):** app checks cache; on miss, reads DB and populates cache. Most common.
- **Write-through:** write to cache and DB together — consistent, slower writes.
- **Write-behind:** write to cache, async flush to DB — fast, risk of loss.
- **Read-through:** cache layer loads from DB on miss transparently.

**Invalidation** (the hard part): **TTL** expiry, **event-based** invalidation on writes, or versioned keys. Watch for **cache stampede** (many misses at once → lock/"single-flight" or stagger TTLs) and **stale data** trade-offs.

**Possible Follow-ups:** What do you cache and what don't you? Where would you put a cache in your architecture? What is a CDN? How do you handle cache invalidation on update?
**Difficulty:** Advanced • **Probability: Medium**

---
**Q76. Production scenario: users report the app is slow/down. Walk me through your debugging. ⭐**

**Answer:** Structured incident response:
1. **Assess scope & impact** — all users or some? Which feature? Check dashboards/alerts. Correlate with a recent deploy or traffic spike.
2. **Check the layers top-down** — Load balancer/health checks → app logs & error rates → **event-loop lag/CPU/memory** on Node instances → **database** (slow queries, locks, connection pool exhaustion, replica lag) → **downstream/3rd-party** dependencies (timeouts) → **cache** hit rate.
3. **Mitigate first, root-cause second** — if a bad deploy, **roll back**; scale out if load; add a circuit breaker if a dependency is down. Restore service, then investigate.
4. **Root cause** with logs, APM traces (correlation IDs), metrics, and reproduction.
5. **Postmortem** — blameless writeup, add monitoring/alerts, and a preventive fix (e.g. the missing index, a timeout, a memory-leak patch).

**Explanation:** This demonstrates the senior instinct: *restore service first, diagnose with data, prevent recurrence.*

**Possible Follow-ups:** How do you detect a memory leak in Node? (Rising heap across GC, heap snapshots, `--inspect`.) What's your rollback strategy? How do you find the slow DB query? (Slow-query log, `EXPLAIN`.)
**Difficulty:** Scenario/Advanced • **Probability: 🔥 High**

---
**Q77. How do you ensure code quality and reliability across a team? (Ownership/leadership-tech)**

**Answer:** Multiple layers: **code reviews** (PRs with clear standards), **linting/formatting** (ESLint/Prettier) and **type safety** (TypeScript), **automated tests** (unit/integration/e2e with meaningful coverage), **CI/CD pipelines** that gate merges on tests + build, **staging environments**, **feature flags** for safe rollout, **monitoring/alerting** and error tracking (Sentry), **documentation**, and a **definition of done**. As a senior, I also mentor, set conventions, and drive design discussions before big changes.

**Possible Follow-ups:** What's your testing strategy / the test pyramid? What do you look for in a code review? How do you do CI/CD? What's your Git branching strategy? (trunk-based / GitFlow.)
**Difficulty:** Intermediate/Advanced • **Probability: Medium**

---
**Q78. How would you design a URL shortener / rate limiter? (Common warm-up design)**

**Answer (URL shortener):** Generate a **short code** (base62 of an auto-increment id, or a hash + collision check); store `code → long_url` in a fast KV store (Redis) backed by a DB; redirect with **301/302** on lookup; scale reads with caching; add analytics via async events. **Rate limiter:** track requests per key (user/IP) in **Redis** using a **token-bucket** or **sliding-window** algorithm; reject with **429** when exceeded; make it distributed (central Redis) so it works across instances.

**Possible Follow-ups:** How do you avoid code collisions? 301 vs 302 for the redirect? Token bucket vs sliding window? How do you make the rate limiter work across multiple servers? (Central store like Redis.)
**Difficulty:** System Design • **Probability: Low/Medium**

---
<a name="coding"></a>
## 9. Coding Round

> **TS coding tips:** think aloud, state brute force → optimized, mention **time/space complexity**, handle **edge cases** (empty, nulls, duplicates), and be ready to **write on paper/whiteboard**. For experienced walk-ins you'll often get **JS output-tracing** and **live logic** more than long DSA.

### — JavaScript Output & Concept Traps (very common for experienced) —

**Q79. Closures — what prints and why?**
```js
for (var i = 0; i < 3; i++) {
  setTimeout(() => console.log(i), 100);
}
// Prints: 3, 3, 3  — var is function-scoped; by the time callbacks run, i === 3.

for (let i = 0; i < 3; i++) {
  setTimeout(() => console.log(i), 100);
}
// Prints: 0, 1, 2  — let is block-scoped; each iteration has its own i.
```
**Explanation:** Tests **closures** + **var vs let scoping**. Fix for var: an IIFE capturing `i`, or use `let`. • **Probability: 🔥 High**

---
**Q80. `this` / hoisting / type coercion quick traps.**
```js
console.log(typeof null);          // "object"  (historic bug)
console.log(0.1 + 0.2 === 0.3);    // false     (floating point)
console.log([] + []);              // ""        (arrays → strings)
console.log(1 + "2" + 3);          // "123"     (string concat)
console.log("5" - 2);              // 3         (numeric coercion)
console.log(typeof NaN);           // "number"
```
Know **hoisting** (var declarations hoisted as `undefined`; `let`/`const` in the temporal dead zone; function declarations fully hoisted). • **Probability: 🔥 High**

---
**Q81. Implement `debounce` (closures + higher-order functions). ⭐ (Reported)**
```js
function debounce(fn, delay) {
  let timer;
  return function (...args) {
    clearTimeout(timer);
    timer = setTimeout(() => fn.apply(this, args), delay);
  };
}
// Usage: window.addEventListener('resize', debounce(onResize, 300));
```
**Explanation:** Debounce delays execution until `delay` ms after the *last* call — great for search inputs/resize. **Throttle** (below) limits to once per interval.
```js
function throttle(fn, limit) {
  let inThrottle = false;
  return function (...args) {
    if (inThrottle) return;
    fn.apply(this, args);
    inThrottle = true;
    setTimeout(() => (inThrottle = false), limit);
  };
}
```
**Follow-up:** Debounce vs throttle — when to use each? • **Difficulty:** Intermediate • **Probability: Medium/High**

---
**Q82. Implement `call`, `bind`, or a `Promise.all` polyfill (asked for stronger candidates).**
```js
// Custom bind
Function.prototype.myBind = function (ctx, ...preset) {
  const fn = this;
  return function (...later) {
    return fn.apply(ctx, [...preset, ...later]);
  };
};

// Promise.all polyfill
function promiseAll(promises) {
  return new Promise((resolve, reject) => {
    const results = []; let done = 0;
    if (!promises.length) return resolve(results);
    promises.forEach((p, i) => {
      Promise.resolve(p).then(val => {
        results[i] = val;
        if (++done === promises.length) resolve(results);
      }).catch(reject); // fail-fast on first rejection
    });
  });
}
```
**Probability: Medium**

---
### — Array / String Problems (TS staples) —

**Q83. Two Sum — return indices of two numbers adding to target. ⭐ (Reported)**
```js
function twoSum(nums, target) {
  const seen = new Map();               // value -> index
  for (let i = 0; i < nums.length; i++) {
    const need = target - nums[i];
    if (seen.has(need)) return [seen.get(need), i];
    seen.set(nums[i], i);
  }
  return [];
}
// twoSum([2,7,11,15], 9) -> [0,1]
```
**Explanation:** Brute force is O(n²); the hash-map approach is **O(n) time, O(n) space** — state this. • **Probability: 🔥 High**

---
**Q84. Move all zeroes to the end (in place), keep order. ⭐ (Reported "empty packets")**
```js
function moveZeroes(arr) {
  let insert = 0;
  for (let i = 0; i < arr.length; i++) {
    if (arr[i] !== 0) [arr[insert++], arr[i]] = [arr[i], arr[insert]];
  }
  return arr;
}
// moveZeroes([0,1,0,3,12]) -> [1,3,12,0,0]
```
**O(n) time, O(1) space** (two-pointer). • **Probability: Medium/High**

---
**Q85. Reverse a string / a sentence's words. ⭐ (Reported)**
```js
const reverseStr = s => s.split('').reverse().join('');       // "abc" -> "cba"
const reverseWords = s => s.trim().split(/\s+/).reverse().join(' ');
// reverseWords("the sky is blue") -> "blue is sky the"

// Two-pointer (no built-ins) — interviewer may ask this
function reverseManual(s) {
  const a = s.split(''); let l = 0, r = a.length - 1;
  while (l < r) { [a[l], a[r]] = [a[r], a[l]]; l++; r--; }
  return a.join('');
}
```
**Probability: 🔥 High**

---
**Q86. Check palindrome. ⭐ (Reported)**
```js
function isPalindrome(s) {
  s = s.toLowerCase().replace(/[^a-z0-9]/g, '');   // normalize
  let l = 0, r = s.length - 1;
  while (l < r) if (s[l++] !== s[r--]) return false;
  return true;
}
// isPalindrome("A man, a plan, a canal: Panama") -> true
```
**O(n) time, O(1) extra.** • **Probability: 🔥 High**

---
**Q87. First character/element with an ODD frequency. (Reported "odd balloon")**
```js
function firstOdd(str) {
  const count = {};
  for (const ch of str) count[ch] = (count[ch] || 0) + 1;
  for (const ch of str) if (count[ch] % 2 === 1) return ch;
  return null;
}
```
**Explanation:** Frequency map, then scan in original order. **O(n).** • **Probability: Medium**

---
**Q88. Find duplicates / remove duplicates / count occurrences.**
```js
const removeDuplicates = arr => [...new Set(arr)];
const findDuplicates = arr => {
  const seen = new Set(), dups = new Set();
  for (const x of arr) seen.has(x) ? dups.add(x) : seen.add(x);
  return [...dups];
};
const wordFrequency = str =>
  str.toLowerCase().split(/\s+/).reduce((m, w) => (m[w] = (m[w]||0)+1, m), {});
```
**Probability: Medium/High**

---
**Q89. Flatten a nested array (without `.flat()`), and other useful one-liners.**
```js
const flatten = arr => arr.reduce(
  (acc, x) => acc.concat(Array.isArray(x) ? flatten(x) : x), []);
// flatten([1,[2,[3,[4]]]]) -> [1,2,3,4]

const isAnagram = (a, b) =>
  a.split('').sort().join('') === b.split('').sort().join('');

// FizzBuzz — classic warm-up
for (let i = 1; i <= 15; i++)
  console.log(i % 15 === 0 ? 'FizzBuzz' : i % 3 === 0 ? 'Fizz' : i % 5 === 0 ? 'Buzz' : i);
```
**Probability: Medium**

---
### — Node.js Exercise —

**Q90. Build a small Express CRUD endpoint with validation & error handling (be ready to sketch this).**
```js
const express = require('express');
const router = express.Router();
const users = [];

router.post('/users', (req, res, next) => {
  try {
    const { name, email } = req.body;
    if (!name || !email) return res.status(400).json({ error: 'name & email required' });
    const user = { id: Date.now(), name, email };
    users.push(user);
    res.status(201).json(user);
  } catch (err) { next(err); }         // forward to error middleware
});

router.get('/users/:id', (req, res) => {
  const user = users.find(u => u.id === Number(req.params.id));
  if (!user) return res.status(404).json({ error: 'Not found' });
  res.json(user);
});
```
**Explanation:** Shows routing, validation, correct status codes (201/400/404), and error forwarding. • **Probability: Medium**

---
### — SQL Query Problems (write these on paper) —

**Q91. Employees earning more than the department average. (Reported)**
```sql
SELECT e.name, e.salary, e.department
FROM employees e
WHERE e.salary > (
  SELECT AVG(salary) FROM employees WHERE department = e.department
);
-- (correlated subquery; or use a window: AVG(salary) OVER (PARTITION BY department))
```

**Q92. Department-wise employee count / departments with > N employees. (Reported)**
```sql
SELECT department, COUNT(*) AS cnt
FROM employees
GROUP BY department
HAVING COUNT(*) > 10;
```

**Q93. Find duplicate rows / emails.**
```sql
SELECT email, COUNT(*) AS c
FROM users
GROUP BY email
HAVING COUNT(*) > 1;
```

**Q94. Employees who earn more than their manager. (Reported)**
```sql
SELECT e.name
FROM employees e
JOIN employees m ON e.manager_id = m.id
WHERE e.salary > m.salary;                 -- self join
```

**Q95. Customers with no orders. (Classic LEFT JOIN + NULL)**
```sql
SELECT c.name
FROM customers c
LEFT JOIN orders o ON o.customer_id = c.id
WHERE o.id IS NULL;
```
*(2nd/Nth highest salary is Q58; JOIN types Q57; WHERE vs HAVING Q67.)* • **Probability: 🔥 High**

---
### — MongoDB Query Problems —

**Q96. Common MongoDB queries you should be able to write.**
```js
// CRUD
db.users.insertOne({ name: "Raju", age: 28, roles: ["dev"] });
db.users.find({ age: { $gte: 25 }, roles: "dev" });          // filter + array match
db.users.updateOne({ _id: id }, { $set: { age: 29 }, $push: { roles: "lead" } });
db.users.deleteOne({ _id: id });

// Aggregation: total order value per customer, top 5
db.orders.aggregate([
  { $match: { status: "completed" } },
  { $group: { _id: "$customerId", total: { $sum: "$amount" } } },
  { $sort: { total: -1 } },
  { $limit: 5 }
]);

// Count per category / 2nd highest via aggregation
db.products.aggregate([{ $group: { _id: "$category", n: { $sum: 1 } } }]);
```
**Explanation:** Know the query operators (`$gte`, `$in`, `$set`, `$push`, `$inc`) and the aggregation stages. • **Probability: Medium**

---
### — React Coding Exercise —

**Q97. Build a small controlled component / custom hook (be ready to write live).**
```jsx
// A debounced search input using a custom hook
function useDebounce(value, delay = 300) {
  const [debounced, setDebounced] = useState(value);
  useEffect(() => {
    const id = setTimeout(() => setDebounced(value), delay);
    return () => clearTimeout(id);      // cleanup cancels the pending update
  }, [value, delay]);
  return debounced;
}

function Search() {
  const [query, setQuery] = useState('');
  const debouncedQuery = useDebounce(query, 400);
  useEffect(() => {
    if (debouncedQuery) fetchResults(debouncedQuery);
  }, [debouncedQuery]);
  return <input value={query} onChange={e => setQuery(e.target.value)} placeholder="Search..." />;
}
```
**Explanation:** Demonstrates controlled inputs, `useEffect` cleanup, custom hooks, and debouncing — a favorite practical React exercise. • **Probability: Medium**

Other likely React live tasks: a **counter with useState**, a **todo list** (add/delete/toggle), a **fetch-and-render list** with loading/error states, or a **toggle/accordion**. Practice one of each tonight.

---
<a name="hr"></a>
## 10. HR + Managerial Round

> The **Managerial (MR)** round mixes behavioral + light technical + project deep-dive, run by a senior panel. The **HR** round covers fitment, notice period, salary, relocation. Answer with **STAR** (Situation, Task, Action, Result) for behavioral questions. Keep answers **honest, specific, and positive** — never bad-mouth your current employer. Sample answers below are templates — **personalize them tonight with your real project details.**

---
**Q98. "Tell me about yourself." ⭐ (Always asked — first question)**

**Sample answer (template):** "I'm Raju, a Senior Software Engineer with about 4 years of experience building full-stack web applications, primarily on the **MERN stack** — Node.js and React on the front, with MongoDB and PostgreSQL on the back. In my current role I've owned features end to end: designing REST APIs in Node/Express, building responsive React UIs, and optimizing database queries. For example, I recently [one concrete achievement — e.g. *reduced an API's response time by X% by adding proper indexing and Redis caching*]. I enjoy taking ownership of a problem from design to production, and I'm looking to bring that experience to a senior role at TS where I can work on larger-scale systems."

**Explanation:** Structure = **present (role + stack) → strengths/scope → one concrete win → why you're here.** Keep it ~60–90 seconds. Don't recite your whole resume; tee up what you *want* them to ask about.

**Possible Follow-ups:** Walk me through your current project. What was your specific contribution? • **Probability: 🔥 High**

---
**Q99. "Explain your current project's architecture and your role in it." ⭐ (Almost always asked — prepare this thoroughly)**

**Sample answer (template):** "My main project is a [type — e.g. *B2B order-management platform*]. The frontend is a **React SPA** using Redux Toolkit for state and React Query for data fetching. The backend is a set of **Node.js/Express REST services**; we use **MongoDB** for [flexible/product data] and **PostgreSQL** for [transactional/financial data]. Auth is **JWT-based**. We deploy via **Docker** containers with a **CI/CD** pipeline on [Jenkins/GitHub Actions], hosted on **AWS**. My role: I own the [module], I designed the [X] API, implemented [feature], and I led the effort to [optimization/migration]. A key decision I drove was [choice + why]."

**Explanation:** They probe *your specific contribution* and *why you made each choice* — this is where seniority shows. **Draw the architecture on the whiteboard** if offered. Be ready for "why MongoDB here and PostgreSQL there?" and "what would you improve?"

**Possible Follow-ups:** Why did you choose X over Y? What was the hardest bug? How did you scale it? What would you do differently? • **Probability: 🔥 High**

---
**Q100. "What is the biggest production issue you solved?" ⭐ (Use STAR)**

**Sample answer (template):** "**(Situation)** In production, our API latency spiked and some requests were timing out during peak hours. **(Task)** As the owner of that service, I had to restore performance quickly. **(Action)** I checked our APM and found the event-loop lag was fine, but the database was the bottleneck — a frequently-hit query was doing a full collection scan because a compound index was missing, and our connection pool was maxing out. I added the right index, introduced **Redis caching** for the hottest read, and tuned the pool size. **(Result)** P95 latency dropped from ~2s to ~200ms and the timeouts disappeared. Afterward I added an alert on event-loop lag and slow queries so we'd catch it earlier."

**Explanation:** STAR + concrete metrics + a preventive follow-up = a senior answer. Have **one real story** ready and know its details cold.

**Possible Follow-ups:** How did you find the root cause? What monitoring did you add? • **Probability: 🔥 High**

---
**Q101. "Why are you leaving your current company?" ⭐**

**Sample answer:** "I've had a great learning experience and grown a lot technically. I'm looking for a change because I want to work on **larger-scale systems and more challenging problems**, and to grow into a more senior, ownership-driven role. TS's scale and the variety of enterprise projects make it a strong next step for me."

**Explanation:** Stay **positive and forward-looking** — frame it as *moving toward* growth, never *running from* something. Never criticize your current employer, manager, or pay.

**Possible Follow-ups:** What's missing in your current role? • **Probability: 🔥 High**

---
**Q102. "Why TS?" ⭐**

**Sample answer:** "TS is one of the largest and most respected IT services companies globally, with a huge range of enterprise clients and technologies. That means exposure to **large-scale, real-world systems** and strong learning and growth opportunities. I'm looking for a stable, reputed organization where I can take on senior responsibilities and keep growing, and TS's scale and engineering culture fit exactly what I want."

**Explanation:** Show you know TS (scale, global clients, learning culture) and connect it to *your* goals. Interviewers reported asking about **TS's recent achievements/competitors** — glance at recent TS news tonight (revenue, major deals, AI initiatives) so you can mention one.

**Possible Follow-ups:** What do you know about TS? Who are TS's competitors? (Infosys, Wipro, Accenture, Cognizant, HCLTech.) • **Probability: 🔥 High**

---
**Q103. "Tell me about a conflict with a team member and how you resolved it." (STAR)**

**Sample answer (template):** "**(Situation)** A teammate and I disagreed on an approach — I favored [X] for maintainability, he favored [Y] for speed. **(Task)** We needed to decide without stalling the sprint. **(Action)** Instead of pushing my view, I set up a short discussion, we listed the trade-offs on both sides, and I proposed we prototype the risky part to get data. **(Result)** The prototype showed [Y] had a scaling issue we hadn't seen, so we went with a hybrid; more importantly it kept the relationship collaborative. I've learned that disagreements are best resolved with **data and respect**, not authority."

**Explanation:** Show **maturity, empathy, and objectivity** — resolve with facts, keep it professional, focus on the outcome and what you learned. Avoid stories where you're the "hero" and others are "wrong."

**Possible Follow-ups:** How do you handle a teammate who resists your idea? How do you give critical feedback? • **Probability: Medium/High**

---
**Q104. "How do you handle a missed deadline or last-minute changes to work you spent weeks on?"**

**Sample answer:** "If I sense a deadline is at risk, I **communicate early** rather than surprise anyone — I flag it, explain the cause, and propose options (re-scope, get help, or adjust the date). For last-minute changes, I stay **adaptable** — requirements evolve, and reacting negatively doesn't help. I try to understand the *why* behind the change, assess the impact honestly, and re-plan. I'd rather deliver the right thing a bit later than the wrong thing on time."

**Explanation:** TS values **communication, adaptability, and ownership** — services work is client-driven and changes constantly. • **Probability: Medium**

---
**Q105. "What is your notice period? Are you open to relocation / different shifts?"**

**Sample answer:** "My notice period is [X days/months], and I can [try to negotiate an earlier release / start immediately if buyout is possible]. I'm open to relocation and flexible about work location. I understand services roles can involve different shifts or client hours, and I'm comfortable with reasonable flexibility."

**Explanation:** Be **honest and flexible** — rigidity here can cost the offer. If your notice is long, mention buyout/early-release possibility. Openness to relocation/shifts is a plus for TS.

**Possible Follow-ups:** Can you negotiate the notice period? Any location constraints? • **Probability: 🔥 High**

---
**Q106. "What are your salary expectations? Is it negotiable?" ⭐ (Handle carefully)**

**Sample answer:** "My current CTC is [X]. Based on my 4 years of experience and the senior scope of this role, I'm looking for a hike in the range of [realistic %, typically 20–40% for a switch], but I'm **open to discussion** and flexible for the right role and growth opportunity at TS."

**Explanation:** Give a **researched, realistic range** and signal flexibility. Interview experiences note TS has role-based salary bands — an **unrealistic ask (e.g. 80–100%)** can quietly end the process. Anchor to market rate for your experience, and emphasize you value the role/growth, not just the number. Have your **current CTC and a minimum acceptable figure** clear in your head.

**Possible Follow-ups:** Do you have other offers? What's the minimum you'd accept? • **Probability: 🔥 High**

---
**Q107. Rapid-fire MR/HR questions — have a crisp line ready for each:**
- **"Your strengths?"** → Ownership, quick learner, strong fundamentals + one example.
- **"Your weakness?"** → A real, improving one ("I used to over-engineer; I've learned to ship the simplest thing that works and iterate"). Never "I'm a perfectionist."
- **"Where do you see yourself in 5 years?"** → Growing into a tech lead/architect role, deeper ownership, mentoring.
- **"Agile or Waterfall?"** → Agile — sprints, standups, iterative delivery; briefly describe your process.
- **"What motivates you?"** → Solving hard problems, shipping impact, learning.
- **"Do you have other offers?"** → Be honest but not pushy; "I'm exploring a couple of opportunities, but TS is a strong preference."
- **"Any questions for us?"** → **Always ask one:** about the team/tech stack/projects, growth path, or what success looks like in the first 6 months. *Never* say "no questions."

**Probability: 🔥 High**

---
<a name="mock"></a>
## 11. 60-Minute Mock Interview

> **How to use this:** Set a timer. Have someone ask these, or answer out loud yourself and check against the earlier sections. Questions are ordered exactly as a TS panel typically flows: **warm-up → core tech → deep dive → coding → design/scenario → managerial → HR → your questions.** Evaluation criteria are given so you can self-score.

### Round 1 — Technical (0:00–0:35)

**Phase A — Warm-up & profile (0:00–0:05)**
1. *Tell me about yourself and your current project.* → [Q98, Q99]
2. *Which part of the stack are you strongest in — frontend or backend?*
> **Evaluation:** clear, structured, ~90s, sets up your strengths. Confidence without rambling.

**Phase B — Node.js core (0:05–0:13)**
3. *Node is single-threaded — how does it handle thousands of concurrent requests?* → [Q1, Q12]
4. *Explain the event loop and its phases.* → [Q6]
5. *What's the output order of `setTimeout`, `setImmediate`, `Promise.then`, and `process.nextTick`?* → [Q7]
6. *Callback vs promise vs async/await — and what is callback hell?* → [Q8]
7. *How would you handle a CPU-intensive task without blocking the event loop?* → [Q14]
> **Evaluation:** Do you distinguish JS single-thread vs libuv thread pool? Correct micro/macrotask ordering? Mentions worker_threads for CPU work?

**Phase C — React (0:13–0:22)**
8. *What is the Virtual DOM and how does reconciliation work? Why are keys important?* → [Q34, Q39]
9. *Explain `useEffect` — what's the difference between no dependency array, empty array, and with dependencies?* → [Q37]
10. *`useMemo` vs `useCallback` — with a real example.* → [Q38]
11. *A component is re-rendering too often and the page feels slow. How do you diagnose and fix it?* → [Q44]
12. *State vs props; controlled vs uncontrolled components.* → [Q33, Q36]
13. *Explain the Redux data flow. Have you used Redux Toolkit?* → [Q43]
> **Evaluation:** Correct dependency-array semantics, names the Profiler, distinguishes value vs function memoization, clear one-way Redux flow.

**Phase D — Express & databases (0:22–0:30)**
14. *What is middleware in Express? What does `next()` do?* → [Q22]
15. *How does JWT authentication work — the three parts of a token?* → [Q25]
16. *How do you handle errors centrally in Express?* → [Q28]
17. *Why MongoDB over a relational DB? Explain the aggregation pipeline.* → [Q51, Q52]
18. *Types of SQL joins? Then: write a query for the 2nd highest salary — and now the Nth.* → [Q57, Q58]
19. *Difference between WHERE and HAVING; DELETE vs TRUNCATE vs DROP.* → [Q67, Q66]
> **Evaluation:** Fluent middleware/`next()` explanation, correct JWT structure, can write the Nth-salary query in ≥2 ways (mentions DENSE_RANK).

**Phase E — Live coding (0:30–0:35)**
20. *Write a `debounce` function and explain it.* → [Q81]  — OR —
21. *Two Sum in O(n); then reverse a string / check palindrome without built-ins.* → [Q83, Q85, Q86]
> **Evaluation:** Thinks aloud, states complexity, handles edge cases, clean working code on paper.

### Round 2 — Managerial / Design (0:35–0:50)

22. *Walk me through your project architecture and the biggest technical decision you made.* → [Q99]
23. *How would you scale your Node app to handle 10x traffic?* → [Q72, Q19]
24. *Design a notification system for millions of users.* → [Q73]
25. *Tell me about the biggest production issue you solved.* → [Q100]
26. *Microservices vs monolith — how do services communicate, and how do you handle a transaction across them?* → [Q74]
27. *Tell me about a conflict with a teammate and how you resolved it.* → [Q103]
> **Evaluation:** Structured design (requirements → components → scale → trade-offs), real metrics in the production story, mature STAR-based conflict answer, honest ownership.

### Round 3 — HR (0:50–1:00)

28. *Why are you leaving your current company? Why TS?* → [Q101, Q102]
29. *What are your salary expectations? Is it negotiable?* → [Q106]
30. *Notice period? Open to relocation and flexible shifts?* → [Q105]
31. *Where do you see yourself in 5 years? Any questions for us?* → [Q107]
> **Evaluation:** Positive framing, realistic salary range, flexibility, and **you ask at least one thoughtful question.**

### Overall scoring rubric (rate yourself /5 each)
| Dimension | What "5" looks like |
|-----------|---------------------|
| **Fundamentals** | Explains *why*, not just *what*; correct on event loop, hooks, joins, ACID. |
| **Depth (seniority)** | Trade-offs, scaling, production instincts, names real tools. |
| **Coding** | Working code, states complexity, edge cases, thinks aloud. |
| **Communication** | Structured, concise, confident, honest when unsure. |
| **Project ownership** | Deep, specific, can defend every choice on the resume. |
| **HR fit** | Positive, flexible, realistic, asks good questions. |

**Target:** ≥4 across the board. Anything ≤3 → revisit that section tonight.

---
<a name="checklist"></a>
## 12. Final Night-Before Checklist

**Technical must-knows (if short on time, these are the highest-ROI):**
- [ ] Node **event loop** + phases + micro/macrotask ordering (Q6, Q7)
- [ ] **Single-thread vs libuv** thread pool; handling CPU work (Q1, Q12, Q14)
- [ ] **async/await, promises**, Promise.all/race/allSettled (Q8)
- [ ] **useEffect** dependency array + cleanup (Q37)
- [ ] **useMemo vs useCallback vs React.memo** (Q38, Q44)
- [ ] **Virtual DOM + reconciliation + keys** (Q34, Q39)
- [ ] **props vs state**, controlled vs uncontrolled (Q33, Q36)
- [ ] **Redux flow** (Q43)
- [ ] **Express middleware + next()**, JWT auth, error handling (Q22, Q25, Q28)
- [ ] **Why MongoDB**, aggregation pipeline (Q51, Q52)
- [ ] **SQL joins**, **Nth highest salary** (2+ ways), WHERE vs HAVING, DELETE/TRUNCATE/DROP, normalization (Q57, Q58, Q66, Q67, Q68)
- [ ] **ACID + indexes + query optimization** (Q59, Q60, Q61)
- [ ] Coding: **debounce, Two Sum, reverse/palindrome, second-highest-salary SQL** (Q81, Q83, Q85, Q86, Q58)

**Project prep:**
- [ ] Can you draw your architecture in 2 minutes?
- [ ] Can you defend every technology choice ("why Mongo here, Postgres there")?
- [ ] One solid **production issue** story in STAR form, with metrics.
- [ ] Know your resume cold — assume every line will be questioned.

**HR prep:**
- [ ] Rehearsed "tell me about yourself," "why TS," "why leaving."
- [ ] Clear on **current CTC, expected range, minimum acceptable, notice period.**
- [ ] One recent TS fact (revenue/deal/AI initiative) to mention.
- [ ] Two questions ready to ask the interviewer.

**Logistics:**
- [ ] Resume (2–3 copies), photo ID, photos, education + experience certificates, payslips.
- [ ] Venue location & travel time confirmed — **reach early** (walk-ins have queues).
- [ ] Formal dress, charged phone, water, a pen.
- [ ] Sleep well — a rested brain beats one more hour of cramming.

**Mindset:** You have 4 years of real experience — you *know* this. Explain the *why*, stay calm, think aloud, be honest when unsure. It's a conversation, not an interrogation. You've got this, Raju. 💪

---

*Sources for reported questions: candidate interview experiences on GeeksforGeeks, AmbitionBox, Glassdoor, Medium, Credo Systemz, Internshala, PrepInsta, Campus Monk, Unstop, InterviewBit, LinkedIn, and Reddit (r/developersIndia). Probability ratings reflect how frequently each topic recurred across these experiences. Verify current TS news and your own project details before the interview.*









