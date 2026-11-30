"use strict";
// Exact replay for mathematics/fixed-map/dyadic_exact_multiplicities_20261130.md.
console.log((() => {
function assert(b,msg){if(!b)throw Error(msg);}
let checks=0,sites=0;
function predicted(n,t,e,z){
 if(t===0)return n*n;
 let j=t,c=0;while(j%2===0){j/=2;c++;}
 if(c===0)return e||z?0:4;
 const h=Math.log2(n);
 if(c<=h-3)return e||z?0:2**(2*c+3);
 if(c===h-2)return e&&!z?n*n/2:0;
 if(c===h-1)return z?n*n:0;
 throw Error("bad level");
}
for(let h=2;h<=8;h++){
 const n=2**h;
 let A=1,B=0;
 for(let t=0;t<n;t++){
  const tr=[0,0,0,0];
  for(let l=0;l<n;l++)for(let k=0;k<n;k++){
   const p=(A-1)*l+2*B*k,q=B*l+(A-1)*k;
   if(p%n||q%n)continue;
   for(let i=0;i<4;i++)tr[i]+=((l*q-k*p+(i&1)*p+(i>>1)*q)/n)%2===0?1:-1;
   sites++;
  }
  for(let i=0;i<4;i++){assert(tr[i]===predicted(n,t,i&1,i>>1),"twisted trace");checks++;}
  [A,B]=[(3*A+4*B)%(2*n),(2*A+3*B)%(2*n)];
 }
}
function image(j){
 const n=2**j,L=n/2;
 const A=new Set(),B=new Set(),r=new Set();
 for(let x=0;x<L;x++){A.add(2*x*x%n);B.add(x*x%n);}
 for(const a of A)for(const b of B)r.add((3*(a-b)%n+n)%n);
 return r;
}
let images=0;
for(let j=2;j<=14;j++){
 const n=2**j,r=image(j);
 assert(r.size===n/2+2,"image size");
 if(j>=3)assert([...r].some(x=>!r.has((x+n/2)%n)),"half-period witness");
 if(j>=4){
  const rem=image(j-2);
  for(let x=0;x<n;x++){
   const expected=x%2?[3,5].includes(x%8):x%4===2?[3,5].includes((x/2)%8):rem.has(x/4);
   assert(r.has(x)===expected,"recursive occupation");images++;
  }
 }
}
return {checks,sites,images};
})());
