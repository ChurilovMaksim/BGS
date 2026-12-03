"use strict";
// Exact BigInt proof-constant comparisons; no diagonalization.
// Each section deliberately keeps its own input ledger.
const composite = (() => {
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



const S=100000n,cap=440n*10n**49n,ledgerDen=10n**250n;
const qmask=m=>[3n,5n,7n].reduce((a,p,j)=>m&(1<<j)?a*p:a,1n);
function bound(f,hi){let lo=0n;guard(f(hi),"initial ceiling");while(hi-lo>1n){const m=(hi+lo)/2n;if(f(m))hi=m;else lo=m;}return hi;}
function guardVoid(a,b,k,s,rootDelta,B,Rn,Rd,gap){
 const qn=8192n+k,qd=8192n*k;
 guard(s*s===k&&rootDelta*rootDelta*qd>qn*10n**6n,"roots");
 const theta=1000n*s*a+708n*b;
 const lossDen=10n**6n*7n*qd*S*S;
 const loss=theta*theta*7n*qd+20n*a*b*rootDelta*1000n*7n*qd+20n*b*b*qn*10n**6n;
 const sinDen=60n*10n**15n,sinLower=196n*B**3n*10n**6n-98n*B**5n;
 guard(loss*sinDen<sinLower*lossDen,"angular sine guard");
 guard((1151n*8192n*cap)**2n*sinDen<sinLower*10n**166n,"short-return sine");
 guard(100000n*((1000n-B)*Rd-1000n*Rn)>(17211n+gap)*1000n*Rd,"reference gap");
}
guard(2n*708n**2n>1000n**2n&&5n*314n**2n>49n*100n**2n&&22n**4n<98n*7n**4n,"absolute constants");
// omega >= 6: use conditioned quadratic ledger and maximal fractional order.
let kn=1n,kd=1n;
for(const p of [3n,5n,7n,11n,13n,17n]){kn*=p+1n;kd*=p;}
guard(14n*kn<32n*kd,"six primes order");
guard(3n*cap**3n*S*S<14n*136n**2n*10n**160n,"six primes linear");
for(let j=0;j<=11;j++){
 const dp=orderMaskLedger(j);
 const R=bound(R=>dp.every((v,m)=>R**92n*ledgerDen>(4n*qmask(m))**46n*cap**5n*v),20000n);
 const Z=conditionalContentZ(Math.min(j,7));
 guard(Z*Z*R*R*cap**6n*S*S<2n*128800n**2n*10n**320n*denZ*denZ,"six primes quadratic");
}
guardVoid(136n,128800n,144n,12n,85n,720n,1n,14n,3500n);
// 3 <= omega <= 5: use ordered exponents on the smallest available primes.
const ps=[3n,5n,7n,11n,13n];
let maxD=1,counts=[];
for(let n=3;n<=5;n++){
 let d=0,visits=0;
 function visit(i,e,M,D){
  if(i===n){d=Math.max(d,D);visits++;return;}
  const p=ps[i];
  for(let a=1;a<=e&&M<=cap/p;a++){M*=p;visit(i+1,a,M,D*(a+1));}
 }
 guard(3n**109n>cap,"exponent cap");
 visit(0,108,1n,1);counts.push([n,d,visits]);maxD=Math.max(maxD,d);
}
guard(maxD===526240&&maxD<729**2,"divisor counts");
kn=1n;kd=1n;for(const p of ps){kn*=p+1n;kd*=p;}
guard(5n*kn<11n*kd,"five primes K");
guard(48n*cap**3n*S*S<35n*350n**2n*10n**160n,"middle linear");
guard(29n*11n*729n*cap**3n*S<5n*40000n*10n**160n,"middle quadratic");
guardVoid(350n,40000n,100n,10n,101n,330n,16n,35n,4000n);
// Exactly two primes excluding the 3,5 pair.
guard(3n**109n>cap,"two exponents");
guard(12n*cap**3n*S*S<5n*454n**2n*10n**160n,"two prime linear");
guard(29n**2n*128n*55n**2n*cap**6n*S*S<25n*2n*2180n**2n*10n**320n,"two prime quadratic");
guardVoid(454n,2180n,9n,3n,334n,90n,8n,11n,1000n);
// The two-factor exception, N=3^u*5^v.
let Dmax=0n,states=0;
for(let a=1n,P=3n;P*5n<=cap;a++,P*=3n)for(let b=1n,Q=5n;P*Q<=cap;b++,Q*=5n){
 const D=(3n+2n*a)*(5n+4n*b);
 if(D>Dmax)Dmax=D;
 states++;
}
const loss35=v=>v.a===0&&(v.b%3===0||v.b%5===0)?v.loss:1;
let Z35=0n;
for(const u of labels)for(const v of labels){
 let D=gcd(u.a*v.b-u.b*v.a,u.a*v.a-2*u.b*v.b),d=1;
 for(const p of [3,5])while(D%p===0){D/=p;d*=p;}
 Z35+=2n*u.mass*v.mass*isqrtUp(BigInt((2*d+1)*Math.min(loss35(u),loss35(v)))*4500000n);
}
guard(1000n*Z35<3455n*denZ,"3 and 5 pair mass");
guard(343n*cap**3n*S*S<1000n*171n**2n*10n**160n,"3 and 5 linear");
guard(Z35*Z35*128n*Dmax*cap**6n*S*S<25n*15n*2n*159n**2n*10n**320n*denZ*denZ,"3 and 5 quadratic");
guardVoid(171n,159n,4n,2n,501n,25n,4n,5n,280n);
return [counts,String(Dmax),states,String(Z35)];

})();
console.log("composite:", JSON.stringify(composite));
(() => {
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



// Small primes use their largest feasible power; one row covers the rest.
function primeList(cutoff){
  const primes=[];
  for(let p=3;p<cutoff;p+=2)if(!primes.some(q=>q*q<=p&&p%q===0))primes.push(p);
  return primes;
}
const primePart=(m,p)=>{
  guard(m>0,"finite valuation");
  let q=1;
  while(m%p===0){m/=p;q*=p;}
  return q;
};
function order(p){
  let a=1,b=0;
  for(let r=1;r<=p+1;r++){
    [a,b]=[(3*a+4*b)%p,(2*a+3*b)%p];
    if(a===1&&b===0) return r;
  }
  throw Error("missing order "+p);
}
const isSeven=v=>v.a===0&&Math.abs(v.b)===7;
const aDen=4000000000n, zDen=48000000000000000n;
function coefficients(p,rNumer,angular){
  const norms=new Map();
  let z=0n;
  for(const u of labels) {
    const lu=primePart(gcd(u.a,u.b),p);
    if(!isSeven(u)) {
      const q=u.a*u.a-2*u.b*u.b;
      norms.set(q,(norms.get(q)??0n)+u.mass*isqrtUp(BigInt(lu)*10n**6n));
    }
    for(const v of labels) {
      const content=gcd(u.a*v.b-u.b*v.a,u.a*v.a-2*u.b*v.b);
      guard(content<167,"large-prime content cutoff");
      const D=primePart(content,p);
      const reduced=p===7&&isSeven(u)&&isSeven(v);
      const weight=BigInt(reduced?49:Math.min(lu,primePart(gcd(v.a,v.b),p)));
      const pd=angular?BigInt(p+1):3n;
      const addition=angular?rNumer:4n;
      const numerator=(BigInt(reduced?1:D)*pd+addition)*weight*9000000n;
      z+=2n*u.mass*v.mass*isqrtUp((numerator+pd-1n)/pd);
    }
  }
  let a2=4n*45n**2n*BigInt(p===7?7:1)*(aDen/100n)**2n;
  for(const m of norms.values())a2+=m*m;
  return [a2,z];
}

const S=10n**8n, cutoff=4099, ps=[...primeList(cutoff),cutoff];
const tau2=10n**160n;
guard(3n*8n**124n>4n*3n**124n*10n**52n,"H_r below 125");
function inputs(p,r,N) {
  const P=BigInt(p);let e=1n,n=P;
  while(n*P<=N){n*=P;e++;}
  if(p===cutoff){n=N;guard(2n*e<P,"tail product monotonicity");}
  const [A2,Z]=coefficients(p,r,true);
  const aL=A2*n**3n*r*S*S,aD=aDen*aDen*P*tau2;
  const bL=Z*Z*n**6n*r*(P+1n)*(P+e*(P-1n))*S*S,bD=zDen*zDen*P**3n*tau2*tau2;
  return [isqrtUp((aL+aD-1n)/aD),isqrtUp((bL+bD-1n)/bD)];
}
for(const [cap,upper] of [[320n,16675n],[440n,16720n],[1000n,16720n]]) {
 const N=cap*10n**49n;
 for(const p of ps){
   const P=BigInt(p), inert=[3,5].includes(p%8), row=p===cutoff;
   const rr=row||inert?(P+1n)/2n:BigInt(order(p));
   guard(3n*rr<=2n*P,"short order");
   const [a,b]=inputs(p,rr,N);
   const d2=7n*a*a+140n*a*b+20n*b*b;
   // 2[0.1−sin(π/10)/π] ≥ (49/5)(1/10)^3/3−98(1/10)^5/60.
   const polyN=196n*100n-98n,polyD=60n*100000n;
   guard(d2*polyD<polyN*7n*S*S,"short recurrence void");
   if(!inert&&!row)continue;
   const r=P+1n;
   const [g,h]=inputs(p,r,N);
   const ds=7n*g*g+140n*g*h+20n*h*h;
   const delta=isqrtUp((ds+6n)/7n);
   const work=25n*140n*delta*S+7n*157n*delta*delta+5n*157n*(875n*g*g+280n*g*h+20n*h*h);
   let wNum,wDen;
   if(row){wNum=work;wDen=21980n*S*S;}else{wNum=P*work;wDen=21980n*r*S*S;}
   const bareN=P-1n,bareD=P*(P+1n);
   guard(100000n*(bareN*wDen+wNum*bareD)<upper*bareD*wDen,["full inert upper void",cap,p]);
 }
}

})();
console.log("prime-power Fourier matching: exact comparisons passed");
(() => {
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



// Small primes use their largest feasible power; one row covers the rest.
function primeList(cutoff){
  const primes=[];
  for(let p=3;p<cutoff;p+=2)if(!primes.some(q=>q*q<=p&&p%q===0))primes.push(p);
  return primes;
}
const primePart=(m,p)=>{
  guard(m>0,"finite valuation");
  let q=1;
  while(m%p===0){m/=p;q*=p;}
  return q;
};
function order(p){
  let a=1,b=0;
  for(let r=1;r<=p+1;r++){
    [a,b]=[(3*a+4*b)%p,(2*a+3*b)%p];
    if(a===1&&b===0) return r;
  }
  throw Error("missing order "+p);
}
const isSeven=v=>v.a===0&&Math.abs(v.b)===7;
const aDen=4000000000n, zDen=48000000000000000n;
function coefficients(p,rNumer,angular){
  const norms=new Map();
  let z=0n;
  for(const u of labels) {
    const lu=primePart(gcd(u.a,u.b),p);
    if(!isSeven(u)) {
      const q=u.a*u.a-2*u.b*u.b;
      norms.set(q,(norms.get(q)??0n)+u.mass*isqrtUp(BigInt(lu)*10n**6n));
    }
    for(const v of labels) {
      const content=gcd(u.a*v.b-u.b*v.a,u.a*v.a-2*u.b*v.b);
      guard(content<167,"large-prime content cutoff");
      const D=primePart(content,p);
      const reduced=p===7&&isSeven(u)&&isSeven(v);
      const weight=BigInt(reduced?49:Math.min(lu,primePart(gcd(v.a,v.b),p)));
      const pd=angular?BigInt(p+1):3n;
      const addition=angular?rNumer:4n;
      const numerator=(BigInt(reduced?1:D)*pd+addition)*weight*9000000n;
      z+=2n*u.mass*v.mass*isqrtUp((numerator+pd-1n)/pd);
    }
  }
  let a2=4n*45n**2n*BigInt(p===7?7:1)*(aDen/100n)**2n;
  for(const m of norms.values())a2+=m*m;
  return [a2,z];
}

const S=10n**8n, cutoff=4099, ps=[...primeList(cutoff),cutoff];
const tau2=10n**160n;
guard(3n*8n**124n>4n*3n**124n*22n*10n**51n,"H_r below 125");
function inputs(p,r,N) {
  const P=BigInt(p);let e=1n,n=P;
  while(n*P<=N){n*=P;e++;}
  if(p===cutoff){n=N;guard(2n*e<P,"tail product monotonicity");}
  const [A2,Z]=coefficients(p,r,true);
  const aL=A2*n**3n*r*S*S,aD=aDen*aDen*P*tau2;
  const bL=Z*Z*n**6n*r*(P+1n)*(P+e*(P-1n))*S*S,bD=zDen*zDen*P**3n*tau2*tau2;
  return [isqrtUp((aL+aD-1n)/aD),isqrtUp((bL+bD-1n)/bD)];
}
for(const [cap,upper] of [[2200n,16720n]]) {
 const N=cap*10n**49n;
 for(const p of ps){
   const P=BigInt(p), inert=[3,5].includes(p%8), row=p===cutoff;
   const rr=row||inert?(P+1n)/2n:BigInt(order(p));
   guard(3n*rr<=2n*P,"short order");
   const [a,b]=inputs(p,rr,N);
   const d2=7n*a*a+140n*a*b+20n*b*b;
   // Lower sine polynomial at B=0.14.
   const polyN=196n*140n**3n*10n**6n-98n*140n**5n,polyD=60n*10n**15n;
   guard(d2*polyD<polyN*7n*S*S,"short recurrence void");
   if((!inert&&!row)||p===3)continue;
   const r=P+1n;
   const [g,h]=inputs(p,r,N);
   const ds=7n*g*g+140n*g*h+20n*h*h;
   const delta=isqrtUp((ds+6n)/7n);
   const work=25n*140n*delta*S+7n*157n*delta*delta+5n*157n*(875n*g*g+280n*g*h+20n*h*h);
   let wNum,wDen;
   if(row){wNum=work;wDen=21980n*S*S;}else{wNum=P*work;wDen=21980n*r*S*S;}
   const bareN=P-1n,bareD=P*(P+1n);
   guard(100000n*(bareN*wDen+wNum*bareD)<upper*bareD*wDen,["full inert upper void",cap,p]);
 }
}

const n109=3n**109n,capSigned=22n*10n**51n;
guard(n109<=capSigned&&capSigned<3n*n109&&3n**33n<10n**16n&&3n**34n>=10n**16n,"3-power discreteness");
const [aa,bb]=inputs(3,4n,capSigned);
guard(aa<1075300n&&bb<468400n,"signed inputs");
const a=10753n,z=4684n,s=10n**6n;
const d=240n*s*s;
const err=240n*a*a+5304n*a*z+935n*z*z+30n*z*s;
// The corrected signed gradient has an additional first-order residual.
const epsDen=10n**25n;
guard(24n*593n*n109*epsDen<500n*10n**80n,"signed gradient residual");
guard(100000n*((d+6n*err)*epsDen+6n*d)<(17018n-160n)*6n*d*epsDen,"corrected signed void gap");

// Replay the actual inert support recursion and the sparse Fourier truncation.
let occupied=[false,true,true,true];
for(let j=2;j<=11;j++){
  const R=3*occupied.length;
  occupied=Array.from({length:R},(_,k)=>k%3!==0||!occupied[k/3]);
  const hole=k=>!occupied[(k+R)%R];
  const grad=k=>Number(hole(k-1))-Number(hole(k+1));
  guard(occupied.filter(x=>x).length===3**j,"simple inert support");
  guard(occupied.every((x,k)=>x||(k%3===0&&!hole(k-1)&&!hole(k+1))),"isolated holes");
  if(j===2)guard(occupied[1]&&occupied[4]&&grad(1)!==grad(4),"true gradient not 3-periodic");
  if(j<4)continue;
  const P=3**(j-3);
  const approx=k=>{
    let x=((k%P)+P)%P, parity=0;
    if(x===0)return false;
    while(x%3===0){x/=3;parity^=1;}
    return parity===1;
  };
  guard(occupied.filter((_,k)=>hole(k)!==approx(k)).length<=36,"sparse hole truncation");
  guard(occupied.filter((x,k)=>x&&grad(k)!==(Number(approx(k-1))-Number(approx(k+1)))).length<=72,
    "sparse gradient truncation");
}

})();
console.log("extended prime-power and signed three-tower: exact comparisons passed");

