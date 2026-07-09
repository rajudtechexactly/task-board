# STEP 1 — Infosys Interview Process (React GenAI Developer, 3–5 yrs)

> Grounded in 2024–2026 first-person accounts (GeeksforGeeks, Medium, LinkedIn) plus Glassdoor/AmbitionBox/Levels.fyi aggregate data. "React GenAI Developer" is not a single documented pipeline — it maps to a **lateral Senior Software Engineer / Technology Analyst (JL4–JL5)** role, and the process is assembled from Infosys React, GenAI, and general-lateral experiences.

## 1. Number of rounds — the realistic picture

Expect a **3–4 round funnel**, sometimes compressed into a single day for experienced/AI hires:

1. **Online / Coding Assessment** (screening; can be waived for strong referrals or senior laterals)
2. **Technical Round — L1** (+ **L2** for AI/"critical" roles)
3. **Managerial round** (design + behavioral; sometimes merged with L2)
4. **HR round** (fitment, notice period, CTC)

| Source (year) | Reported sequence |
|---|---|
| Glassdoor React Developer (2024–25) | resume shortlist → technical → management → HR |
| Dataford AI Engineer guide (2026) | 4 rounds over 3–5 weeks: Online Assessment → Technical → Managerial → HR; "often consolidates multiple rounds into a single day" |
| InterviewBit (2024) | Same as freshers; "for critical roles, two technical rounds then HR" |
| GeeksforGeeks (2024–25) | Coding Assessment → Technical (DSA) → Technical + Behavioral/HR |
| Glassdoor React mid-level (2025) | Some laterals get just 2: technical skill round + HR |

**Bottom line:** A frontend-only lateral skews to **2 rounds** (Tech + HR). A React **GenAI** / "critical" role skews to **3–4** (L1 tech, L2 tech/managerial, HR).

## 2. Round-by-round breakdown

### Online / Coding Assessment
- **Platform:** HackerRank (SP/DSE/HackWithInfy) and Infosys's own InfyTQ contest platform.
- **SP/DSE track (documented):** 3 coding problems / **180 minutes**, mixed (e.g. 2 medium + 1 hard).
- **AI/GenAI laterals:** frequently report a general DSA screen or *2 coding questions in a preferred language* — sometimes the OA is waived entirely for referrals.
- **Fresher aptitude battery** (Reasoning/Math/Verbal/Pseudocode/Puzzles, ~100 min) is usually **skipped** for experienced laterals.

### L1 — Technical (Applied / Implementation depth)
Interviewers test *"whether you've actually built something — not just read about it."* Typical duration **45–90 min**.
- **React role:** hooks (`useState`/`useEffect`/`useMemo`/`useCallback`/custom), `useEffect` ↔ lifecycle, debouncing, lazy-loading/code-splitting, class→hooks conversion, Redux, performance, plus a **short live coding task** (build+render a component in a shared editor, ~5–6 min).
- **GenAI role (L1 = "Applied AI + Backend"):** fine-tune vs prompt engineering, token limits on app design, managing OpenAI/Azure rate limits, logging/monitoring LLM failures, temperature vs top_p, caching LLM responses for cost, how streaming responses work.
- **Always bundled with core web:** HTML5 semantic/void elements, CSS (flexbox/grid), Promises/async-await, closures, HTTP methods, Git.

### L2 — Technical (Design / Optimization / Consulting)
For AI/critical roles the L2 is about *"decision-making, cost-awareness, and client communication."* Often merged with the managerial round.
- Design an RFP-analysis automation with GenAI; prevent enterprise-data leakage into public models; define KPIs for GenAI success; OpenAI vs open-source selection; SLM vs LLM; reduce inference cost; risks in regulated industries.
- **SP-track L2 (documented, 1.5 hr):** 2 medium DSA (e.g. *Insert Interval*, *Circular Tour*), a medium SQL query, project deep-dive, system design (Singleton, Interface Segregation), cloud/sockets.

### Managerial round
- Leadership, cross-functional collaboration, past-project error-resolution scenarios, front-end/solution architecture, technical risk planning, and "why you chose this approach."

### HR round
- Fitment, communication, notice period, salary expectations. Often loops back to your projects (e.g. "questions mostly related to projects and RAG").

### L3?
No reliable first-person source shows a distinct **L3** for this band. The "third touchpoint" is the **Managerial** round, not an L3 technical.

## 3. Duration, difficulty, focus

| Round | Typical duration |
|---|---|
| OA (SP/DSE) | 180 min / 3 problems |
| Technical (general SWE) | 30–45 min |
| Technical (AI/SP deep) | 60–90 min |
| React tech + HR (virtual) | 30–45 min each |
| Full loop → offer | ~12 days (Sr SWE); 19–25 days (React Dev) |

**Self-reported difficulty (Glassdoor):** Senior Software Engineer **2.8/5** (67% positive), React Developer **2.5–3.0/5**, AI Engineer **2.3/5**. → **Moderate**, not brutal. Depth of *your own project* matters more than trick DSA.

**What interviewers reward:** clear reasoning about *trade-offs* (why Redux vs Context, why RAG vs fine-tune, why this chunking strategy), honest project ownership, and communication — this is a client-facing consulting company.

## 4. Compensation (3–5 yrs band)

| Data point | Figure |
|---|---|
| Infosys React Developer (Glassdoor) | ₹3.7L–9.0L typical; higher percentiles to ~₹20L+ |
| 3–4 yr experienced UI dev | ₹5.8–8.5 LPA |
| SWE bands (Levels.fyi India) | JL3B ₹516K → JL6A ₹1.05M; median ~₹830K |
| Specialist Programmer L2 offer (first-person, 2024–25) | **₹13 LPA** (L1 ≈ 9.5, DSE ≈ 6.5) |
| Specialist Programmer range | ₹10–21 LPA |
| GenAI premium | ~40–60% over equivalent SWE |

**Realistic target for a 3–5 yr React+GenAI lateral (JL4/JL5):** **₹8–16 LPA** on a standard lateral offer, up to **~₹18–21 LPA** on the Specialist Programmer / high-demand GenAI track. Usually 10–15% variable + heavy PF (reduces in-hand).

**Negotiation tips:** anchor on your GenAI skill premium; get the split (fixed/variable/joining bonus) in writing; Infosys is flexible on notice-period buyout for in-demand skills.

## 5. Infosys-specific context to name-drop
- **Infosys Topaz** — Infosys's AI-first GenAI platform (services + solutions + platforms).
- **Topaz Fabric** — composable AI-agents platform.
- **Responsible AI Suite** — "Scan, Shield, Steer" framework (bias/privacy/transparency). Expect responsible-AI + data-leakage questions tied to this.
- RAG is described internally as *"a core component of almost every AI solution built at Infosys."* Knowing RAG deeply is the single highest-leverage prep.

## 6. Your 3-round game plan
1. **L1:** nail React fundamentals + a clean live-coding component + core JS. Bundle in HTML/CSS/HTTP.
2. **L2:** defend a GenAI architecture end-to-end (RAG pipeline, cost/latency/accuracy trade-offs) and walk your resume project at the "why" level.
3. **Managerial + HR:** STAR stories (see `07-behavioral-star.md`), risk planning, client communication, honest CTC/notice conversation.
