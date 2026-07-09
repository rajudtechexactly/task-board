# STEP 5 — Coding Problems (Infosys, with solutions)

> Infosys React rounds = theory-heavy + **1–2 live coding tasks** (CodeSandbox) + 1–2 predict-output. The SP/DSE/HackWithInfy online test adds DSA (arrays/strings/DP). Below: working solutions for the most-reported tasks.

---

## A. React machine-coding (live editor)

### A1. Counter with hooks ⭐⭐⭐⭐⭐
```jsx
function Counter(){
  const [count,setCount]=useState(0);
  return (
    <div>
      <button onClick={()=>setCount(c=>c-1)}>-</button>
      <span>{count}</span>
      <button onClick={()=>setCount(c=>c+1)}>+</button>
    </div>
  );
}
```
Use the functional updater `c=>c+1` so rapid clicks batch correctly.

### A2. Fetch a list from an API ⭐⭐⭐⭐⭐ *(Infosys-reported)*
```jsx
function Users(){
  const [users,setUsers]=useState([]);
  const [loading,setLoading]=useState(true);
  const [error,setError]=useState(null);
  useEffect(()=>{
    const ctrl=new AbortController();
    fetch('https://jsonplaceholder.typicode.com/users',{signal:ctrl.signal})
      .then(r=>{ if(!r.ok) throw new Error(r.status); return r.json(); })
      .then(setUsers).catch(e=>{ if(e.name!=='AbortError') setError(e.message); })
      .finally(()=>setLoading(false));
    return ()=>ctrl.abort();          // cleanup → no leak / state-on-unmounted
  },[]);
  if(loading) return <p>Loading…</p>;
  if(error) return <p>Error: {error}</p>;
  return <ul>{users.map(u=><li key={u.id}>{u.name}</li>)}</ul>;
}
```

### A3. Pass API data across components (child fetch → parent render) ⭐⭐⭐⭐ *(Infosys-reported)*
Lift state up: fetch in the parent (or in a child via a callback prop `onData`), store in parent state, pass down to siblings via props.

### A4. Debounced search input ⭐⭐⭐⭐⭐ *(Infosys-reported)*
```jsx
function useDebounce(value,delay=500){
  const [v,setV]=useState(value);
  useEffect(()=>{ const id=setTimeout(()=>setV(value),delay); return ()=>clearTimeout(id); },[value,delay]);
  return v;
}
function Search(){
  const [q,setQ]=useState(''); const dq=useDebounce(q,500);
  useEffect(()=>{ if(dq) fetch(`/api/search?q=${dq}`); },[dq]); // one call after typing stops
  return <input value={q} onChange={e=>setQ(e.target.value)} />;
}
```

### A5. Class lifecycle → hooks conversion ⭐⭐⭐⭐ *(Infosys-reported)*
```jsx
// class: componentDidMount + componentWillUnmount
useEffect(()=>{
  const id=setInterval(tick,1000);   // didMount
  return ()=>clearInterval(id);       // willUnmount
},[]);
```

### A6. Controlled `<datalist>` autocomplete ⭐⭐⭐ *(Infosys Aug 2025)*
```jsx
function Auto({options}){
  const [val,setVal]=useState('');
  return (<>
    <input list="opts" value={val} onChange={e=>setVal(e.target.value)} />
    <datalist id="opts">{options.map(o=><option key={o} value={o}/>)}</datalist>
  </>);
}
```

### A7. `withAuth` HOC ⭐⭐⭐ *(Infosys-reported)*
```jsx
const withAuth = Wrapped => props => {
  const user = useAuth();
  if(!user) return <Navigate to="/login" />;
  return <Wrapped {...props} user={user} />;
};
```

Other reported/common React MC: Todo CRUD, Star rating, Accordion, Pagination, Typeahead, Modal, Theme toggle (Context), Countdown timer (cleanup), Nested comments (recursion).

---

## B. JavaScript polyfills / implementations

### B1. debounce & throttle ⭐⭐⭐⭐⭐ (see `02-javascript-questions.md` §13)

### B2. Function.prototype.bind / call / apply ⭐⭐⭐⭐⭐ *(Infosys-reported)*
```js
Function.prototype.myCall=function(ctx,...args){
  ctx=ctx||globalThis; const key=Symbol();
  ctx[key]=this; const res=ctx[key](...args); delete ctx[key]; return res;
};
Function.prototype.myApply=function(ctx,args=[]){ return this.myCall(ctx,...args); };
Function.prototype.myBind=function(ctx,...pre){
  const fn=this; return function(...rest){ return fn.myCall(ctx,...pre,...rest); };
};
```

### B3. Array.prototype.map polyfill ⭐⭐⭐⭐
```js
Array.prototype.myMap=function(cb){
  const out=[]; for(let i=0;i<this.length;i++) if(i in this) out[i]=cb(this[i],i,this);
  return out;
};
```
(filter/reduce/forEach follow the same shape.)

### B4. Promise.all ⭐⭐⭐⭐⭐
```js
function promiseAll(promises){
  return new Promise((resolve,reject)=>{
    const res=[]; let done=0;
    if(promises.length===0) return resolve(res);
    promises.forEach((p,i)=>{
      Promise.resolve(p).then(v=>{ res[i]=v; if(++done===promises.length) resolve(res); }, reject);
    });
  });
}
```
Preserves order, resolves `[]` on empty, rejects on first failure.

### B5. memoize ⭐⭐⭐⭐
```js
function memoize(fn){
  const cache=new Map();
  return function(...args){
    const k=JSON.stringify(args);
    if(cache.has(k)) return cache.get(k);
    const r=fn.apply(this,args); cache.set(k,r); return r;
  };
}
```

### B6. flatten (nested array) ⭐⭐⭐⭐
```js
const flatten=a=>a.reduce((f,x)=>f.concat(Array.isArray(x)?flatten(x):x),[]);
```

### B7. curry / deep clone / EventEmitter — see `02-javascript-questions.md` §9–10; EventEmitter:
```js
class EventEmitter{
  constructor(){ this.ev={}; }
  on(e,fn){ (this.ev[e]??=[]).push(fn); return this; }
  off(e,fn){ this.ev[e]=(this.ev[e]||[]).filter(f=>f!==fn); return this; }
  emit(e,...a){ (this.ev[e]||[]).forEach(f=>f(...a)); return this; }
}
```

### B8. Custom useState / useEffect (concept)
```js
// Simplified single-hook useState (illustrates closures + re-render)
let _state, _render;
function useState(init){
  _state = _state ?? init;
  const setState = v => { _state = typeof v==='function'? v(_state): v; _render(); };
  return [_state, setState];
}
```
Real React keeps an array of hook cells indexed by call order (why hooks must be top-level).

---

## C. Predict the output — see `02-javascript-questions.md` §1–3, 15 for the full worked set (event loop, closures in loops, hoisting/TDZ, `[]==[]`, `parseInt` radix, `this` in forEach).

---

## D. Array / string / object (JS + HackerRank DSA)

### D1. Count character frequency ⭐⭐⭐⭐⭐
```js
const freq=s=>[...s].reduce((m,c)=>(m[c]=(m[c]||0)+1,m),{});
```

### D2. Reverse / palindrome ⭐⭐⭐⭐⭐
```js
const rev=s=>[...s].reverse().join('');
const isPal=s=>s===rev(s);
```

### D3. Anagram check ⭐⭐⭐⭐
```js
const norm=s=>[...s.toLowerCase()].sort().join('');
const isAnagram=(a,b)=>norm(a)===norm(b);
```

### D4. Second largest ⭐⭐⭐⭐
```js
function secondLargest(a){
  let max=-Infinity, second=-Infinity;
  for(const n of a){ if(n>max){ second=max; max=n; } else if(n>second && n<max) second=n; }
  return second;
}
```

### D5. Find duplicates ⭐⭐⭐⭐
```js
function duplicates(a){
  const seen=new Set(), dup=new Set();
  for(const x of a){ seen.has(x)?dup.add(x):seen.add(x); }
  return [...dup];
}
```

### D6. Group / frequency map ⭐⭐⭐; array rotation ⭐⭐⭐:
```js
const rotate=(a,k)=>{ k%=a.length; return [...a.slice(-k),...a.slice(0,-k)]; };
```

### D7. Shallow vs deep copy (produce both) ⭐⭐⭐⭐⭐ *(Infosys-reported)* — see `02-javascript-questions.md` §9.

### D8. DSA tier (SP/DSE online test): Insert Interval, Circular Tour (gas station), binary search, linked-list reversal, longest common subsequence (DP). Practice on LeetCode; language Java/Python/C++ typical.

---

## E. Promises / async problems

### E1. Refactor promise chain → async/await ⭐⭐⭐⭐
```js
// chain
getUser(id).then(u=>getOrders(u.id)).then(render).catch(handle);
// async/await
async function load(id){
  try{ const u=await getUser(id); const o=await getOrders(u.id); render(o); }
  catch(e){ handle(e); }
}
```

### E2. Parallel independent calls
```js
const [a,b]=await Promise.all([fetchA(),fetchB()]); // not sequential awaits
```

### E3. delay / timeout helpers
```js
const delay=ms=>new Promise(r=>setTimeout(r,ms));
const timeout=(p,ms)=>Promise.race([p,delay(ms).then(()=>{throw new Error('timeout');})]);
```

---

## F. DOM / misc frontend coding

### F1. Event delegation
```js
list.addEventListener('click',e=>{ if(e.target.matches('li')) handle(e.target.dataset.id); });
```

### F2. Event bubbling vs capturing — `stopPropagation()`, `{capture:true}`, `preventDefault()` (see JS §12).

### F3. React.lazy + Suspense code splitting
```jsx
const Dash=React.lazy(()=>import('./Dash'));
<Suspense fallback={<Spinner/>}><Dash/></Suspense>
```

---

## Coding-round tips
- **Think aloud**, clarify inputs/edge cases (empty array, nulls, huge input) before coding.
- For React tasks: cleanup effects, correct `key`, functional state updates, handle loading/error.
- State time/space complexity for DSA.
- Prefer readable, correct code over clever one-liners; then optimize.
