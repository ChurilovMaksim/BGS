"use strict";
// Exact replay for mathematics/fixed-map/dyadic_joint_gap_law_20261130.md.
console.log((() => {
const gaps=[1,2,3,4,6],cnt=Array.from({length:5},()=>Array(5).fill(0));
let kept=0,count=0,leftFour=[];
function W(x,b) {
 if(x%16===0)return b;
 while(x%2===0)x/=2;
 return [3,5].includes((x%8+8)%8)?1:0;
}
for(let r=0;r<64;r++)for(let b=0;b<2;b++){
 count++;
 if(!W(r,b))continue;
 kept++;
 let l=1,h=1;
 while(!W(r-l,b))l++;
 while(!W(r+h,b))h++;
 if(!gaps.includes(l)||!gaps.includes(h))throw Error("illegal gap");
 cnt[gaps.indexOf(l)][gaps.indexOf(h)]++;
 if(l===4)leftFour.push([r,b,h]);
}
const expected=[[16,8,2,4,2],[8,4,2,0,2],[2,2,4,0,0],[4,0,0,0,0],[2,2,0,0,0]];
if(JSON.stringify(cnt)!==JSON.stringify(expected)||kept!==64)throw Error("counts");
const mixed=cnt.reduce((total,row,i)=>total+row.reduce((t,n,j)=>t+n*gaps[i]*gaps[j],0),0);
if(mixed!==240)throw Error("covariance");
return {count,kept,leftFour,mixed};
})());
