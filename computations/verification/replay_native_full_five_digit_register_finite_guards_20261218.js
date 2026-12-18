"use strict";
// Exact finite guard for digits 0..4 with forbidden constant extremal triples.
const check=(b,m)=>{if(!b)throw Error(m);};
const mod=(d,m)=>(d%m+m)%m, id=(a,b,j)=>20*a+4*b+j;
const graph=Array.from({length:100},(_,i)=>{
  const a=Math.floor(i/20),b=Math.floor(i/4)%5,j=i%4;
  return [0,1,2,3,4].filter(c=>!(a===b&&b===c&&(a===0||a===4)))
   .map(c=>id(b,c,mod(3*(j-b),4)));
});
let all=0;for(let i=0;i<100;i++){
  const seen=new Set([i]),q=[i];
  for(let j=0;j<q.length;j++)for(const v of graph[q[j]])if(!seen.has(v)){seen.add(v);q.push(v);}
  check(seen.size===100,"not strongly connected");all+=seen.size;
}
check(graph[id(2,2,1)].includes(id(2,2,1)),"not primitive");
const mv=v=>graph.map(es=>es.reduce((s,j)=>s+v[j],0n));
const v=mv(mv(graph.map(()=>1n))),w=mv(v);
check(w.every((a,i)=>25n*a>=123n*v[i]),"Perron 123/25 witness");
// Show log(123/25)−(log 6)/2 > .697 using e^(697/500).
let den=1n;for(let j=1n;j<=21n;j++)den*=j*500n;
let fact=1n,pow=1n,numer=den;
for(let j=1n;j<=20n;j++){fact*=j*500n;pow*=697n;numer+=pow*(den/fact);}
// From term 21 onward, ratio ≤ 697/(500*22) < 1/10.
const tail=697n**21n, u=9n*numer+10n*tail,q=9n*den;
check(u*3750n<q*15129n,"strict .697 weighted exponent");
console.log("PASS five-digit exact register",JSON.stringify({states:100,edges:graph.reduce((s,e)=>s+e.length,0),reach:all,rho:"123/25",weightedBound:".697"}));

function expBounds(p,q,n=24n){
  let den=1n;for(let j=1n;j<=n+1n;j++)den*=j*q;
  let fact=1n,pow=1n,num=den;
  for(let j=1n;j<=n;j++){fact*=j*q;pow*=p;num+=pow*(den/fact);}
  check(10n*p<q*(n+2n),"Taylor tail ratio");
  return {lower:[num,den],upper:[9n*num+10n*p**(n+1n),9n*den]};
}
check(5657n**2n>8n*2000n**2n,"lambda upper");
const [wn,wd]=expBounds(1423801n,1000000n).upper;
check(wn*625n*11657n<wd*123n**2n*2000n,"five-digit physical lower .7119");
const [fn,fd]=expBounds(1762799n,1000000n).lower;
check(fn*2000n>fd*11657n,"full physical upper .8814");
console.log("PASS exact physical pressure decimals with .5e-6 adapted-cone allowance: five-digit >.7119, full <.8814.");
