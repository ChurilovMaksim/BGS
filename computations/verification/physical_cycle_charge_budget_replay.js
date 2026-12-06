"use strict";
const assert = require("node:assert/strict");
// Finite field stand-ins for spectral variables.
// Verify the ordinary clock grading, including diagonal veto and signed Fourier.
const P=1009, cap=10, mod=x=>((x%P)+P)%P;
function power(x,j) {
  j=(j%(P-1)+P-1)%(P-1);
  let r=1;
  for (;j;j>>=1,x=mod(x*x)) if (j&1) r=mod(r*x);
  return r;
}
const grid=()=>Array.from({length:cap+1},()=>Array(cap+1).fill(0));
function conv(x,y) {
  const z=grid();
  for(let i=0;i<=cap;i++)for(let j=0;j<=cap;j++) if(x[i][j])
    for(let s=0;s+i<=cap;s++)for(let t=0;t+j<=cap;t++) if(y[s][t])
      z[i+s][j+t]=mod(z[i+s][j+t]+x[i][j]*y[s][t]);
  return z;
}
const choose=(n,k)=>{if(k<0||k>n)return 0;let a=1;for(let i=1;i<=k;i++)a=a*(n+1-i)/i;return a;};
const lambdas=[2,11,43,99,417];
const tau=j=>mod(lambdas.reduce((s,z)=>s+power(z,j),0)*power(lambdas.length,-1));
let scalar=0;
const byDegree=[];
for(let d=1;d<=8;d++) {
  const e=grid();
  for(const z of lambdas){
    const q=grid();q[0][0]=1;
    for(let j=1;j<=cap;j++){q[j][0]=power(z,j);q[0][j]=power(z,-j);}
    let a=grid();a[0][0]=1;
    for(let i=0;i<d;i++)a=conv(a,q);
    for(let x=0;x<=cap;x++)for(let y=0;y<=cap;y++)e[x][y]=mod(e[x][y]+a[x][y]*power(lambdas.length,-1));
  }
  for(let x=0;x<=cap;x++)for(let y=0;y<=cap;y++){
    let b=0;
    for(let j=0;j<=Math.min(d,x,y);j++)
      b=mod(b+(j%2?-1:1)*choose(d,j)*choose(d-1+x-j,d-1)*choose(d-1+y-j,d-1));
    assert.equal(e[x][y],mod(b*tau(x-y))); scalar++;
  }
  if(d===1)e[0][0]=0;
  byDegree[d]=e;
}
// Recover independently colored cycle components by an exact cyclic Fourier
// projection. The order-42 character distinguishes every imbalance in [-10,10].
const g=Array.from({length:P-1},(_,i)=>i+1).find(x=>[2,3,7].every(d=>power(x,(P-1)/d)!==1));
const w=power(g,(P-1)/42);
assert.equal(power(w,42),1);assert.notEqual(power(w,6),1);assert.notEqual(power(w,14),1);assert.notEqual(power(w,21),1);
const ups=(a,h)=>a===0?0:Math.max(Math.abs(a),8*h);
let packetChecks=0, nonzeroExcess=0;
for(const d of [1,2,3,5,8])for(const e of [1,2,4,6,8])for(const h of [1,2,3]) {
  const inverse=power(42,-1);
  const F=byDegree[d], G=byDegree[e];
  for(let n=0;n<=cap;n++){
    const direct=new Map(), spectral=new Map(), modes=new Map();
    for(let x=0;x<=n;x++)for(let y=0;y<=n;y++){
      const j=x-y, v=mod(F[x][y]*G[n-x][n-y]), B=2*ups(j,h);
      direct.set(B,mod((direct.get(B)||0)+v));
      modes.set(j,mod((modes.get(j)||0)+v));
    }
    const sampled=Array.from({length:42},(_,t)=>mod([...modes.entries()].reduce((s,[j,b])=>s+b*power(w,t*j),0)));
    for(let j=-n;j<=n;j++){
      const v=mod(inverse*sampled.reduce((s,a,t)=>s+a*power(w,-t*j),0)), B=2*ups(j,h);
      spectral.set(B,mod((spectral.get(B)||0)+v));
    }
    assert.deepEqual([...direct].sort((a,b)=>a[0]-b[0]),[...spectral].sort((a,b)=>a[0]-b[0]));
    nonzeroExcess += [...direct].filter(([B,v])=>B>2*n && v).length;
    packetChecks++;
  }
}
assert.deepEqual([scalar,packetChecks],[968,825]);
assert.ok(nonzeroExcess>0);
console.log({scalar,packetChecks,nonzeroExcess});
