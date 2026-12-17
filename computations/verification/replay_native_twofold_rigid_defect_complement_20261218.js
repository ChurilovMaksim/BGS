"use strict";
// Scalar / tiny fake Weyl algebra and finite assignment graphs only; no native run.
const ck=(b,m)=>{if(!b)throw Error(m)};
const P=1009,n=3,r=2;
const mod=(a,p=P)=>(a%p+p)%p;
function pow(x,k,p=P){let r=1;while(k){if(k&1)r=r*x%p;x=x*x%p;k>>=1;}return r;}
let zeta=1;for(let x=2;zeta===1;x++)zeta=pow(x,(P-1)/n);
const W=[[0,0],[1,1],[2,1]], ch=[[1,1],[2,1],[1,3]];
const a=ch.map(([x,y])=>mod(x+y*zeta)),ac=ch.map(([x,y])=>mod(x+y*pow(zeta,2)));
ck(a.some((u,i)=>u!==ac[i]),"unequal complex coefficients are used");
const p=a.map((x,i)=>mod(x*ac[i]));
function F(u,v,x){const y=2*x%n;return[mod(y+u,n),mod(v*(y+2*u),n)];}
function trace(word,sgn){
 let z=0;
 for(let a=0;a<n;a++){
  let b=a,s=0;
  for(let i=word.length-1;i>=0;i--){const [x,v]=F(...W[word[i]],b);b=x;s+=v;}
  if(b===a)z=mod(z+pow(zeta,mod(sgn*s,n)));
 }
 return z;
}
const pairs=[];
for(let i=0;i<3;i++)for(let j=0;j<3;j++)pairs.push([i,j]);
function classify(u,v){
 if(u[0]===u[1])return [1,0];
 if(u[0]===v[0]&&u[1]===v[1])return[0,0];
 if(u[0]===v[1]&&u[1]===v[0])return[0,1];
 return [1,0];
}
const full=[],good=[],badDirect=[],badSplit=[];
for(const u of pairs)for(const v of pairs) {
 const coef=mod(a[u[0]]*a[u[1]]%P*ac[v[0]]%P*ac[v[1]]);
 const item={u,v,coef,d:1,h:0};full.push(item);badSplit.push(item);
 const gate=classify(u,v);
 if(gate[0])badDirect.push(item);
}
for(const u of pairs)if(u[0]!==u[1])for(let h=0;h<2;h++){
 const v=h?u.slice().reverse():u;
 const c=mod(p[u[0]]*p[u[1]]);
 good.push({u,v,coef:c,d:0,h});
 badSplit.push({u,v,coef:mod(-c),d:1,h:0});
}
ck(full.length===81&&good.length===12&&badDirect.length===69,"exact good/tied/unequal counts");
function weighted(local,g,L,maxDef,a0){
 const result=Array.from({length:maxDef+1},()=>Array(g+1).fill(0));
 const out=[];
 function play(t,d,h,coef){
  if(t===g){
   const u=Array(r*g),v=Array(r*g);
   for(let j=0;j<r;j++)for(let k=0;k<g;k++){u[j*g+k]=out[k].u[j];v[(j*g+k+a0)%(r*g)]=out[k].v[j];}
   function survive(x){for(let j=0;j<x.length;j++){let i=0;while(i<L&&x[(j+i)%x.length]===0)i++;if(i===L)return false;}return true;}
   if(!survive(u)||!survive(v))return;
   result[d][h]=mod(result[d][h]+mod(coef*trace(u,1))*trace(v,-1));return;
  }
  for(const a of local)if(d+a.d<=maxDef){
   out.push(a);play(t+1,d+a.d,h+a.h,mod(coef*a.coef));out.pop();
  }
 }
 play(0,0,0,1);return result;
}
let cycles=0;
for(let g=1;g<=3;g++)for(let L=1;L<=7;L++)for(let maxDef=0;maxDef<=1;maxDef++)for(let a0=0;a0<g;a0++){
 const x=weighted(good.concat(badDirect),g,L,maxDef,a0);
 const y=weighted(good.concat(badSplit),g,L,maxDef,a0);
 ck(JSON.stringify(x)===JSON.stringify(y),"exact good-plus-original-complement identity with both markers, seam and literal rigid masks");
 cycles++;
}
const fac=k=>{let r=1n;while(k)r*=BigInt(k--);return r;};
const bc=(k,d)=>d>k?0n:fac(k)/(fac(d)*fac(k-d));
function coeff(ell,d){return (d%2?-1n:1n)*bc(2*ell,d);}
for(let ell=1;ell<=40;ell++){
 let s=0n;for(let d=0;d<=2*ell;d++){
  const r=coeff(ell,d);ck(r!==0n&&((r<0n)===(d%2===1)),"alternating defect coefficients");
  s+=r;
 }
 ck(s===0n,"complete analytic target vanishes at z=1");
}
function get(n){return Array.from({length:n},(_,i)=>i);}
function rank(n,es){
 const a=get(n),rep=x=>{while(a[x]!==x)x=a[x];return x};
 let count=0;
 for(const [x,y] of es){const u=rep(x),v=rep(y);if(u!==v){a[u]=v;count++;}}
 return count;
}
function assign(s,m,shift,ps,holes){
 const g=m/s,out=Array(m).fill(-1),bad=new Set;
 for(let t=0;t<g;t++)for(let i=0;i<s;i++){
  if(holes.has(t)){bad.add(t+g*i);continue;}
  const j=mod(t+shift+g*ps[t][i],m);
  ck(out[j]===-1,"actual lower-source map is a partial injection");
  out[j]=t+g*i;
 }
 return [out,bad];
}
function edges(f1,f2,bad){
 const es=[];
 for(let j=0;j<f1.length;j++){
  const u=f1[j],v=f2[j];
  if(u>=0&&v>=0&&u!==v&&!bad.has(u)&&!bad.has(v))es.push([u,v]);
 }
 ck(new Set(es.map(e=>e[0])).size===es.length&&new Set(es.map(e=>e[1])).size===es.length,"degree-two collision graph");
 ck(rank(f1.length,es)*2>=es.length,"rank at least half the nonloop directed edges");
 return es;
}
const odd3=[[1,0,2],[0,2,1],[2,1,0]];
let check3=0,checkR=0;
for(const m of [12,18,24,30,36]){
 const g2=m/2,g3=m/3;
 for(let a2=0;a2<g2;a2++)for(let a3=0;a3<g3;a3++)for(let i2=0;i2<g2;i2++)for(let i3=0;i3<g3;i3++){
  const p2=get(g2).map(i=>i%2?[1,0]:[0,1]);
  const p3=get(g3).map((i)=>odd3[i%3]);
  const [f2]=assign(2,m,a2,p2,new Set([i2]));
  const [f3,bad]=assign(3,m,a3,p3,new Set([i3]));
  const before=edges(f2,f3,new Set),after=edges(f2,f3,bad),b3=g3-1;
  ck(before.length>=2*b3-2,"fold-three versus fold-two raw conflicts before defective upper removal");
  ck(after.length>=2*b3-2-6,"fold-three versus fold-two deleted-incidence lower bound");
  check3++;
 }
}
for(const r of [6,12,18])for(const g of [3,4,5]){
 const m=r*g,g2=m/2;
 const hard=get(r).map(i=>r-1-i);
 const min=Math.min(...get(r/2).map(b=>hard.filter((u,i)=>mod(u-i-b,r/2)!==0).length));
 ck(min>r/60,"toy hard permutation excludes all s=2 layer templates");
 for(let a2=0;a2<g2;a2++)for(let ar=0;ar<g;ar++)for(let i2=0;i2<g2;i2++)for(let ir=0;ir<g;ir++){
  const [f2]=assign(2,m,a2,get(g2).map(i=>i%2?[1,0]:[0,1]),new Set([i2]));
  const [fr,bad]=assign(r,m,ar,get(g).map(()=>hard),new Set([ir]));
  const before=edges(f2,fr,new Set),after=edges(f2,fr,bad);
  ck(before.length>=min*(g-1)-2,"growing fold versus fold-two s=2 row template, with original seam");
  ck(after.length>=min*(g-1)-2-2*r,"growing versus fold-two after deleting bad upper incidents");
  checkR++;
 }
}
console.log("PASS exact complex-grade twofold marker split, including both ties and unequal, incl. shifted rigid cyclic masks:",cycles);
console.log("PASS 40 exact alternating binomial defect carriers and their zero complete mass.");
console.log("PASS actual partial-injection and collision graph comparisons, r2 vs r3 / r2 vs growing:",check3,checkR);
