const SCALE = 10n ** 52n;
const I = k => [BigInt(k) * SCALE, BigInt(k) * SCALE];
function fd(x,y) { if (y<=0n) throw Error("nonpositive denominator"); return x>=0n ? x/y : -((-x+y-1n)/y); }
function cd(x,y) { return -fd(-x,y); }
function rat(p,q) { p=BigInt(p); q=BigInt(q); return [fd(p*SCALE,q),cd(p*SCALE,q)]; }
function add(a,b) { return [a[0]+b[0],a[1]+b[1]]; }
function negate(a) { return [-a[1],-a[0]]; }
function sub(a,b) { return add(a,negate(b)); }
function min(x) { return x.reduce((u,v)=>u<v?u:v); }
function max(x) { return x.reduce((u,v)=>u>v?u:v); }
function mul(a,b) { const x=a.flatMap(s=>b.map(t=>s*t)); return [fd(min(x),SCALE),cd(max(x),SCALE)]; }
function div(a,b) { if (b[0]<=0n) throw Error("nonpositive interval denominator"); return [min(a.flatMap(s=>b.map(t=>fd(s*SCALE,t)))),max(a.flatMap(s=>b.map(t=>cd(s*SCALE,t))))]; }
function widen(a,u) { return [a[0]-u[1],a[1]+u[1]]; }
function arctan(k) {
  let y=rat(1n,BigInt(k)),y2=mul(y,y),term=y,sum=I(0);
  for(let n=0;n<64;n++) { const z=div(term,I(2*n+1)); sum=(n%2?sub:add)(sum,z); term=mul(term,y2); }
  return widen(sum,div(term,I(129)));
}
const pi=sub(mul(I(16),arctan(5)),mul(I(4),arctan(239)));
function isqrt(n) { let a=0n,b=1n; while(b*b<=n)b*=2n; while(b-a>1n){const c=(a+b)/2n;(c*c<=n)?(a=c):(b=c);} return a; }
const s8=isqrt(8n*SCALE*SCALE);
if (!(s8*s8<=8n*SCALE*SCALE && (s8+1n)*(s8+1n)>8n*SCALE*SCALE)) throw Error("integer square root");
const lam=widen(add(I(3),[s8,s8+1n]),rat(1n,10n**20n));  // actual multipliers are in here by the separate analytic derivative bound
if (!(lam[0]>rat(23,4)[1] && lam[1]<I(6)[0])) throw Error("multiplier range");
function si(x) {
  if(x[0]<0n||x[1]>20n*SCALE) throw Error("Si series range");
  const x2=mul(x,x); let t=x, s=I(0);
  for(let n=0;n<82;n++) { const a=div(t,I(2*n+1)); s=(n%2?sub:add)(s,a); t=div(mul(t,x2),I((2*n+2)*(2*n+3))); }
  // Continued absolute term ratio is x^2(2n+1)/[(2n+3)^2(2n+2)] <= 400/(2n+3)^2 < 1.
  return widen(s,div(t,I(165)));
}
function J(c) { const b=mul(mul(rat(6,5),pi),c);return div(mul(I(2),sub(si(b),si(div(b,lam)))),mul(pi,c)); }
const a=sub(I(1),div(I(1),lam)), b=sub(lam,I(1)), j1=J(a), j2=J(b);
const coeff=mul(rat(363,10),mul(j1,j2));  // four fixed points, each in same enclosure
if (coeff[0]<=rat(-157292958839n,10n**11n)[1] || coeff[1]>=rat(-157292958837n,10n**11n)[0]) throw Error("coefficient enclosure");
if (coeff[1]>=rat(-4,3)[0]) throw Error("target comparison");
const tail=rat(363n*140n*529n*256n,10n*27n*513n**3n);
if (tail[1]>=rat(189,1000)[0] || add(coeff,tail)[1]>=rat(-4,3)[0]) throw Error("complete residence tail comparison");
const rationalSign=sub(sub(rat(49,264),rat(1,9)),rat(1,24));
if (rationalSign[0]<=0n || rationalSign[0]<rat(13,396)[0]-2n || rationalSign[1]>rat(13,396)[1]+2n) throw Error("rational sign certificate");
function key(s,u,k) { return [s,u,k].join(","); }
function monomial(A,s,u,k,c) { const v=key(s,u,k); A.set(v,(A.get(v)??0)+c); }
function terms(A,ss,us) { for(const [s,k,a] of ss)for(const [u,l,b] of us) monomial(A,s,u,k+l,a*b); }
let symbolic=0;
for(let k=1;k<=32;k++)for(let d=1;d<=128;d++){
 const A=new Map();
 terms(A,[[0,0,1],[1,0,-1]],[[0,-d,1],[1,d,-1]]);
 terms(A,[[0,-k,1],[1,-k-d,-1]],[[1,k+d,1],[0,k,-1]]);
 monomial(A,0,0,-d,-1);monomial(A,0,0,0,1);
 monomial(A,1,1,d,-1);monomial(A,1,1,0,1);
 if([...A.values()].some(t=>t!==0))throw Error("phase coefficient");
 symbolic++;
}
const fmt=x=>(x<0n?"-":"")+(x<0n?-x:x).toString().padStart(53,"0").replace(/(\d{52})$/,".$1");
const out={lambda:lam.map(fmt),pi:pi.map(fmt),J1:j1.map(fmt),J2:j2.map(fmt),physicalFourPointCoefficient:coeff.map(fmt),completeResidenceTailCap:tail.map(fmt),exactLaurentCancellationChecks:symbolic};

function absInterval(a){const k=max([a[0]<0n?-a[0]:a[0],a[1]<0n?-a[1]:a[1]]);return [0n,k];}
function sincos(a){
 const twoPi=mul(I(2),pi), mid=(a[0]+a[1])/2n, twomid=(twoPi[0]+twoPi[1])/2n;
 const n=(mid+twomid/2n)/twomid, x=sub(a,mul(I(n),twoPi));
 if(x[0]<-4n*SCALE||x[1]>4n*SCALE) throw Error("trig reduction failure");
 const x2=mul(x,x); let p=x,q=I(1),s=I(0),c=I(0);
 for(let k=0;k<64;k++){
  s=(k%2?sub:add)(s,p); c=(k%2?sub:add)(c,q);
  p=div(mul(p,x2),I((2*k+2)*(2*k+3))); q=div(mul(q,x2),I((2*k+1)*(2*k+2)));
 }
 return [widen(s,absInterval(p)),widen(c,absInterval(q))];
}
function siAny(x){
 if(x[1]<26n*SCALE) {
  let a=x, x2=mul(x,x), y=I(0);
  for(let n=0;n<94;n++){const q=div(a,I(2*n+1));y=(n%2?sub:add)(y,q);a=div(mul(a,x2),I((2*n+2)*(2*n+3)));}
  return widen(y,div(a,I(189)));
 }
 if(x[0]<25n*SCALE)throw Error("Si tail range");
 const [s,c]=sincos(x); let t=div(I(1),x), a=I(0);
 for(let n=0;n<32;n++){
   const k=mul(t,n%2?s:c); a=(Math.floor(n/2)%2?sub:add)(a,k);
   if(n===31) return sub(div(pi,I(2)),widen(a,t));
   t=div(mul(t,I(n+1)),x);
 }
}
function JAny(c){const b=mul(mul(rat(6,5),pi),c);return div(mul(I(2),sub(siAny(b),siAny(div(b,lam)))),mul(pi,c));}

const D=20;  // compute exact-outward d=2,...,20, bound all d>=21
let lpow=I(1),total=I(0),part=[];
const tr=[2n,6n], f=[0n], prim=[0n];
for(let d=1;d<=D;d++) {
  if(d>=2)tr[d]=6n*tr[d-1]-tr[d-2]; f[d]=tr[d]-2n;
  prim[d]=f[d]; for(let j=1;j<d;j++) if(d%j===0)prim[d]-=prim[j];
  if(prim[d]<0n)throw Error("negative primitive centre count");
  lpow=mul(lpow,lam);
  let count=0n;for(let j=2;j<=d;j++)if(d%j===0)count+=BigInt(j)*prim[j];
  if (d>=2) {
    const A=sub(I(1),div(I(1),lpow)),B=sub(lpow,I(1));
    const term=mul(rat(count*363n,40n),mul(JAny(A),JAny(B)));
    total=add(total,term);part.push({d,phasePairs:String(count),coefficient:term.map(fmt)});
  }
}
if (part[0].phasePairs!=="56"||part[1].phasePairs!=="576"||part[2].phasePairs!=="4536")throw Error("phase count convention");
let r=rat(96,529), rn=I(1);for(let n=0;n<D+1;n++)rn=mul(rn,r);
const ss=sub(I(1),r),tt=sub(I(1),rat(16,529));
const aggTail=mul(div(rat(363n*140n,40n*27n),mul(tt,tt)),mul(rn,add(div(I(D+1),ss),div(r,mul(ss,ss)))));
const result=widen(total,aggTail);
if(result[1]>=rat(-3,10)[0]||result[0]<=rat(-4,10)[1])throw Error("aggregate sign interval");
const outNew={newSignedPhysicalAggregate:result.map(fmt),explicitAbsoluteTail:aggTail.map(fmt),firstTerms:part.slice(0,8),exactRepairs:symbolic};
if(typeof text==="function")text(outNew);else console.log(outNew);
