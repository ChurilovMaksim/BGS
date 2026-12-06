'use strict';
// Finite exact forced-arrow replay. Does not verify the analytic asymptotic estimate.
function factorial(n) { let a = 1n; for (let j=2; j<=n; ++j) a*=BigInt(j); return a; }
function choose(n,k) { return factorial(n)/(factorial(k)*factorial(n-k)); }
function coeff(lengths) {
  let poly = [1n];
  for (const ell of lengths) {
    const next = Array(poly.length+ell-1).fill(0n);
    for (let j=0; j<poly.length; ++j) for (let k=0; k<ell; ++k)
      next[j+k] += poly[j]*choose(ell,k)*(k%2===0 ? 1n : -1n);
    poly=next;
  }
  const n=lengths.reduce((a,b)=>a+b,0), den=2520n;
  const integral=poly.reduce((a,b,j)=>a+b*(den/BigInt(j+1)),0n);
  const numerator=factorial(n-1)*integral;
  if (numerator%den!==0n) throw Error('nonintegral full-cycle count');
  return Number(numerator/den);
}
let seed=613;const rnd=n=>{seed=(1664525*seed+1013904223)>>>0;return Math.floor(n*seed/4294967296)},shuffle=a=>{for(let i=a.length-1;i>0;i--){let j=rnd(i+1);[a[i],a[j]]=[a[j],a[i]]}return a},idx=n=>Array.from({length:n},(_,i)=>i),lens=perm=>{let v=new Set(),a=[];for(let j=0;j<perm.length;j++)if(!v.has(j)){let q=j,k=0;while(!v.has(q)){v.add(q);k++;q=perm[q]}a.push(k)}return a},partners=new Map();for(let n=2;n<=8;n++){let all=[],path=[0],s=new Set([0]);function walk(){if(path.length===n){let sigma=Array(n);for(let k=0;k<n;k++)sigma[path[k]]=path[(k+1)%n];all.push(sigma);return}for(let i=1;i<n;i++)if(!s.has(i)){s.add(i);path.push(i);walk();path.pop();s.delete(i)}}walk();partners.set(n,all)}
const calc=(delta,arrows)=>{let n=delta.length,D=idx(n).filter(i=>!arrows.some(([s])=>s===i)),C0=idx(n).filter(i=>!arrows.some(([s,t])=>t===i)),first=new Map(arrows),second=new Map(arrows.map(([s,t])=>[s,delta[t]]));function check(B){for(let [s] of B){let x=s,V=new Set();while(B.has(x)){if(V.has(x))return false;V.add(x);x=B.get(x)}}return true}if(!check(first)||!check(second))return 0;let f=(x,M)=>{while(M.has(x))x=M.get(x);return x},d=Array(D.length);for(let c of C0)d[D.indexOf(f(c,first))]=D.indexOf(f(delta[c],second));return coeff(lens(d))};
let tested=0,zeros=0,positive=0,untouched=0;for(let n=2;n<=8;n++)for(let i=0;i<(n<8?100:40);i++){let delta=shuffle(idx(n)),ps=partners.get(n).filter(s=>lens(s.map(x=>delta[x])).length===1);for(let k=0;k<8;k++){let b=rnd(n-1),orig=shuffle(idx(n)).slice(0,b),tar=shuffle(idx(n)).slice(0,b);let arrows=orig.map((s,i)=>[s,tar[i]]);let want=ps.filter(sig=>arrows.every(([s,t])=>sig[s]===t)).length,got=calc(delta,arrows);if(want!==got)throw Error(JSON.stringify({n,delta,arrows,want,got}));tested++;if(want)positive++;else zeros++;if(n<=5){let augmented=[...delta,n+1,n+2,n];const add=partners.get(n+3).filter(sig=>arrows.every(([s,t])=>sig[s]===t)&&lens(sig.map(t=>augmented[t])).length===1).length;if(calc(augmented,arrows)!==add)throw Error('augmented');untouched++}}}
if (tested !== 5120 || positive !== 1669 || zeros !== 3451 || untouched !== 3200) throw Error('replay coverage changed');
console.log({forcedPatterns:tested,positive,zeros,untouchedTriadAugmentations:untouched});
