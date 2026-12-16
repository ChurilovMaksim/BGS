/* node computations/verification/verify_bgs_growing_unbalanced_active_area.cjs
   Exact integers/rationals for the cyclic inverse, cap and coboundary. This
   deliberately makes no numerical assertion about the physical map at large N. */
"use strict";
let checks=0;
const guard=(x,t)=>{++checks;if(!x)throw Error(t);};
const abs=x=>x<0n?-x:x;
let state=313377;
function rng(n){state=(Math.imul(state,1664525)+1013904223)>>>0;return state%n;}
let inverses=0, huge=0, delays=0, caps=0;
for(let q=1;q<=45;++q)for(let test=0;test<65;++test){
 const twist=rng(q),d=1+rng(250),pow=6n**BigInt(d);
 for(const sign of [-1,1]){
  const num=sign>0?pow:1n,den=sign>0?1n:pow;
  const u=Array.from({length:q},()=>BigInt(rng(2001)-1000));
  const z=u.map((x,j)=>j===twist?num*u[(j+1)%q]-den*x:den*(u[(j+1)%q]-x));
  const uz=u.map(abs).reduce((a,b)=>a>b?a:b,0n);
  const zz=z.map(abs).reduce((a,b)=>a>b?a:b,0n);
  guard(4n*uz*den<=9n*BigInt(q)*zz,"uniform cyclic inverse");
  guard(z.reduce((a,b)=>a+b,0n)===(num-den)*u[(twist+1)%q],"single twist sum");
  // δ arbitrary: on the last-exit annulus uz>δ/6, use δ=5.9 uz.
  if(uz){
    const deltaNum=59n*uz,deltaDen=10n;
    guard(14n*BigInt(q)*zz*deltaDen>=deltaNum*den,"active radial lower bound");
    // 2δ²/(100q*|z|) ≤ 28δ/100, the exact inverse stable bound.
    guard(2n*deltaNum*den<=28n*BigInt(q)*zz*deltaDen,"area cap stable inverse");
    ++caps;
  }
  ++inverses;if(d>=200)++huge;
 }
 const D=1+rng(25),old=Array.from({length:q},()=>rng(2*D+1)-D),net=old.reduce((x,y)=>x+y,0);
 const eps=Array(q).fill(0);
 for(let j=0;j<q-1;++j)eps[j+1]=eps[j]+(j===0?net:0)-old[j];
 for(let j=0;j<q;++j){
  guard(old[j]+eps[(j+1)%q]-eps[j]===(j===0?net:0),"coboundary target");
  guard(Math.abs(eps[j])<=q*D,"raw start shift bound");
  const sourceGap=Math.max(-old[j],0)+rng(D-Math.abs(old[j])+1);
  const canonicalGap=Math.max(j===0?-net:0,0);
  guard(Math.abs(sourceGap+eps[j]-canonicalGap)<=3*q*D,"raw endpoint shift bound");
  ++delays;
 }
}
console.log(JSON.stringify({checks,inverses,huge,caps,delays}));
