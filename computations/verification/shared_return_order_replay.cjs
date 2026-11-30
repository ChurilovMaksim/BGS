"use strict";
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
    const mass = isqrtUp(BigInt(x*x + y*y) * 10n**6n);
    labels.push({a,b,loss,mass});
  }
}


const isSeven = v => v.a === 0 && Math.abs(v.b) === 7;
const denZ = 48000000000000000n;
for (const [j,zUpper,expect] of [
  [0,23n,1076349872327947096n],
  [1,12n,563473084862347096n],
  [2,29n,1388663661393547096n]
]) {
  let total=0n;
  const loss=v=>isSeven(v)?[1,3,7][j]:v.loss;
  for (const u of labels) for (const v of labels) {
    const D=gcd(u.a*v.b-u.b*v.a,u.a*v.a-2*u.b*v.b);
    let value=BigInt((3*D+4)*Math.min(loss(u),loss(v)))*3000000n;
    if (isSeven(u)&&isSeven(v)&&j===1) value=(10n*9n*3n*3000000n+13n)/14n;
    if (isSeven(u)&&isSeven(v)&&j===2) value=1470000000n;
    total += 2n*u.mass*v.mass*isqrtUp(value);
  }
  guard(total===expect && total<zUpper*denZ,"weighted seven content");
}
function restrictedZ(j) {
  let total=0n;
  const loss=v=>isSeven(v)?7:v.loss;
  for(const u of labels)for(const v of labels){
    const D=gcd(u.a*v.b-u.b*v.a,u.a*v.a-2*u.b*v.b);
    let value=BigInt((3*D+4)*Math.min(loss(u),loss(v)))*3000000n;
    if(isSeven(u)&&isSeven(v)){
      if(j<7){
        const d=7n+6n*BigInt(j);
        value=(1470000000n*(d-6n)+d-1n)/d;
      }else value=1470000000n;
    }
    total+=2n*u.mass*v.mass*isqrtUp(value);
  }
  return total;
}

function orderMaskLedger(branch) {

const must=(x,m)=>{if(!x)throw Error(m)};
const scale=10n**250n;
const primes=[];
for(let p=3;p<3000;p+=2){if(!primes.some(q=>q*q<=p&&p%q===0))primes.push(p);}
const shared=[3,5,7];
const productMask=mask=>shared.reduce((v,p,j)=>mask&(1<<j)?v*BigInt(p):v,1n);
const lcmMask=b=>shared.reduce((v,p,j)=>b%p===0?v|(1<<j):v,0);
function pwr(e,p){
 let a=1n,b=0n,c=3n,d=2n; const P=BigInt(p);
 while(e){if(e%2)[a,b]=[(a*c+2n*b*d)%P,(a*d+b*c)%P];[c,d]=[(c*c+2n*d*d)%P,2n*c*d%P];e=Math.floor(e/2);}
 return a===1n&&b===0n;
}
function ord(b,p){
 must(pwr(b,p),"full order");
 let d=b;
 for(let q=2;q<=b;q++)if(b%q===0){
   while(d%q===0&&pwr(d/q,p))d/=q;
 }
 must(pwr(d,p),"local verified divisor");
 return d;
}
function step(dp,m,score){
 const nxt=dp.slice();
 for(let i=0;i<8;i++){
   const v=(dp[i]*score+scale-1n)/scale;
   if(v>nxt[i|m])nxt[i|m]=v;
 }
 return nxt;
}
let dp=[scale,...Array(7).fill(0n)];
 let fixed;
for(const p of primes){
 if(p===7&&branch===0)continue;
 const split=[1,7].includes(p%8);
 const b=ord(split?(p-1)/2:p+1,p),m=lcmMask(b);
 let h=b;
 for(let i=0;i<2&&h%2===0;i++)h/=2;
 const P=BigInt(p),dn=P*P*P*productMask(m);
 let score=0n;
 for(let a=p===7?BigInt(branch):1n;a<=(p===7?BigInt(branch):10n);a++){
   const n=(2n*(P+1n)*BigInt(h)*(P+a*(P-1n)))**46n;
   const d=dn**46n*P**(5n*a);
   const u=(n*scale+d-1n)/d;
   if(u>score)score=u;
 }
 if(p===7){fixed=[m,score];continue;}
 dp=step(dp,m,score);
}
must(primes.length===429,"prime list");
for(let m=1;m<8;m++){
 const n=2002n**46n,d=(1000n*productMask(m))**46n*3000n**5n;
 dp=step(dp,m,(n*scale+d-1n)/d);
}
must(3n**46n<2n**46n*3000n**5n,"tail a cutoff");
must(11n**46n<3n**5n*10n**46n,"exponent tail");
must(3001n**2n*1000n<3000n**2n*1001n&&1001n**46n<500n**46n*3000n**5n,"prime tail");
if(fixed){
 const [m,s]=fixed,forced=Array(8).fill(0n);
 for(let i=0;i<8;i++){
  const q=(dp[i]*s+scale-1n)/scale;
  if(q>forced[i|m])forced[i|m]=q;
 }
 dp=forced;
}
return dp;
}

const S=100000n,N=430n*10n**49n,grid=100000n,dpDen=10n**250n;
const maskProduct=m=>[3n,5n,7n].reduce((v,p,b)=>m&(1<<b)?v*p:v,1n);
const boundBelow=(predicate,maximum)=>{
 if(!predicate(maximum))throw Error("initial ceiling");
 let lo=0n,hi=maximum;
 while(hi-lo>1n){const m=(lo+hi)/2n;if(predicate(m))hi=m;else lo=m;}
 return hi;
};
const a=boundBelow(a=>4n*N**3n*grid**2n<a*a*10n**160n,1000n);
guard(a===564n,"linear endpoint guard");
const aDen=4000000000n;
let others=0n;
const norms=new Map();
for(const v of labels){
 const q=v.a*v.a-2*v.b*v.b;
 if(q===-98)continue;
 const s=v.mass*isqrtUp(BigInt(v.loss)*10n**6n);
 norms.set(q,(norms.get(q)??0n)+s);
}
for(const m of norms.values())others+=m*m;
guard(others*1000n+2835n*aDen*aDen<3000n*aDen*aDen,"linear mean square");
const Qd=121n*8192n,Qn=8192n+121n;
guard(92n*92n*Qd>1000n**2n*Qn&&708n*708n*2n>1000n**2n,"root ceilings");
const branches=[];
for(let j=0;j<=11;j++){
 const ledger=orderMaskLedger(j);
 const R=boundBelow(R=>ledger.every((v,m)=>R**92n*dpDen>(4n*maskProduct(m))**46n*N**5n*v),20000n);
 const Z=j===0?1076349872327947096n:j===1?563473084862347096n:restrictedZ(Math.min(j,7));
 const b=boundBelow(b=>Z*Z*R*R*N**6n*grid**2n<2n*b*b*10n**320n*denZ*denZ,500000n);
 const d=2n*1000n**2n*7n*Qd*S*S;
 const theta=11000n*a+708n*b;
 const loss=theta**2n*7n*Qd+920n*a*b*2000n*7n*Qd+10n*b*b*Qn*2n*1000n**2n;
 guard(1000n*(d-loss)>137n*d,"combined block endpoint");
 branches.push([j,Number(R),Number(b)]);
}
const L=100000n;
guard(2n*36n**2n>49n**2n,"eight projections");
guard(5n*22n<2n*7n*8n,"nearest grid derivative");
guard(L*(27n*11n*2n*973n-729n*400n)>36n*400n*2n*973n*1000n,"Chernoff exponent");
guard((8n*(4000n*L+1n)+1n)*3n**36n*10n**5n<8n**36n,"union bound");
guard(1151n*8192n*N<5000n*10n**55n,"short-return telescope");
console.log("PASS: shared lcm, seven branches, chronological and reference endpoint guards");
console.log("Branch v7 (11 denotes >=11), arithmetic bound R, 10^5 times b bound: "+JSON.stringify(branches));

// The lag equation only sees the content common to the dimension.
// Removing powers of two is unconditional; the seven branch removes
// any power of seven not available in that dimension.
function conditionalContentZ(j) {
  let total=0n;
  const loss=v=>isSeven(v)?[1,3,7][Math.min(2,j)]:v.loss;
  for(const u of labels)for(const v of labels){
    let D=gcd(u.a*v.b-u.b*v.a,u.a*v.a-2*u.b*v.b);
    guard(D>0,"nonzero pair content");
    while(D%2===0) D/=2;
    if(j===0) while(D%7===0) D/=7;
    if(j===1) while(D%49===0) D/=7;
    let value=BigInt((3*D+4)*Math.min(loss(u),loss(v)))*3000000n;
    if(isSeven(u)&&isSeven(v)&&j===1) value=(7n*27n*3000000n+13n)/14n;
    if(isSeven(u)&&isSeven(v)&&j>=2){
      const full=7n*49n*3000000n;
      const d=7n+6n*BigInt(j);
      value=j<7 ? (full*(d-6n)+d-1n)/d : full;
    }
    total+=2n*u.mass*v.mass*isqrtUp(value);
  }
  return total;
}

const conditionalLedgers=Array.from({length:12},(_,j)=>orderMaskLedger(j));
for(const [cap,gap] of [[475n,170n],[485n,69n],[490n,13n]]){
  const n=cap*10n**49n;
  const aa=boundBelow(v=>4n*n**3n*grid**2n<v*v*10n**160n,1000n);
  const den=2n*1000n**2n*7n*Qd*S*S;
  guard(1151n*8192n*n<5000n*10n**55n,"conditional short return");
  for(let j=0;j<=11;j++){
    const R=boundBelow(R=>conditionalLedgers[j].every((v,m)=>
      R**92n*dpDen>(4n*maskProduct(m))**46n*n**5n*v),20000n);
    const Z=conditionalContentZ(Math.min(j,7));
    const b=boundBelow(b=>Z*Z*R*R*n**6n*grid**2n
      <2n*b*b*10n**320n*denZ*denZ,500000n);
    const theta=11000n*aa+708n*b;
    const loss=theta**2n*7n*Qd+920n*aa*b*2000n*7n*Qd
      +10n*b*b*Qn*2n*1000n**2n;
    guard(1000n*(den-loss)>(36n+gap)*den,"conditional-content gap");
  }
}
console.log("PASS: 36 conditional-content comparisons through 4.9e51");
