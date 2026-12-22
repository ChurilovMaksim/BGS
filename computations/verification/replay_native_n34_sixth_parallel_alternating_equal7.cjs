#!/usr/bin/env node
'use strict';
// Exact finite arithmetic for the alternating repeated raw inverse pair.
// No matrix of dimension N, no time sampling, and no numerical trigonometry.
const demand=(v,m)=>{if(!v)throw Error(m)};
const p=41n,N=p**34n,k=10n**160n/(42000n*N*N),m=5n*k;
const labels=[0,1,2,3,4,5], fact=[1,1,2,6,24,120,720];
const sum=a=>a.reduce((x,y)=>x+y,0);
const perms=a=>a.length===0?[[]]:a.flatMap((v,i)=>
  perms(a.filter((_,j)=>i!==j)).map(t=>[v,...t]));
const mod=(a,M)=>(a%M+M)%M;
const modp=a=>(a%41+41)%41;
const pow=(a,e,M)=>{let b=1n;for(a=mod(a,M);e;e>>=1n,a=a*a%M)if(e&1n)b=b*a%M;return b;};

// Check the primitive native units and the repeated raw rail amplitude.
const sqrt2=Array.from({length:41},(_,j)=>17n+p*BigInt(j))
  .find(x=>(x*x-2n)%(p*p)===0n);
const lam=3n+2n*sqrt2,rho=pow(lam,5n,p*p),epsilon=(rho-1n)/p;
const gamma=Array.from({length:41},(_,j)=>j)
  .find(g=>mod(6n*sqrt2*BigInt(g)-49n*epsilon**3n,p)===0n);
demand(lam%p!==1n&&rho%p===1n&&rho%(p*p)!==1n&&epsilon===2n&&gamma===36,"actual native p-adic units");
function r(b){return ({0:4,1:2,6:-1,7:-2,8:-1})[Math.abs(b)]??0;}
for(const b of [7,-7])
  demand(2000+100*r(b)===1800&&r(b+1)===r(b-1),"literal raw amplitude 9/20");

// Scan each of the 120 rooted representatives of cyclic words. For a
// fixed representative the arbitrary prefix and increasing suffix
// determine exactly one summand. Rotate the word before testing suffixes.
const increasing=a=>a.every((x,j)=>j===0||x>a[j-1]);
function coeff(w){
 let c=0;
 for(let j=0;j<6;j++){
  const a=w.slice(j).concat(w.slice(0,j));
  for(let q=0;q<=6;q++)if(increasing(a.slice(q)))c+=(-1)**q*720/fact[q];
 }
 return c;
}
const words=perms(labels.slice(1)).map(a=>[0,...a]);
demand(words.length===120,"120 cyclic words");
const coeffs=words.map(w=>[w,coeff(w)]);
const patterns={};
for(let mask=0;mask<64;mask++){
 const signs=labels.map(i=>mask>>i&1?1:-1);
 if(sum(signs)!==0)continue;
 let tails=signs.slice(1).map((_,i)=>sum(signs.slice(i+1)));
 if(!tails.some(t=>t<0)||!tails.some(t=>t>0))continue;
 if(tails.filter(t=>t<0).length!==1)tails=tails.map(x=>-x);
 const sorted=tails.slice().sort((x,y)=>x-y).join(",");
 const kind=({"-1,0,1,1,2":"A","-1,0,0,1,1":"B"})[sorted];
 demand(kind,"unit-gap exact elimination");
 const kept=coeffs.filter(([w])=>w.every((i,j)=>signs[i]!==signs[w[(j+1)%6]]));
 demand(kept.length===12,"12 alternating cyclic words per feasible sign string");
 const c=kept.map(([,v])=>v), sig=signs.map(t=>t===1?1:0).join("");
 patterns[sig]=[kind,sum(c),sum(c.map(Math.abs))];
}
const table={
 "001110":["A",-720,720],"011100":["A",-720,720],
 "100011":["A",-720,720],"110001":["A",-720,720],
 "010110":["B",-1200,1320],"011010":["B",-1200,1320],
 "100101":["B",-1200,1320],"101001":["B",-1200,1320],
 "011001":["B",240,1440],"100110":["B",240,1440],
};
demand(Object.keys(patterns).length===10&&Object.keys(table)
 .every(x=>JSON.stringify(table[x])===JSON.stringify(patterns[x])),"exact chronology coefficient table");
let signed=0,absolute=0;
for(const [kind,c,a] of Object.values(patterns)){
 const multiplier=kind==="A"?1:3;  // 1440/denominator of five-dimensional volume.
 signed+=multiplier*c;absolute+=multiplier*a;
}
demand(signed===-11*1440&&absolute===19*1440,"signed -11/720, individual absolute 19/720");

// Exact cubic polynomial phase. Each formal variable contributes a
// signed coordinate; direct monomial expansion gives the finite tables.
const alternating=[1,-1,1,-1,1,-1], P3=perms([0,1,2]);
const vander={102:-6,120:6,201:6,210:-6,"012":6,"021":-6};
function monomials(variable,sgn,reduceY2){
 const a={};
 for(let i=0;i<6;i++)for(let j=i+1;j<6;j++)for(let g=0;g<=3;g++){
  const e=[0,0,0];e[variable[i]]+=3-g;e[variable[j]]+=g;
  if(reduceY2&&e[1]>=2){e[1]-=2;e[0]+=2;}
  const key=e.join("");
  a[key]=(a[key]||0)+alternating[i]*alternating[j]*[1,-3,3,-1][g]*sgn[i]**(3-g)*sgn[j]**g;
 }
 return Object.fromEntries(Object.entries(a).filter(([,v])=>v!==0));
}
function equalPoly(a,b){return Object.keys(a).length===Object.keys(b).length&&
 Object.keys(b).every(i=>a[i]===b[i]);}
for(const q of P3){
 const a=monomials([0,q[0],1,q[1],2,q[2]],[1,1,1,1,1,1],false);
 demand(equalPoly(a,q.join("")==="201"?vander:{}),"distinct-residue permutation cubic");
}
const doubleNonzero={
 "01":{102:-6,210:-6,300:6,"012":6},
 "12":{102:6,210:6,300:-6,"012":-6},
 "20":{102:-6,210:6,300:6,"012":-6},
};
function withSingleton(i,v){
 const seq=Array(3),other=[0,1,2].filter(j=>j!==i);
 seq[i]=[2,1];seq[other[0]]=[v,1];seq[other[1]]=[v,-1];
 return seq;
}
for(let i=0;i<3;i++)for(let j=0;j<3;j++){
 const a=withSingleton(i,0),b=withSingleton(j,1),t=a.flatMap((x,k)=>[x,b[k]]);
 demand(equalPoly(monomials(t.map(([v])=>v),t.map(([,s])=>s),true),doubleNonzero[""+i+j]||{}),
  "double-residue placement cubic");
}

// Independently check all p-residue cubic phases, deduplicating equal roots.
const count=Array(41).fill(0);
for(let a=0;a<41;a++)for(let b=0;b<41;b++)for(let c=0;c<41;c++){
 if(a===b&&b===c)continue;
 const t=[a,b,c], seen=new Set();
 for(const perm of P3){
  const u=perm.map(i=>t[i]), key=u.join(",");
  if(seen.has(key))continue;
  seen.add(key);
  const x=t.flatMap((z,i)=>[z,u[i]]);
  let phase=0;
  for(let i=0;i<6;i++)for(let j=i+1;j<6;j++)
    phase+=alternating[i]*alternating[j]*(x[i]-x[j])**3;
  count[modp(gamma*phase)]++;
 }
}
demand(count[0]===334560&&count.slice(1).every(t=>t===1599)&&sum(count)===398520,
 "exact uniform nontrivial cyclotomic multiplicities");
const signedP=BigInt(count[0]-count[1]),absP=BigInt(sum(count));
demand(signedP===332961n,"rational cyclotomic sum");
let zeros=0;
for(let a=0;a<41;a++)for(let b=0;b<41;b++)for(let c=0;c<41;c++)for(let d=0;d<41;d++)
 if(modp(a*a+b*b-c*c-d*d-(a+b-c-d)**2)===0)zeros++;
demand(zeros===Number(p**3n+p*p-p),"split rank-four quadratic, including its zero");
const Q4=BigInt(zeros-1);
const E=p*(p-1n)*(p-2n)*p**9n,D2=p**4n*(p**4n-p**3n)*(2n*p*(p**3n-p**2n)+p**4n);
const signedP4=5n*E+6n*D2,absP4=6n*E+9n*D2;
demand(signedP4===494490768986014452840n&&absP4===710327130693265060920n,"exact depth-10 counts");

// Final directed lattice errors. Common denominator includes 1/720;
// the complete measure includes five residue classes and trace factor +2.
const RATIO_NUM=10n*9n**6n*N**6n;
const DEN=720n*20n**6n*10n**480n;
const cases={
 10:[792200000n,792400000n],
 11:[7160000000n,7162000000n],
 12:[37000000n,37020000n],
 13:[22000n,22030n],
};
const Sd=10n**20n,Ugrid=10n**30n,delta=T=>(T+9n)**5n-(T-9n)**5n;
let lo=0n,hi=0n,declaredLo=0n,declaredHi=0n;
const results={};
for(let d=10n;d<=13n;d++){
 const L=p**(d-1n),n=34n-2n*d,P=p**n,H=k/L,r=k%L,T0=(H-1n)/P,T1=H/P;
 const linearDivisor=p**(d<=11n?2n*d:34n-d);
 demand(3n*(H+1n)<linearDivisor,"physical linear closure is integer equality");
 demand(T0>9n&&T1<=T0+1n,"true chronological cube range");
 let Rs,Ra;
 if(d===10n){Rs=signedP4*p**40n;Ra=absP4*p**40n;}
 else if(d===11n){Rs=signedP*p**44n;Ra=absP*p**44n;}
 else Rs=Ra=P*Q4*p**(3n*(n-1n));
 const main=11n*Rs*((L-r)*T0**5n+r*T1**5n);
 const err=19n*Ra*((L-r)*delta(T0)+r*delta(T1));
 const low=RATIO_NUM*(main-err),high=RATIO_NUM*(main+err);
 const [a,b]=cases[d];
 demand(a*DEN<low*Sd&&high*Sd<b*DEN,"strict whole-depth interval "+d);
 lo+=low;hi+=high;declaredLo+=a;declaredHi+=b;
 results[d]={
  highClassMinimum:String(H),residueModulus:String(P),
  minimumCoarseHeight:String(T0),maximumCoarseHeight:String(T1),
  negativeMagnitudeLowerOver1e30:String(low*Ugrid/DEN),
  negativeMagnitudeUpperOver1e30:String((high*Ugrid+DEN-1n)/DEN),
 };
}
demand(declaredLo===7989222000n&&declaredHi===7991442030n,"stated exact combined endpoints");
demand(declaredLo*DEN<lo*Sd&&hi*Sd<declaredHi*DEN,"direct combined interval replay");
console.log(JSON.stringify({
 certificate:"PASS",p:41,towerLevel:34,horizon:String(m),exactSlopeDepths:[10,11,12,13],
 chronologicalPatternCounts:{A:4,B:6},
 signedChronologyNumeratorOver720:-11,absoluteWordChronologyNumeratorOver720:19,
 cubicPrimeCounts:{zero:count[0],eachNonzero:count[1],total:sum(count),signed:String(signedP)},
 cubicPrimeFourthCounts:{signed:String(signedP4),absolute:String(absP4)},
 splitRankFourPrimitiveZeros:String(Q4),perDepth:results,
 negativeMagnitudeLowerOver1e30:String(lo*Ugrid/DEN),
 negativeMagnitudeUpperOver1e30:String((hi*Ugrid+DEN-1n)/DEN),
 declaredSignedInterval:["-7.99144203e-11","-7.989222e-11"]
},null,2));
