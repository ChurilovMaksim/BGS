"use strict";
// Exact common diagonal floors only. No physical trace or physical width comparison.
(()=>{const Z=10n**28n,p=41n,N=p**33n;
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
const H=Q(5879,1000),A=Q(9,10),Bmix=Q(12442,10n**6n);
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
 // Incidence replay bounds the whole short derivative, including deepest exceptional strips.
 const dM=plus(Q([3799,6962,10069,12789][k-11],1000000),times(times(Q(k),Q(713,10n**6n)),root(sing)));
 const aH=k===14?Q(3,2):Q(1), rankCharge=div(Q(k===14?64:32),times(D,Q(p*p)));
 const dC=plus(times(times(times(Q(k),sq(A)),Kmax),div(minus(H,aH),times(pi,Q(41)))),rankCharge);
 const varianceAdj=minus(variance,times(Q(1000-2*curve,1000),Q(58,10n**6n)));
 const P=Q(928,10n**6n), DD=Q(4788,10n**6n), D32=Q(333,10n**6n), sinTop=root(sing); const Xt=sm([times(P,Q(843,10n**5n)),times(DD,Q(184,10n**5n)),times(D32,Q(1325,10n**5n)),Q(1,10n**19n)]); const aa=sm([varianceAdj,sq(P),sq(DD),times(Q(2),Xt)]); // Mixed residual Hessian uses the exact norm-fiber test and separate coset overlaps.
 const P0=Q(1635,10n**6n),D0=Q(4880,10n**6n),D032=Q(339,10n**6n);
 const allCross=sm([times(Q(12906,10n**6n),P0),times(Q(3774,10n**6n),D0),times(Q(13253,10n**6n),D032),Q(1,10n**19n)]);
 const newQsq=sq(Q(18997,10n**6n));
 const activeRR=Q(319,10n**7n);
 const short0=minus(sm([E,newQsq,times(Q(2),plus(cross,Q(626,10n**8n)))]),times(Q(1000-2*curve,1000),activeRR));
 const Hess=times(Q(k*k,2),sm([short0,sq(P0),sq(D0),times(Q(2),allCross)])); const Dtail=plus(times(Q(k),plus(times(P,sinTop),Q(1351,10n**7n))),Q(2,10n**6n));
 const lower=minus(base,sm([dE,dQ,dM,dC,times(Q(k),Q(575,10n**7n)),Hess,Dtail,Q(1,10n**19n)]));
 
 check(lt(Q([4748,4747,4862,5079][k-11],10000),lower),"strict common diagonal lower");
  outputs.push({k,display:show(lower),Dtail:show(Dtail),Hx:show(Hess),derSin:show(sinTop)});
}
console.log(JSON.stringify({onsite:outputs}));
return "PASS";
})();
