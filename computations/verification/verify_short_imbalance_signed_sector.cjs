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
const out={lambda:lam.map(fmt),pi:pi.map(fmt),J1:j1.map(fmt),J2:j2.map(fmt),physicalFourPointCoefficient:coeff.map(fmt),exactLaurentCancellationChecks:symbolic};
if (typeof text==="function") text(out); else console.log(out);
const apBound = mul(mul(rat(363,10000),rat(69,100)),sub(I(460),rat(9,4)));
const exterior = sub(sub(apBound,coeff),I(4));
if (apBound[0] < rat(45861057,4000000)[0] ||
    exterior[0] <= rat(903819383837n,10n**11n)[1]) throw Error("joint exterior bound");
console.log({analyticAPLowerBound:apBound.map(fmt),certifiedJointExteriorLower:fmt(exterior[0])});
function log_unit_log_form(q) {
  const x=rat(1,q), xx=mul(x,x); let p=x,s=I(0);
  for(let n=0;n<128;n++){s=add(s,div(p,I(2*n+1)));p=mul(p,xx);}
  const tail=div(p,mul(I(257),sub(I(1),xx)));
  return mul(I(2),[s[0],s[1]+tail[1]]);
}
function li2_small(q) {
  const x=rat(1,q); let p=x,s=I(0);
  for(let n=1;n<=192;n++){s=add(s,div(p,I(n*n)));p=mul(p,x);}
  const tail=div(p,mul(I(193*193),sub(I(1),x)));
  return [s[0],s[1]+tail[1]];
}
const l2=log_unit_log_form(3), l10=add(mul(I(3),l2),log_unit_log_form(9));
const lower_endpoint=rat(4n,10n**200n);
const correction=widen(I(0),div(lower_endpoint,sub(I(1),lower_endpoint)));
const exactIntegral=add(add(mul(l2,sub(mul(I(200),l10),mul(I(3),l2))),sub(li2_small(2),li2_small(4))),correction);
const positiveAP=div(mul(rat(363,1000),exactIntegral),mul(pi,pi));
const jointPositive=sub(positiveAP,coeff);
if(positiveAP[0]<=rat(1169882620344n,10n**11n)[1] || positiveAP[1]>=rat(1169882620345n,10n**11n)[0]) throw Error("positive AP enclosure");
if(jointPositive[0]<=rat(1327175579182n,10n**11n)[1] || jointPositive[1]>=rat(1327175579183n,10n**11n)[0]) throw Error("joint positive enclosure");
const addOut={positiveAP:positiveAP.map(fmt),jointPositive:jointPositive.map(fmt),independentFiniteOperations:"128-term positive log series x=1/3,1/9; 192-term positive dilogarithm series x=1/2,1/4; outward tail bounds."};
if (typeof text==="function") text(addOut); else console.log(addOut);
