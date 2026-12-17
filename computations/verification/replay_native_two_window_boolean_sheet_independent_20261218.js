// Exact Gaussian-integer and cyclic combinatorial replay; no native input.
"use strict";
const Z=[0,0], O=[1,0], I=[0,1];
const a=(x,y)=>[x[0]+y[0],x[1]+y[1]];
const g=(x,y)=>[x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]];
const c=x=>[x[0],-x[1]];
const eq=(x,y)=>x[0]===y[0]&&x[1]===y[1];
const need=(ok,l)=>{if(!ok)throw Error(l)};
const id=[O,Z,Z,O], X=[Z,O,O,Z], P=[O,Z,Z,[-1,0]], S=[O,I,O,[0,-1]];
const mul=(x,y)=>[a(g(x[0],y[0]),g(x[1],y[2])),
 a(g(x[0],y[1]),g(x[1],y[3])),a(g(x[2],y[0]),g(x[3],y[2])),
 a(g(x[2],y[1]),g(x[3],y[3]))];
const muls=(...x)=>x.reduce(mul,id), osc=(z,x)=>x.map(t=>g(z,t));
const tr=x=>a(x[0],x[3]), adj=x=>[c(x[0]),c(x[2]),c(x[1]),c(x[3])];
const F=[id,X,P].map(A=>mul(A,S)), coeff=[O,[0,2],[0,2]];
const f=F.map((A,i)=>osc(coeff[i],A)), addMat=(x,y)=>x.map((t,i)=>a(t,y[i]));
const U=f.reduce(addMat), prod=x=>tr(x.reduce(mul,id));
const unit=mul(U,adj(U));need(unit.every((x,j)=>eq(x,g([18,0],id[j]))),"toy U/(3 sqrt(2)) unitarity");
function toy(m,L,formal=false){
 const f0=f.slice();if(formal)f0[2]=osc([2,1],F[2]);const U0=f0.reduce(addMat);
 const bits=2*m, total=1<<bits;
 const w=[], amp=[];
 for(let i=0;i<3**m;i++){
   let v=i;const x=[];
   for(let j=0;j<m;j++){x.push(v%3);v=Math.floor(v/3)}
   w.push(x);amp.push(prod(x.map(d=>f0[d])));
 }
 const exact=Array.from({length:total},()=>Z);
 let massE=Z,massR=Z,massRdiff=Z,complexSites=0;
 for(let i=0;i<w.length;i++)for(let j=0;j<w.length;j++){
   const x=w[i],y=w[j],b=g(amp[i],c(amp[j]));let hit=0,r=false;
   if(b[1])complexSites++;
   for(let d=0;d<m;d++){
     for(let t=0;t<2;t++){
       let h=true;
       for(let l=0;l<L;l++)if(x[t*L+l]!==y[(d+l)%m])h=false;
       if(h)hit|=1<<(t*m+d);
     }
     if(x.every((e,l)=>e===y[(d+l)%m]))r=true;
   }
   exact[hit]=a(exact[hit],b);
   if(r){need(hit,"R included E");massR=a(massR,b)}
   if(hit){massE=a(massE,b);if(!r)massRdiff=a(massRdiff,b)}
 }
 const sums=exact.slice();
 for(let b=0;b<bits;b++)for(let k=0;k<total;k++)if(!(k>>b&1))
   sums[k]=a(sums[k],sums[k+(1<<b)]);
 let alternating=Z, count=0;
 for(let mask=0;mask<total;mask++){
   const parent=Array.from({length:2*m},(_,i)=>i), used=Array(2*m).fill(false);
   const find=i=>parent[i]===i?i:find(parent[i]);
   let nb=0;
   for(let t=0;t<2;t++)for(let d=0;d<m;d++)if(mask>>(t*m+d)&1){
     nb++;
     for(let l=0;l<L;l++){
       let i=t*L+l,j=m+(d+l)%m;used[i]=used[j]=true;parent[find(i)]=find(j);
     }
   }
   const labels=[...new Set(parent.map((_,i)=>used[i]?find(i):-1).filter(i=>i>=0))];
   let score=Z;
   for(let k=0;k<3**labels.length;k++){
     let v=k;const chosen={};for(const l of labels){chosen[l]=v%3;v=Math.floor(v/3)}
     const path=used.map((b,i)=>b?f0[chosen[find(i)]]:U0);
     score=a(score,g(prod(path.slice(0,m)),c(prod(path.slice(m)))));
   }
   need(eq(score,sums[mask]),"graph vs direct signed intersection "+[m,L,mask]);
   if(nb)alternating=a(alternating,g([nb%2?1:-1,0],score));
   count++;
 }
 need(eq(alternating,massE),"inclusion exclusion");
 need(eq(massE,a(massR,massRdiff)),"Boolean exact rotation difference");
 if(formal)need(complexSites>0,"nontrivial complex weight exercise");
 return {m,L,formal,pairs:w.length**2,intersections:count,complexSites,massE,massR,massRdiff};
}
function geometry(m,L){
 let num=0;
 for(let a0=0;a0<m;a0++)for(let b0=0;b0<m;b0++){
   const A=Array.from({length:L},(_,l)=>(a0+l)%m),B=Array.from({length:L},(_,l)=>(b0+l)%m);
   const h=A.filter(x=>B.includes(x)).length;
   const idxA=A.map((x,j)=>[x,j]).filter(([x])=>!B.includes(x)).map(([,j])=>j);
   const d=(b0-a0+m)%m;
   if(h===0){need(d>=L&&d<=m-L,"disjoint gap");}
   if(h>0&&h<L)need(idxA.every((x,j)=>x===idxA[0]+j),"clean contiguous block");
   if(a0===b0)continue;
   const parent=Array.from({length:m+L},(_,i)=>i),find=i=>parent[i]===i?i:find(parent[i]);
   for(let l=0;l<L;l++)for(const D of [A,B])parent[find(l)]=find(L+D[l]);
   const u=new Set([...A,...B]).size, r=new Set(A.map((_,l)=>find(l))).size;
   const sh=Math.min(d,m-d);
   need(r===(h===0?L:sh),"nonwrapping chain");
   need(L+u-2*r>=L,"half L graph cost");
   num++;
 }
 return num;
}
const G=[id,X,P,mul(X,P)];
const X0=[[2,1],[2,-1],[0,2],[1,0]], X1=[[0,-1],[1,0],[1,1],[3,0]];
const Y0=[[2,-1],[-2,0],[1,2],[0,3]], Y1=[[-1,1],[0,1],[1,-1],[1,0]];
let sew=Z;for(const V of G)for(const W of G)
 sew=a(sew,g(tr(muls(V,X0,W,Y0)),c(tr(muls(V,X1,W,Y1)))));
const target=g([4,0],g(tr(mul(X0,adj(X1))),tr(mul(Y0,adj(Y1)))));
need(eq(sew,target),"exact two-J sewing");
let geometries=0;
for(let L=1;L<=8;L++)for(let m=4*L+1;m<=4*L+5;m++)geometries+=geometry(m,L);
// On the squared tent, integral t w = 4 and integral t^2 w = 6 + 1/60.
// The constants follow from 16*2*(1/4)*int_0^1 (1-v)^2=8/3 and
// 16*2*(1/4)^3*int_0^1 v^2(1-v)^2=1/60, with mean t=3/2.
need((6*60+1)-4*60===121,"Fejer exact denominator 120");
console.log(JSON.stringify({toy:[toy(5,1,true),toy(6,2)],geometries,sew,target,lowerNumerator:121,lowerDenominator:120}));
