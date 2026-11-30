"use strict";
// Finite exact checks for the even Pell route. No eigenvalues or asymptotics.
const guard = (x,m) => {if(!x)throw Error(m);};
const mod = (x,n) => ((x%n)+n)%n;
const gcd = (x,y) => {x=Math.abs(x);while(y)[x,y]=[y,x%y];return x;};
const det = ([a,b],[c,d]) => a*d-b*c;
const S = ([a,b]) => [3*a+4*b,2*a+3*b];
const J = ([a,b]) => [2*b,a];
function val2(x,cap) {
  let k=0;
  while(k<cap && x%2===0){k++;x/=2;}
  return k;
}
let affines=0,maxRatio=0;
for(let a=1;a<=8;a++){
  const n=2**a,h=n/2;
  const G=[];
  for(let A=0;A<n;A++)for(let B=0;B<n;B++)
    if((A*A-2*B*B-1)%n===0)G.push([A,B]);
  guard(G.length<=4*n,"quadratic root count");
  for(let d=0;d<n;d++)for(let c=0;c<h;c++){
    let count=0;
    for(const [A,B] of G) if((c*(A-1)-2*d*B)%h===0)count++;
    const exactDivisor=2**val2(d,a);
    guard(count<=64*exactDivisor,"affine output bound");
    maxRatio=Math.max(maxRatio,count/exactDivisor);
    affines++;
  }
}
const coord=([x,y],n)=>[mod(x,n),mod(y,n)];
const same=([x,y],[a,b])=>x===a&&y===b;
function order(N){
  if(N===1)return 1;
  let x=[1,0];
  for(let j=1;j<=2*N;j++){
    x=coord(S(x),N);
    if(same(x,[1,0]))return j; // the first column determines A+B J.
  }
  throw Error("missing Pell period "+N);
}
function K(q){
  let p=3,num=1,den=1;
  while(p<=q){
    if(q%p===0){
      num*=p+1; den*=p;
      while(q%p===0)q/=p;
    }
    p+=2;
  }
  return [num,den];
}
function odd(n){while(n%2===0)n/=2;return n;}
let kernels=0,labels=0,aliases=0;
for(let a=1;a<=14;a++)guard(order(2**(a+1))===2**a,"two-primary order");
for(let N=2;N<=220;N+=2){
  const r=order(2*N),n=odd(N);
  guard(r<=N/n*order(n)&&3*r<=4*N&&r%order(N)===0&&r<=2*order(N),"full period");
  for(let d=1;d<=N;d++)if(N%d===0){
    const rd=order(d),[kn,kd]=K(n);guard(r%rd===0&&r*d*kd<=2*kn*N*rd,"return reduction");
    kernels++;
  }
  for(let a=-9;a<=9;a++)for(let b=-9;b<=9;b++)if(a||b){
    const v=coord([a,b],N),g=gcd(det([a,b],J([a,b])),N);
    let x=coord(S(v),N),m=1;while(!same(x,v)){x=coord(S(x),N);m++;}
    const [kn,kd]=K(odd(g));
    guard(r%m===0&&r*kd<=2*g*kn*m,"label repetition");
    labels++;
  }
}
function rep([a,b],N){
  const x=mod(a,N),y=mod(b,N);
  return [[x,y],mod(x*((b-y)/N)-y*((a-x)/N),2)*N];
}
for(const N of [2,4,6,8,10,12,16]){
  for(let a=-N;a<N;a++)for(let b=-N;b<N;b++){
    const u=[a,b],[base,s]=rep(u,N);
    const [l,p]=rep(S(u),N),[r,q]=rep(S(base),N);
    guard(same(l,r)&&mod(p-q-s,2*N)===0,"signed alias covariance");
    for(const w of [[1,0],[0,1],[1,1],[-1,0],[0,-1]]){
      guard(det(u,w)===det(S(u),S(w)),"Weyl product covariance");
      aliases++;
    }
  }
}
console.log(JSON.stringify({affines,maxRatio,kernels,labels,aliases}));

