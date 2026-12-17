const Z=10n**28n,p=41n,N=p**33n;
const check=(x,s)=>{if(!x)throw Error(s)};
const abs=n=>n<0n?-n:n;
const gcd=(a,b)=>{a=abs(a);while(b){let r=a%b;a=b;b=r;}return a};
const Q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);const g=gcd(a,b);return[a/g,b/g]};
const plus=(x,y)=>Q(x[0]*y[1]+x[1]*y[0],x[1]*y[1]),times=(x,y)=>Q(x[0]*y[0],x[1]*y[1]),div=(x,y)=>Q(x[0]*y[1],x[1]*y[0]),minus=(x,y)=>plus(x,[-y[0],y[1]]);
const lt=(x,y)=>x[0]*y[1]<x[1]*y[0];const sq=x=>times(x,x);
const show=x=>Number(x[0]*10n**12n/x[1])/1e12;
const sm=x=>x.reduce(plus,Q(0));
const root=(x)=>{const a=x[0]*Z*Z/x[1];if(a<=0n)return Q(1,Z);let b=1n<<BigInt(Math.ceil(a.toString(2).length/2));while(true){const y=(b+a/b)>>1n;if(y>=b)return Q(b+1n,Z);b=y;}};
const fact=n=>Array.from({length:n},(_,i)=>BigInt(1+i)).reduce((x,y)=>x*y,1n);
function series(n,d,bessel){
 let s=0n;for(let j=0;j<=60;j++){const f=bessel?fact(j)**2n*4n**BigInt(j):fact(2*j);const f0=n**BigInt(2*j)*Z/(d**BigInt(2*j)*f);s+=(j%2?-f0:f0);}
 return Q(s,Z);
}
const D=Q(41,5),DP=times(D,Q(41)),Kmax=Q(5646613,10n**8n),pi=Q(314,100);
const H=Q(5879,1000),A=Q(9,10),Bmix=Q(12390,10n**6n);
let HH=Q(0);for(let i=1;i<=200;i++)HH=plus(HH,Q(1,i));check(lt(HH,H),"harmonic");
const sqrtK=Q(238,1000),sqrtD=Q(2864,1000);check(lt(Kmax,sq(sqrtK))&&lt(D,sq(sqrtD)),"literal square roots");
const cross=sm([Q(2260,10n**8n),Q(1090,10n**8n),Q(126,10n**9n),Q(2,10n**11n)]);
const E=times(Kmax,minus(Q(6603188,4000**2),Q(405,1000))); // placeholder replaced
const variance=sm([E,Q(246192,10n**9n),times(Q(2),cross)]);
const defs=[[11,33682639,40,1,4292],[12,36744697,100,1,4113],[13,39806755,165,5,4022],[14,42868814,232,19,4048]];
let outputs=[];
for(const [k,sc,curve,tail,goal] of defs){
 const u=BigInt(sc),d=10000000n;
 const ss=100n**2n*5n*100000000n,kk=BigInt(k);
 check((u-20n)**2n*ss < kk**2n*45n**2n*41n*5646612n*d*d && (u+20n)**2n*ss >kk**2n*45n**2n*41n*5646613n*d*d,"s enclosing");
 const cp=series(u,d,false),errC=Q(20000000001n,10n**16n), chol=minus(cp,errC),chih=plus(cp,errC);
 // certified Taylor truncations at largest s and Bessel argument 4s: true error < 1e-16 (+61 round units).
 check(2n*18n**122n*10n**16n < 4n**61n*fact(61)**2n,"Bessel mathematical tail");
 check(2n*5n**122n*10n**16n < fact(122),"cos mathematical tail");
 const b17= k===14?Q(429,100):k===13?Q(4):Q(3675,1000);
 // 28w<8.58 etc., b17 dominates actual half-argument. Compute a two-sided high odd harmonic tail.
 check(lt(plus(Q(u,d),Q(2,1000000)),b17),"half-argument bound");
 let t19=Q(2,fact(19));for(let i=0;i<19;i++)t19=times(t19,b17);
 const bTail=div(t19,minus(Q(1),div(sq(b17),Q(20*21))));
 check(lt(bTail,Q(tail,10n**6n)),"odd high harmonic tail");
 const b41=Q(858,100);let t41=Q(2,fact(41));for(let i=0;i<41;i++)t41=times(t41,b41);
 check(lt(plus(div(t41,minus(Q(1),div(b41,Q(42)))),Q(2,p**13n)),Q(1,10n**10n)),"discrete alias");
 const b1=minus(series(2n*u,d,true),Q(40001000001n,10n**16n));
 const b2=minus(series(4n*u,d,true),Q(80001000001n,10n**16n));
 const base=minus(minus(Q(1),div(sm([times(Q(64),minus(Q(1),chol)),times(Q(8),minus(Q(1),b1)),Q(4)]),DP)),Q(2650,N));
 const dE=times(Q(30768,10n**6n),Q(k,12));
 const dQ=times(times(times(Q(4*k),sq(A)),Kmax),times(div(H,pi),plus(Q(18*4,p**3n),Q(tail,10n**6n))));
 const sing=plus(div(sm([times(Q(64),minus(Q(1),sq(chih))),times(Q(4),minus(Q(1),b2)),Q(2)]),DP),Q(1325,N));
 const dM=times(times(Q(k),Bmix),root(sing));
 const aH=k===14?Q(3,2):Q(1), rankCharge=div(Q(k===14?64:32),times(D,Q(p*p)));
 const dC=plus(times(times(times(Q(k),sq(A)),Kmax),div(minus(H,aH),times(pi,Q(41)))),rankCharge);
 const varianceAdj=minus(variance,times(Q(1000-2*curve,1000),Q(58,10n**6n)));
 const Hess=times(Q(k*k,2),sq(plus(root(varianceAdj),Bmix)));
 const lower=minus(base,sm([dE,dQ,dM,dC,Hess,Q(1,10n**19n)]));
 check(lt(Q(goal,10000),lower),"four-clock J200 onsite floor");
 const qCond=minus(minus(Q(goal,10000),times(Q(39672,10n**6n),Q(k,13))),Q(18,1000));
 outputs.push({k,low:Q(goal,10000),display:show(lower),qCond,q:show(qCond)});
}
let V=Q(0);for(let i=0;i<4;i++){check(lt(Q(0),outputs[i].qCond),"positive q given transfer");V=plus(V,times(Q([3600,19600,11664,784][i],1681),sq(outputs[i].qCond)));}
check(lt(Q(8,3),V),"conditional complete band");
console.log({onSite:outputs.map(o=>[o.k,show(o.low),o.display]), conditionalPhysical:outputs.map(o=>o.q),conditionalEnergy:show(V)});
// Complement checks: old cross per normalized HS, and two J200 harmonic-scaled cross components.
const ws2=times(Q(405,2000),times(D,Kmax));
const old=times(times(root(div(times(Q(2),Kmax),Q(41))),div(times(Q(2),times(root(Q(2)),ws2)),times(times(Q(2),pi),root(DP)))),Q(1865,10000));
// Use a directed LOWER square root of Dp in denominator (18.335 is below sqrt(336.2)).
check(lt(sq(Q(18335,1000)),DP),"old rank sqrt floor");
const safeOld=times(times(root(div(times(Q(2),Kmax),Q(41))),div(times(Q(2),times(root(Q(2)),ws2)),times(times(Q(2),pi),Q(18335,1000)))),Q(1865,10000));
check(lt(safeOld,Q(2260,10n**8n)),"J200 old cross");
check(lt(times(Q(960,10n**8n),div(H,Q(5187,1000))),Q(1090,10n**8n)),"J200 residual double cross");
check(lt(times(Q(111,10n**9n),div(H,Q(5187,1000))),Q(126,10n**9n)),"J200 simple cross");
