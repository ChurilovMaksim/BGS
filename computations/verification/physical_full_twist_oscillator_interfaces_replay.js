// Standalone exact BigInt replay: moving flat holonomy, tangent determinant,
// and oscillator swap identities. Run node file.js; no floating output.
'use strict';
const add=(a,b)=>a.map((v,i)=>v+b[i]), sub=(a,b)=>a.map((v,i)=>v-b[i]);
const dot=(a,b)=>a[0]*b[0]+a[1]*b[1], mod=(x,q)=>((x%q)+q)%q;
const vmod=(a,q)=>a.map(v=>mod(v,q)), veq=(a,b)=>a.every((v,i)=>v===b[i]);
const mm=(a,b)=>a.map(row=>b[0].map((_,j)=>row.reduce((s,v,i)=>s+v*b[i][j],0n)));
const mv=(a,b)=>a.map(row=>dot(row,b)); const tr=a=>a.reduce((s,row,i)=>s+row[i],0n);
const eye=[[1n,0n],[0n,1n]], L=[[3n,-4n],[-2n,3n]], Lt=[[3n,-2n],[-4n,3n]], Lti=[[3n,2n],[4n,3n]];
const det2=a=>a[0][0]*a[1][1]-a[0][1]*a[1][0];
const eq=(a,b,tag)=>{if(a!==b) throw new Error(tag+' '+a+' != '+b)};
let states=0,cases=0,gaugeSteps=0,swap=0,det=0;
for(let q=1n;q<=14n;q++) for(let dd=1;dd<=18;dd++) {
 let M=eye;
 for(let j=0;j<dd;j++) M=mm(M,L);
 // y labels rational with common denominator q and m-periodic winding.
 let roots=[];
 for(let a=0n;a<q;a++)for(let b=0n;b<q;b++){
  let x=[a,b];if(veq(vmod(mv(M,x),q),x))roots.push(x);
 }
 for(let a=0n;a<q;a++)for(let b=0n;b<q;b++){
   let alpha=[a,b], aa=alpha;
   for(let j=0;j<dd;j++) aa=vmod(mv(Lti,aa),q);
   if(!veq(aa,alpha)) continue;
   states++;
   for(let z=0;z<roots.length;z++){
     let x=roots[z], yy=x;
     let y0=yy, al=alpha, g=0n;
     for(let j=0;j<dd;j++){
       let jj=BigInt(j), p=j+1===dd?sub(mv(M,x),mv(L,yy)):[2n+jj*jj+q,-3n+jj-q];
       let yy1=add(mv(L,yy),p), al1=vmod(mv(Lti,al),q);
       // All y,p share denom q; alpha reps also denom q. g has denom q^2.
       let rn=sub(mv(Lt,al1),al);
       eq(mod(rn[0],q)+mod(rn[1],q),0n,'transition integer');
       g+=dot(al1,p)+dot(rn,yy);
       yy=yy1;al=al1;gaugeSteps++;
     }
     eq(g,dot(alpha,sub(mv(M,x),y0)),'exact holonomy telescope');
     cases++;
   }
 }
}
for(let t=1n;t<=50n;t++) {
 let D=[[1n,t],[1n,1n+t]], P=D;
 for(let j=1;j<=7;j++){
   eq(det2(P),1n,'symplectic determinant');
   const delta=eye.map((row,i)=>row.map((v,k)=>v-P[i][k]));
   if(tr(P)<=2n) throw new Error('test has wrong hyperbolic branch');
   eq(-det2(delta),tr(P)-2n,'positive branch determinant removal');
   det++;P=mm(P,D);
 }
 const n=2+Number(t%6n);
 let K=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>BigInt(7*i*i-11*i*j+3*j*j)-t));
 let X=mm(K,K);
 let flipTrace=0n;
 for(let i=0;i<n;i++)for(let j=0;j<n;j++) flipTrace+=K[j][i]*K[i][j];
 eq(flipTrace,tr(X),'oscillator flip'); swap++;
}
console.log({states,cases,gaugeSteps,swap,det});
