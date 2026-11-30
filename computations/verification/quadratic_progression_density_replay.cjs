"use strict";
const ledger=(()=>{
const gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return Math.abs(a)};
const lcm=(a,b)=>a/gcd(a,b)*b;
function jacobi(a,n){
 let s=1;a=(a%n+n)%n;
 while(a){
  while(a%2===0){a/=2;if(n%8===3||n%8===5)s=-s;}
  [a,n]=[n,a];
  if(a%4===3&&n%4===3)s=-s;
  a%=n;
 }
 return n===1?s:0;
}
function kronecker(a,n){
 let s=1;while(n%2===0){n/=2;if(a%2===0)return 0;if(a%8===3||a%8===5)s=-s;}
 return s*jacobi(a,n);
}
const phi=n=>{let r=0;for(let j=1;j<=n;j++)if(gcd(j,n)===1)r++;return r;};
const dis=[5,8,12,13,17,21,24,28,29,33,37,40,41,44,53,56,60,65,69,73,76,77,85,88,92,93,97,101,104,105,120];
const powers=[2,4,8,16,32,3,9,27,5,25,7,11,13,19];
let single=0,joint=0;
for(const F of dis){
 for(let i=0;i<powers.length;i++){
  const d=powers[i];
  for(let j=i;j<powers.length;j++){
   const e=powers[j],D=lcm(d,e),M=lcm(F,D);
   let count=0,num=0;
   for(let a=1;a<M;a++){
    if(gcd(a,M)!==1)continue;
    num++;
    const chi=kronecker(F,a);
    if(Math.abs(chi)!==1)throw Error("quadratic character");
    if((a-chi)%d===0&&(a-chi)%e===0)count++;
   }
   if(count*phi(D)!==num)throw Error("density "+[F,d,e,count,num]);
   if(i===j)single++;else joint++;
  }
 }
}
return {single,joint};

})();
console.log(JSON.stringify(ledger));
