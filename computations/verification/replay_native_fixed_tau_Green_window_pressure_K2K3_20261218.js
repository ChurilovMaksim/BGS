"use strict";
// Standalone integer guard for a fixed Green-window register. No physical matrix.
// Every final inequality checked with exact integers below 2^53.
for (const K of [2, 3]) {
  const W=[10000000000,1715728753,294372515,50506339];
  const theta=[0,0,27900000000,28200000000][K];
  const denominator=10000, target=K===2?57400:58130;
  const n=7**(2*K), mod=n/7, seed=(n-1)/2;
  const next=new Int32Array(n*7).fill(-1), prev=Array.from({length:n},()=>[]);
  for (let s=0;s<n;s++) {
    let i=s, sum=0;
    for(let j=2*K-1;j>=0;j--){
      sum+=(i%7-3)*W[Math.abs(j-K)]; i=Math.floor(i/7);
    }
    for(let x=0;x<7;x++) if(Math.abs(sum+(x-3)*W[K])<=theta){
      const t=(s%mod)*7+x; next[s*7+x]=t;prev[t].push(s);
    }
  }
  function dist(reverse){
    const d=new Int32Array(n).fill(-1),q=[seed];d[seed]=0;
    function edge(s,t){if(t>=0&&d[t]<0){d[t]=d[s]+1;q.push(t);}}
    for(const s of q) {
      if(reverse){for(const t of prev[s])edge(s,t);}
      else for(let j=0;j<7;j++)edge(s,next[s*7+j]);
    }
    return d;
  }
  const fw=dist(false),bw=dist(true),core=[];let ret=0;
  for(let s=0;s<n;s++)if(fw[s]>=0&&bw[s]>=0){core.push(s);ret=Math.max(ret,bw[s]);}
  let v=new Float64Array(n);for(const s of core)v[s]=10000000;
  function row(v,s){let x=0;for(let j=0;j<7;j++){const t=next[7*s+j];if(t>=0)x+=v[t];}return x;}
  for(let it=0;it<60;it++) {
    const w=new Float64Array(n);let max=0;
    for(const s of core){w[s]=row(v,s);max=Math.max(max,w[s]);}
    for(const s of core)w[s]=Math.max(1,Math.floor(w[s]*1e7/max));
    v=w;
  }
  for(const s of core) {
    const x=row(v,s);
    if(!(Number.isSafeInteger(denominator*x)&&Number.isSafeInteger(target*v[s])&&
        denominator*x>=target*v[s]&&v[s]>0)) throw Error("coefficient guard");
  }
  if (core.length!==(K===2?1611:57757) || ret!==(K===2?6:9)) throw Error("graph guard");
  const msg={K,core:core.length,returnSteps:ret,exactRate:target+"/"+denominator};
  if(typeof text==="function")text(msg);else console.log(JSON.stringify(msg));
}
