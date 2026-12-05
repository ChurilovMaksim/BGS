"use strict";
// Exact Gaussian-integer coefficients and zero-sum census at the pinned symbol.
// This is not a trace computation at physical tau or a substitute for the cyclic-gap proof.
const cumulant = function cumulant() {
 const R={0:4,1:2,7:-2,8:-1,6:-1};for(let k of [1,6,7,8])R[-k]=R[k];
 const mp=new Map();
 function put(x,y,a,b){const k=x+','+y, v=mp.get(k)??[0n,0n];mp.set(k,[v[0]+BigInt(a),v[1]+BigInt(b)]);}
 put(0,7,2000,0);put(0,-7,2000,0);put(0,0,-400,0);
 for(let [iy,r] of Object.entries(R)){let y=+iy;put(0,y,r*100,0);put(0,y+1,0,-r*5);put(0,y-1,0,r*5);for(let l of [-1,1]){let t=r*(Math.abs(y)%2?-1:1);put(l,y,-3*t,-4*l*t);}}
 for(let [k,v] of mp)if(v.every(x=>x===0n))mp.delete(k);
 const B=(x,y,j)=> {for(;j>0;j--)[x,y]=[3n*x+4n*y,2n*x+3n*y];for(;j<0;j++)[x,y]=[3n*x-4n*y,-2n*x+3n*y];return [x,y];}
 const all=[];for(let [k,v] of mp){all.push([k.split(',').map(BigInt),v]);}
 const mult=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]];
 const abs = x => x<0n ? -x : x;
 const l1 = ([a,b]) => abs(a)+abs(b);
 let omegaMax=0n, weightedPhase=0n;
 let full=[0n,0n], byTime=[], count=0;
 for(let a=-6;a<=6;a++) for(let b=-6;b<=6;b++) {
  let total=[0n,0n], per=0;
  let va=all.map(([v,c])=>[B(...v,a),c]), vb=all.map(([v,c])=>[B(...v,b),c]);
  for(let [[x,y],ca] of va)for(let [[z,w],cb] of vb){
   let c=mp.get((-(x+z))+','+(-(y+w)));if(!c)continue;
   const omega=abs(-(x+z)*y+(y+w)*x);
   if(omega>omegaMax) omegaMax=omega;
   weightedPhase+=omega*l1(c)*l1(ca)*l1(cb);
   let t=mult(c,mult(ca,cb));total[0]+=t[0];total[1]+=t[1];per++;
  }
  if(per)byTime.push([a,b,per,total.map(String)]);
  full[0]+=total[0];full[1]+=total[1];count+=per;
 }
 return {frequencyCount:all.length,count,byTime,omegaMax:String(omegaMax),weightedPhase:String(weightedPhase),full:full.map(String),decimal:Number(full[0])/4000**3};
};
const r=cumulant();
function check(p,msg){if(!p)throw Error(msg);}
check(r.frequencyCount===32,'modes');
check(r.count===630,'zero sums');
check(r.byTime.length===13,'time pairs');
check(r.full[0]==='-908755200'&&r.full[1]==='0','Gaussian-integer sum');
check(r.omegaMax==='24'&&r.weightedPhase==='1797841440','phase-error arithmetic');
const expectedByTime = [
  [-2, -1, 4, ["-7760000", "0"]],
  [-1, -2, 4, ["-7760000", "0"]],
  [-1, -1, 32, ["-184960", "0"]],
  [-1, 0, 32, ["-173440", "0"]],
  [-1, 1, 4, ["-7760000", "0"]],
  [0, -1, 32, ["-173440", "0"]],
  [0, 0, 414, ["-861120000", "0"]],
  [0, 1, 32, ["-184960", "0"]],
  [1, -1, 4, ["-7760000", "0"]],
  [1, 0, 32, ["-184960", "0"]],
  [1, 1, 32, ["-173440", "0"]],
  [1, 2, 4, ["-7760000", "0"]],
  [2, 1, 4, ["-7760000", "0"]]
];
check(JSON.stringify(r.byTime)===JSON.stringify(expectedByTime),'individual time-pair table');
console.log(r);
