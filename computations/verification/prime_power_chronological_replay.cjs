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
  let a2=2n*45n**2n*BigInt(p===7?7:1)*(aDen/100n)**2n;
  for(const m of norms.values())a2+=m*m;
  return [a2,z];
}
const caps=[[725n,140n,false],[740n,56n,false],
  [790n,139n,true],[800n,92n,true],[810n,43n,true],[815n,18n,true]];
const scale=10n**6n;
const Qd=12n*8192n, Qn=8192n+12n; // delta <= Qn/Qd
guard(3465n**2n>12n*1000n**2n,"square root 12");
guard(289n**2n*Qd>1000n**2n*Qn&&2n*708n**2n>1000n**2n,"root ceilings");
for(const [cap,gap,angular] of caps){
  const cutoff=angular?4099:167;
  const primes=primeList(cutoff);
  const N=cap*10n**50n;
  guard(1151n*8192n*N<1000n*10n**57n,"short prime-power return");
  for(const p of [...primes,cutoff]) {
    const P=BigInt(p);
    let a=1n,level=P;
    while(level*P<=N){level*=P;a++;}
    const size=p===cutoff?N:level;
    if(p===cutoff) guard(2n*a<P,"large-prime product monotonicity");
    const rNumer=BigInt(p===cutoff?p+1:order(p));
    const [A2,Z]=coefficients(p,rNumer,angular);
    const aaLeft=A2*size**3n*rNumer*scale**2n;
    const aaRight=aDen**2n*P*10n**160n;
    const bLeft=Z**2n*size**6n*rNumer*(P+1n)*(P+a*(P-1n))*scale**2n;
    const bRight=zDen**2n*P**3n*10n**320n;
    const aa=isqrtUp((aaLeft+aaRight-1n)/aaRight);
    const bb=isqrtUp((bLeft+bRight-1n)/bRight);
    const theta=3465n*aa+708n*bb;
    const den=2n*1000n**2n*7n*Qd*scale**2n;
    const loss=theta**2n*7n*Qd+10n*289n*aa*bb*2000n*7n*Qd
      +10n*bb*bb*Qn*2n*1000n**2n;
    if(!angular){
      guard(1000n*(den-loss)>(36n+gap)*den,["prime-power gap",p,cap]);
      continue;
    }
    const Lden=1000n*scale;
    guard(theta<2n*Lden,"angular interval");
    const cosDen=720n*Lden**6n;
    const cosNum=cosDen-360n*theta**2n*Lden**4n
      +30n*theta**4n*Lden**2n-theta**6n;
    const quadraticLoss=theta**2n*7n*Qd;
    guard(1000n*(cosNum*den-(loss-quadraticLoss)*cosDen)>
      (36n+gap)*den*cosDen,["angular prime-power gap",p,cap]);
  }
}
console.log("PASS: angular prime-power guards through 8.15e52");
