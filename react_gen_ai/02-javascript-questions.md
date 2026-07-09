# STEP 3 — JavaScript Interview Questions (Infosys, 2023–2026)

> ⭐ frequency. Infosys/TCS/Capgemini love **"predict the output and explain why."** Each core concept below has a crisp definition + the trap that trips candidates. Verbatim-reported-at-Infosys items are tagged.

---

## 1. Closures ⭐⭐⭐⭐⭐

**What is a closure?** *(verbal, Infosys-reported)* A function bundled with references to its surrounding lexical scope — it "remembers" variables from where it was defined, even after that outer function has returned. Enables data privacy, function factories, currying, memoization, and the module pattern.

**The canonical loop trap:**
```js
for (var i=0;i<3;i++){ setTimeout(()=>console.log(i),0); } // 3 3 3
for (let i=0;i<3;i++){ setTimeout(()=>console.log(i),0); } // 0 1 2
```
`var` is function-scoped → one shared `i` (=3 by the time callbacks run). `let` is block-scoped → a fresh binding per iteration. **Fix without changing `var`:** IIFE capturing the value: `(function(j){ setTimeout(()=>console.log(j),0); })(i);`. *(Infosys variant loops 1..10, prints 11 ten times.)*

**Private counter (factory):**
```js
function makeCounter(){ let c=0; return { inc:()=>++c, get:()=>c }; }
```
Two calls produce independent counters — closures don't share state across invocations.

**Memory-leak angle:** a closure that captures a large object keeps it alive; null out references or scope narrowly.

---

## 2. Hoisting, TDZ, var/let/const ⭐⭐⭐⭐⭐

**What is hoisting?** *(verbal, Infosys-reported)* During the **creation phase**, declarations are registered before code runs. `var` is hoisted and initialized to `undefined`; `function` declarations are hoisted **fully** (callable before their line); `let`/`const` are hoisted but **uninitialized** — accessing them before declaration throws `ReferenceError` (the **Temporal Dead Zone**).

```js
console.log(x); var x=10;        // undefined
console.log(a); let a=5;         // ReferenceError (TDZ)
console.log(foo()); function foo(){return 'hi';} // 'hi'
console.log(bar); var bar=()=>1; // undefined (expression not hoisted)
```

| | var | let | const |
|--|--|--|--|
| Scope | function | block | block |
| Hoisted | yes→`undefined` | yes→TDZ | yes→TDZ |
| Redeclare | yes | no | no |
| Reassign | yes | yes | no |

**Lexical scope:** scope is determined by where code is *written*, not called. Inner functions can access outer variables (scope chain), not vice versa.

---

## 3. Execution context & event loop ⭐⭐⭐⭐⭐

**Execution context:** the environment a piece of JS runs in (Global EC + one per function call), each with a variable environment, scope chain, and `this`. Contexts stack on the **call stack** (LIFO).

**Event loop:** JS is single-threaded. Sync code runs on the call stack. Async callbacks queue: **microtasks** (Promise `.then`, `queueMicrotask`, `await` continuations) and **macrotasks** (`setTimeout`, `setInterval`, I/O, UI events). After each macrotask + when the stack is empty, the loop **drains ALL microtasks** before the next macrotask.

**Signature ordering question (Infosys/TCS):**
```js
console.log('Start');
setTimeout(()=>console.log('Timeout 1'),1000);
Promise.resolve().then(()=>console.log('Promise 1'));
setTimeout(()=>console.log('Timeout 2'),0);
Promise.resolve().then(()=>console.log('Promise 2'));
console.log('End');
// Start, End, Promise 1, Promise 2, Timeout 2, Timeout 1
```
Sync first (`Start`,`End`) → microtasks (`Promise 1/2`) → macrotasks in timer order (`Timeout 2` at 0ms, then `Timeout 1` at 1000ms).

**Senior trap — synchronous executor:**
```js
console.log(1);
new Promise(()=>console.log(4)); // executor runs SYNCHRONOUSLY
Promise.resolve().then(()=>console.log(2));
setTimeout(()=>console.log(3));
// 1, 4, 2, 3
```

---

## 4. Promises & async/await ⭐⭐⭐⭐⭐

**Promise:** an object representing the eventual result of an async op — states `pending → fulfilled | rejected`. Chain with `.then/.catch/.finally`. *(Write Promise syntax reported at Infosys Aug 2025.)*

**`Promise.all` vs `allSettled` vs `race` vs `any`:**
- `all` — resolves with all values; **rejects on first failure** (fail-fast).
- `allSettled` — waits for all; returns `[{status:'fulfilled',value} | {status:'rejected',reason}]`; never rejects.
- `race` — settles as soon as the first settles (resolve or reject).
- `any` — resolves with first fulfilled; rejects only if all reject (`AggregateError`).

**Classic async ordering (Wipro/Cognizant/Infosys):**
```js
async function a1(){ console.log('a1 start'); await a2(); console.log('a1 end'); }
async function a2(){ console.log('a2'); }
console.log('script start');
setTimeout(()=>console.log('setTimeout'),0);
a1();
new Promise(r=>{ console.log('promise1'); r(); }).then(()=>console.log('promise2'));
console.log('script end');
// script start, a1 start, a2, promise1, script end, a1 end, promise2, setTimeout
```
Everything after `await` becomes a microtask.

**async/await** is syntactic sugar over promises: `await` pauses the async function until the promise settles; use `try/catch` for errors. Sequential `await`s run serially — use `Promise.all` to parallelize independent calls.

---

## 5. `this` keyword ⭐⭐⭐⭐⭐

`this` is determined by **how a function is called**:
- Method call `obj.fn()` → `this` = `obj`.
- Plain call `fn()` → `this` = `undefined` (strict) / global (sloppy).
- Arrow functions have **no own `this`** — they inherit from the enclosing lexical scope.
- `call`/`apply` invoke with an explicit `this` (args list vs array); `bind` returns a new bound function.
- `new` → `this` = the new instance.

**Traps:**
```js
const obj={ y:'z', print:()=>this.y==='z' }; obj.print(); // false (arrow: this≠obj)
const {greet}=obj; greet();                                // this lost when detached
[1,2].forEach(function(){ this.x }); // this undefined; use arrow or pass thisArg
```
Arrows ignore `call/apply/bind` for `this`. This is why React class handlers needed `.bind(this)` or class-field arrows.

---

## 6. Prototype & inheritance ⭐⭐⭐⭐

**Prototypal inheritance:** objects delegate to their prototype via the `[[Prototype]]` chain. Property lookup walks the chain until found or `null`. `Foo.prototype` is the object instances delegate to; `instance.__proto__ === Foo.prototype`. `class` is syntactic sugar over this.

```js
function Dog(n){ this.name=n; }
Dog.prototype.speak=function(){ return this.name+' barks'; };
const d=new Dog('Rex');
d.hasOwnProperty('name');  // true (own)
d.hasOwnProperty('speak'); // false (on prototype)
```
`Object.create(proto)` makes a new object with `proto` as its prototype (`Object.create(null)` → no prototype). Methods on the prototype are shared (memory-efficient) vs defined in the constructor (per-instance).

---

## 7. Map / Set / WeakMap / WeakSet ⭐⭐⭐⭐

- **Map** — keys of any type, insertion-ordered, `.size`, directly iterable. Prefer over `{}` for frequent add/remove or non-string keys.
- **Set** — unique values, no coercion (`.has('1')` ≠ `.has(1)`), iterable.
- **WeakMap/WeakSet** — keys/values must be objects, held **weakly** (GC can collect them), **not iterable**, no `.size`. Use for private metadata and caches that shouldn't prevent GC.

```js
new Set([1,1,2,3]);        // {1,2,3}
new Set([1,2,3]).has('1'); // false (no coercion)
```

---

## 8. Symbol & BigInt ⭐⭐⭐

- **Symbol** — unique, immutable primitive; used as non-colliding object keys and well-known hooks (`Symbol.iterator`). `Symbol('x') !== Symbol('x')`.
- **BigInt** — arbitrary-precision integers beyond `Number.MAX_SAFE_INTEGER` (2⁵³−1); suffix `n`. `typeof 1n === 'bigint'`; `42n === 42` is `false`, `42n == 42` is `true`; can't mix BigInt and Number in arithmetic (`1n + 1` → TypeError).

---

## 9. Deep vs shallow copy ⭐⭐⭐⭐⭐ *(Infosys-reported)*

- **Shallow** (`{...obj}`, `Object.assign`, `slice`) — copies top level; nested objects remain **shared references**.
- **Deep** (`structuredClone(obj)`, `JSON.parse(JSON.stringify(obj))`, `_.cloneDeep`) — fully independent. JSON method drops functions/`undefined`/Symbols and mangles Dates; `structuredClone` handles most (not functions).

```js
const a={x:1,b:{c:2}}; const s={...a}; s.b.c=99;
a.b.c; // 99  ← nested object was shared
```

**Implement deep clone:**
```js
function deepClone(v){
  if(v===null || typeof v!=='object') return v;
  if(v instanceof Date) return new Date(v);
  if(Array.isArray(v)) return v.map(deepClone);
  return Object.fromEntries(Object.entries(v).map(([k,val])=>[k,deepClone(val)]));
}
```

---

## 10. Currying ⭐⭐⭐⭐

Transforming `f(a,b,c)` into `f(a)(b)(c)` — a series of unary functions using closures. Enables partial application/reuse.
```js
const sum = a => b => c => a+b+c;   sum(1)(2)(3); // 6
const infinite = a => b => b ? infinite(a+b) : a; infinite(1)(2)(3)(); // 6
```

---

## 11. Modules & ES6 ⭐⭐⭐⭐

- **CommonJS (`require`/`module.exports`)** — synchronous, runtime, dynamic; Node default (legacy).
- **ES Modules (`import`/`export`)** — static, async, **tree-shakeable**; browser + modern Node. Static structure lets bundlers drop unused exports (tree-shaking); CJS can't because requires are dynamic.
- **Destructuring / spread / rest:** `const {a,b}=obj`, `[...arr]`, `function f(...args)`. Rest must be last (`function(a,...rest,b)` → SyntaxError).
- **`??` vs `||`:** `0 || 10 → 10` (falsy), `0 ?? 10 → 0` (nullish only). **Optional chaining `?.`** short-circuits on null/undefined.
- **Arrow vs regular:** arrows have no own `this`/`arguments`, aren't constructable, and can't be generators.

---

## 12. DOM ⭐⭐⭐⭐

- **Event bubbling vs capturing:** an event travels down (capture) then up (bubble). Handlers default to bubble; `addEventListener(fn,{capture:true})` for capture. `stopPropagation()` halts travel; `preventDefault()` cancels default behavior. *(Infosys-reported.)*
- **Event delegation:** attach one listener to a parent and use `event.target` — handles dynamically added children and saves listeners.
- **`innerHTML` vs `textContent` vs `innerText`:** HTML parse (XSS risk) vs raw text vs rendered/visible text. **NodeList vs HTMLCollection:** static vs live.

---

## 13. Debouncing & throttling ⭐⭐⭐⭐⭐ *(Infosys-reported)*

- **Debounce** — run only after activity **stops** for N ms (search-as-you-type).
- **Throttle** — run at most **once per N ms** (scroll/resize/mousemove).

```js
function debounce(fn, delay){
  let t;
  return function(...args){
    clearTimeout(t);
    t = setTimeout(()=>fn.apply(this,args), delay);
  };
}
function throttle(fn, limit){
  let wait=false;
  return function(...args){
    if(wait) return;
    fn.apply(this,args); wait=true;
    setTimeout(()=>wait=false, limit);
  };
}
```

**React scenario (Infosys Aug 2025):** typing "Apple" fires an API call per keystroke — debounce it. Gotcha: a plain `debounce` **recreated each render** resets its timer — keep it stable with `useMemo`/`useRef`, or debounce inside `useEffect` with cleanup, or use `useDebounce`.

---

## 14. Memory leaks & garbage collection ⭐⭐⭐⭐ *(Infosys-reported: "how is memory management done in JS?")*

**GC = mark-and-sweep:** starting from roots (global, stack), the collector marks all **reachable** objects and sweeps the rest. Handles circular references (unlike reference counting). You can't force or prevent GC.

**Common leaks:** uncleared timers/intervals, forgotten event listeners, closures holding large objects, detached DOM nodes, accidental globals, unbounded caches (use WeakMap).

**In React:** subscriptions/timers/listeners set in `useEffect` must be cleaned up in the returned function — otherwise they leak and can trigger "state update on unmounted component." Use `AbortController` to cancel fetches on unmount.

---

## 15. Type coercion & output classics ⭐⭐⭐⭐

| Snippet | Output | Why |
|--|--|--|
| `"5"+2` / `"5"-2` | `"52"` / `3` | `+` concatenates with string; `-` coerces to number |
| `0.1+0.2 === 0.3` | `false` | IEEE-754 float rounding |
| `[2]==2` | `true` | array→primitive `"2"`→number `2` |
| `true==1` / `true===1` | `true` / `false` | `==` coerces, `===` checks type |
| `[]==[]` | `false` | different references |
| `null==undefined` / `null===undefined` | `true` / `false` | special `==` rule |
| `typeof null` | `"object"` | historical bug |
| `[31,2,8].sort()` | `[2,31,8]` | default sort is lexicographic |

Always answer **"what and why"** — Infosys explicitly asks for the reasoning.

---

## 16. Rapid-fire verbal set (drill for Infosys)
`==` vs `===` · `var/let/const` · shallow vs deep copy · closures · hoisting · event loop & call stack · `this` (arrow vs regular) · `call/bind/apply` · prototypal inheritance · Promise vs async/await · `map` vs `forEach` · `null` vs `undefined` · pure vs impure functions · debounce vs throttle · Map vs Object · spread vs rest · `slice` vs `splice` · synchronous vs asynchronous · higher-order functions.

> **Prep priority (5+ sources):** var/let loop closure · TDZ · promise+setTimeout ordering · classic async ordering · method-vs-detached `this` · arrow-as-method `this` · `__proto__` vs `prototype` · prototypal inheritance (verbal) · deep vs shallow + nested mutation · currying `sum(1)(2)(3)` · write debounce · React debounce-search scenario.
