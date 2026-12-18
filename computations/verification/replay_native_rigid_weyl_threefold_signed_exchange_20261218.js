"use strict";
// Scalar and tiny n=3 Weyl algebra only; no native large matrix or production.
const ck=(b,m)=>{if(!b)throw Error(m)};
const P=1009,n=3,r=3;
const mod=(a,p=P)=>(a%p+p)%p;
function pow(x,k,p=P){let r=1;while(k){if(k&1)r=r*x%p;x=x*x%p;k>>=1;}return r;}
let zeta=1;for(let x=2;zeta===1;x++)zeta=pow(x,(P-1)/n);
ck(pow(zeta,n)===1 && zeta!==1,"exact cubic root");
const perms=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]];
const odd=a=>a.reduce((s,x,i)=>s+a.slice(i+1).filter(y=>y<x).length,0)%2;
const cyc=a=>{let s=0;const been=new Set();for(let i=0;i<r;i++){if(been.has(i))continue;s++;let j=i;while(!been.has(j)){been.add(j);j=a[j];}}return s;};
const comp=(a,b)=>a.map((_,i)=>a[b[i]]);
const inv=(a)=>a.map((_,i)=>a.indexOf(i));
const eq=(a,b)=>a.length===b.length&&a.every((x,j)=>x===b[j]);
const id=perms[0];
let wireGate=0;
for(const a of perms)for(const b of perms){
 const c=comp(b,inv(a)),d=r-cyc(c);
 if(d===1&&!eq(a,id)&&!eq(b,id)){
  ck(c.some((t,i)=>t===i&&b[i]!==i),"distance-one nontrivial wires force a singleton grade collision");
  wireGate++;
 }
}
const eye=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>i===j?1:0));
const mm=(A,B)=>A.map(a=>B[0].map((_,j)=>mod(a.reduce((s,v,i)=>s+v*B[i][j],0))));
const tr=A=>mod(A.reduce((s,a,i)=>s+a[i],0));
const mp=(A,k)=>{let r=eye(A.length);while(k-- >0)r=mm(r,A);return r;};
const gamma=[2,0,1], gammaInv=inv(gamma);
const gammaR=perms.map((a,i)=>perms.map((b,j)=>eq(a,comp(gamma,comp(b,gammaInv)))?1:0));
for(let c=1;c<=4;c++)for(let s=0;s<=7;s++)for(let k=0;k<=13;k++){
 const M=perms.map((a,i)=>perms.map((b,j)=>i===j?s*odd(a):odd(a)!==odd(b)?c:0));
 const T=[[0,3*c],[3*c,s]];
 ck(tr(mm(gammaR,mp(M,k)))===mod(tr(mp(T,k))+(k===0?2:0)-pow(s,k)),
   "threefold parity seam and signed moments");
}
const A=[[0,0],[1,1],[2,1]];
const w=[1,2,3].map(x=>x*pow(6,P-2)%P);
const F=(u,v,x)=>{const y=2*x%n;return[mod(y+u,n),mod(v*(y+2*u),n)];};
function traceword(word,sign){
 let r=0;
 for(let a=0;a<n;a++){
  let b=a,s=0;
  for(let i=word.length-1;i>=0;i--){const [x,v]=F(...A[word[i]],b);b=x;s+=v;}
  if(b===a)r=mod(r+pow(zeta,mod(sign*s,n)));
 }
 return r;
}
const p=N=>Array.from({length:N},(_,i)=>i);
const idx=arr=>arr.reduce((s,v)=>n*s+v,0);
const dig=(x,k)=>p(k).map(i=>Math.floor(x/n**(k-1-i))%n);
const dim=n**(2*r);
const seam=p(dim).map(i=>{let a=dig(i,2*r);return idx([a[1],a[2],a[0],a[4],a[5],a[3]]);});
const terms=[];
for(const u of perms)for(const sigma of perms){
 const v=sigma.map(i=>u[i]),coef=u.reduce((s,i)=>s*w[i]%P,1),tm=p(dim).map(i=>{
   let x=dig(i,2*r),a=u.concat(v).map((w,j)=>F(...A[w],x[j]));
   let out=idx(a.map(b=>b[0])),ph=mod(a.reduce((s,b,j)=>s+(j<r?b[1]:-b[1]),0),n);
   return[out,mod(coef*pow(zeta,ph))];});
 terms.push({u,v,coef,tm,h:odd(sigma)});
}
function rigid(x,L){
 for(let j=0;j<x.length;j++){let k=0;while(k<L&&x[(j+k)%x.length]===0)k++;if(k===L)return false;}
 return true;
}
let exact=0;
for(let g=1;g<=2;g++)for(let L=1;L<=7;L++){
 const d0=Array(g+1).fill(0),d1=Array(g+1).fill(0),out=[];
 function walk(k,h,perm,amp){
   if(k===g){
     const x=[],y=[];for(let j=0;j<r;j++)for(let t=0;t<g;t++){x.push(out[t].u[j]);y.push(out[t].v[j]);}
     if(!rigid(x,L)||!rigid(y,L))return;
     let scalar=out.reduce((s,a)=>s*a.coef%P,1);
     d0[h]=mod(d0[h]+mod(scalar*traceword(x,1))*traceword(y,-1));
     let val=0;for(let i=0;i<dim;i++)if(seam[perm[i]]===i)val=mod(val+amp[i]);
     d1[h]=mod(d1[h]+val);
     return;
   }
   for(const a of terms){
     let perm1=[],amp1=[];
     for(let i=0;i<dim;i++){
       let j=a.tm[i][0];perm1[i]=perm[j];amp1[i]=mod(amp[j]*a.tm[i][1]);
     }
     out.push(a);walk(k+1,h+a.h,perm1,amp1);out.pop();
   }
 }
 walk(0,0,p(dim),Array(dim).fill(1));
 ck(eq(d0,d1),"all rigid/no-tie threefold exact signed operator terms with parity marker");
 exact++;
}
const pf=ff;
function gcf(x,y){if(x<0n)x=-x;while(y)[x,y]=[y,x%y];return x;}
function ff(x,y=1n){x=BigInt(x);y=BigInt(y);const g=gcf(x,y);return[x/g,y/g];}
const fa=([x,y],[u,v])=>ff(x*v+y*u,y*v),fm=([x,y],[u,v])=>ff(x*u,y*v);
const fp=([x,y],k)=>ff(x**BigInt(k),y**BigInt(k));
const fl=([x,y],[u,v])=>x*v<y*u;
function fac(k){let r=1n;while(k)r*=BigInt(k--);return r;}
function bin(k,j){return fac(k)/(fac(j)*fac(k-j));}
let total=ff(0),last=ff(0);
for(let ell=1;ell<=12;ell++){
 let X=ff(0),Y=ff(0),w=ell-1;
 for(let j=0;j<=w;j++)X=fa(X,fm(ff((j%2?-1n:1n)*2n*bin(w,j),2*j+1),fp(ff(1,4),w+j+1)));
 const n=2*ell+1;
 for(let j=0;2*j<=n;j++){
  const moment=ff(64n,BigInt(2*j+1)*BigInt(2*j+2)*BigInt(2*j+3)*4n**BigInt(2*j+1));
  Y=fa(Y,fm(fm(ff(bin(n,2*j)),fp(ff(3,2),n-2*j)),moment));
 }
 last=fm(fm(X,Y),ff(1n,9n*fac(ell-1)*fac(ell)));
 if(ell===1)ck(last[0]===121n&&last[1]===240n,"exact lower band");
 total=fa(total,last);
}
const upper=fa(total,fm(last,ff(1,200))); // pointwise remainder ratio ≤49/(64·12·13)
ck(fl(ff(64902831591339n,10n**14n),total)&&fl(upper,ff(64902831591343n,10n**14n)),"band scalar rational interval");
console.log("PASS exact wire gate:",wireGate,"nonidentity distance-one pairs; 448 sewn parity/Gamma moments.");
console.log("PASS exact modular Weyl chronological threefold vs tensor, rigid masks/marker",exact);
console.log("PASS exact signed band strictly (0.64902831591339,0.64902831591343).");
