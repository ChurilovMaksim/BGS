#!/usr/bin/env node
'use strict';
// Exact integer finite identities for BGS-TRACE-986.
// All four-copy transition matrices use the common denominator 5^4 per step.
// This checks algebra, masks and lift multiplicities, not any asymptotic estimate.
const check = (v, label) => { if (!v) throw new Error(label); };
const make = (n, f) => Array.from({length: n}, (_, i) =>
  Array.from({length: n}, (_, j) => f(i, j)));
const zeros = n => make(n, () => 0n);
const eye = n => make(n, (i,j) => i === j ? 1n : 0n);
const plus = (a,b) => make(a.length, (i,j) => a[i][j]+b[i][j]);
const minus = (a,b) => make(a.length, (i,j) => a[i][j]-b[i][j]);
function mul(a,b) {
  const n=a.length, c=zeros(n);
  for (let i=0;i<n;++i) for(let k=0;k<n;++k)
    if(a[i][k]!==0n) for(let j=0;j<n;++j)
      c[i][j]+=a[i][k]*b[k][j];
  return c;
}
const trace = a => a.reduce((s,r,i)=>s+r[i],0n);
const same = (a,b) => a.every((r,i)=>r.every((x,j)=>x===b[i][j]));
function powers(a,n) {
  const out=[eye(a.length)];
  for(let i=1;i<=n;++i) out.push(mul(out[i-1],a));
  return out;
}
const H=[[3n,4n],[4n,-3n]];
const labels=Array.from({length:16},(_,i)=>[i>>3&1,i>>2&1,i>>1&1,i&1]);
const V=make(16,(i,j)=>labels[i].reduce((s,c,k)=>s*H[c][labels[j][k]],1n));
const paired=labels.map(([a,b,c,d])=>(a===c&&b===d)||(a===d&&b===c));
check(paired.filter(Boolean).length===6,'duplicate pairing');
const Q=make(16,(i,j)=>i===j&&paired[i]?1n:0n);
const C=minus(eye(16),Q);
const vp=powers(V,4);
const mv=a=>mul(mul(Q,a),Q);
const moments=vp.map(mv);
const first=[zeros(16)];
const cvp=powers(mul(C,V),3);
for(let m=1;m<=4;++m) {
  first.push(mv(mul(V,cvp[m-1])));
  let fromFirst=zeros(16);
  for(let j=1;j<=m;++j) fromFirst=plus(fromFirst,mul(first[j],moments[m-j]));
  check(same(fromFirst,moments[m]),'first-return convolution');
}
function words(alphabet,n,f,w=[]) {
  if(w.length===n) { f(w); return; }
  for(const a of alphabet) { w.push(a); words(alphabet,n,f,w); w.pop(); }
}
const all=labels.map((_,i)=>i), small=all.filter(i=>paired[i]);
const checks=[];
for(const K of [0,1]) {
  const hit=(i,j)=>paired[i]&&paired[j]&&Math.abs(labels[i][0]-labels[j][0])<=K;
  const S=make(16,(i,j)=>hit(i,j)?V[i][j]:0n), R=minus(V,S), rp=powers(R,4);
  for(const m of [2,3,4]) {
    const count=Array(m+1).fill(0n);
    words(all,m,w=>{
      let p=1n, k=0;
      for(let j=0;j<m;++j) {
        const a=w[j], b=w[(j+1)%m]; p*=V[a][b]; k+=Number(hit(a,b));
      }
      count[k]+=p;
    });
    let telescope=0n, markedTangent=0n, doubleTagged=0n;
    for(let j=0;j<m;++j)
      telescope+=trace(mul(mul(vp[m-1-j],S),rp[j]));
    for(let j=0;j<m;++j)
      markedTangent+=trace(mul(mul(vp[m-1-j],S),vp[j]));
    for(let i=0;i<m;++i) for(let j=i+1;j<m;++j)
      doubleTagged+=trace(mul(mul(mul(mul(vp[i],S),vp[j-i-1]),S),vp[m-j-1]));
    const tagged1=count.reduce((a,x,k)=>a+BigInt(k)*x,0n);
    const tagged2=count.reduce((a,x,k)=>a+BigInt(k*(k-1)/2)*x,0n);
    const union=count.slice(1).reduce((a,b)=>a+b,0n);
    check(union===telescope && union===trace(vp[m])-trace(rp[m]),'first mark union');
    check(tagged1===markedTangent && tagged2===doubleTagged,'signed tagged moments');
    checks.push({width:K,clock:m,first_mark:union.toString(),tagged1:tagged1.toString(),tagged2:tagged2.toString()});
  }
  const short=moments[1], long=moments[2], shortR=minus(short,S);
  const viaGrid=trace(mul(mul(short,long),short))-trace(mul(mul(shortR,long),shortR));
  let brute=0n;
  words(small,3,w=>{
    if(hit(w[0],w[1])||hit(w[2],w[0]))
      brute+=V[w[0]][w[1]]*vp[2][w[1]][w[2]]*V[w[2]][w[0]];
  });
  check(viaGrid===brute,'paired grid with unchecked gap');
}
const mod=(a,n)=>((a%n)+n)%n;
let aliasChecks=0, seamChecks=0;
for(let d=2;d<=23;++d) for(let p=0;p<d;++p) for(let q=0;q<d;++q) {
  const p1=mod(3*p-2*q,d),q1=mod(3*q-4*p,d);
  let count=0;
  for(let e=0;e<2;++e) {
    const source=3*p-p1-e*d-2*q,target=3*p1-p+e*d+2*q1;
    if(mod(source,2*d)===0&&mod(target,2*d)===0) ++count;
  }
  check(count===1,'unique two-lift Poisson alias'); ++aliasChecks;
}
for(const N of [41,81,101,1681]) for(let x=0;x<N;++x) for(let l=-Math.floor(N/20);l<=Math.floor(N/20);++l) {
  if(x-l<0||x-l>=N) {
    const midpointTwice=mod(2*x-l,2*N);
    check(10*midpointTwice<2*N||10*midpointTwice>18*N,'interior cutoff seam');
    ++seamChecks;
  }
}
process.stdout.write(JSON.stringify({
  status:'pass', fourfold_dimension:16, pairing_union_rank:6,
  fixed_grid_gaps:[1,2,1], first_return_convolution_clocks:4,
  exact_two_lift_aliases:aliasChecks, exact_seam_wrap_cases:seamChecks,
  signed_integer_numerators:checks,
  scope:'finite exact bookkeeping and lift/seam checks only'
})+'\n');
