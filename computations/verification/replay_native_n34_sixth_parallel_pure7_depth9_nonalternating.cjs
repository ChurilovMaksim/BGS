'use strict';
// Exact finite arithmetic companion. Literal N=41^34; original sixth coefficient.
// Full two-sign normalization includes 2 for the real trace and 2 for inverse raw signs.
function nativeCoefficient(){
 const p=41n,P=p**26n, m=(a,M=P)=>(a%M+M)%M;
 function inv(a,M=P){let x=1n,y=0n,b=M;a=m(a,M);while(b){let q=a/b;[a,b]=[b,a-q*b];[x,y]=[y,x-q*y];}if(a!==1n)throw Error('unit');return m(x,M);}
 function pow(a,j){let z=1n;while(j){if(j&1n)z=z*a%P;a=a*a%P;j>>=1n;}return z;}
 let r=17n,pp=p;for(let j=1;j<26;j++){r+=m(-((r*r-2n)/pp)*inv(2n*r,p),p)*pp;pp*=p;}
 if(m(r*r-2n)!==0n)throw Error('Hensel lift');
 const u=m(pow(3n+2n*r,5n)-1n);if(u%p||u%(p*p)===0n)throw Error('principal unit');
 let l=0n;for(let j=1n;j<26n;j++)l=m(l+(-1n)**(j-1n)*pow(u,j)*inv(j));
 const g=m(49n*(l/p)*inv(r),p**25n);
 const M=p**9n;let d=m(4n*g,M);if(d>M-d)d=M-d;
 if(d!==99364283178239n||66n*d<=20n*M)throw Error('geometric chord');
 return g;
}
function maxFiveUnit(){
const a=[0,1,2,3,4,5],F=[1,1,2,6,24,120,720],CW={};
function perm(l,r,q,w){if(!r.length){let u=l.concat(q),i=u.indexOf(0),cy=u.slice(i).concat(u.slice(0,i)).join("");CW[cy]=(CW[cy]||0)+w;return;}for(let i=0;i<r.length;i++)perm(l.concat(r[i]),r.filter((_,j)=>i!==j),q,w);}
for(let m=0;m<64;m++){let l=a.filter(i=>m>>i&1),q=a.filter(i=>!(m>>i&1));perm([],l,q,(-1)**l.length*720/F[l.length]);}
const out=Array.from({length:6},()=>[0,0,0]),cnt=Array(6).fill(0),first={};
for(let m=1;m<64;m+=2){let x=a.map(i=>m>>i&1?1:-1);if(x.reduce((s,t)=>s+t))continue;
for(let [cy,ww] of Object.entries(CW)){if(!ww)continue;let w=[...cy].map(Number),A=Array(6),v=0;for(let i of w){A[i]=-x[i]*(2*v+x[i]);v+=x[i];}
let X=[0],B=[0];for(let j=1;j<=5;j++){X[j]=x.slice(j).reduce((s,t)=>s+t,0);B[j]=A.slice(j).reduce((s,t)=>s+t,0);}
let M=0,L;for(let i=0;i<6;i++)for(let j=i+1;j<6;j++){if(X[i]===X[j]&&B[i]===B[j])continue;let C=a.filter(k=>(X[k]-X[i])*(B[j]-B[i])===(B[k]-B[i])*(X[j]-X[i]));if(C.length>M){M=C.length;L=C;}}
if(M!==5)continue;const bad=a.find(j=>!L.includes(j)),crit=[(bad+5)%6,bad];
const prefix=A[a.find(i=>!crit.includes(i))]*x[a.find(i=>!crit.includes(i))];
if(x[crit[0]]===x[crit[1]]||Math.abs(A[crit[1]]*x[crit[1]]-prefix)!==2||
   Math.abs(A[crit[0]]*x[crit[0]]-prefix)!==2)throw Error('not excursion');
const wd=Math.max(...X)-Math.min(...X);out[bad][wd-1]+=Math.abs(ww);cnt[bad]++;
if(bad===1){const lane=x.map(y=>y>0?1:0).join('');(first[lane]??=[]).push([cy,ww,wd]);}
}}
if(cnt.some(x=>x!==46)||JSON.stringify(out)!==JSON.stringify([[840,2340,720],[1020,3240,960],[840,2580,1080],[900,2520,960],[840,2580,1080],[1020,3240,960]]))throw Error('census');
const p=41n,N=p**34n,k=10n**160n/(42000n*N*N),q=p**16n,P=p**9n,Td=p**26n;
const d0=128653368037483n, c4=(P-d0)/2n;
if ((P-d0)%2n || !(0n<c4 && 66n*c4>20n*P)) throw Error('geometry');
const denominator=10n**480n*20n**6n*720n*Td*(2n*p*p)*4n*p**72n*p**7n*20n;
const ns=out.map(row=>{const W=row.reduce((acc,w,i)=>{const Tn=BigInt(i+1)*k+2n*Td;return acc+BigInt(w)*(2n*p*p*Tn+(32n*p-34n)*(Tn+p*Td));},0n);
return N**6n*k*5n*9n**6n*32n*q**3n*W*(k+4n*p**24n)**2n*(k+2n*p**24n)*33n;});
if(!(ns[1]*10n**18n<45142n*denominator))throw Error('first anchors cap');
const U=ns.reduce((s,n)=>s+n,0n);
if(!(U*10n**16n<2424n*denominator))throw Error('unit cap');
return {widthRows:out, numerator:String(U), denominator:String(denominator)};
}
function maxFiveValuationOne(){
const out=[[840,2340,720],[1020,3240,960],[840,2580,1080],[900,2520,960],[840,2580,1080],[1020,3240,960]];
const p=41n,N=p**34n,k=10n**160n/(42000n*N*N),q=p**16n,P=p**9n,Td=p**26n;
const d0=128653368037483n, c4=(P-d0)/2n;
if ((P-d0)%2n || !(0n<c4 && 66n*c4>20n*P) || !(3n*k<p**3n*Td)) throw Error('geometry or t=0');
const den=10n**480n*20n**6n*720n*Td*p**3n*4n*p**72n*p**7n*20n;
const replay=(includeNonprimitive)=>out.map(row=>{const W=row.reduce((acc,w,i)=>{const Tn=BigInt(i+1)*k+2n*Td;return acc+BigInt(w)*(4n*(Tn+p*Td)+BigInt(includeNonprimitive)*16n*(p-1n)*p*Td);},0n);
return N**6n*k*5n*9n**6n*16n*(p-1n)*q**3n*W*(k+4n*p**24n)**2n*(p*k+2n*p**24n)*33n;});
let ns=replay(false),sum=ns.reduce((a,b)=>a+b),loose=replay(true).reduce((a,b)=>a+b);
if (!(sum*10n**18n<8380n*den && ns[1]*10n**18n<1561n*den && loose*10n**18n<12960n*den)) throw Error('cap');
return {numerator:String(sum),denominator:String(den)};
}
function maxFiveHigherValuations(){
const p=41n, N=p**34n, k=10n**160n/(42000n*N*N), p8=p**8n, q=p**16n, P=p**9n;
function gcd(a,b){while(b)[a,b]=[b,a%b];return a;}
function F(a,b=1n){const g=gcd(a,b);return[a/g,b/g];}
function mul(...v){return v.reduce(([a,b],[c,d])=>F(a*c,b*d),F(1n));}
function add(...v){return v.reduce(([a,b],[c,d])=>F(a*d+b*c,b*d),F(0n));}
function dec([a,b]){return Number(a*10n**40n/b)/1e40;}
const weights=[5460n,16500n,5760n];
const beta6=F(N**6n,10n**480n);
const raw=F(9n**6n,20n**6n);
const dateCells=F((k+4n*p**24n)**2n,4n*p**48n);
const common=mul(beta6,F(k*5n*4n,720n),raw,F(2n),dateCells,F(q*q),F(33n,20n));
const tailMax=3n*k/(p**26n);
if(!(tailMax<p**3n))throw Error('t=0 for valuations ≥3');
let caps=[];
for(let a=2n;a<=16n;a++){
 const g0=a<16n ? 2n*q*(p-1n)/p**(a+1n) : 2n;
 const midpoint=F(k+2n*p**(24n-a),p**(24n-a));
 const density=a===2n ? F(6n,p**7n) : a<7n ? F(4n,p**7n) : F(a+1n,p**a);
 const winding= a===2n ? add(...weights.map((w,i)=>mul(F(w),F(BigInt(i+1)*k+2n*p**28n,p**28n)))) : F(weights.reduce((s,n)=>s+n));
 caps.push(mul(common,F(g0),midpoint,density,winding));
}
let total=add(...caps); if(!(total[0]*10n**19n<5644n*total[1]))throw Error('tail bound');
return {numerator:String(total[0]),denominator:String(total[1])};
}
function noFiveGeometry(){
const a=[0,1,2,3,4,5],F=[1,1,2,6,24,120,720],CW={};
function perm(l,r,q,w){if(!r.length){let u=l.concat(q),i=u.indexOf(0),cy=u.slice(i).concat(u.slice(0,i)).join("");CW[cy]=(CW[cy]||0)+w;return;}for(let i=0;i<r.length;i++)perm(l.concat(r[i]),r.filter((_,j)=>i!==j),q,w);}
for(let m=0;m<64;m++){let l=a.filter(i=>m>>i&1),q=a.filter(i=>!(m>>i&1));perm([],l,q,(-1)**l.length*720/F[l.length]);}

 const p=41n;
 const gg=nativeCoefficient();
 function center(a,m){let t=(a%m+m)%m;return t>m-t?m-t:t;}
 let low=[], high=[];let mass=0,cases=0;
 for(let h=9;h<=18;h++){
  let worst=null, badw, excludes;
  for(let m=1;m<64;m+=2){let x=a.map(i=>m>>i&1?1:-1);if(x.reduce((s,t)=>s+t))continue;
  for(let [cy,ww] of Object.entries(CW)){if(!ww)continue;let w=[...cy].map(Number),A=Array(6),v=0;for(let i of w){A[i]=-x[i]*(2*v+x[i]);v+=x[i];}
  let X=[0],B=[0];for(let j=1;j<=5;j++){X[j]=x.slice(j).reduce((s,t)=>s+t,0);B[j]=A.slice(j).reduce((s,t)=>s+t,0);}
  let M=1;for(let i=0;i<6;i++)for(let j=i+1;j<6;j++){if(X[i]===X[j]&&B[i]===B[j])continue;let C=a.filter(k=>(X[k]-X[i])*(B[j]-B[i])===(B[k]-B[i])*(X[j]-X[i]));M=Math.max(M,C.length);}
  if(M>=5) continue;
  if(h===9){mass+=Math.abs(ww);cases++;}
  const q=p**BigInt(h);
  for(const z of a) for(const ex of a){if(z===ex)continue;
     const c=a.filter(k=>k!==z&&k!==ex);
     let best=[0n,1n];
     for(let i=0;i<c.length;i++)for(let j=i+1;j<c.length;j++){
       let x1=X[c[i]]-X[z],x2=X[c[j]]-X[z],b1=B[c[i]]-B[z],b2=B[c[j]]-B[z];
       const D=x1*b2-x2*b1; if(!D)continue;
       const t=[center(gg*BigInt(D),q),BigInt(Math.abs(x1)+Math.abs(x2))*q];
       if(t[0]*best[1]>best[0]*t[1])best=t;
     }
     if(!best[0])throw Error('collinear contrary to census');
     if(!worst||best[0]*worst[1]<worst[0]*best[1]){worst=best;badw=cy;excludes=[z,ex];}
  }
  }}
  if(!(100n*worst[0]>worst[1]))throw Error('nearest cutoff');const F=42n+(worst[1]+3n*worst[0]-1n)/(3n*worst[0]); low.push([h,F.toString(),Number(worst[0])/Number(worst[1]),badw,excludes]);
 }
 if(mass!==70020||cases!==786||low.map(x=>x[1]).join(',')!=='46,46,46,50,47,49,47,48,73,54')throw Error('directed contour census'); return {low,mass,cases};
}
function noFiveBound(){
const p=41n,N=p**34n,k=10n**160n/(42000n*N*N),B=32000000n,Q=p**25n,K=(k-1n)/p**8n;
if(!((K+5n)*B<Q && (K+5n)*p**9n>1000n*Q && K+5n<2n**110n && p**16n+2n<2n**86n))throw Error("physical contour scales");
const commonN=N**6n*k*5n*9n**6n*4n*70020n*408n*36n*10n;
const commonD=10n**480n*20n**6n*720n*25n;
function gcd(a,b){while(b)[a,b]=[b,a%b];return a;}
function F(a,b=1n){const g=gcd(a,b);return[a/g,b/g];}
function add(...v){return v.reduce(([a,b],[c,d])=>F(a*d+b*c,b*d),F(0n));}
let low=[];for(let s=0n;s<9n;s++){
 const j=9n+s,P=p**j,Wn=P+42n*B,Wd=P*B,t=s<6n?6n-s:0n;
 const f=[46n,46n,46n,50n,47n,49n,47n,48n,73n][Number(s)];
 low.push(F(commonN*2n*p**(82n+s-t/2n)*f**2n*Wn**2n*(t%2n?5n:1n), commonD*P**2n*Wd**2n*(t%2n?32n:1n)));
}
const H=p**18n,Hn=H+42n*B,Hd=H*B;
const hi=F(commonN*3n*p**91n*54n**2n*Hn**2n,commonD*H**2n*Hd**2n);
const all=add(...low,hi), dec=([a,b])=>Number(a*10n**36n/b)/1e36;
if(!(all[0]*10n**17n<5791n*all[1]))throw Error('strict bound');return {numerator:String(all[0]),denominator:String(all[1])};
}

const unit=maxFiveUnit(), one=maxFiveValuationOne(), tail=maxFiveHigherValuations(), geom=noFiveGeometry(), other=noFiveBound();
function gcd(a,b){while(b)[a,b]=[b,a%b];return a;}
function addR(x,y){const a=BigInt(x.numerator),b=BigInt(x.denominator),c=BigInt(y.numerator),d=BigInt(y.denominator),u=a*d+b*c,v=b*d,g=gcd(u,v);return{numerator:u/g,denominator:v/g};}
const five=addR(addR(unit,one),tail), all=addR(five,other);
if(five.numerator*10n**16n>=2514n*five.denominator || all.numerator*10n**17n>=30931n*all.denominator)throw Error('combined directed guard');
const unitScale=x=>(BigInt(x.numerator)*10n**36n/BigInt(x.denominator)).toString();
console.log(JSON.stringify({version:1,depth:9,census:{fiveWidthRows:unit.widthRows,noFiveCases:geom.cases,noFiveAbsNumerator:geom.mass,forcedFactors:geom.low.map(x=>x[1])},directedTruncationInUnits1eMinus36:{unit:unitScale(unit),valuation1:unitScale(one),higher:unitScale(tail),five:unitScale(five),nofive:unitScale(other),all:unitScale(all)}},null,2));
