"use strict";
// Finite exact replay of truncated-degree query certificates and signed fibers.
// Integer graph closures only; not a computation of physical trace asymptotics.
let seed=112938;
const rnd=n=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;seed>>>=0;return seed%n};
const mod=(a,m)=>(a%m+m)%m;
const roots=(n,E)=>{
 const a=Array.from({length:n},(_,i)=>i);
 const find=i=>a[i]===i?i:(a[i]=find(a[i]));
 for(const [x,y] of E){const u=find(x),v=find(y);if(u<v)a[v]=u;else if(v<u)a[u]=v;}
 return a.map((_,i)=>find(i));
};
const stats={cases:0,subsets:0,actualCore:0,paired:0,survivors:0,replays:0,maxDepth:0};
function pc(m){let z=0;for(;m;m&=m-1)z++;return z;}
for(let round=0;round<100;round++){
 const m=5+rnd(5),L=2+rnd(Math.floor((m-1)/2)),q=6+rnd(3);
 const boundary=Array.from({length:rnd(4)},()=>[rnd(m),m+rnd(m)]);
 const starts=[], keys=new Set();
 while(starts.length<q){let x=rnd(m),y=rnd(m),k=x*m+y;if(!keys.has(k)){keys.add(k);starts.push([x,y]);}}
 const W=starts.map(([x,y])=>Array.from({length:L},(_,i)=>[mod(x+i,m),m+mod(y+i,m)]));
 const E=F=>[...boundary,...W.flatMap((w,i)=>F&(1<<i)?w:[])];
 function deg(edges){
  const b=Array.from({length:2*m},()=>new Set());
  for(const [x,y] of edges){b[x].add(y);b[y].add(x);}return b;
 }
 function baseRun(oracle,d){
  const status=Array(q).fill(-1), now=deg(boundary);let base=0;
  const depths=[Array(m).fill(0),Array(m).fill(0)];
  for(let side=0;side<2;side++)for(let x=0;x<m;x++)while(now[side*m+x].size<d[side*m+x]){
   const candidates=[];
   for(let i=0;i<q;i++){
    if(status[i]!==-1)continue;
    const t=mod(x-starts[i][side],m);
    if(t>=L)continue;
    const [p,y]=W[i][t], neighbor=side?p:y;
    if(!now[side*m+x].has(neighbor))candidates.push([L-1-t,i]);
   }
   candidates.sort((a,b)=>b[0]-a[0]||a[1]-b[1]);let chosen=-1;
   for(const [,i] of candidates){status[i]=oracle&(1<<i)?1:0;if(status[i]===1){chosen=i;break;}}
   if(chosen<0)throw Error("unmet demand");
   base|=1<<chosen;
   for(const [x,y] of W[chosen]){now[x].add(y);now[y].add(x);depths[side][side?y-m:x]++;}
  }
  let dep=Math.max(...depths[0],...depths[1]);if(dep>8)throw Error("depth");
  return {base,status,now,dep};
 }
 const exact=new Map(),residual=new Map();
 for(let F=0;F<1<<q;F++){
  const eg=E(F), r=roots(2*m,eg), key=r.join(","), sign=pc(F)%2?-1:1;
  stats.subsets++;
  const n=new Map();for(let x=0;x<r.length;x++)n.set(r[x],(n.get(r[x])??0)+1);
  if([...n.values()].some(s=>s<3))continue;
  stats.actualCore++;
  const d=deg(eg).map(b=>Math.min(2,b.size));
  const B=baseRun(F,d), B2=baseRun(B.base,d);
  if(B2.base!==B.base||B2.status.join()!==B.status.join())throw Error("replay");
  stats.replays++;stats.maxDepth=Math.max(stats.maxDepth,B.dep);
  const J=roots(2*m,E(B.base));let C=new Set(J).size,v=new Set(r).size;
  let min=Array(2*m).fill(0);for(let i=0;i<J.length;i++)min[J[i]]++;
  if(min.some(z=>z&&z<3))throw Error("base component");
  const eligible=W.map((w,i)=>B.status[i]===-1&&w.every(([x,y])=>(d[x]!==1||B.now[x].has(y))&&(d[y]!==1||B.now[y].has(x))));
  const first=H=>{
   let b=E(B.base);
   for(let i=0;i<q;i++)if(eligible[i]){
    const u=roots(2*m,b);
    if(W[i].every(([x,y])=>u[x]===u[y]))return i;
    if(H&(1<<i))b.push(...W[i]);
   }
   return -1;
  };
  const f=first(F);exact.set(key,(exact.get(key)??0)+sign);
  if(f!==-1){
   const H=F^(1<<f), dd=deg(E(H)).map(a=>Math.min(2,a.size));
   if(first(H)!==f||roots(2*m,E(H)).join(",")!==key||dd.join()!==d.join())throw Error("toggle");
   const bH=baseRun(H,d);if(bH.base!==B.base||bH.status.join()!==B.status.join())throw Error("toggle replay");
   stats.paired++;
  }else{
   stats.survivors++;
   if(pc(F&~B.base)>C-v)throw Error("strict rank");
   residual.set(key,(residual.get(key)??0)+sign);
  }
 }
 for(const [k,v] of exact)if((residual.get(k)??0)!==v)throw Error("signed sum");
 stats.cases++;
}
const expected={cases:100,subsets:15424,actualCore:4741,paired:2840,survivors:1901,replays:4741,maxDepth:5};
if(JSON.stringify(stats)!==JSON.stringify(expected))throw Error("finite coverage changed");
console.log(stats);
