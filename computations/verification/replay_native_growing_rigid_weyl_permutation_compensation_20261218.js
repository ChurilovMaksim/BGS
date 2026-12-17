"use strict";
// Exact small permutation/seam checks only. No native operator, production, or Monte Carlo.
const ck=(b,m)=>{if(!b)throw Error(m)};
const eq=(a,b)=>a.length===b.length&&a.every((x,j)=>x===b[j]);
const id=r=>Array.from({length:r},(_,i)=>i);
const c=(a,b)=>b.map(j=>a[j]);
const inv=a=>a.map((_,i)=>a.indexOf(i));
const ham=(a,b)=>a.reduce((s,v,i)=>s+(v!==b[i]),0);
const mod=(a,r)=>(a%r+r)%r;
const cycles=a=>{let s=0;const hit=new Set();for(let i=0;i<a.length;i++){if(hit.has(i))continue;s++;let j=i;while(!hit.has(j)){hit.add(j);j=a[j];}}return s;};
const key=a=>a.join(",");
function permutations(r){
 const P=[], temporary=Array(r), used=Array(r).fill(false);
 const visit=(i)=>{if(i===r){P.push(temporary.slice());return;}for(let j=0;j<r;j++)if(!used[j]){temporary[i]=j;used[j]=true;visit(i+1);used[j]=false;}};
 visit(0);return P;
}
function transpositions(r){
 const out=[];for(let i=0;i<r;i++)for(let j=i+1;j<r;j++){const a=id(r);[a[i],a[j]]=[a[j],a[i]];out.push(a);}
 return out;
}
let wireComparisons=0, heatMoments=0, fibers=0, repairs=0, reroot=0;
for(let r=2;r<=6;r++){
 const P=permutations(r), idx=new Map(P.map((a,i)=>[key(a),i])), L=transpositions(r);
 const gamma=id(r).map(i=>(i+1)%r), gammaI=inv(gamma);
 const ends=P.map(a=>idx.get(key(c(inv(a),c(gammaI,c(a,gamma))))));
 const counts=new Map();
 for(const x of ends)counts.set(x,(counts.get(x)??0)+1);
 ck([...counts.values()].every(s=>s===r),"each sewn endpoint fiber has exactly centralizer size");
 fibers+=counts.size;
 let f=Array(P.length).fill(0n);f[0]=1n;
 for(let h=0;h<=14;h++){
   const mom=ends.reduce((s,x)=>s+f[x],0n);
   const hook=id(r).reduce((s,k)=>s+BigInt(r*(r-1-2*k)/2)**BigInt(h),0n);
   ck(mom===hook,"exact sewn transposition heat coefficient vs hook spectrum");
   const next=Array(P.length).fill(0n);
   for(let i=0;i<P.length;i++)for(const a of L)next[idx.get(key(c(P[i],a)))]+=f[i];
   f=next;heatMoments++;
 }
 // Wire singleton gate in every relative distance-one case (nonidentity wires).
 for(const a of P)for(const b of P){
    const rel=c(b,inv(a));
    if(r-cycles(rel)===1&&!eq(a,id(r))&&!eq(b,id(r))){
       ck(rel.some((x,i)=>x===i&&b[i]!==i),"at least one forced singleton collision");
       wireComparisons++;
    }
 }
 if(r<=4){
   for(let k=1;k<=4;k++)for(const start of P){
    const path=[start];
    function make(j){
      if(j===k){
       if(!eq(path[k],c(gammaI,c(path[0],gamma))))return;
       for(let s=0;s<k;s++){
        const rotated=path.slice(s,k).concat(path.slice(0,s+1).map(a=>c(gammaI,c(a,gamma))));
        ck(eq(rotated[k],c(gammaI,c(rotated[0],gamma))),"twisted path reroot retains true seam");
        for(let l=0;l<k;l++)ck(ham(rotated[l],rotated[l+1])===2,"every reroot edge remains one transposition");
        reroot++;
       }
       return;
      }
      for(const a of L){path.push(c(path[j],a));make(j+1);path.pop();}
    }
    make(0);
   }
 }
 if(r===6)for(const a of P)for(const s of [1,2,3])for(let b=0;b<r/s;b++){
    const q=r/s,unused=new Set(id(r)),target=[],bad=[];
    for(let i=0;i<r;i++){
      if(mod(a[i]-i,q)===b){target[i]=a[i];unused.delete(a[i]);}
      else bad.push(i);
    }
    for(const i of bad){
      const x=[...unused].find(y=>mod(y-i,q)===b);
      ck(x!==undefined,"exact template repair with same count of unused class targets");
      target[i]=x;unused.delete(x);
    }
    ck(ham(a,target)===bad.length,"exact row repairs, no additional moved rows");
    const u=c(inv(a),c(gammaI,c(a,gamma)));
    ck(u.reduce((s,x,i)=>s+(mod(x-i,q)!==0),0)<=2*bad.length,
       "soft starting permutation implies commutator cross-class deficit");
    repairs++;
 }
}
let graphChecks=0;
const r=6,L=transpositions(r);
for(const s of [1,2,3])for(let h=1;h<=4;h++){
 let e=0,words=0;
 function visit(j,p,deg){
   if(j===h){
     let isolated=0;
     for(let v=0;v<r;v++)if(deg[v]===1&&deg[p[v]]===1&&p[p[v]]===v&&p[v]!==v&&mod(p[v]-v,r/s)!==0)isolated++;
     ck(isolated<=p.reduce((s1,v,i)=>s1+(mod(v-i,r/s)!==0),0),"isolated edges force cross-class movement");
     words++;e+=isolated;return;
   }
   for(const a of L){
     const d=deg.slice();for(let i=0;i<r;i++)if(a[i]!==i)d[i]++;
     visit(j+1,c(p,a),d);
   }
 }
 visit(0,id(r),Array(r).fill(0));
 const choose2=n=>n*(n-1)/2;
 const cross=choose2(r)-(r/s)*choose2(s), avoid=choose2(r-2);
 ck(BigInt(e)===2n*BigInt(h)*BigInt(cross)*BigInt(avoid)**BigInt(h-1),"isolated-edge expectation, pure integer finite relation");
 graphChecks+=words;
}
console.log("PASS exact group wire gates",wireComparisons,"heat moments",heatMoments,"closure fibers",fibers,"twisted reroots",reroot);
console.log("PASS coset repairs",repairs,"isolated-edge cross-class controls",graphChecks);
