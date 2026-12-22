#!/usr/bin/env node
'use strict';
// Exact finite arithmetic checks for the sharp native first-rank-zero geometry.
// This is a fixed-witness replay, not an exhaustive proof of the rank bound.
const p=41n,N=p**34n,R=N/p,P=p*p;
const requireTrue=(x,s)=>{if(!x)throw Error(s);};
const mod=(a,M)=>(a%M+M)%M;
function inv(a,M){
 let x=1n,y=0n,b=M;
 for(a=mod(a,M);b;){const q=a/b;[a,b]=[b,a%b];[x,y]=[y,x-q*y];}
 requireTrue(a===1n,"unit inversion");
 return mod(x,M);
}
function power(x,e,M){
 let z=1n;requireTrue(e>=0n,"nonnegative exponent");
 for(x=mod(x,M);e;e>>=1n,x=x*x%M)if(e&1n)z=z*x%M;
 return z;
}
function sum(xs){return xs.reduce((a,b)=>a+b,0n);}
const wedge=([a,b],[c,d])=>a*d-b*c;
const dot=(a,b)=>sum(a.map((x,j)=>x*b[j]));
const Cart=([a,b])=>[a,-b];
const axes=i=>[0,1,2].map(j=>i===j?1n:0n);
const plus=(...v)=>v[0].map((_,i)=>sum(v.map(w=>w[i])));
const sym=[[0,0],[0,1],[0,2],[1,1],[1,2],[2,2]];

// Native split data, without reading any precomputed matrix.
let sqrt2=17n;
for(let u=p;u<N;u*=p){
 const e=(sqrt2*sqrt2-2n)/u;
 sqrt2+=u*mod(-e*inv(2n*sqrt2,p),p);
}
requireTrue(sqrt2*sqrt2%N===2n,"sqrt(2) Hensel lift");
const lambda=mod(3n+2n*sqrt2,N),rho=power(lambda,5n,N);
requireTrue(lambda%p!==1n&&rho%p===1n&&rho%P!==1n,"literal Cartan order and principal unit");
let logarithm=0n,term=1n;
for(let j=1n;j<34n;j++){
 term=term*(rho-1n)%N;
 logarithm=mod(logarithm+(j&1n?1n:-1n)*term*inv(j,N),N);
}
requireTrue(logarithm%p===0n&&(logarithm/p)%p!==0n,"unit logarithmic scale");
const epsilon=logarithm/p,kappa=mod(-inv(4n*sqrt2,R),R);
const k=10n**160n/(42000n*N*N),m=5n*k;

const raw=[[0n,-7n,3n],[-1n,-6n,0n],[0n,1n,4n],[-1n,-1n,4n],[0n,-5n,3n],[0n,5n,3n]];
const time=[
 3n,
 4248808932713036919122886104984744499361568010n,
 8497617988314271298848997488221769898402000854n,
 12746426790210978997481628475796626042089187419n,
 21244045032943442165439051821822482167648551343n,
 16995236007226603236981444642743259892167580068n
];
// Rebuild the six literal Fourier coefficients (4000 times each).
function window(v){
 v=v<0n?-v:v;
 return ({0:4n,1:2n,6:-1n,7:-2n,8:-1n})[String(v)]??0n;
}
const numerator=([a,b])=>a!==0n?[-3n*window(b),-4n*a*window(b)]:[
  (b===7n||b===-7n?2000n:0n)+100n*window(b)-(b===0n?400n:0n),
  5n*(window(b+1n)-window(b-1n))
];
const amplitude=raw.map(numerator);
requireTrue(amplitude.every(z=>z.some(x=>x!==0n)),"all chosen labels in original kick support");
requireTrue(time.every((t,i)=>0n<=t&&t<m&&mod(t,5n)===raw[i][2]),"physical horizon and residues");
const order=raw.map((_,i)=>i).sort((a,b)=>time[a]<time[b]?-1:time[a]>time[b]?1:0);
requireTrue(order.join("")==="012354"&&new Set(time).size===6,"strict chronology");
const A=time.map((t,i)=>(t-raw[i][2])/5n);
requireTrue(A.map(t=>String(t%p)).join(",")==="0,6,18,0,0,0","low physical high dates");
const W=raw.map(([a,b],i)=>{
 // Use the physical date directly rather than propagating a short residue lift.
 const z=power(lambda,time[i],N);
 return [mod((a+sqrt2*b)*z,N),mod((a-sqrt2*b)*inv(z,N),N)];
});
requireTrue([0,1].every(j=>mod(sum(W.map(w=>w[j])),N)===0n),"literal native mod-N closure");
const theta=[1545n,1528n];
function constraints(w,M,target=[1,2]){
 const [i,j]=target;
 const d=inv(wedge(w[i],w[j]),M);
 const free=[1,2,3,4,5].filter(a=>a!==i&&a!==j);
 const tangent=free.map(a=>w.map((_,b)=>
  b===a?1n:b===i?mod(-d*wedge(w[a],w[j]),M):b===j?mod(-d*wedge(w[i],w[a]),M):0n));
 requireTrue(tangent.every(n=>[0,1].every(q=>mod(sum(w.map((v,b)=>n[b]*v[q])),M)===0n)),
  "exact tangent closure");
 function targets(U){return w.map((_,b)=>
  b===i?mod(d*wedge(U,w[j]),M):b===j?mod(d*wedge(w[i],U),M):0n);}
 return {tangent,targets};
}
function ordered(fn){
 let s=0n;for(let i=0;i<6;i++)for(let j=i+1;j<6;j++)s+=fn(i,j);return s;
}
function hess(w,theta,u,v){
 return ordered((i,j)=>wedge(w[i],w[j])*(u[i]-u[j])*(v[i]-v[j]))-
  sum(w.map((z,i)=>dot(theta,z)*u[i]*v[i]));
}
// Compute actual Fourier frequencies, their stationarity, and the next
// congruence. A single cyclic order stays fixed throughout.
const G=W.map((_,i)=>
 sum(W.map((v,j)=>j<i?wedge(v,Cart(W[i])):j>i?wedge(Cart(W[i]),v):0n)));
const h=W.map((w,i)=>mod(kappa*epsilon*(dot(theta,Cart(w))-G[i]),R));
requireTrue(mod(sum(h),R)===0n,"frequency descends to relative high dates");
const tang=constraints(W,R).tangent;
const gradient= tang.map(u=>mod(sum(u.map((x,i)=>x*(kappa*epsilon*G[i]+h[i]))),R));
requireTrue(gradient.every(x=>x===0n),"true stationary twists at physical dates");
const H2=sym.map(([a,b])=>mod(hess(W,theta,tang[a],tang[b]),P));
requireTrue(H2.every(x=>x===0n),"initial Hessian and first scaled Hessian both zero");

// Polarize the physical constrained cubic independently, with the natural
// clock acceleration obtained from the second differentiated closure.
const w=W.map(a=>a.map(x=>x%p)),th=theta.map(x=>x%p);
const {tangent,targets}=constraints(w,p);
function cubic(e){
 const n=w.map((_,i)=>mod(sum(e.map((x,j)=>x*tangent[j][i])),p));
 const rhs=[0,1].map(q=>mod(-sum(w.map((v,i)=>Cart(v)[q]*n[i]**2n)),p));
 const acceleration=targets(rhs);
 requireTrue([0,1].every(q=>mod(sum(w.map((v,i)=>v[q]*acceleration[i])),p)===rhs[q]),
  "second tangent closure");
 // Cubic here means the homogeneous Taylor coefficient, not its third jet.
 const direct=ordered((i,j)=>
  wedge(Cart(w[i]),w[j])*(n[i]-n[j])**3n)-
  sum(w.map((v,i)=>dot(th,Cart(v))*n[i]**3n));
 return mod((direct+3n*hess(w,th,n,acceleration))*inv(6n,p),p);
}
function polarization(a,b,c){
 return mod(cubic(plus(a,b,c))-cubic(plus(a,b))-cubic(plus(a,c))-cubic(plus(b,c))+
  cubic(a)+cubic(b)+cubic(c)-cubic([0n,0n,0n]),p);
}
const cols=[0,1,2].map(c=>sym.map(([a,b])=>polarization(axes(a),axes(b),axes(c))));
for(let j=0;j<2;j++)cols.push(sym.map(([a,b])=>
 mod(-sum(w.map((v,i)=>v[j]*tangent[a][i]*tangent[b][i])),p)));
function rank(rows){
 const A=rows.map(v=>v.slice());let r=0;
 for(let j=0;j<A[0].length&&r<A.length;j++){
  const i=A.findIndex((v,i)=>i>=r&&mod(v[j],p)!==0n);
  if(i<0)continue;
  [A[r],A[i]]=[A[i],A[r]];
  const z=inv(A[r][j],p);A[r]=A[r].map(x=>mod(z*x,p));
  for(let i=r+1;i<A.length;i++){const c=A[i][j];A[i]=A[i].map((x,b)=>mod(x-c*A[r][b],p));}
  r++;
 }
 return r;
}
const ranks=[rank(cols.slice(0,3)),rank(cols.slice(3)),rank(cols)];
requireTrue(ranks.join(",")==="3,2,4","exact clock, spectator, combined ranks");

// A cyclic word may arise from several sizes of the unordered-exponential
// prefix. Scrutinize its six cyclic representatives directly (no permutation
// enumeration or floating point). In each representative the tail must be
// increasing in chronological labels; the prefix can be in any order.
const inverseChron=raw.map((_,i)=>order.indexOf(i));
const fact=[1n,1n,2n,6n,24n,120n,720n];
const increasing=v=>v.every((x,j)=>j===0||x>v[j-1]);
let fractions=0n;
for(let j=0;j<6;j++){
 const w=inverseChron.slice(j).concat(inverseChron.slice(0,j));
 for(let d=0;d<=6;d++)if(increasing(w.slice(d)))fractions+=(d%2?-1n:1n)*720n/fact[d];
}
requireTrue(fractions===-270n,"nonzero signed coefficient of this cyclic word");
const asString=a=>a.map(x=>Array.isArray(x)?asString(x):String(x));
console.log(JSON.stringify({
 certificate:"PASS",p:41,towerLevel:34,
 datesInCyclicLabelOrder:asString(time),chronologicalOrder:order.join(""),
 rawNumeratorsOver4000:asString(amplitude),literalClosure:true,
 stationaryGradientModR:asString(gradient),normalizedHessianModP2:asString(H2),
 affineColumnsModP:cols.map(c=>c.map(Number)),clockSpectatorCombinedRanks:ranks,
 cyclicWordNumeratorOver720:Number(fractions)
},null,2));
