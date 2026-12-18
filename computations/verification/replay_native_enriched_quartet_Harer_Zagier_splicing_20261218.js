"use strict";
// Standalone integer replay: labeled Harer-Zagier central cycles, group splice,
// and paired-cut Hamming identity across an actual wrap. No native operator.
const check = (ok,description) => { if (!ok) throw Error(description); };
const mod = (value,modulus) => (value%modulus+modulus)%modulus;
function dfac(n) { let x=1n; for(let i=n;i>0;i-=2)x*=BigInt(i); return x; }
function cyclicSize(n,successor) {
  const seen=new Set(); let i=0;
  while(!seen.has(i)){seen.add(i);i=successor(i);}
  check(i===0 && seen.size<=n,"not a well-formed cycle");
  return seen.size;
}
function enumerate(x,mate,visit){
  if(!x.length){visit([...mate]);return;}
  for(let i=1;i<x.length;i++){
    const a=x[0],b=x[i];mate[a]=b;mate[b]=a;
    enumerate(x.filter((_,j)=>j!==0&&j!==i),mate,visit);
  }
}
const count=[];
for (const n of [4,8,12]) {
  const k=n+8; let checked=0,winners=0,moved=0,hammingTotal=0;
  enumerate(Array.from({length:n},(_,i)=>i),[],central=>{
    checked++;
    if(cyclicSize(n,i=>(central[i]+1)%n)!==n)return;
    winners++;
    const pi=[2,3,0,1,...central.map(j=>j+4),k-2,k-1,k-4,k-3];
    const beta=i=>(pi[i]+1)%k;
    check(cyclicSize(k,beta)===k,"three local group cycles did not splice to one");
    const cuts=Array.from({length:k},(_,i)=>9+97*i+mod(i*i+7*i,11));
    const m=99*k+113,start=m-11;
    const delta=Array(k).fill(0);
    for(let i=0;i<k;i++)if(i<pi[i]){
      const r=(i+1)%k,s=(pi[i]+1)%k,d=mod(i+winners,11)-5;
      delta[r]=d;delta[s]=d;
    }
    function make(x,at){
      const offset=[],f=[],inv=[];
      for(let i=0,count=0;count<k;count++,i=beta(i)){
        const q=x[i],len=i+1<k?x[i+1]-q:m+x[0]-q;
        offset[i]=mod(at-q,m);
        for(let r=0;r<len;r++){const a=mod(q+r,m),b=mod(at+r,m);f[a]=b;inv[b]=a;}
        at+=len;
      }
      return {offset,f,inv};
    }
    const a=make(cuts,start),b=make(cuts.map((z,i)=>z+delta[i]),start+delta[0]);
    const h=a.f.filter((v,i)=>v!==b.f[i]).length;
    check(h===delta.reduce((s,d)=>s+Math.abs(d),0)&&h%2===0,"forward paired displacement count");
    check(a.offset.every((d,i)=>d===b.offset[i]),"paired cut shifts changed an offset");
    check(h===a.inv.filter((v,i)=>v!==b.inv[i]).length,"inverse Hamming identity");
    if(h>0)moved++;
    hammingTotal+=h;
  });
  check(BigInt(winners)===dfac(n-1)/BigInt(n/2+1),"Harer-Zagier maximal-genus count");
  check(moved===winners&&hammingTotal>0,"nonvacuous wrapped Hamming check");
  count.push({central:n,totalLabeledPairings:checked,fusedOneCycles:winners,nonzeroHamming:moved,hammingTotal});
}
console.log("PASS exact labeled central pairings, consecutive-group splice, and forward/inverse physical paired cuts",JSON.stringify(count));
