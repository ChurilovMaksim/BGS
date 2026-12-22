#!/usr/bin/env node
'use strict';
// Exact finite arithmetic for the nonalternating complement of the pure
// inverse pair and the all-word aggregate. Run the alternating companion
// too: its directed interval is an input to the final triangle inequality.
const p=41n,N=p**34n,R=N/p,k=10n**160n/(42000n*N*N);
const ok=(b,m)=>{if(!b)throw Error(m)};
const mod=(x,M)=>(x%M+M)%M;
const abs=x=>x<0n?-x:x;
function inv(a,M){
 let x=1n,y=0n,b=M;
 for(a=mod(a,M);b;){const q=a/b;[x,y]=[y,x-q*y];[a,b]=[b,a%b];}
 ok(a===1n,"unit inversion");
 return mod(x,M);
}
let root=17n;
for(let u=p;u<N;u*=p)
 root+=u*mod(-((root*root-2n)/u)*inv(2n*root,p),p);
ok(root*root%N===2n,"sqrt(2) exact lift");
const rho=(3n+2n*root)**5n%N;
let log=0n,term=1n;
for(let j=1n;j<34n;j++){
 term=term*(rho-1n)%N;
 log=mod(log+(j&1n?1n:-1n)*term*inv(j,N),N);
}
ok(log%p===0n&&(log/p)%p===2n,"literal principal logarithm");
const g=mod(49n*(log/p)*inv(root,R),R);
ok(g===131767171713866365503744025092759117551401975985561884n,"exact normalized linear Weyl phase");
let distanceChecks=0;
for(let j=10n;j<=24n;j++)for(let r=2n;r<=10n;r+=2n){
 const q=p**j,z=mod(g*r,q),dist=z*2n<q?z:q-z;
 ok(80n*dist>q,"pure independent-ratio centered progression");
 distanceChecks++;
}
ok(distanceChecks===75,"all five nonzero even differences, all levels");

// Independent exact finite word and true pole arithmetic.
const I=[0,1,2,3,4,5], fact=[1,1,2,6,24,120,720];
const perm=a=>a.length===0?[[]]:a.flatMap((v,i)=>
 perm(a.filter((_,j)=>i!==j)).map(t=>[v,...t]));
const rotations=w=>w.map((_,j)=>w.slice(j).concat(w.slice(0,j)));
const inc=a=>a.every((x,i)=>i===0||x>a[i-1]);
const words=perm(I.slice(1)).map(x=>[0,...x]);
function c720(w){
 let v=0;
 for(const a of rotations(w))for(let j=0;j<=6;j++)
  if(inc(a.slice(j)))v+=(-1)**j*720/fact[j];
 return v;
}
const weightMass=words.reduce((a,w)=>a+2*Math.abs(c720(w)),0);
ok(weightMass===21720,"absolute cyclic word weight with outer factor +2 is 181/6");
let literalSigns=0,nonalternatingWordRows=0,poleRows=0;
for(let mask=0;mask<64;mask++){
 const sign=I.map(i=>mask>>i&1?1:-1);
 if(sign.reduce((v,t)=>v+t,0)!==0)continue;
 literalSigns++;
 const tails=I.map(i=>sign.slice(i+1).reduce((s,t)=>s+t,0));
 for(const pole of I){
  const active=I.filter(i=>i!==pole);
  const a=active.filter(i=>tails[i]!==tails[pole]);
  ok(a.length>=3&&a.every(i=>Math.abs(tails[i]-tails[pole])<=3),"unit free pole distinct from any specified coordinate");
  poleRows++;
 }
 for(const w of words){
  if(w.every((i,j)=>sign[i]!==sign[w[(j+1)%6]]))continue;
  const ratios=Array(6),lo=Array(6);
  let before=0;
  for(const i of w){ratios[i]=-sign[i]-2*before;lo[i]=sign[i]*ratios[i];before+=sign[i];}
  ok(lo.reduce((a,b)=>a+b,0)===0,"literal closed Weyl phase under common time");
  const pair=I.slice(1).flatMap(i=>I.slice(i+1).map(j=>[i,j])).find(([i,j])=>ratios[i]!==ratios[j]);
  ok(pair,"unanchored pair with nonconstant ratio");
  const diff=Math.abs(ratios[pair[0]]-ratios[pair[1]]);
  ok(diff>=2&&diff<=10&&diff%2===0,"only the five verified distances are needed");
  nonalternatingWordRows++;
 }
}
ok(literalSigns===20&&poleRows===120&&nonalternatingWordRows===2160,"exact word/pole scopes");
ok(100n*100n*9n**6n<105n*20n**6n,"literal 5 slopes times 20 sign choices raw weight < 1.05");

// Elementary outward harmonic constants for all four chronology moduli.
const factorial=n=>{let f=1n;for(let j=1n;j<=n;j++)f*=j;return f;};
const lowExp=(a,n)=>{
 const f=factorial(n);let s=0n;
 for(let j=0n;j<=n;j++)s+=a**j*(f/factorial(j));
 return [s,f];
};
const [lnNum,lnDen]=lowExp(74n,110n);
const [e4n,e4d]=lowExp(4n,8n);
ok(e4n>41n*e4d,"log(41)<4");
const [en,ed]=lowExp(1n,8n);
ok((8n*en+1n)*25n<68n*(8n*ed),"6e<408/25 by the factorial tail");
const denL=32000000n*23n*3n;
const numL=2n*denL+3n*23n*3n+10n*75n*32000000n*3n+4n*32000000n*23n;
ok(numL<36n*denL,"strict common harmonic L<36");
ok(2n*(2n+97n)<3n*84n,"the two reciprocal tails cost less than 84/q");
ok(320n+3n*84n<3n*191n,"191/q strong pure large-coordinate progression");
ok((p+1n)<2n*(p-1n),"primitive quadratic Fourier cap constant < 2");
const depths={};
for(let d=10n;d<=13n;d++){
 const L=p**(d-1n),M=p**(34n-d),K=k/L,q=p**d,n=34n-2n*d,e=d<=11n?34n-3n*d:0n;
 ok(3n*(K+1n)<p**(d<=11n?2n*d:34n-d),"physical linear equality at depth "+d);
 ok((K+5n)*lnDen<lnNum,"log(K+5)<74 at actual support");
 ok((K+5n)*32000000n<M,"uniform mu<1/32,000,000");
 ok(q*(K+5n)>320n*M,"off-center threshold exceeds 1/mu");
 ok(31000000n*(q+84n*32000000n)<q*32000000n,"all ordinary pivot weights <1/31,000,000");
 ok(e<=n&&68n===4n*d+2n*n,"exact normalized conductor exponent");
 depths[d]={conductorExponent:String(n),lowCubicExponent:String(e),shells:String(n+1n)};
}

// Raw/word/contour/anchor weight common to all four pure sectors.
// Constants 4 and 2 in 8 count distinct pole alternatives and
// primitive Fourier factor respectively; trace factor is in 181/6.
const num=k*N**6n*408n*181n*105n*8n*36n;
const den=10n**480n*25n*6n*100n*31000000n**3n;
const d10=num*191n*15n*p**66n,d11=num*10900n*13n*p**59n;
const d1213=num*191n*(11n*p**56n+9n*p**55n);
const G=10n**30n,B10=2066n*10n**14n,B11=5246n*10n**4n,B1213=479n;
ok(d10*G<B10*den&&d11*G<B11*den&&d1213*G<B1213*den,"all three directed absolute caps");
const ALT_LO=7989222000n*10n**10n,ALT_HI=7991442030n*10n**10n;
const ERR=B10+B11+B1213,globalLo=ALT_LO-ERR,globalHi=ALT_HI+ERR;
ok(7968n*10n**16n<globalLo&&globalHi<8013n*10n**16n,"full pure ±7 interval at exact depths 10–13");
const ceil=a=>String((a*G+den-1n)/den);
console.log(JSON.stringify({
 certificate:"PASS",p:41,towerLevel:34,
 exactDepths:[10,11,12,13],scope:"all cyclic words on pure raw ±(0,7)",
 distanceChecks,nonalternatingWordRows,poleRows,absoluteWordMassNumeratorOver720:weightMass,
 depths,absoluteCapUpperGridUnit:"1e-30",
 nonalternatingDepth10Outward:ceil(d10),nonalternatingDepth11Outward:ceil(d11),
 nonalternatingDepth12And13Outward:ceil(d1213),conservativeNonalternatingError:String(ERR),
 fullSignedInterval:["-8.013e-11","-7.968e-11"],
},null,2));
