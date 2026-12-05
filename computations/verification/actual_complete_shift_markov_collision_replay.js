// Exact raw complete-shift subsets, physical Markov trace, and collision rank.
"use strict";
const seq=n=>Array.from({length:n},(_,i)=>i);
const mod=(x,m)=>(x%m+m)%m;
const gcd=(a,b)=>b?gcd(b,a%b):a;
const pc=x=>{let n=0;while(x){x&=x-1;n++;}return n;};
const gamma=(m,L)=>BigInt(m%(L+1)===0?L:-1);
const U=[[3n,4n],[-4n,3n]]; // common divisor 5
const P=U.map(r=>r.map(x=>x*x));
function graph(n,edges){
 const parent=seq(n), find=x=>parent[x]===x?x:(parent[x]=find(parent[x]));
 for(let [a,b] of edges){a=find(a);b=find(b);if(a!==b)parent[Math.max(a,b)]=Math.min(a,b);}
 return seq(n).map(i=>String.fromCharCode(65+find(i))).join('');
}
function evalGraph(m,G){
 const roots=[...new Set(G)], pos=seq(2*m).map(i=>roots.indexOf(G[i]));let v=0n;
 for(let f=0;f<(1<<roots.length);f++){
  const q=seq(2*m).map(i=>f>>pos[i]&1);let z=1n;
  for(let j=0;j<m;j++)z*=U[q[(j+1)%m]][q[j]]*U[q[m+(j+1)%m]][q[m+j]];
  v+=z;
 }
 return v;
}
function raw(m,L){
 const W=seq(m).flatMap(h=>seq(m).map(x=>({
  h,e:seq(L).map(j=>[mod(x+j,m),m+mod(x+h+j,m)]),
  mask:seq(L).reduce((a,k)=>a|1<<mod(x+k,m),0)
 })));
 const all=(1<<m)-1,out=new Map(),unsat=new Map();let hit=0,ns=0;
 function insert(a,k,s){a.set(k,(a.get(k)||0n)+s);}
 for(let f=1;f<(1<<(m*m));f++){
  const occ=seq(m).map(()=>0),ed=[];
  for(let j=0;j<W.length;j++)if(f>>j&1){occ[W[j].h]|=W[j].mask;ed.push(...W[j].e);}
  const full=seq(m).filter(h=>occ[h]===all);if(!full.length)continue;
  const signed=pc(f)%2?-1n:1n,G=graph(2*m,ed);hit++;
  insert(out,G,signed);
  const sat=graph(2*m,full.flatMap(h=>seq(m).map(x=>[x,m+mod(x+h,m)])));
  if(sat!==G){insert(unsat,G,signed);ns++;}
 }
 let result=0n,positive=0n,nonsat=0n;
 for(const [G,a] of out)if(a){
  const v=a*evalGraph(m,G);result+=v;
  if(new Set(G).size<m)positive+=v;
 }
 for(const [G,a] of unsat)if(a)nonsat+=a*evalGraph(m,G);
 return {result,positive,nonsat,ns,hit,graphs:out.size};
}
function intensity(m,x){let v=1n;for(let j=0;j<m;j++)v*=P[x[(j+1)%m]][x[j]];return v;}
function eqWindow(x,y,h,j,L){
 const m=x.length;for(let k=0;k<L;k++)if(x[(j+k)%m]!==y[(j+h+k)%m])return false;return true;
}
function directWords(m,L){
 let out=0n,ramp=0n,guarded=0n,conflict=0n,rawSecond=0n;
 for(let a=0;a<(1<<m);a++)for(let b=0;b<(1<<m);b++){
  const x=seq(m).map(j=>a>>j&1),y=seq(m).map(j=>b>>j&1);
  let A=1n,R=1n,H=1n,G=1n;
  for(let h=0;h<m;h++){
   const E=seq(m).every(j=>x[j]===y[(j+h)%m]);
   const emp=seq(m).map(j=>eqWindow(x,y,h,j,L));
   const Z=emp.some(Boolean)?0n:1n;
   const forbidden=emp.some((e,j)=>e&&x[mod(j-1,m)]!==y[mod(j+h-1,m)]);
   for(let j=0;j<m;j++)if((emp[j]&&!emp[mod(j-1,m)])!==(emp[j]&&x[mod(j-1,m)]!==y[mod(j+h-1,m)]))
    throw Error('literal guarded rising edge');
   A*=Z;R*=Z-(E?gamma(m,L):0n);H*=Z+(E?1n:0n);G*=forbidden?0n:1n;
  }
  if(H!==G)throw Error('guarded per-shift identity');
  let z=1n;for(let j=0;j<m;j++)z*=U[x[(j+1)%m]][x[j]]*U[y[(j+1)%m]][y[j]];
  out+=(A-R)*z;ramp+=(G-A)*z;guarded+=G*z;conflict+=(1n-G)*z;rawSecond+=z;
 }
 if(guarded+conflict!==rawSecond)throw Error('actual complement');
 return {result:out,ramp};
}
function markov(m,L){
 let result=0n,bas=0n,coll=0n,periodic=0n,ramp=0n;
 for(let a=0;a<(1<<m);a++){
  const x=seq(m).map(j=>a>>j&1), weight=intensity(m,x);
  bas+=weight;
  const p=seq(m).map(j=>j+1).find(h=>seq(m).every(i=>x[i]===x[(i+h)%m])),r=m/p;
  const repeated=seq(m-1).map(h=>h+1).some(h=>seq(m).some(j=>eqWindow(x,x,h,j,L)));
  if(repeated)coll+=weight;
  if(seq(m-1).map(h=>h+1).some(h=>h%p&&seq(m).some(j=>eqWindow(x,x,h,j,L))))continue;
  const t=BigInt(p)*gamma(m,L)*(-gamma(m,L))**BigInt(r-1)*weight;
  result+=t;if(p<m)periodic+=t;ramp+=BigInt(p)*weight;
 }
 const rz=BigInt(m)*gamma(m,L)*bas;
 const positive=result-rz;
 if(positive!==periodic-BigInt(m)*gamma(m,L)*coll)throw Error('positive collision decomposition');
 return {result,positive,ramp};
}
let binaryCycles=0;
for(let n=1;n<=14;n++)for(let f=0;f<(1<<n);f++){
 const e=seq(n).map(j=>f>>j&1), G=e.reduce((z,x,j)=>z*(1-x+x*e[mod(j-1,n)]),1);
 if(G!==Number(f===0||f===(1<<n)-1))throw Error('universal cyclic no-rise');
 binaryCycles++;
}
let rawCells=0,rawTerms=0,graphs=0,nonsaturatedTerms=0,weightedWords=0,collisionRanks=0,nonsatFixtures=[];
for(let m=2;m<=4;m++)for(let L=2;L<=5;L++){
 const a=raw(m,L),b=markov(m,L);
 if(a.result!==b.result||a.positive!==b.positive)throw Error('raw/Markov exact trace mismatch');
 rawTerms+=a.hit;graphs+=a.graphs;nonsaturatedTerms+=a.ns;rawCells++;
 if(a.nonsat)nonsatFixtures.push([m,L,a.ns,String(a.nonsat),String(5n**BigInt(2*m))]);
}
for(let m=1;m<=7;m++)for(let L=2;L<=m+2;L++){
 const a=directWords(m,L),b=markov(m,L);
 if(a.result!==b.result||a.ramp!==b.ramp)throw Error('direct physical telescope/ramp mismatch');
 weightedWords++;
}
for(let m=2;m<=43;m++)for(let L=1;L<=m;L++)for(let h=1;h<m;h++){
 const G=graph(m,seq(L).map(j=>[j,mod(j+h,m)]));
 if(m-new Set(G).size!==Math.min(L,m-gcd(m,h)))throw Error('exact cyclic collision rank');
 collisionRanks++;
}
if(!nonsatFixtures.length)throw Error('no nonsaturated signed test fixture');
console.log(JSON.stringify({binaryCycles,rawCells,rawTerms,graphs,nonsaturatedTerms,weightedWords,collisionRanks,nonsatFixtures}));
