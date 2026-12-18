"use strict";
// Exact finite complex/field contraction, true cyclic wraps, rational constants; not a native computation.
const ck=(b,m)=>{if(!b)throw Error(m)};
const P=1009,N=3,mod=(a,p=P)=>(a%p+p)%p;
function pow(x,k){let r=1;if(k<0){x=pow(x,P-2);k=-k;}while(k){if(k&1)r=r*x%P;x=x*x%P;k>>=1;}return r;}
function root(order){
 for(let x=2;x<P;x++){
  const y=pow(x,(P-1)/order);
  if(pow(y,order)===1&&Array.from({length:order-1},(_,i)=>i+1).every(j=>pow(y,j)!==1))return y;
 }
 throw Error("root not found");
}
const z3=root(3),z7=root(7),exps=[0,1,3],ident=x=>[x,1];
const u=(sign,x)=>[x,pow(z7,sign*exps[x])];
const weyl=(d,v,sign,x)=>[mod(x+d,N),pow(z3,sign*v*x)];
const labels=Array.from({length:9},(_,i)=>[Math.floor(i/3),i%3]);
function raw(m,L,gap,a0,V,W,s){
 const out=Array(m).fill(null).map(()=>x=>u(s,x));
 for(let k=0;k<L;k++){out[mod(a0+k,m)]=ident;out[mod(a0+L+gap+k,m)]=ident;}
 out[a0]=x=>weyl(V[0],V[1],s,x);
 out[mod(a0+L+gap,m)]=x=>weyl(W[0],W[1],s,x);
 return out;
}
function trace(word,dir){
 let out=0;
 for(let i=0;i<N;i++){
  let x=i,c=1;
  for(let j=0;j<word.length;j++){
    const [y,d]=word[dir?word.length-1-j:j](x);x=y;c=c*d%P;
  }
  if(x===i)out=mod(out+c);
 }
 return out;
}
function q(t,zt=z7,es=exps){return mod(es.reduce((s,j)=>s+pow(zt,j*t),0)*pow(es.length,P-2));}
let contractions=0;
for(let M=0;M<=8;M++)for(let L=1;L<=3;L++){
 const m=M+2*L;
 for(let a=0;a<=M;a++)for(let b=0;b<=M;b++)for(const seam of [0,m-1])for(const dir of [0,1]){
  let s=0;
  for(const V of labels)for(const W of labels){
   const H=trace(raw(m,L,a,0,V,W,1),dir),K=trace(raw(m,L,b,seam,V,W,-1),dir);
   s=mod(s+H*K);
  }
  s=mod(s*pow(81,P-2));
  ck(s===mod(q(a-b)*q(b-a)),"exact complete contraction after independent cyclic roots, both order conventions");
  contractions++;
 }
}
let fejer=0,tight=0;
for(let J=1;J<=36;J++){
 const tr=(j,k)=>mod(q(j-k)*q(k-j));
 let all=0,sum=0,gram=0;
 for(let a=0;a<J;a++)for(let b=0;b<J;b++)all=mod(all+tr(a,b));
 for(let k=1-J;k<J;k++)sum=mod(sum+mod(J-Math.abs(k))*mod(q(k)*q(-k)));
 for(const a of exps)for(const b of exps){
  let s=0,sbar=0;
  for(let j=0;j<J;j++){s=mod(s+pow(z7,j*(a-b)));sbar=mod(sbar+pow(z7,j*(b-a)));}
  gram=mod(gram+s*sbar);
 }
 ck(all===sum&&all===mod(gram*pow(N*N,P-2)),"Toeplitz mean, signed Fourier count and Fejer square equal");
 fejer++;
}
for(const J of [3,4,6,7,8,9,12,16,21,24,28,36]){
 const Z=root(J);
 for(let e2=2;e2<J;e2++){
  const es=[0,1,e2];
  for(let a=0;a<J;a++){
   let r=0;
   for(let b=0;b<J;b++)r=mod(r+mod(q(a-b,Z,es)*q(b-a,Z,es)));
   ck(r===mod(J*pow(N,P-2)),"each row tight for a grid subset, not merely average");
   tight++;
  }
 }
}
// 2*121/120-(2/88)*361/60 = 4963/2640; subtract 4/3 -> 481/880.
ck((2n*121n*44n-2n*361n)*2640n===4963n*5280n,"fixed-radius negative constant");
ck((4963n*3n-4n*2640n)*880n===481n*2640n*3n,"fixed-radius conditional positive complement");
ck((121n*3n-4n*60n)===41n*3n,"thin-ramp conditional positive complement");
console.log("PASS exact arbitrary upper/lower gap contractions, wrap and both conventions:",contractions);
console.log("PASS Fejer Fourier/Gram identities and tight individual rows:",fejer,tight,"; exact band and conditional constants");
