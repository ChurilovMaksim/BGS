"use strict";
// General signed Weyl returns. Exact finite checks, not a proof by sampling.
const check0=(()=>{
const check=(b,msg)=>{if(!b)throw Error(msg)};
const gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return Math.abs(a)};
const mats=[
 [2,1,1,1],[3,4,2,3],[7,3,2,1],[-2,1,1,-1],[1,5,3,16],
 [5,2,2,1],[13,8,8,5],[9,4,2,1],[8,3,5,2],[1,6,4,25],
];
let affine=0,kernels=0,signedAlias=0,products=0,polar=0,localSize=0;
for(const [a,b,c,d] of mats){
 check(a*d-b*c===1&&Math.abs(a+d)>2,"matrix");
 const f=gcd(gcd(b,c),a-d),J=[(a-d)/f,b/f,c/f,0],T=J[0],D=-(J[1]*J[2]),disc=T*T-4*D;
 const det=([a,b],[c,d])=>a*d-b*c, j=([a,b])=>[J[0]*a+J[1]*b,J[2]*a];
 const Q=v=>det(v,j(v)), B=(u,v)=>det(u,j(v))+det(v,j(u));
 for(let x=-2;x<=2;x++)for(let y=-2;y<=2;y++)for(let u=-2;u<=2;u++)for(let v=-2;v<=2;v++){
   const w=[x,y],z=[u,v];check(2*B(w,j(z))-T*B(w,z)===disc*det(w,z),"polar");
   polar++;
 }
 for(let A=1;A<=7;A++){
  const n=2**A, mod=(v,k=n)=>(v%k+k)%k;
  const tor=[];
  for(let x=0;x<n;x++)for(let y=0;y<n;y++)if(mod(x*x+T*x*y+D*y*y)===1)tor.push([x,y]);
  check(tor.length<=8*n,"size");localSize++;
  for(let m=0;m<=A;m++){
   const q=2**m,len=tor.filter(([x,y])=>mod(x-1,q)===0&&mod(y,q)===0).length;
   check(len<=8*n/q,"kernel");kernels++;
  }
  for(let c0=0;c0<n;c0++)for(let b0=0;b0<n;b0++){
    const count=tor.filter(([x,y])=>mod(c0*(x-1)+b0*y)===0).length;
    check(count<=16*gcd(n,2*b0-T*c0),"affine");affine++;
  }
  // On integer labels compare phases of aliases and the product of the clock and shift.
  const detS=([u,v])=>[a*u+b*v,c*u+d*v];
  for(let x=-3;x<=3;x++)for(let y=-3;y<=3;y++)for(let u=-2;u<=2;u++)for(let v=-2;v<=2;v++){
   const [X,Y]=detS([x,y]),[U,V]=detS([u,v]);
   check(mod(x*v+y*u,2)===mod(X*V+Y*U,2),"alias sign");signedAlias++;
   check(mod(x*v-y*u,2*n)===mod(X*V-Y*U,2*n),"Weyl phase");products++;
  }
 }
}
return {affine,kernels,signedAlias,products,polar,localSize};

})();
if(check0!==undefined)console.log("ledger 1:",JSON.stringify(check0,(_,v)=>typeof v==="bigint"?String(v):v));
const check1=(()=>{
const mats=[[2,1,1,1],[3,4,2,3],[7,3,2,1],[-2,1,1,-1],[1,5,3,16],[5,2,2,1],[13,8,8,5],[9,4,2,1],[8,3,5,2],[1,6,4,25],[3,8,1,3]];
const I=[1,0,0,1], gcd=(x,y)=>{while(y)[x,y]=[y,x%y];return Math.abs(x);};
const det=(u,v)=>u[0]*v[1]-u[1]*v[0], apply=([a,b,c,d],[x,y])=>[a*x+b*y,c*x+d*y];
const mod=(a,n)=>(a%n+n)%n;
const eq=(u,v,n)=>u.every((x,i)=>mod(x-v[i],n)===0);
const multiply=([a,b,c,d],[e,f,g,h],n)=>[a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h].map(x=>mod(x,n));
function orbit(S,n){let A=I,out=[];do{out.push(A);A=multiply(A,S,n);}while(!eq(A,I,n));return out;}
let orders=0,divisors=0,stabilizers=0,lines=0;
for(const S of mats){
 const [a,b,c,d]=S,f=gcd(gcd(b,c),a-d),J=[(a-d)/f,b/f,c/f,0],D=J[0]**2+4*J[1]*J[2];
 for(let n=6;n<=360;n+=2){
  if((n&(n-1))===0)continue;
  const G=orbit(S,n),r=G.length,R=orbit(S,2*n).length;
  let n0=n,K=1,w=0;while(n0%2===0)n0/=2;
  for(let p=3;p<=n0;p+=2)if(n0%p===0){K*=D%p===0?2:1+1/p;w++;while(n0%p===0)n0/=p;}
  if(R>2*r||r>3*n||2**w*r>3*n*K+1e-9)throw Error("order");orders++;
  for(let d=1;d<=n;d++)if(n%d===0){if(r*d>3*n*orbit(S,d).length)throw Error("divisor");divisors++;}
  for(let x=-2;x<=2;x++)for(let y=-2;y<=2;y++){
   if(!x&&!y)continue;const v=[x,y],ell=G.findIndex((A,i)=>i>0&&eq(apply(A,v),v,n));
   const q=det(v,apply(J,v));if(R>6*gcd(n,q)*(ell<0?r:ell))throw Error("stabilizer");stabilizers++;
   if(n>72)continue;
   for(let u=-2;u<=2;u++)for(let z=-2;z<=2;z++){
    const wv=[u,z],Q=v=>det(v,apply(J,v)), base=Q([u-x,z-y]);let count=0;
    for(const A of G){const av=apply(A,v);if(mod(Q([u-av[0],z-av[1]])-base,n)===0)count++;}
    if(count>4*2**w*gcd(n,D*det(wv,v)))throw Error("affine");lines++;
   }
  }
 }
}
return {orders,divisors,stabilizers,lines};

})();
if(check1!==undefined)console.log("ledger 2:",JSON.stringify(check1,(_,v)=>typeof v==="bigint"?String(v):v));
const check2=(()=>{
const gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return Math.abs(a)};
const matrices=[[2,1,1,1],[3,4,2,3],[7,3,2,1],[-2,1,1,-1],[1,5,3,16],[5,2,2,1],[13,8,8,5],[9,4,2,1],[8,3,5,2],[1,6,4,25]];
let samples=0;
for(const [a,b,c,d] of matrices){
 const det=(a-1)*(d-1)-b*c,den=2*det;
 for(let N=3;N<=16;N++)for(let i=-1;i<=1;i++)for(let j=-1;j<=1;j++){
  const L=2*i-N*a*c,R=2*j-N*b*d;
  const x=L*(d-1)-R*c,y=R*(a-1)-L*b;
  for(let k=-3;k<=3;k++)for(let l=-3;l<=3;l++){
   const u=a*k+b*l,v=c*k+d*l;
   const phase=2*(x*(u-k)+y*(v-l))+den*N*(u*v-k*l);
   if(phase%(2*den)!==0)throw Error("compatible boundary phase");
   samples++;
  }
 }
}
return samples;

})();
if(check2!==undefined)console.log("ledger 3:",JSON.stringify(check2,(_,v)=>typeof v==="bigint"?String(v):v));

