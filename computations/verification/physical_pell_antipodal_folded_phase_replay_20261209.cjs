"use strict";
// Exact Gaussian-integer finite checks. No physical phase sampling or pair-law test.
console.log((function(){
// Exact finite-cyclic counts for the balanced plaquette; products are integral and below 2^53 in the raw small-data loops; final inequalities use BigInt.
const I=[[1,0],[0,1],[-1,0],[0,-1]], add=(x,y)=>[x[0]+y[0],x[1]+y[1]],co=([x,y])=>[x,-y],mul=([a,b],[c,d])=>[a*c-b*d,a*d+b*c],norm=z=>z[0]*z[0]+z[1]*z[1],rot=t=>I[(t%4+4)%4], ck=(v,t)=>{if(!v)throw Error(t)};
let ct=0,tt=0,cc=0;
for(let N of [3,5,7,9,35]){const L=4*N, md=x=>(x%L+L)%L, a=N===35?99:1+4*N; const f=[0,1].map(s=>Array.from({length:L},(_,j)=>[(3*j*j+5*j+7*s+2)%11-5,(5*j*j+6*j+3*s)%13-6]));
const corr=(s,h)=>f[s].reduce((z,x,j)=>add(z,mul(f[s][md(j+4*h)],co(x))),[0,0]);let c=[0,1].map(s=>Array.from({length:N},(_,h)=>corr(s,h))),S=c.map(row=>row.reduce((u,z)=>u+norm(z),0));
const cross=c[0].reduce((u,z,i)=>add(u,mul(z,co(c[1][i]))),[0,0]);ck(cross[1]===0,"real residue overlap");
function g(s,u){return f[s].map((z,j)=>mul(f[(s+u)&1][md(j+a*u)],co(z)))}
for(let s of [0,1]){let p=[0,0,0,0];for(let u=0;u<L;u++){let z=g(s,u).reduce((acc,x,j)=>add(acc,mul(rot(u*j),x)),[0,0]);p[u%4]+=norm(z);ct++}
ck(p[0]===S[s]&&p[2]<=S[s]&&p[1]<=cross[0]&&p[3]<=cross[0],"residue-wise IPR");let pn=p.reduce((a,b)=>a+b),inn=4*S[s];ck(4*pn>=inn&&2*pn<=inn+4*cross[0],"full IPR");
for(let e=0;e<4;e++)for(let U of [1,2,Math.min(N,3)])for(let V of [1,2,Math.min(L,5)]){let z=[0,0];for(let d=1-U;d<U;d++){let u=e+4*d,w=g(s,u);for(let v=1-V;v<V;v++){let C=w.reduce((t,x,j)=>add(t,mul(w[md(j+v)],co(x))),[0,0]);let wgt=(V-Math.abs(v))*(U-Math.abs(d));z=add(z,mul([wgt,0],mul(rot(u*v),C)))}}
ck(z[1]===0&&z[0]>=0,"positive triangular test");let lhs=(BigInt(z[0])*BigInt(U*V)*BigInt(N*L*L))**2n, rhs=BigInt(S[s])*BigInt(S[(s+e)&1])*(BigInt(L*N)*BigInt(U*U*V*V*L))**2n;ck(lhs<=rhs,"two Fejer gains");tt++}}
let inv=Array.from({length:L},(_,i)=>i).find(i=>i*a%L===1);for(let target of [-N,1-N]){let C=md(inv*target);ck(md(C*a)===md(target),"chosen aliased chirp");for(let u=0;u<L;u++)for(let v=0;v<L;v++){// exponent of the second finite difference of c j^2/(2L), multiplied by L.
ck(md((C*a+N)*u*v)===md((target+N)*u*v),"near-resonance identity");cc++}}}
return {full_coset_shift_coefficients:ct,exact_positive_triangular_tapers:tt,near_resonance_modular_plaquettes:cc};

})());
