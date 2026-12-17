"use strict";
// Scalar / tiny fake Weyl transfer only, no native matrix or production.
const ck=(b,m)=>{if(!b)throw Error(m)};
const P=1009,n=3,r=3;
const mod=(a,p=P)=>(a%p+p)%p;
function pow(x,k,p=P){let r=1;while(k){if(k&1)r=r*x%p;x=x*x%p;k>>=1;}return r;}
let zeta=1;for(let x=2;zeta===1;x++)zeta=pow(x,(P-1)/n);
const pm=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]];
const odd=a=>a.reduce((s,x,i)=>s+a.slice(i+1).filter(y=>y<x).length,0)%2;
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
const triples=[];
for(let i=0;i<3;i++)for(let j=0;j<3;j++)for(let k=0;k<3;k++)triples.push([i,j,k]);
const decRaw=(u,v)=>{
 if(new Set(u).size!==3||new Set(v).size!==3)return[-1,1,0];
 const pi=u.map(k=>v.indexOf(k));if(pi.includes(-1))return[-1,1,0];
 return[pi,0,odd(pi)];
};
const full=[],good=[],badDirect=[],badSplit=[];
for(const u of triples)for(const v of triples){
 const coef=mod(u.reduce((x,k)=>x*a[k]%P,1)*v.reduce((x,k)=>x*ac[k]%P,1));
 const item={u,v,coef,d:1,h:0};full.push(item);badSplit.push(item);
 const gate=decRaw(u,v);
 if(gate[1])badDirect.push(item);
}
for(const u of pm)for(const pi of pm){
 const v=Array(3);for(let i=0;i<3;i++)v[pi[i]]=u[i];
 const c=u.reduce((s,k)=>s*p[k]%P,1);
 good.push({u,v,coef:c,d:0,h:odd(pi)});
 badSplit.push({u,v,coef:mod(-c),d:1,h:0});
}
ck(full.length===729&&good.length===36&&badDirect.length===693,"exact good/tied/unequal counts");
function weighted(local,g,L,maxDef){
 const result=Array.from({length:maxDef+1},()=>Array(g+1).fill(0));
 const out=[];
 function play(t,d,h,coef){
  if(t===g){
   const u=[],v=[];
   for(let j=0;j<r;j++)for(let k=0;k<g;k++){u.push(out[k].u[j]);v.push(out[k].v[j]);}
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
for(let g=1;g<=2;g++)for(let L=1;L<=7;L++)for(let maxDef=0;maxDef<=1;maxDef++){
 const x=weighted(good.concat(badDirect),g,L,maxDef);
 const y=weighted(good.concat(badSplit),g,L,maxDef);
 ck(JSON.stringify(x)===JSON.stringify(y),"exact good-plus-original-complement identity with both markers and literal rigid masks");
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
console.log("PASS exact complex-grade threefold marker split, including both ties and unequal; rigid chronological cases",cycles);
console.log("PASS 40 exact alternating binomial defect carriers and their zero complete mass.");
