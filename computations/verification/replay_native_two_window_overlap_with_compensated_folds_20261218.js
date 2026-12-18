"use strict";
// Exact finite complex-coefficient marker/seam/subset algebra and clock graphs only; no native run.
const ck=(b,m)=>{if(!b)throw Error(m)};
const P=1009,n=3;
const mod=(a,p=P)=>(a%p+p)%p;
function pow(x,k,p=P){let r=1;while(k){if(k&1)r=r*x%p;x=x*x%p;k>>=1;}return r;}
let zeta=1;for(let x=2;zeta===1;x++)zeta=pow(x,(P-1)/n);
const W=[[0,0],[1,1],[2,1]], ch=[[1,1],[2,1],[1,3]];
const a=ch.map(([x,y])=>mod(x+y*zeta)),ac=ch.map(([x,y])=>mod(x+y*pow(zeta,2)));
const p=a.map((x,i)=>mod(x*ac[i]));
ck(a.some((u,i)=>u!==ac[i]),"unequal complex coefficients are used");
const vec=(r,f)=>Array.from({length:r},(_,i)=>f(i));
function perms(r){
 if(r===0)return [[]];
 let out=[];for(const p of perms(r-1))for(let i=0;i<r;i++){let q=p.slice();q.splice(i,0,r-1);out.push(q);}
 return out;
}
function words(r,k){
 if(!r)return [[]];
 return words(r-1,k).flatMap(w=>vec(k,i=>w.concat(i)));
}
const odd=p=>p.reduce((t,x,i)=>t+p.slice(i+1).filter(y=>y<x).length,0)%2;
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
function local(r,B){
 const all=words(r,3), perms_r=perms(r), direct=[], split=[], good=[];
 for(const u of all)for(const v of all){
  if(B.some(([i,j])=>u[i]!==v[j]))continue;
  const c=mod(u.reduce((x,k)=>x*a[k]%P,1)*v.reduce((x,k)=>x*ac[k]%P,1));
  const order=u.map(x=>v.indexOf(x));
  const G=new Set(u).size===r&&new Set(v).size===r&&order.every(x=>x>=0);
  direct.push({u,v,c,d:G?0:1,h:G?odd(order):0});
  split.push({u,v,c,d:1,h:0});
 }
 for(const u of all)if(new Set(u).size===r)for(const pi of perms_r){
  if(B.some(([i,j])=>pi[i]!==j))continue;
  const v=Array(r);for(let i=0;i<r;i++)v[pi[i]]=u[i];
  const c=u.reduce((s,k)=>s*p[k]%P,1);
  good.push({u,v,c,d:0,h:odd(pi)});
  split.push({u,v,c:mod(-c),d:1,h:0});
 }
 return [direct,good.concat(split)];
}
function folded(r,ls,g,shift,rigid,maxDef){
 const bin=vec(maxDef+1,()=>Array(g+1).fill(0));
 const out=[];
 function play(t,d,h,c){
  if(t===g){
   const u=Array(r*g),v=Array(r*g);
   for(let j=0;j<r;j++)for(let k=0;k<g;k++){u[j*g+k]=out[k].u[j];v[(j*g+k+shift)%(r*g)]=out[k].v[j];}
   function survive(x){for(let j=0;j<x.length;j++){let i=0;while(i<rigid&&x[(j+i)%x.length]===0)i++;if(i===rigid)return false;}return true;}
   if(!survive(u)||!survive(v))return;
   bin[d][h]=mod(bin[d][h]+mod(c*trace(u,1))*trace(v,-1));return;
  }
  for(const a of ls[t])if(d+a.d<=maxDef){
   out.push(a);play(t+1,d+a.d,h+a.h,mod(c*a.c));out.pop();
  }
 }
 play(0,0,0,1);return bin;
}
let exact=0,nonzero=0;
for(const r of [2,3]){
 const masks=[[],[[0,0]],[[1,0]],[[0,1],[1,0]],[[0,0],[1,0]],[[0,0],[1,1]]];
 for(let i=0;i<masks.length;i++)for(let j=0;j<masks.length;j++){
  const [u,v]=local(r,masks[i]),[u2,v2]=local(r,masks[j]);
  for(let a0=0;a0<2;a0++)for(const R of [2,5]) {
   const A=folded(r,[u,u2],2,a0,R,1),B=folded(r,[v,v2],2,a0,R,1);
   ck(JSON.stringify(A)===JSON.stringify(B),"true constrained complex defect subtraction across changing masks/seam");
   if(A.some(a=>a.some(x=>x!==0)))nonzero++;
   exact++;
  }
 }
}
ck(nonzero>0,"not a vacuous finite algebra");
function rank(N,edges){
 const par=vec(N,i=>i),root=i=>{while(par[i]!==i)i=par[i];return i;};
 let k=0;
 for(const [u,v] of edges){const a=root(u),b=root(v);if(a!==b){par[a]=b;k++;}}
 return k;
}
let geo=0,repeated=0,transRank=0;
function rawAssign(s,g,shift,hole){
 const m=s*g,y=Array(m).fill(-1);
 for(let t=0;t<g;t++)if(t!==hole)for(let i=0;i<s;i++){
  const q=(i+1+(t%(s-1)))%s;
  y[mod(t+shift+q*g,m)]=t+i*g;
 }
 return y;
}
for(const s of [2,3,6,12])for(const g of [3,5,7,9]){
 const m=s*g,L=Math.floor(m/5);
 for(let a0=0;a0<g;a0++)for(let q1=0;q1<s;q1++)for(let q2=0;q2<s;q2++){
  const d1=a0+q1*g,d2=a0+q2*g;
  const masks=vec(g,t=>{
   const E=[];
   for(let i=0;i<s;i++){
    const u=t+i*g;
    if(u<2*L){
     const d=u<L?d1:d2;
     const j=mod(u+d-a0,m);
     ck(j%g===t,"seam alignment reindexing exactly by modulo m");
     const jLayer=Math.floor(j/g);
     ck(jLayer===mod(i+Math.floor((d-a0)/g),s),"exact layer correspondence");
     E.push([i,jLayer]);
    }
   }
   return E;
  });
  const ct=masks.filter((a,i)=>i===0||JSON.stringify(a)!==JSON.stringify(masks[i-1])).length;
  ck(ct<=5,"only raw window boundary residues change compat mask");
  const f=rawAssign(s,g,a0,0);
  if(q1!==q2){
   const e=[];
   for(let u=0;u<L;u++){
    const j=f[mod(u+d1,m)],k=f[mod(u+d2,m)];
    if(j>=0&&k>=0)ck(j!==k,"good lower assignment is injective");
    if(j>=0&&j!==u)e.push([u,j]);if(k>=0&&k!==u)e.push([u,k]);
   }
   ck(e.length>=L-2*s&&rank(m,e)*4>=e.length,"repeat aligned actual assignment collision-rank lower bound");
   repeated++;
  }
  geo++;
 }
}
for(let m=6;m<=80;m++)for(let L=1;L<m/2;L++)for(let delta=1;delta<m;delta++){
 const e=vec(L,i=>[i,(i+delta)%m]);
 ck(rank(m,e)===L,"no foreign translation orbit fits the protected interval");
 transRank++;
}
// First-order exact Gram embedding over F_P[x]/x^2; all inputs rational modulo P.
function mat(n,m,f){return vec(n,i=>vec(m,j=>f(i,j)));}
function tr(A){return mat(A[0].length,A.length,(i,j)=>A[j][i]);}
function mul(A,B){return mat(A.length,B[0].length,(i,j)=>mod(A[i].reduce((z,x,k)=>z+x*B[k][j],0)));}
function add(A,B,c=1){return mat(A.length,A[0].length,(i,j)=>mod(A[i][j]+c*B[i][j]));}
function flatEq(A,B){return JSON.stringify(A)===JSON.stringify(B);}
function adj(p,q){return p.reduce((n,x,i)=>n+(x!==q[i]),0)===2?1:0;}
const ident=n=>mat(n,n,(i,j)=>+(i===j));
let grams=0,seam=0;
for(const r of [2,3,4]){
 const ps=perms(r),k=ps.length, A=mat(k,k,(i,j)=>adj(ps[i],ps[j]));
 const sets=[vec(k,i=>i),vec(k,i=>i).filter(i=>ps[i][0]===0),vec(k,i=>i).filter(i=>ps[i][1]===0),vec(k,i=>i).filter(i=>ps[i][0]===r-1)];
 const ims=sets.map(ids=>{
  const I=mat(k,ids.length,(i,j)=>+(i===ids[j])),As=mul(mul(tr(I),A),I);
  const K=mat(k,ids.length,(i,j)=>mod((mul(A,I)[i][j]-mul(I,As)[i][j])*pow(2,P-2)));
  ck(flatEq(mul(tr(I),I),ident(ids.length)),"constant active isometry");
  ck(flatEq(add(mul(tr(K),I),mul(tr(I),K)),mat(ids.length,ids.length,()=>0)),"first-order Gram isometry");
  return[I,K];
 });
 for(let i=0;i<ims.length;i++)for(let j=0;j<ims.length;j++){
  const [I,K]=ims[i],[J,L]=ims[j];
  const X=mul(tr(J),I),Y=add(mul(tr(L),I),mul(tr(J),K));
  ck(flatEq(X,mat(sets[j].length,sets[i].length,(u,v)=>+(sets[j][u]===sets[i][v]))),"constant Gram boundary is actual set intersection");
  ck(Y.length===X.length,"finite first-order transition shape");
  grams++;
 }
 const gam=p=>vec(r,i=>(p[mod(i-1,r)]+1)%r);
 for(const p of ps){
  const fix=JSON.stringify(gam(p))===JSON.stringify(p);
  const rotation=p.every((x,i)=>mod(x-i,r)===p[0]);
  ck(fix===rotation,"seam fixed permutations are precisely the powers of the cycle");
  seam++;
 }
}
const fac=k=>{let r=1n;while(k)r*=BigInt(k--);return r;};
const bc=(k,d)=>d>k?0n:fac(k)/(fac(d)*fac(k-d));
let flips=0;
for(let d=0;d<=32;d+=2){
 let v=0n;for(let i=0;i<=d;i++)v+=(i%2?-1n:1n)*bc(d,i);
 ck(v===(d?0n:1n),"exact summed continuum flip marker");
 flips++;
}
console.log("PASS changing partial-mask complex Weyl marker/seam compositions incl. contradicted rows:",exact,"nonzero:",nonzero);
console.log("PASS raw compatible layer boundaries / repeated roots / foreign translation exact rank:",geo,repeated,transRank);
console.log("PASS Gram first-order frame/intersections, seam fixed permutations, alternating carriers:",grams,seam,flips);
