const p=41, rr=b=>({0:4,1:2,6:-1,7:-2,8:-1}[Math.abs(b)]??0),md=x=>((x%p)+p)%p,H=[1,37,16,18,10],PH=new Set([...H,...H.map(x=>p-x)]);
const inv=Array.from({length:p},(_,x)=>[...Array(p).keys()].find(y=>md(x*y)===1)??0);
const g=x=>Math.min(...H.map(y=>md(x*y))), ag=x=>Math.min(...[...PH].map(y=>md(x*y))), check=(x,s)=>{if(!x)throw Error(s);};
const cats=[];for(let l=-1;l<=1;l++)for(let b=-9;b<=9;b++){const x=l?-3*rr(b):2000*+(Math.abs(b)===7)+100*rr(b)-400*+(b===0);const y=l?-4*l*rr(b):5*(rr(b+1)-rr(b-1));if(x||y)cats.push({x,y,C:l*l-2*b*b,u:md(l+17*b),top:l===0&&Math.abs(b)===7});}
const Q=(a,b=1n)=>[BigInt(a),BigInt(b)], add=(x,y)=>[x[0]*y[1]+x[1]*y[0],x[1]*y[1]], mul=(x,y)=>[x[0]*y[0],x[1]*y[1]], div=(x,y)=>[x[0]*y[1],x[1]*y[0]], neg=x=>[-x[0],x[1]], lt=(a,b)=>a[0]*b[1]<b[0]*a[1],v=x=>Number(x[0])/Number(x[1]);
const D=Q(41,5),kap=Q(5646612,10n**8n),pi=Q(22,7),w2=mul(Q(45n*45n,10000n),mul(D,kap));
const L=Array.from({length:200},(_,j)=>BigInt(j+1)).reduce((x,y)=>x*y), clean=new Set;let a=0;
for(let R=1;R<p;R++){
 const top=Array.from({length:38},(_,i)=>i+2).filter(z=>md(-98*z-R*(z-1)**2)===0);
 if(!top.length||PH.has(top[0])||cats.some(w=>!w.top&&md(4*R+w.C)===0))continue;
 const G=new Set(top.flatMap(z=>[g(37*inv[z-1]),g(-37*inv[z-1])]));check(G.size===4,"active cosets");clean.add(R);
 let ms={};for(const w of cats)if(!w.top)for(let z=2;z<p;z++)if(z!==40&&md(w.C*z-R*(z-1)**2)===0){const P=g(w.u*inv[z-1]);if(!G.has(P))continue;const i=[w.C,z,P].join(",");const q=ms[i]??[0,0];q[0]+=w.x;q[1]+=w.y;ms[i]=q;}
 for(const [x,y] of Object.values(ms))a+=x*x+y*y;
}
check(a===457228&&clean.size===14&&!clean.has(14),"E matched mass");
for(const unit of [29,12]){const k=md(unit*(-98));let B=0n;for(const R of clean){const r=md(unit*R);const Y=Array.from({length:41},(_,j)=>j).filter(y=>md(k*y*y+k*y-r)===0),G=new Set(Y.map(ag));check(G.size===2,"Born active groups");const cnt={};for(let h=-200;h<=200;h++)if(h){let roots=Array.from({length:41},(_,y)=>y).filter(y=>md(k*y*y+(h+k)*y-r)===0);if(roots.length!==2)continue;for(let y of roots){const u=ag(y);if(G.has(u))cnt[u]=(cnt[u]??0n)+L/BigInt(h);}}for(const x of Object.values(cnt))B+=x*x;}
 const m=Q(B,L*L);check(lt(Q(145,10),m),"restricted Gram mass");const energyQ=div(mul(mul(w2,w2),mul(Q(2),m)),mul(mul(Q(4),mul(pi,pi)),mul(D,Q(41))));
 const energyE=div(mul(kap,Q(a)),Q(41*4000*4000));
 const lower=add(add(energyQ,energyE),neg(Q(225,1000000000)));
 check(lt(Q(580,10000000),lower),"combined active norm lower");
 console.log({unit,k,clean:clean.size,a,MNumeratorCount:String(m[0]).length, M:Number(m[0]*1000000000n/m[1])/1e9,matchedELower:v(energyE),matchedQLower:Number(energyQ[0]*10n**15n/energyQ[1])/1e15,combinedActiveLower:Number(lower[0]*10n**15n/lower[1])/1e15});
}