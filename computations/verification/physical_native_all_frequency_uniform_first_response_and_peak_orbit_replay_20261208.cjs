// Exact ordinary native Fourier orbit scores; arithmetic only, not a quantum trace.
const D=4000n,f=new Map(),key=(k,l)=>k+","+l,add=(k,l,re,im=0)=>{let t=f.get(key(k,l))??[0n,0n];f.set(key(k,l),[t[0]+BigInt(re),t[1]+BigInt(im)]);};
add(7,0,2000);add(-7,0,2000);add(0,0,-400);
for(const [k,r] of [[0,4],[1,2],[-1,2],[7,-2],[-7,-2],[8,-1],[-8,-1],[6,-1],[-6,-1]]){add(k,0,100*r);add(k+1,0,0,-5*r);add(k-1,0,0,5*r);for(const l of [-1,1])add(k,l,-3*r*((-1)**k),-4*l*r*((-1)**k));}
const b=new Map([...f].map(([idx,c])=>{let [k,l]=idx.split(",").map(Number),q=BigInt(2*k*k-l*l);return [idx,c.map(z=>z*q)]}).filter(e=>e[1].some(z=>z!==0n)));
const vals=[...b].map(([ki,c])=>[ki.split(",").map(Number),c]);
const trans=(v,t)=>{let [u,w]=v;for(let l=0;l<Math.abs(t);l++)[u,w]=t>0?[3*u+2*w,4*u+3*w]:[3*u-2*w,-4*u+3*w];return [u,w];};

let groups=[],seen=new Set();for(const [v,c] of vals){if(seen.has(v+""))continue;let list=[];for(let j=-3;j<=3;j++){let w=trans(v,j);if(b.has(w+"")){list.push(w);seen.add(w+"")}}
let w=list.reduce((s,x)=>b.get(x+"").map((a,i)=>s[i]+a),[0n,0n]);groups.push({members:list,z:w.map(String),sumSq:w.reduce((s,x)=>s+x*x,0n).toString()})}
groups.sort((g,h)=>Number(BigInt(h.sumSq)-BigInt(g.sumSq)));if(groups.length!==30||groups.filter(g=>g.sumSq==="31116960000").length!==2||groups.filter(g=>g.sumSq==="165478400").length!==2)throw Error("ranking"); if(groups.filter(g=>g.sumSq==="31116960000").some(g=>g.members.length!==1||Math.abs(g.members[0][0])!==7||g.members[0][1]!==0))throw Error("wrong maximizing orbit"); if(groups.filter(g=>g.sumSq==="165478400").some(g=>g.members.length!==1||Math.abs(g.members[0][0])!==8||g.members[0][1]!==0))throw Error("wrong second orbit"); if(Math.min(...groups.map(x=>Number(x.sumSq)))!==144)throw Error("minimum active orbit"); const total=groups.reduce((z,g)=>z+BigInt(g.sumSq),0n);if(total!==62677248488n)throw Error("variance"); console.log({orbits:groups.length,top:groups.slice(0,6),sum_sq_num:total.toString(), denominator_sq:(D*D).toString()});
