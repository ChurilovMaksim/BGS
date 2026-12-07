// Physical third cumulant: node, exact Gaussian-integer arithmetic.
const D=4000n,f=new Map(),key=(k,l)=>k+","+l,add=(k,l,re,im=0)=>{let t=f.get(key(k,l))??[0n,0n];f.set(key(k,l),[t[0]+BigInt(re),t[1]+BigInt(im)]);};
add(7,0,2000);add(-7,0,2000);add(0,0,-400);
for(const [k,r] of [[0,4],[1,2],[-1,2],[7,-2],[-7,-2],[8,-1],[-8,-1],[6,-1],[-6,-1]]){add(k,0,100*r);add(k+1,0,0,-5*r);add(k-1,0,0,5*r);for(const l of [-1,1])add(k,l,-3*r*((-1)**k),-4*l*r*((-1)**k));}
const b=new Map([...f].map(([idx,c])=>{let [k,l]=idx.split(",").map(Number),q=BigInt(2*k*k-l*l);return [idx,c.map(z=>z*q)]}).filter(e=>e[1].some(z=>z!==0n)));
const vals=[...b].map(([ki,c])=>[ki.split(",").map(Number),c]);
const trans=(v,t)=>{let [u,w]=v;for(let l=0;l<Math.abs(t);l++)[u,w]=t>0?[3*u+2*w,4*u+3*w]:[3*u-2*w,-4*u+3*w];return [u,w];};
const mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]];let result=[0n,0n],n=0,blocks=[];
for(let i=-8;i<=8;i++)for(let j=-8;j<=8;j++){let r=[0n,0n],hits=0;for(const [v1,c1] of vals)for(const [v2,c2] of vals){const [x,y]=trans(v1,i),[p,q]=trans(v2,j),c0=b.get(key(-x-p,-y-q));if(c0){const z=mul(c0,mul(c1,c2));r=r.map((a,k)=>a+z[k]);hits++;}}if(hits){blocks.push([i,j,r[0].toString(),hits]);n+=hits;result=result.map((z,k)=>z+r[k]);}}
if(result[0]!==-17330214796800n||result[1]!==0n||n!==630)throw Error("regression failed");
console.log({result:result.map(String),n,blocks,den:(D**3n).toString()});
// Completeness: the two left eigencovectors of S^T evaluate up to common scale as sqrt(2) k ± l.
// On finite support nonzero v they have absolute value ≥sqrt(2)−1 and ≤9 sqrt(2)+1.
// For sorted triple times t0≤t1≤t2 the growing projection bounds λ^(t2−t1) by 2(9sqrt(2)+1)/(sqrt(2)−1)<67.
// The shrinking projection similarly bounds λ^(t1−t0). Thus each gap ≤2, and both signed lags relative to the distinguished time 0 lie in [−4,4], covered with slack.
