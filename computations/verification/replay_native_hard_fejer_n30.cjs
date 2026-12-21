#!/usr/bin/env node
'use strict';
// Directed integer certificate for the unpunctured n=30 projected causal sign.
// Analytic estimates and the numerical definitions are in the companion annex.
// Only exact BigInt rational comparisons enter the checks.
const out = Object.create(null);
let checks = 0;
function ck(ok, name) { if (!ok) throw Error(name); checks++; }
function Q(a = 0n, b = 1n) {
  a = BigInt(a); b = BigInt(b);
  if (!b) throw Error("zero denominator");
  if (b < 0n) { a = -a; b = -b; }
  let x = a < 0n ? -a : a, y = b;
  while (y) { const t = x % y; x = y; y = t; }
  return [a / x, b / x];
}
const add = (...xs) => xs.reduce((a,b) => Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),Q());
const mul = (...xs) => xs.reduce((a,b) => Q(a[0]*b[0],a[1]*b[1]),Q(1));
const div = (a,b) => Q(a[0]*b[1],a[1]*b[0]);
const neg = a => Q(-a[0],a[1]);
const sub = (a,b) => add(a,neg(b));
const pow = (a,k) => Q(a[0]**BigInt(k),a[1]**BigInt(k));
const lt = (a,b) => a[0]*b[1] < b[0]*a[1];
const max = (a,b) => lt(a,b) ? b : a;
function isqrt(x) {
  if (x < 0n) throw Error("negative square root");
  if (x < 2n) return x;
  let y=1n<<BigInt((x.toString(2).length+1)>>1);
  while (true) { const z=(y+x/y)>>1n; if (z>=y) return y; y=z; }
}
const un=10n**90n;
const up = a => Q(isqrt(a[0]*un*un/a[1])+1n,un);
const lo = a => Q(isqrt(a[0]*un*un/a[1]),un);
function roundDisplay(a) {
  // Signed, 24 decimal places, truncated toward zero; never used in a check.
  const scale=10n**24n, z=a[0]*scale/a[1], s=z<0n?"-":"", y=z<0n?-z:z;
  return s+(y/scale).toString()+"."+(y%scale).toString().padStart(24,"0");
}
function mod(a,m) { const x=a%m; return x<0n?x+m:x; }
function modpow(a,n,m) { let r=1n; while(n){ if(n&1n)r=r*a%m; a=a*a%m;n>>=1n;}return r; }
function expLower(a,k) { let s=Q(1),y=Q(1); for(let j=1;j<=k;j++){y=div(mul(y,a),Q(j));s=add(s,y);}return s; }
const p=41n,n=30n,N=p**n,T=5n*N/p,h=8n*T,q=(N+1n)/2n,L=10n**18n;
const s=Q(N,10n**80n),kap=mul(pow(s,2),Q(T));
const rtN=up(Q(N)),lrN=lo(Q(N)),fourN=up(rtN),half=p**(n/2n);
const pi=Q(157,50),piU=Q(22,7),one=Q(1),two=Q(2);
const a=Q(1151,1000),sig=Q(66037,160000),b=mul(Q(150),s);
const Nt=Q(T,N),Nh=Q(h,N);
function arctanBoundsInv(k) {
  const x=Q(1,k); let y=Q(0), cap=Q(0);
  for (let j=0;j<=32;j++) {
    y=add(y,mul(Q(j%2?-1:1,2*j+1),pow(x,2*j+1)));
    if (j===31) cap=y;
  }
  return [cap,y];
}
const p5=arctanBoundsInv(5),p239=arctanBoundsInv(239);
ck(lt(pi,sub(mul(Q(16),p5[0]),mul(Q(4),p239[1])))&&
   lt(sub(mul(Q(16),p5[1]),mul(Q(4),p239[0])),piU),"Archimedean bounds by Machin");
ck(lt(Q(10),expLower(Q(7,3),9))&&lt(Q(4),expLower(Q(7,5),8))
   &&lt(expLower(Q(1),8),Q(11,4)),"exponential lower guards");
{
  // upper e: the first omitted 1/9! geometric tail is at most 10/(9*9!).
  ck(lt(add(expLower(Q(1),8),Q(10,9n*362880n)),Q(11,4)),"upper e");
}
ck(T%2n===1n && T<10n**48n && T<2n**170n && 4n*L*half<T && 2n*L<half,
   "n30 dynamic/multicut and logarithmic ranges");

// Exact native support / bare split torus. Here the Weyl coordinates are (ell,b).
const RR=new Map([[0n,4n],[1n,2n],[-1n,2n],[6n,-1n],[-6n,-1n],[7n,-2n],[-7n,-2n],[8n,-1n],[-8n,-1n]]);
const rr=x=>RR.get(x)??0n, kxy=(x,y)=>x+","+y, cat=(x,y)=>[3n*x+4n*y,2n*x+3n*y];
const marks=[];
for(let ell=-1n;ell<=1n;ell++)for(let m=-9n;m<=9n;m++){
  const re=ell?-3n*rr(m):2000n*BigInt(m===7n||m===-7n)+100n*rr(m)-400n*BigInt(m===0n);
  const im=ell?-4n*ell*rr(m):5n*(rr(m+1n)-rr(m-1n));
  if(re||im) marks.push({ell,m,re,im,norm:ell*ell-2n*m*m});
}
ck(marks.length===32&&marks.reduce((v,x)=>v+x.re*x.re+x.im*x.im,0n)===6603300n
   &&lt(add(...marks.map(x=>up(Q(x.re*x.re+x.im*x.im,4000n**2n)))),a),"native Fourier support and Wiener size");
ck(marks.every(x=>mod(x.norm,p)!==0n)&&new Set(marks.map(x=>mod(x.norm,p))).size===new Set(marks.map(x=>x.norm)).size,
   "primitive split rails and distinct norms");
const buckets=new Map(), raw=new Map(marks.map(x=>[kxy(x.ell,x.m),x]));
let rrLag=0n, iiLag=0n,cLag=0;
for(const z of marks){
  let x=z.ell,y=z.m;
  const orb=[];
  for(let j=0;j<5;j++){orb.push(kxy(mod(x,p),mod(y,p)));[x,y]=cat(x,y);}
  ck(new Set(orb).size===5&&mod(x,p)===mod(z.ell,p)&&mod(y,p)===mod(z.m,p),"length five residue rail");
  const key=z.norm+":"+orb.sort().join("|"); if(!buckets.has(key))buckets.set(key,[]);
  buckets.get(key).push(kxy(z.ell,z.m));
  const [u,v]=cat(z.ell,z.m),w=raw.get(kxy(u,v));
  // Compare the x, y, constant coefficients after multiplying the raw
  // Weyl/kernel phases by 8. This locks the plus-shift convention.
  if(8n*v-6n*u!==-2n*z.ell || 2n*u!==6n*z.ell+8n*z.m ||
     -3n*u*u+4n*v*u!==-3n*z.ell*z.ell-4n*z.m*z.ell) throw Error("raw chirp / Weyl convention");
  if(w){cLag++;rrLag+=z.re*w.re+z.im*w.im;iiLag+=z.im*w.re-z.re*w.im;}
}
ck(JSON.stringify([...buckets.values()].filter(z=>z.length>1).map(z=>z.sort().join("|")).sort())===JSON.stringify(["-1,-1|1,-1","-1,1|1,1"])
   &&cLag===2&&rrLag===-56n&&iiLag===0n,"two native rail overlaps");
ck(mod(58n*58n-2n,p*p)===0n &&modpow(119n,5n,p*p)===1n+2n*p
   &&[37n,16n,18n,10n,1n].every((v,i)=>modpow(119n,BigInt(i+1),p)===v),"Pell residue and exact lifted order");

// Dynamic + static comparison parameters (Schur/Stark normal form).
const Hcap=add(Q(9,8),Q(128n*(n-1n))), Gcap=add(Q(9,8),Q(32n*(n-1n)));
ck(lt(mul(pow(a,2),add(up(mul(two,Hcap)),mul(up(mul(two,Gcap)),add(one,Q(6n*L,T))))),Q(180))
   &&lt(mul(Q(125),a),Q(150))&&lt(b,Q(1,10)),"dynamic mode and Magnus bounds");
const h1=mul(s,up(mul(sig,Q(T,8n*L))));
const h2=div(mul(Q(180),kap),Q(14n*L,5n));
const d2=add(mul(two,b,h1),mul(b,s));
const gam=add(up(mul(sig,kap)),div(mul(Q(180),kap),lo(Q(L))));
const Gam=mul(rtN,gam), xi=div(mul(Q(180),rtN,kap),lo(Q(L)));
const E4=Q(2n*(1n+8n*(n/2n)));
const C4=mul(a,s,fourN,up(Q(T)),up(up(E4)));
const Kbase=add(mul(two,C4),xi);
let K2=Q(),K4=Q(),St4=Q(),cnt=0n;
for(let S=L;S;){
  const cut=S>1n?(S+15n)/16n:0n;
  const f=div(cut?up(Q(1,2n*cut)):one,pi);
  const band=add(mul(two,up(Q(2n*cut+1n))),up(Q(2n*(S-cut))));
  K2=add(K2,mul(Gam,f)); K4=add(K4,mul(Kbase,f)); St4=add(St4,mul(pow(Kbase,2),f,band));
  S=cut;cnt++;
}
const logL=add(one,Q(7n*BigInt(L.toString().length),3n));
const seam=up(div(mul(Q(4n*cnt),pow(Gam,2),logL),mul(Q(2n*T),pow(pi,2))));
const bridgeHS=add(mul(two,Gam,up(Q(L*(L+1n),T))),mul(piU,Gam,Q(L,2n*T),up(Q(2n*L+1n))));
const dy4=add(div(up(up(E4)),sub(one,up(Q(1,2)))),
              div(up(up(Q(8n*L*half,T))),sub(one,up(up(Q(1,2))))));
const hf4=div(mul(a,s,fourN,up(Q(T)),dy4),lo(Q(8n*L)));
const R4=mul(C4,up(Q(2n*L+1n)),Q(1,T));
const Y4=add(mul(two,b,hf4),mul(b,R4));
const Yl4=mul(xi,up(Q(2n*L+1n)),Q(1,T));
const Yh4=add(mul(rtN,d2),Yl4);
const dyn1=mul(Q(T),add(mul(two,rtN,pow(b,3)),mul(Q(4),b,pow(hf4,2)),mul(Q(8),pow(b,2),rtN,h1)));
const dyn2=mul(Q(T),add(mul(rtN,h2,add(mul(two,R4),Y4,Yl4)),mul(add(R4,Yl4),Yh4)));
const Ehs=add(dyn1,dyn2,bridgeHS,St4),dZ=add(mul(rtN,add(h1,h2)),K2),V4=add(C4,xi);
ck(lt(Ehs,Q(732n*10n**9n))&&lt(dZ,Q(82n*10n**14n))
   &&lt(Gam,Q(1313n*10n**13n))&&lt(V4,Q(74400)),"same-seam n30 normal form and native gauge output");

// Shifted clusters, Hardy/Poisson frame and conservative uniform B_{P,j}.
const beta=Q(1,10),margin=Q(27,10),a0=sub(sub(pi,beta),margin);
const Kbad=mul(div(Q(27,512),mul(beta,pow(a0,3))),pow(V4,4));
const Dq=mul(two,add(pow(mul(div(piU,mul(two,margin)),Ehs),2),Kbad));
const gaR=add(mul(Q(1,2),pow(add(K4,hf4,mul(rtN,h2)),2)),mul(rtN,h2),seam,div(xi,pi));
const eps=mul(a,s),Mq=div(Q(3),lrN),eMass=Q(8n*n+1n),Jstar=mul(Mq,eMass);
ck(lt(mul(Q(10),eps,rtN),Q(1,100))&&lt(mul(Q(10,T),piU,rtN),Q(1,100))
   &&lt(div(Q(1,10),lrN),Q(1,100)),"wide physical Poisson small ratios");
const poisson=mul(pow(Q(100,99),2),Q(10001,10000),Q(100,199),Q(47,10));
ck(lt(poisson,Q(3))&&lt(add(Q(1,10),mul(two,add(one,div(up(Q(p)),Q(5))))),Q(47,10)),
   "actual and bare coordinate bin maximum");
ck(16n*L<T&&T>144n&&9n*T/16n-9n>T/2n&&lt(div(pow(div(piU,Q(16)),2),Q(6)),Q(1,100)),
   "linear gauge harmonic splitter");
const Lsum=mul(C4,add(mul(div(Q(100,99),pi),add(one,Q(7n*BigInt(T.toString().length),3n))),Q(7,6)));
const sqrtI=add(pow(add(up(up(eMass)),mul(up(up(Jstar)),Lsum)),2),
  mul(two,up(Mq),add(up(Dq),gaR)));
const I=Q(82400);
ck(lt(pow(sqrtI,2),I),"physical fine-bin square mass");
ck(lt(add(Q(3),div(pow(piU,2),Q(12))),Q(4)),"any T-window shifted entry square cap");
const A1=Q(2954n*10n**13n);
ck(lt(add(mul(two,dZ),Gam,Ehs),A1),"all actual one-arm powers up to T in HS");
const BP=Q(3519,10n**11n);
const BP2=mul(pow(A1,2),add(Q(240),mul(Q(18),add(mul(Q(6),eMass),
  mul(Q(4),up(mul(eMass,Q(64),I))),mul(Q(64),I)))));
ck(lt(div(BP2,Q(N)),BP),"conservative uniform B_P,j squared/N with fixed pair linear cancellation");

// Actual four-label angular variance, hard positive discrepancy and terminal masses.
const D2=pow(mul(div(add(piU,beta),sub(pi,beta)),add(Gam,mul(Q(1,2),piU,Ehs))),2);
const bvar=div(mul(I,D2),Q(N)), Xvar=mul(Q(32),bvar);
const BH=Q(13,10n**10n), Btheta=Q(23,10n**11n);
ck(lt(add(mul(Q(4),add(piU,beta)),Q(51,100)),mul(Q(6),pi))
   &&lt(Q(13),mul(Q(5),pi)),"hard nominal residue reach");
const hardSquares=add(Q(5),div(pow(piU,2),Q(12))); // 4 at k=0, 1 for |k|=1,2; far <pi²/12
ck(lt(hardSquares,Q(6))&&lt(mul(Q(192),bvar),BH),"hard gate weighted absolute discrepancy");
ck(lt(pow(div(Q(51,100),sub(mul(two,pi),Q(51,100))),2),Q(1,100))
   &&lt(mul(Q(26,25),Xvar),Btheta),"true external hard angular moment");

// Bare marked spectrum and true terminal covariances.
const b1=(5n*N-1n)/4n,b2=(7n*N+1n)/4n;
ck(b2+q+8n<19n*T&&b1>8n&&b2>8n,"all raw actual X arm powers in first 19 periods");
const A19=add(mul(two,dZ),mul(Q(19),add(Gam,Ehs)));
ck(lt(A19,Q(266n*10n**15n)),"actual physical X power HS cap");
let marksTest=0;for(let j=-2;j<=2;j++)for(let ell=-16;ell<=16;ell++){
 let m=BigInt(j)*q+BigInt(ell);if(m===0n){ck(!j&&!ell,"zero mark uniqueness");continue;}
 if(m%T===0n)throw Error("phase alias");
 if(m%5n===0n&&m%(5n*p)===0n)throw Error("high p conductor");
 marksTest++;
}
ck(marksTest===164,"nonzero stencil harmonics g_s<=41");
let depth=0n;for(let j=1n;j<=n;j++)depth+=j+1n;
const gv=mul(Q(p),add(one,mul(Q(p-1n,p),pow(Q(p,5n),2),Q(depth))));
const bareErr=mul(Q(4),add(Q(2n*N*p,T),mul(add(mul(Q(p),up(gv)),mul(two,up(Q(p)))),rtN)));
ck(lt(div(bareErr,Q(N)),Q(13,10n**20n)),"bare full marked harmonic nuclear/N");
const cB=Q(41,600);
const stencil=Array.from({length:17},(_,j)=>BigInt(j-8)*(9n-BigInt(Math.abs(j-8))));
ck(stencil.reduce((v,w)=>v+(w<0n?-w:w),0n)===240n &&
   stencil.reduce((v,w)=>v+w*w,0n)*600n===41n*240n**2n, "exact stencil Wiener/square normalizations");
ck(2n*b2<29n*T && lt(Q(657),Q(N)) &&
   lt(Q(1,4),mul(pow(Q(51,100),2),sub(one,Q(1,16n*T*T)))), "hard physical angles and stencil carrier");
const muB=add(pow(add(up(add(mul(Q(16),cB),Q(657,N))),mul(Q(64),eps),up(BP)),2),BH);
const muMass=add(pow(add(Q(4),up(BP)),2),BH);
const muX=add(mul(Q(4),muB),mul(Q(17,T),muMass)),muFi=mul(Q(58),up(mul(Btheta,muB)));
ck(lt(muB,Q(1094,1000))&&lt(muMass,Q(17))&&lt(muX,Q(4377,1000))&&lt(muFi,Q(921,10n**6n)),
   "actual true terminal spectral mass, absolute stencil and imaginary stencil");
const slot=mul(Q(4),eMass);
const xErr=div(mul(Q(64),up(slot),A19),lrN);
const term=add(mul(Q(4),BH),mul(Q(4),up(BP),add(Q(8),up(BP))),xErr);
ck(lt(term,Q(64,10000)),"unpunctured signed terminal nuclear/N versus bare");
const shiftFull=mul(Q(16),Nh,div(mul(Q(2),up(mul(Btheta,muX))),lo(Q(3))));
const imFull=mul(Nh,muFi);
const fullBudget=add(mul(two,Nh,add(term,div(bareErr,Q(N)))),shiftFull,imFull);

// All T actual rounded colors and primitive radial resolvent comparison.
const eBin=add(up(BP),up(mul(Q(76),bvar)));
const dBin=mul(eBin,add(Q(8),eBin));
const iterRound=mul(Q(45),Nt,dBin);
const hNext=add(Q(8),Q(1,T));
const angL1=add(pow(hNext,2),mul(hNext,add(one,Q(1,3),Q(1,5),Q(1,7))),Q(1,6));
const angleRound=mul(Nt,angL1,up(mul(Xvar,add(Q(16),dBin))));
const allRound=add(iterRound,angleRound);
const absResSum=add(hNext,mul(Q(1001,1000),add(div(Q(114),pi),div(piU,sub(Q(24),pow(piU,2))))));
ck(lt(absResSum,Q(45)),"uniform all-root resolvent absolute sum /T");
const compSl1=add(Q(9,16),div(two,pi),mul(Q(11,4),piU,Q(3,10)));
ck(lt(compSl1,Q(38,10)),"compensated Fejer |1-z^T| weighted L1");
ck(lt(allRound,Q(9778,10n**6n)),"full actual F-compressed radial symbol error");
const bareMu=mul(Q(1,8),Q(p-1n,p),Q(2n*N-1n,N));
const primErr=mul(two,compSl1,allRound);
const muLower=sub(sub(bareMu,primErr),Q(4,p));
const yUpper=sub(fullBudget,mul(Q(8),cB,muLower));
ck(lt(Q(7217,100000),muLower),"original primitive chronology trace lower");
ck(lt(yUpper,Q(-25,1000)),"strict negative unpunctured original F-projected chronology");

for (const [k,v] of Object.entries({Ehs,dZ,Gam,V4,I_upper:pow(sqrtI,2),D2_over_N:div(D2,Q(N)),
  BP2_over_N:div(BP2,Q(N)),terminal_trace_error_over_N:term,
  radial_symbol_error_over_N2:allRound,mu_lower_over_N2:muLower,
  projected_unpunctured_Y_upper_over_N2:yUpper})) out[k]=roundDisplay(v);
console.log(JSON.stringify({checks,...out},null,2));
