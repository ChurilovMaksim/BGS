"use strict";
// Even Pell literal return envelope. Exact finite checks, not a proof by sampling.
const check0=(()=>{
const caps=[33n*10n**49n,3n*10n**50n];
const primes=[];for(let p=2;primes.length<100;p++){if(primes.every(q=>q*q>p||p%q!==0))primes.push(p)}
const P=primes.map(BigInt);let best=caps.map(()=>({d:0n,n:0n,path:[]}));let nodes=0;
function visit(i,maxe,n,d,path){
 nodes++;
 for(let k=0;k<caps.length;k++)if(n<=caps[k]&&d>best[k].d)best[k]={d,n,path};
 let next=n;
 for(let e=1;e<=maxe;e++){next*=P[i];if(next>caps[0])break;visit(i+1,e,next,d*BigInt(e+1),[...path,e]);}
}
visit(0,170,1n,1n,[]);
const bounds=[];
for(let i=0;i<caps.length;i++){
 let u=1n,v=1n,n=2n,j=1;
 while(n*P[j]<=caps[i]){n*=P[j];u*=P[j]+1n;v*=P[j];j++;}
 if(5n*u>=18n*v)throw Error("K");
 const M=caps[i],a=[42n,36n][i],z=[548n,408n][i],d=best[i].d;
 if(69n**2n*M**3n*10n**10n>=a*a*100n*10n**160n)throw Error("a");
 if(333n**2n*M**6n*18n**2n*3n*d*10n**6n>=z*z*25n*4n*10n**320n)throw Error("z");
 // a0 denominator 100000 and z denominator 1000; numerator for half delta squared uses 4*10^10.
 const defnum=2n*a*a+5200n*a*z+110000n*z*z;
 const defden=40000000000n;
 const gap=(i===0?67n:430n);
 if(defnum*1000n>=(896n-gap)*defden)throw Error("gap");
 bounds.push({best:best[i],oddPrimes:j-1,K:[u,v],defnum,defden});
}
return {nodes,bounds};

})();
if(check0!==undefined)console.log("ledger 1:",JSON.stringify(check0,(_,v)=>typeof v==="bigint"?String(v):v));
const check1=(()=>{
// Exact arithmetic guards for the analytic chronological return estimate.
const guard = (valid, label) => { if (!valid) throw Error(label); };
function isqrtUp(n) {
  let low = 0n, high = 1n;
  while (high * high < n) high *= 2n;
  while (high - low > 1n) {
    const mid = (high + low) / 2n;
    if (mid * mid >= n) high = mid;
    else low = mid;
  }
  return high;
}
function gcd(a,b) {
  a = Math.abs(a); b = Math.abs(b);
  while (b) [a,b] = [b,a % b];
  return a;
}
function fourR(b) {
  const j = Math.abs(b);
  return j === 0 ? 4 : j === 1 ? 2 : j === 7 ? -2 : [6,8].includes(j) ? -1 : 0;
}
const labels = [];
for (let a = -1; a <= 1; a++) {
  for (let b = -9; b <= 9; b++) {
    const x = a === 0 ? 2000 * Number(Math.abs(b) === 7) + 100 * (fourR(b) - (b === 0 ? 4 : 0))
      : -3 * fourR(b);
    const y = a === 0 ? -5 * (fourR(b - 1) - fourR(b + 1)) : -4 * a * fourR(b);
    if (x === 0 && y === 0) continue;
    let loss = 1;
    if (a === 0) {
      let odd = Math.abs(b);
      while (odd % 2 === 0) odd /= 2;
      if (odd > 1) {
        let p = 3;
        while (odd % p !== 0) p += 2;
        loss = odd + odd / p;
      }
    }
    if (a !== 0) {
      loss = 2;
    } else {
      let twos = 1;
      while (b % (2 * twos) === 0) twos *= 2;
      loss *= 4 * twos;
    }
    const mass = isqrtUp(BigInt(x*x + y*y) * 10n**6n);
    labels.push({a,b,loss,mass});
  }
}


let A=0n,Z=0n;
for(const u of labels){
  A+=u.mass*isqrtUp(BigInt(u.loss)*10n**6n);
  for(const v of labels){
    const D=gcd(u.a*v.b-u.b*v.a,u.a*v.a-2*u.b*v.b);
    Z+=4n*u.mass*v.mass*isqrtUp(BigInt((6*D+4)*Math.min(u.loss,v.loss))*3000000n);
  }
}
const aDen=4000000000n,zDen=48000000000000000n;
guard(4n*A*A*100n<3n*69n**2n*aDen*aDen,"linear coefficient");
guard(Z<333n*zDen,"quadratic coefficient");
return {A:A.toString(),Z:Z.toString(),a:Number(A)/Number(aDen)*Math.sqrt(4/3),z:Number(Z)/Number(zDen)};

})();
if(check1!==undefined)console.log("ledger 2:",JSON.stringify(check1,(_,v)=>typeof v==="bigint"?String(v):v));

// Exact one-spacing branch: d(N) <= 21,403,533,312, K < 18/5,
// D# <= 3 d(N)/4, at N <= 10^50 and |tau| = 10^-80.
{
  const d = 21403533312n;
  const zNum = 152n, zDen = 10000n;
  if (333n**2n * 18n**2n * 3n * d * zDen**2n >=
      5n**2n * 4n * zNum**2n * 10n**20n) throw Error("one-spacing quadratic parameter");
  const deltaNum = 1297993561n, deltaDen = 10n**12n;
  const a = 69n, z = 15200n, den = 10n**6n;
  if (2n*a*a+52n*a*z+11n*z*z !== 2n*deltaNum*den**2n/deltaDen)
    throw Error("one-spacing trace arithmetic");
  if (27n*deltaNum*3500n**3n >= 16n*465n**3n*deltaDen)
    throw Error("one-spacing angular bound");
}
