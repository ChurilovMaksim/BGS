"use strict";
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
    const mass = isqrtUp(BigInt(x*x + y*y) * 10n**6n);
    labels.push({a,b,loss,mass});
  }
}

function moments(p) {
  let A = 0n, Z = 0n;
  function periodLoss(v) {
    if (p === 0) return v.loss;
    if (p >= 11 || v.a !== 0) return 1;
    let power = 1;
    while (v.b % (power*p) === 0) power *= p;
    return power === 1 ? 1 : power + power/p;
  }
  for (const u of labels) {
    const lu = periodLoss(u);
    A += u.mass * isqrtUp(BigInt(lu) * 10n**6n);
    for (const v of labels) {
      const D = gcd(u.a*v.b-u.b*v.a, u.a*v.a-2*u.b*v.b);
      const loss = Math.min(lu, periodLoss(v));
      Z += 2n*u.mass*v.mass*isqrtUp(BigInt((3*D+4)*loss)*3000000n);
    }
  }
  return [A,Z];
}
const aDen=4000000000n, zDen=48000000000000000n;
const [A,Z]=moments(0);
guard(A===11428540000n && 4n*A*A*100n<3n*33n**2n*aDen*aDen, "weighted linear");
guard(Z===2587809837393547096n && Z<54n*zDen, "weighted quadratic");
const ps=[];
for (let p=3;p<=137;p+=2) if (!ps.some(q=>q*q<=p&&p%q===0)) ps.push(p);
const maxN=10n**51n;
let prim=1n,kNum=1n;
for(const p of ps.slice(0,31)){prim*=BigInt(p);kNum*=BigInt(p+1);}
guard(prim<=maxN && prim*BigInt(ps[31])>maxN && 5n*kNum<18n*prim,"primorial");
let best=1n,states=0;
function visit(i,max,n,d){
  states++;
  if(d>best)best=d;
  if(i===31)return;
  const p=BigInt(ps[i]);
  for(let a=1;a<=max&&n<=maxN/p;a++){
    n*=p;visit(i+1,a,n,d*BigInt(a+1));
  }
}
guard(3n**107n>maxN,"max exponent");
visit(0,106,1n,1n);
guard(states===5592614&&best===6341787648n&&best<80000n**2n,"sharp divisor replay");
const s=100000n, cap=7n*10n**50n;
const tauDen=10n**80n;
function gap(a,z,g) {
  const den=4n*s*s, num=den-2n*a*a-52n*a*z-11n*z*z;
  guard(1000n*num>(104n+g)*den,"gap");
}
guard(33n**2n*cap**3n*s*s<62n**2n*100n*tauDen**2n,"all odd linear");
guard(54n*18n*80000n*cap**3n*s<53400n*5n*tauDen**2n,"all odd quadratic");
gap(62n,53400n,107n);
const capP=2n*10n**52n;
const table=[
[3,110n,12075n,224200n,4n,3n,4n,3n,3950n,25100n],
[5,75n,11550n,223710n,6n,5n,6n,5n,3580n,18600n],
[7,62n,27971n,518930n,8n,7n,3n,7n,5180n,22900n],
[11,51n,11510n,223710n,12n,11n,12n,11n,3410n,14000n]];
for (const [p,d,bA,bZ,kN,kD,rN,rD,a,z] of table) {
  const [u,v]=moments(p);
  guard(u*10000n<bA*aDen && v*10000n<bZ*zDen,"case moments");
  guard(BigInt(p)**d>capP,"case exponent");
  guard(bA**2n*rN*capP**3n*s*s<a*a*rD*10n**8n*tauDen**2n,"case linear");
  guard(bZ**2n*kN*rN*d*capP**6n*s*s<z*z*kD*rD*10n**8n*tauDen**4n,"case quadratic");
  gap(a,z,590n);
}

const mil = 1000000n;
guard(3n * 577351n**2n > mil**2n && 3n * 816497n**2n > 2n * mil**2n,
      "tree square roots");
guard(19n * (577351n + 2n * 816497n) < 42n * mil,
      "tree size ratio");
guard(2n * 707107n**2n > mil**2n &&
      19n * (14n * mil + 9n * 707107n) < 13n * 5n * 6n * mil,
      "cubic coefficient");
console.log("PASS " + states + " ordered exponent vectors; max d(N)=" + best);
console.log("PASS weighted Weyl constants, one all-odd and four prime-power gaps");

// Totient-weighted divisor upper bound; all quantities are nonnegative.
let weightedNum=1n, weightedDen=1n;
for (const p of ps.slice(0,31).map(BigInt)) {
  weightedNum *= (p+1n)**2n*(2n*p-1n);
  weightedDen *= 2n*p**3n;
}
const weightedCap=200600n;
guard(best*weightedNum<weightedCap**2n*weightedDen,"weighted divisor product");
for (const [N,a,z,g] of [
  [7n*10n**50n,620n,371600n,512n],
  [78n*10n**49n,720n,514100n,164n],
  [8n*10n**50n,750n,555000n,43n],
]) {
  const den=1000000n, squareTau=tauDen*tauDen;
  guard(33n**2n*N**3n*den**2n<100n*a*a*squareTau,"weighted linear");
  guard(54n*weightedCap*N**3n*den<z*squareTau,"weighted quadratic");
  const traceScale=4n*den**2n;
  const traceNumerator=traceScale-2n*a*a-52n*a*z-11n*z*z;
  guard(1000n*traceNumerator>(104n+g)*traceScale,"weighted gap");
}
console.log("PASS totient-weighted divisor product and three strengthened all-odd gaps");
