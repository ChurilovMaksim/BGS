"use strict";
// All exceptional early admissible s. Exact modular coefficient and primitive-root certificates.
const finite = function finitePellCubic() {
 const R={0:4,1:2,7:-2,8:-1,6:-1};for(let k of [1,6,7,8])R[-k]=R[k];
 const mp=new Map();
 function put(x,y,a,b){const k=x+','+y, v=mp.get(k)??[0n,0n];mp.set(k,[v[0]+BigInt(a),v[1]+BigInt(b)]);}
 put(0,7,2000,0);put(0,-7,2000,0);put(0,0,-400,0);
 for(let [iy,r] of Object.entries(R)){let y=+iy;put(0,y,r*100,0);put(0,y+1,0,-r*5);put(0,y-1,0,r*5);for(let l of [-1,1]){let t=r*(Math.abs(y)%2?-1:1);put(l,y,-3*t,-4*l*t);}}
 for(let [k,v] of mp)if(v.every(x=>x===0n))mp.delete(k);
 const B=(x,y,j)=> {for(;j>0;j--)[x,y]=[3n*x+4n*y,2n*x+3n*y];for(;j<0;j++)[x,y]=[3n*x-4n*y,-2n*x+3n*y];return [x,y];}
 const all=[];for(let [k,v] of mp){all.push([k.split(',').map(BigInt),v]);}
 const mult=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]];
 const out=[];
 function certificate(N,ph){
   const order=4n*N;function isPrime(x){if(x<2n)return false;for(let i=2n;i*i<=x;i++)if(x%i===0n)return false;return true;}
   function mp(a,b,M){let r=1n;for(;b;b>>=1n,a=a*a%M)if(b&1n)r=r*a%M;return r;}
   let prime=order+1n;while(!isPrime(prime))prime+=order;
   let nn=order, pf=[];for(let i=2n;i*i<=nn;i++)if(nn%i===0n){pf.push(i);while(nn%i===0n)nn/=i;}if(nn>1n)pf.push(nn);
   let g=0n;for(let z=2n;z<prime;z++){let cand=mp(z,(prime-1n)/order,prime);if(pf.every(p=>mp(cand,order/p,prime)!==1n)){g=cand;break;}}
   let val=0n;for(let [n,[a,b]] of ph){val+=a*mp(g,2n*n,prime)+b*mp(g,2n*n+N,prime);}
   val=(val%prime+prime)%prime;
   if(!val)throw Error('No certificate for tiny s');
   return [prime,g,val].map(String);
 }
 let N=1n,K=0n;
 for(let s=1;s<=23;s++){
   [N,K]=[N+2n*K,N+K]; if(s<5||s%2===0)continue;
   const mod=(a,M)=>(a%M+M)%M;
   const reduced=new Map(all.map(([v,c])=>[mod(v[0],N)+','+mod(v[1],N),[v,c]])), phase=new Map();
   const bv=Array.from({length:s},(_,j)=>all.map(([v,c])=>[B(...v,j).map(x=>mod(x,2n*N)),c]));
   let count=0;
   for(let a=0;a<s;a++)for(let b=0;b<s;b++)for(let [[x,y],ca] of bv[a])for(let [[z,w],cb] of bv[b]){
     const v0=reduced.get(mod(-x-z,N)+','+mod(-y-w,N));if(!v0)continue;const [[i,j],c0]=v0;
     let pp=i*y-j*x+(i+x)*w-(j+y)*z, vx=(i+x+z)/N,vy=(j+y+w)/N;
     if(mod(vx*vy,2n))pp+=N;
     pp=mod(pp,2n*N); const cc=mult(c0,mult(ca,cb)); let old=phase.get(pp)??[0n,0n];phase.set(pp,[old[0]+cc[0],old[1]+cc[1]]);
     count++;
   }
   const abs=x=>x<0n?-x:x;let mass=0n;for(let [p,v] of phase)if(p!==0n)mass+=abs(v[0])+abs(v[1]);let center=phase.get(0n)??[0n,0n];
   let cert=s<=9?certificate(N,phase):null;
   out.push({s,N:String(N),count,phase0:center.map(String),otherL1:String(mass),buckets:phase.size,cert,negative:center[1]===0n&&center[0]+mass<0n});
 }
 return out;
};
const result=finite();
const expected=[['821','32','5'],['1913','9','53'],['5573','2','1039']];
if(result.length!==10)throw Error('wrong finite coverage');
const count=[1110,678,634,630,630,630,630,630,630,630];
for(let i=0;i<result.length;i++){
 if(result[i].s!==5+2*i || result[i].count!==count[i])throw Error('wrong modular triple count');
 if(i<3 && String(result[i].cert)!==String(expected[i]))throw Error('wrong primitive root certificate');
 if(i>=3 && (!result[i].negative || result[i].phase0.join()!=='-873600000,0' || result[i].otherL1!=='60307200'))throw Error('wrong sign bound');
}
console.log(result);
