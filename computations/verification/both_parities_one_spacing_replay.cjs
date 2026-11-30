"use strict";
// Exact finite comparisons; no diagonalization or fixed-coupling asymptotic.
const block0=(()=>{
const data = (() => {
const cap=61n*10n**49n;
const primes=[];for(let p=2;primes.length<80;p++){if(primes.every(q=>q*q>p||p%q))primes.push(p);}
const isTag=p=>p%8===1||p%8===3;
const T=primes.filter(isTag),U=primes.filter(p=>!isTag(p));
function ledger(tags){
 const list=tags===null?primes:[...U,...T.slice(0,tags)].sort((a,b)=>a-b);
 const gl=list.map(p=>[BigInt(p),tags!==null&&isTag(p)]);
 const best=Array(40).fill(0n);let visits=0;
 function walk(k,max1,max2,n,d,countTag){
   visits++;
   if(k&&d>best[k-1]&&(tags===null||countTag===tags))best[k-1]=d;
   const [p,t]=gl[k];let v=n;
   for(let e=1;e<=(t?max2:max1);e++){
     v*=p;if(v>cap)break;
     walk(k+1,t?max1:e,t?e:max2,v,d*BigInt(e+1),countTag+Number(t));
   }
 }
 walk(0,169,169,1n,1n,0);
 return {visits,best:best.map(String),ps:list};
}
return [ledger(null),ledger(0),ledger(1),ledger(2)];
})();
const finite = (() => {
const cap=61n*10n**49n,scale=10n**8n,tau2=10n**160n;
function gcd(a,b){while(b)[a,b]=[b,a%b];return a;}
function add([a,b],[c,d]){const n=a*d+b*c,e=b*d,g=gcd(n<0n?-n:n,e);return [n/g,e/g];}
function ceiling(f){let hi=1n,lo=0n;while(!f(hi))hi*=2n;while(hi-lo>1n){const m=(hi+lo)/2n;if(f(m))hi=m;else lo=m;}return hi;}
function guard(b,reason){if(!b)throw Error(reason);}
function check(data,half,minOmega=1){
 const [L,U,pden]=[314159n,314160n,100000n];
 let Kn=1n,Kd=1n,Fn=1n,Fd=1n,maxZ=0n,classes=0;
 for(let w=1;w<data.best.length;w++){
  const p=BigInt(data.ps[w]),d=BigInt(data.best[w]);
  Kn*=p+1n;Kd*=p;
  Fn*=(p+1n)*(2n*p-1n);Fd*=2n*p*p;
  if(w<minOmega||d===0n)continue;
  const rn=Kn,rd=Kd*2n**BigInt(w);
  const a=ceiling(v=>100n*4n*rd*v*v*tau2>69n**2n*3n*rn*cap**3n*scale**2n);
  const z=ceiling(v=>4n*half*Fd*v*v*tau2**2n>333n**2n*3n*Fn*d*cap**6n*scale**2n);
  if(z>maxZ)maxZ=z;
  // With R<=rn/rd, a hit rate 0.795 would require folded excess >=B.
  const B=7950n*rd-10000n*rn,denB=10000n*rd;
  guard(B>0n&&B<denB,"excess "+w);
  let E=[0n,1n];
  let k=0;
  for(const denominator of [3n,60n,2520n,181440n]){
    k++;
    const j=BigInt(k),num=k%2?L:U,sign=k%2?1n:-1n;
    E=add(E,[sign*num**(2n*j)*B**(2n*j+1n),denominator*pden**(2n*j)*denB**(2n*j+1n)]);
  }
  const chord=2n*a*a+52n*a*z+11n*z*z;
  guard(chord*E[1]<2n*scale**2n*E[0],"chord "+w);
  classes++;
 }
 return {classes,maxZ:String(maxZ)};
}
const [all,zero,one,two]=data;
guard(data.map(x=>x.visits).join(",")==="39312362,7430662,91492664,323583282","enumeration sizes");
const twos={...two,best:two.best.map((v,w)=>w===2||w===3?all.best[w]:v)};
return [check(all,8n,3),check(zero,1n),check(one,2n),check(twos,4n,2)];
})();
const small = (() => {
const NMAX=10000;
function order(n){
 if(n===1)return 1;
 let a=1,b=0,j=0;
 do{[a,b]=[(3*a+4*b)%n,(2*a+3*b)%n];j++;}while(a!==1||b!==0);
 return j;
}
const orders=Array.from({length:2*NMAX+1},(_,n)=>n?order(n):0);
let dimensions=0,divisors=0,hasEligiblePrime=0;
for(let n=2;n<=NMAX;n+=2){
 const r=orders[2*n],k=r/orders[n];let m=n,w=0,Kn=1n,Kd=1n,special=0;
 while(m%2===0)m/=2;
 for(let p=3;p<=m;p+=2)if(m%p===0){w++;Kn*=BigInt(p+1);Kd*=BigInt(p);special += Number(p%8===3||p%8===1);while(m%p===0)m/=p;}
 if(BigInt(r)*2n**BigInt(w)*Kd>BigInt(n)*Kn)throw Error("R bound");
 if(BigInt(r*k)*2n**BigInt(w+special)*Kd>BigInt(n)*Kn*2n)throw Error("chronological order");
 if(special)hasEligiblePrime++;
 for(let b=1;b*b<=n;b++)if(n%b===0){
  for(const d of b*b===n?[b]:[b,n/b]){if(r*d>2*n*orders[d])throw Error("divisor order");divisors++;}
 }
 dimensions++;
}
return {dimensions,divisors,hasEligiblePrime};
})();
console.log({finite, small});

})();
if(block0!==undefined)console.log("ledger 1",block0);
const block1=(()=>{
function guard(b,label){if(!b)throw Error(label);}
function occupied(x,e) {
 if(e<=2)return true;
 if(x%2)return [1,7].includes(x%8);
 if(x%4===2)return e===3||[1,7].includes((x/2)%8);
 return occupied(x/4,e-2);
}
let residues=0;
for(let e=2;e<=12;e++){
 const N=2**e,L=N/2,values=new Set();
 for(let u=0;u<L;u++)for(let v=0;v<L;v++)values.add(((2*u*u-v*v)%N+N)%N);
 guard(values.size===N/2+2,"cardinality");
 for(let j=0;j<N;j++){guard(values.has(j)===occupied(j,e),"residue");residues++;}
}
const N=2n**172n,T=10n**80n,unit=1000n,a=32n,z=67n,last=286n;
guard(2n**53n<10n**16n&&49n*10n**49n<N,"dimension range");
guard(69n**2n*N**3n*unit**2n<a*a*100n*T*T,"linear constant");
guard(333n**2n*N**6n*87n*unit**2n<z*z*T**4n,"quadratic constant");
guard(2n*a*a+52n*a*z+11n*z*z<2n*last*last,"full return chord");
const D=8n*unit**2n,loss=2n*last*unit+244n*a*a+104n*a*z+11n*z*z;
guard(loss===1094211n,"transport fraction");
guard((2n**25n-1n)*D*100000n>(36322n*D+100000n*loss)*2n**26n,"physical void");
return {residues,loss:String(loss),scale:String(D)};

})();
if(block1!==undefined)console.log("ledger 2",block1);
const block2=(()=>{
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
    let loss=2;
    if(a===0){let k=Math.abs(b);loss=4;while(k%2===0){loss*=2;k/=2;}}
    const mass=isqrtUp(BigInt(x*x+y*y)*10n**6n);
    labels.push({a,b,loss,mass});
  }
}

let A=0n,Z=0n,other=0n,peak=0n;
for(const u of labels){
 const lin=u.mass*isqrtUp(BigInt(u.a!==0||u.b%2!==0?1:u.loss)*10n**6n);
 A+=lin;
 if(u.a===0&&Math.abs(u.b)===7)peak+=lin*lin;else other+=lin;
 for(const v of labels){
  const D=gcd(u.a*v.b-u.b*v.a,u.a*v.a-2*u.b*v.b);
  let p2=1;while(D%(2*p2)===0)p2*=2;
  Z+=4n*u.mass*v.mass*isqrtUp(BigInt(Math.min(u.loss,v.loss)*(1+2*p2))*10n**6n);
 }
}
const aDen=4000000000n,zDen=16000000000000000n;

guard(10n**6n*(peak+other*other)<866n**2n*aDen**2n,"linear 0.866");
guard(100n*Z<2792n*zDen,"quadratic 27.92");
const N=2n**174n,T=10n**80n;
guard(866n**2n*N**3n<33n**2n*T*T,"linear at cap");
guard(2792n**2n*N**6n*88n*10n**6n<360n**2n*10n**4n*T**4n,"quadratic at cap");
// Fourier tail, linear harmonic term, cross term and quadratic term over pi^2 > 49/5.
const Q=4n*1000n**2n;
const loss=2n*Q+248n*33n**2n+104n*33n*360n+11n*360n**2n;
guard(221n*49n*Q*2n**26n+5000n*loss*2n**26n<1000n*49n*Q*(2n**25n-1n),"void above 0.221");
return {A:String(A),Z:String(Z),a:Number(A)/Number(aDen),best:Math.sqrt(Number(peak+other*other))/Number(aDen),peak:String(peak),other:String(other),z:Number(Z)/Number(zDen)};

})();
if(block2!==undefined)console.log("ledger 3",block2);

