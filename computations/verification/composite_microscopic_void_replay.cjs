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


const S=100000n,cap=285n*10n**49n,ledgerDen=10n**250n;
const qmask=m=>[3n,5n,7n].reduce((a,p,j)=>m&(1<<j)?a*p:a,1n);
const need=(x,label)=>{if(!x)throw Error(label)};
function bound(f,hi){let lo=0n;need(f(hi),"initial ceiling");while(hi-lo>1n){const m=(hi+lo)/2n;if(f(m))hi=m;else lo=m;}return hi;}

const normLinks=new Map(), aDen=4000000000n;
for(const v of labels){
 if(isSeven(v))continue;
 const Q=v.a*v.a-2*v.b*v.b;
 const M=v.mass*isqrtUp(BigInt(v.loss)*10n**6n);
 normLinks.set(Q,(normLinks.get(Q)??0n)+M);
}
let other=0n;for(const M of normLinks.values())other+=M*M;
need(1000000n*other<23213n*aDen*aDen,"non-dominant norm grouping");
need(4n*(405000n+23213n)<5n*343000n,"three-five linear coefficient");
need(5n*314n**2n>49n*100n**2n&&22n**4n<98n*7n**4n,"elementary pi bounds");

const a=179n,b=48936n;
need(48n*cap**3n*S*S<35n*a*a*10n**160n,"three-prime linear");
for(let j=0;j<=11;j++){
 const dp=orderMaskLedger(j);
 const R=bound(R=>dp.every((v,m)=>R**92n*ledgerDen>(4n*qmask(m))**46n*cap**5n*v),20000n);
 const Z=j===0?1076349872327947096n:j===1?563473084862347096n:restrictedZ(Math.min(j,7));
 need(Z*Z*R*R*cap**6n*S*S<2n*b*b*10n**320n*denZ*denZ,"three-prime quadratic");
}
function protectsVoid(a,b,k,sqrtK,rootDelta,B,rNum,rDen,gap,capHere=cap){
 const qn=8192n+k,qd=8192n*k;
 need(rootDelta*rootDelta*qd>qn*1000n**2n,"block square root");
 const theta=1000n*sqrtK*a+708n*b;
 const lossDen=1000n**2n*7n*qd*S*S;
 const loss=theta*theta*7n*qd+20n*a*b*rootDelta*1000n*7n*qd+20n*b*b*qn*1000n**2n;
 // B/1000 is upper bound on (H_1-r/N)_+.
 const sinDen=60n*10n**15n;
 const sinLower=196n*B**3n*10n**6n-98n*B**5n;
 need(loss*sinDen<sinLower*lossDen,"sine comparison");
 need((1151n*8192n*capHere)**2n*sinDen<sinLower*10n**166n,"short-return sine comparison");
 need(100000n*((1000n-B)*rDen-1000n*rNum)>(17211n+gap)*1000n*rDen,"void reference");
}
protectsVoid(a,b,100n,10n,101n,360n,16n,35n,1070n);
need(3n**109n>cap,"number of exponents");
need(12n*cap**3n*S*S<5n*240n**2n*10n**160n,"two-prime general linear");
need(29n**2n*128n*55n**2n*cap**6n*S*S<25n*2n*600n**2n*10n**320n,"two-prime general quadratic");
protectsVoid(240n,600n,9n,3n,334n,50n,8n,11n,5000n);
let D=0n,states=0;
for(let a=1n,P=3n;5n*P<=cap;a++,P*=3n)
 for(let b=1n,Q=5n;P*Q<=cap;b++,Q*=5n){
  const d=(3n+2n*a)*(5n+4n*b);
  if(d>D)D=d;states++;
 }
need(D===16837n&&states===3879,"3 5 exact exponents");
need(343n*cap**3n*S*S<1000n*90n**2n*10n**160n,"3 5 linear");
const Z=1076349872327947096n;
need(Z*Z*128n*D*cap**6n*S*S<25n*15n*2n*280n**2n*10n**320n*denZ*denZ,"3 5 quadratic");
protectsVoid(90n,280n,9n,3n,334n,24n,4n,5n,380n);
console.log("PASS: three microscopic void branches, 3879 exponent pairs");


const extended=320n*10n**49n;
need(48n*extended**3n*S*S<35n*213n**2n*10n**160n,"extended three-prime linear");
for(let j=0;j<=11;j++){
 const dp=orderMaskLedger(j);
 const R=bound(R=>dp.every((v,m)=>R**92n*ledgerDen>(4n*qmask(m))**46n*extended**5n*v),20000n);
 const Z=conditionalContentZ(Math.min(j,7));
 need(Z*Z*R*R*extended**6n*S*S<2n*48700n**2n*10n**320n*denZ*denZ,"extended three-prime quadratic");
}
protectsVoid(213n,48700n,100n,10n,101n,361n,16n,35n,970n,extended);
need(3n**109n>extended,"extended number of exponents");
need(12n*extended**3n*S*S<5n*281n**2n*10n**160n,"extended two-prime general linear");
need(29n**2n*128n*55n**2n*extended**6n*S*S<25n*2n*837n**2n*10n**320n,"extended two-prime general quadratic");
protectsVoid(281n,837n,9n,3n,334n,55n,8n,11n,4500n,extended);
let Dextended=0n,extendedStates=0;
for(let a=1n,P=3n;5n*P<=extended;a++,P*=3n)
 for(let b=1n,Q=5n;P*Q<=extended;b++,Q*=5n){
  const d=(3n+2n*a)*(5n+4n*b);
  if(d>Dextended)Dextended=d;extendedStates++;
 }
need(343n*extended**3n*S*S<1000n*107n**2n*10n**160n,"extended three-five linear");
const Zextended=conditionalContentZ(0);
need(Zextended*Zextended*128n*Dextended*extended**6n*S*S<25n*15n*2n*100n**2n*10n**320n*denZ*denZ,"extended three-five quadratic");
protectsVoid(107n,100n,9n,3n,334n,20n,4n,5n,780n,extended);
console.log("PASS: conditional-content microscopic void through 3.20e51 ("+extendedStates+" exponent pairs, 15D# <= "+Dextended+")");
