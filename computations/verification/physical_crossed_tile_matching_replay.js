"use strict";
const assert = require("node:assert/strict");
const bit = n => 1 << n;
const pop = n => { let s = 0; for (; n; n &= n - 1) s++; return s; };
const edges = n => Array.from({length: n*n}, (_, k) => [Math.floor(k/n), n+k%n]);
function forest(n, all, mask, priority) {
  const parent = Array.from({length:n}, (_, i) => i);
  const root = i => { while (parent[i] !== i) i = parent[i]; return i; };
  let T = 0, R = 0;
  for (const k of priority) if (mask & bit(k)) {
    const [u,v] = all[k].map(root);
    if (u !== v) { parent[u] = v; T |= bit(k); R++; }
  }
  return {T,R};
}
function maximumMatching(n, adj) {
  let reachable = 1;
  for (const choices of adj) {
    let next = reachable;
    for (let S = 0; S < bit(n); S++) if (reachable & bit(S)) {
      for (let b = choices & ~S; b; b &= b-1) next |= bit(S|(b&-b));
    }
    reachable = next;
  }
  let ans = 0;
  for (let S = 0; S < bit(n); S++) if (reachable & bit(S)) ans = Math.max(ans,pop(S));
  return ans;
}
let graphs = 0, coverChecks = 0;
const maximalCovers = [0,0,0,0];
for (let n = 2; n <= 4; n++) for (let H = 0; H < bit(n*n); H++) {
  const all = edges(n);
  const adj = Array.from({length:n}, (_, i) => (H >> (i*n)) & (bit(n)-1));
  const degree = maximumMatching(n,adj);
  const present = all.filter((_,k) => H & bit(k));
  const d = [0,0,0,0,0];
  for (let C = 0; C < bit(2*n); C++) {
    if (pop(C) >= 4) continue;
    if (!present.every(([u,v]) => C & (bit(u)|bit(v)))) continue;
    let privateVertices = 0;
    for (const [u,v] of present) if (pop(C & (bit(u)|bit(v))) === 1) privateVertices |= C & (bit(u)|bit(v));
    if (privateVertices === C) d[pop(C)]++;
  }
  for (let k = 1; k <= 4; k++) {
    const a = d.slice(0,k).reduce((x,y)=>x+y,0);
    maximalCovers[k-1] = Math.max(maximalCovers[k-1],a);
    assert.ok(a <= bit(k-1));
    let choice = 1, alternating = 0;
    for (let j = 1; j <= a; j++) {
      choice = choice*(a-j+1)/j; alternating += (j%2 ? 1 : -1)*choice;
    }
    assert.equal(Number(H!==0)*(1-alternating),Number(degree>=k));
    coverChecks++;
  }
  graphs++;
}
assert.deepEqual([graphs,coverChecks,...maximalCovers],[66064,264256,1,2,4,8]);

let intervalChecks = 0, connected = 0;
for (let shift = 0; shift < 8; shift++) {
  const all = edges(3), order = all.map((_,k)=>(k+shift)%9), intervals = new Map();
  for (let H = 0; H < 512; H++) {
    const {T,R} = forest(6,all,H,order);
    if (R !== 5) continue;
    if (!intervals.has(T)) intervals.set(T,[]);
    intervals.get(T).push(H); connected++;
  }
  for (const [T,hs] of intervals) {
    const possible = all.reduce((M,_,j)=>!(T&bit(j)) && forest(6,all,T|bit(j),order).T===T ? M|bit(j) : M,0);
    const prediction = [];
    for(let sub=possible;;sub=(sub-1)&possible) {
      prediction.push(T|sub); if(!sub) break;
    }
    assert.deepEqual(hs,prediction.sort((a,b)=>a-b)); intervalChecks++;
  }
}
assert.deepEqual([connected,intervalChecks],[1640,648]);

let localChecks = 0;
for (let r = 2; r <= 4; r++) {
  const all = edges(r), order = all.map((_,k)=>k), monotone = [];
  for(let X=1;X<bit(r);X++) for(let Y=1;Y<bit(r);Y++) {
    if(pop(X)!==pop(Y) || pop(X)<r-1) continue;
    const x = order.slice(0,r).filter(i=>X&bit(i)), y = order.slice(0,r).filter(i=>Y&bit(i));
    monotone.push({x,y,M:x.reduce((p,i,k)=>p|bit(r*i+y[k]),0)});
  }
  for (let H=0; H<bit(r*r); H++) {
    const b = monotone.find(({M})=>(M&H)===M);
    if (!b) continue;
    const L=b.x.length, R=forest(2*r,all,H,order).R;
    let G=0,S=0,previous=-1;
    for(let j=0;j<L;j++){
      const i=b.x[j], k=b.y[j];
      if ((H & all.reduce((z,[u,v],a)=>u===i||v===r+k?z|bit(a):z,0))!==bit(r*i+k)) continue;
      if(previous<0 || i!==b.x[previous]+1 || k!==b.y[previous]+1) S++;
      previous=j; G++;
    }
    assert.ok(G>=L-2*(R-L) && S<=2*(r-G)+1); localChecks++;
  }
}
assert.equal(localChecks,41127);
console.log({graphs,coverChecks,maximalCovers,connected,intervalChecks,localChecks});
