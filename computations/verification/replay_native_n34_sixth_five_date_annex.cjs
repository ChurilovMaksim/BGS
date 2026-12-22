#!/usr/bin/env node
'use strict';
// Exact n=34 unweighted five-date coefficient certificate.
// The only earlier inputs are the public TRACE-1008 three/four formulas.

const unbalancedDouble = (() => {
const ck=(b,s)=>{if(!b)throw Error(s)};
const p0=41, md=x=>(x%p0+p0)%p0, iv=Array.from({length:p0},(_,x)=>{
 if(!x)return 0;for(let i=1;i<p0;i++)if(md(i*x)===1)return i;throw Error("inverse");
});
const abs=n=>n<0n?-n:n,gcd=(a,b)=>{a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a;};
const Q=(a,b=1)=>{a=BigInt(a);b=BigInt(b);ck(b>0n,"positive denominator");let g=gcd(a,b);return [a/g,b/g]};
const add=(a,b)=>Q(a[0]*b[1]+a[1]*b[0],a[1]*b[1]),mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),
  lt=(a,b)=>a[0]*b[1]<b[0]*a[1],prod=xs=>xs.reduce(mul,Q(1)),sq=a=>mul(a,a),
  rat=a=>Number(a[0]*10n**41n/a[1])/1e41;
const isq=n=>{if(n<2n)return n;let x=1n<<BigInt((n.toString(2).length+1)>>1);for(;;){let y=(x+n/x)>>1n;if(y>=x)return x;x=y}};
const scale=10n**6n,den=4000n*scale, R4=k=>({0:4,1:2,6:-1,7:-2,8:-1})[Math.abs(k)]??0;
let tags=[],rawN=0,oppMass=0n;
for(let a=-1;a<=1;a++)for(let b=-9;b<=9;b++){
 let t=R4(b),re=a?-3*t:2000*(Math.abs(b)===7)+100*t-400*(b===0),im=a?-4*a*t:5*(R4(b+1)-R4(b-1));
 if(!re&&!im)continue;
 rawN++;oppMass+=BigInt(re*re+im*im);
 let n=BigInt(re*re+im*im)*scale**2n,h=isq(n),weight=h+(h*h<n?1n:0n),x=a,y=b,q=md(a*a-2*b*b);
 for(let j=0;j<5;j++){
  let X=md(x+17*y),Y=md(x-17*y);
  ck(X&&Y&&md(X*Y)===q,"split units");
  tags.push({X,Y,q,slope:md(Y*iv[X]),weight});
  [x,y]=[md(3*x+4*y),md(2*x+3*y)];
 }
}
ck(rawN===32&&oppMass===6603300n&&tags.length===160,"native raw rails");
ck(new Set(tags.map(x=>x.X+":"+x.Y)).size===150,"distinct split values");

const raw=[];for(let a=-1;a<=1;a++)for(let b=-9;b<=9;b++){
 const t=R4(b),re=a?-3*t:2000*(Math.abs(b)===7)+100*t-400*(b===0),im=a?-4*a*t:5*(R4(b+1)-R4(b-1));
 if(re||im){let n=BigInt(re*re+im*im)*scale**2n,h=isq(n);raw.push({a,b,w:h+(h*h<n?1n:0n)});}
}
const IX=(a,b)=>p0*md(a)+md(b), NN=p0*p0;
let Sw=Array(NN).fill(0n), Dw=Array(NN).fill(0n), Dn=new Set(), Dt=0, axis=0;
for(let t of tags)Sw[IX(t.X,t.Y)]+=t.weight;
for(let u of raw)for(let v of raw){
 let x=u.a+v.a,y=u.b+v.b;if(!x&&!y)continue;Dt++;
 for(let r=0;r<5;r++){
  let X=md(x+17*y),Y=md(x-17*y);ck(X||Y,"nonopposite double mod p nonzero");
  if(!X||!Y)axis++;
  Dw[IX(X,Y)]+=u.w*v.w;Dn.add(IX(X,Y));
  [x,y]=[md(3*x+4*y),md(2*x+3*y)];
 }
}
ck(Dt===992&&Dw[0]===0n,"actual nonopposite double tags");
const conv=(A,B,power=1)=>{
 const out=Array(p0**power).fill(0n),sa=A.map((v,k)=>[v,k]).filter(([v])=>v>0n),sb=B.map((v,k)=>[v,k]).filter(([v])=>v>0n);
 for(let [u,i] of sa)for(let [v,j] of sb){
    let k=power===1?md(i+j):IX(Math.floor(i/p0)+Math.floor(j/p0),i%p0+j%p0);
    out[k]+=u*v;
 }
 return out;
};
const SS=conv(Sw,Sw,2),SSSS=conv(SS,SS,2);let wAll=0n,wPar=0n;
for(let i=0;i<NN;i++)wAll+=Dw[i]*SSSS[IX(-Math.floor(i/p0),-(i%p0))];
let largest=[];
for(let a=1;a<p0;a++){
 let v=Array.from({length:p0},(_,t)=>Sw[IX(t,a*t)]),v2=conv(v,v),v4=conv(v2,v2),w=0n;
 for(let t=1;t<p0;t++)w+=Dw[IX(t,a*t)]*v4[md(-t)];
 wPar+=w;largest.push([a,rat(Q(w,den**6n))]);
}
ck(wPar<=wAll,"parallel inclusion");

ck(Dn.size===630&&axis===80,"native doubled tag size and axes");
const D6=den**6n, Wpar=Q(wPar,D6), Wnp=Q(wAll-wPar,D6);
ck(lt(Q(wAll,D6),Q(14782059,1000000))&&lt(Wpar,Q(494754,1000000))&&lt(Wnp,Q(14287306,1000000)),"literal weighted ledger");
const p=41n,N=p**34n,R=p**33n,H=10n**80n,k=H**2n/(42000n*N*N),P=p**16n;
const ceil=(a,b)=>(a+b-1n)/b;
function affine(L,P){ck(lt(L,Q(P)),"short high intervals");return add(add(sq(L),Q(p*P*61n**2n)),mul(Q(16n*p*61n),L));}
const Cnp=mul(Q(k*k),affine(add(Q(k,P),Q(4)),P));
const Cnear=[];
for(let ell=1n;ell<=3n;ell++){
 let PP=p**(16n-ell),K=ceil(k,p**ell),L=add(Q(K,PP),Q(4));
 ck(K<p**(33n-2n*ell),"unique target under rescaled modulus");
 Cnear.push(mul(Q(2n*p**(ell+3n)*K*K),affine(L,PP)));
}
const J=add(Q(1),Q(k,p**3n)),Cdeep=prod([Q(k),J,add(mul(Q(2),J),mul(Q(2n*k,R),Q(2n*p**17n+1081n*k)))]);
const Cp=Cnear.reduce(add,Cdeep),b6=Q(N**6n,H**6n),N3=Q(k**3n);
ck(lt(Cnp,mul(Q(1255,10n**9n),N3))&&lt(Cp,mul(Q(4321958,10n**9n),N3)),"strict physical time counts");
const bound=prod([b6,Q(64,24), add(mul(Wpar,Cp),mul(Wnp,Cnp))]);
ck(lt(bound,Q(7761,10n**20n)),"literal total nonopposite doubled date");
ck(lt(add(bound,Q(1887,10n**19n)),Q(2664,10n**19n)),"all unpaired exactly-five types");
const norm=a=>rat(mul(a,Q(1n,k**3n)));
return {exact:bound,Dt,distinctD:Dn.size,axis,W_np:rat(Wnp),W_parallel:rat(Wpar),
 C_np:norm(Cnp),C_parallel_depth_1_2_3:Cnear.map(norm),C_parallel_deep:norm(Cdeep),C_parallel:norm(Cp),bound:rat(bound)};
})();

const balancedNoOpposite = (() => {
const ck=(b,s)=>{if(!b)throw Error(s)};
const p0=41, md=x=>(x%p0+p0)%p0, iv=Array.from({length:p0},(_,x)=>{
 if(!x)return 0;for(let i=1;i<p0;i++)if(md(i*x)===1)return i;throw Error("inverse");
});
const abs=n=>n<0n?-n:n,gcd=(a,b)=>{a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a;};
const Q=(a,b=1)=>{a=BigInt(a);b=BigInt(b);ck(b>0n,"positive denominator");let g=gcd(a,b);return [a/g,b/g]};
const add=(a,b)=>Q(a[0]*b[1]+a[1]*b[0],a[1]*b[1]),mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),
  lt=(a,b)=>a[0]*b[1]<b[0]*a[1],prod=xs=>xs.reduce(mul,Q(1)),sq=a=>mul(a,a),
  rat=a=>Number(a[0]*10n**41n/a[1])/1e41;
const isq=n=>{if(n<2n)return n;let x=1n<<BigInt((n.toString(2).length+1)>>1);for(;;){let y=(x+n/x)>>1n;if(y>=x)return x;x=y}};
const scale=10n**6n,den=4000n*scale, R4=k=>({0:4,1:2,6:-1,7:-2,8:-1})[Math.abs(k)]??0;
let tags=[],rawN=0,oppMass=0n;
for(let a=-1;a<=1;a++)for(let b=-9;b<=9;b++){
 let t=R4(b),re=a?-3*t:2000*(Math.abs(b)===7)+100*t-400*(b===0),im=a?-4*a*t:5*(R4(b+1)-R4(b-1));
 if(!re&&!im)continue;
 rawN++;oppMass+=BigInt(re*re+im*im);
 let n=BigInt(re*re+im*im)*scale**2n,h=isq(n),weight=h+(h*h<n?1n:0n),x=a,y=b,q=md(a*a-2*b*b);
 for(let j=0;j<5;j++){
  let X=md(x+17*y),Y=md(x-17*y);
  ck(X&&Y&&md(X*Y)===q,"split units");
  tags.push({X,Y,q,slope:md(Y*iv[X]),weight});
  [x,y]=[md(3*x+4*y),md(2*x+3*y)];
 }
}
ck(rawN===32&&oppMass===6603300n&&tags.length===160,"native raw rails");
ck(new Set(tags.map(x=>x.X+":"+x.Y)).size===150,"distinct split values");
const neg=v=>({...v,X:md(-v.X),Y:md(-v.Y)}),
 opp=(u,v)=>md(u.X+v.X)===0&&md(u.Y+v.Y)===0;
let buckets=Array.from({length:p0*p0},()=>[]);
for(let u of tags)for(let v of tags)if(!opp(u,v))buckets[p0*md(u.X+v.X)+md(u.Y+v.Y)].push([u,v,u.weight*v.weight]);
function curv(u,v,g,h){ // u+v=g+h; test log of target g
 let y=md(v.X*iv[u.X]),z=md(g.X*iv[u.X]),P=md(u.q*y+v.q),Q=md((h.q-g.q)*y-P*(1+y)),
     Qy=md(h.q-g.q-u.q*(1+y)-P),fz=md(2*P*z+Q),fy=md(u.q*z*z+Qy*z+g.q*(1+2*y));
 ck(md(P*z*z+Q*z+g.q*y*(1+y))===0,"pair equation");
 if(!fz)return false;
 let zp=md(-fy*iv[fz]),zpp=md(-(-2*u.q*z+2*g.q+2*(2*u.q*z+Qy)*zp+2*P*zp*zp)*iv[fz]), D=md(y*zp*iv[z]);
 return !!md(D+y*y*zpp*iv[z]-D*D);
}
let seen=new Map(),count={4:0,3:0,1:0},weight={4:0n,3:0n,1:0n};
for(let bucket of buckets)for(let [u,v,w] of bucket)for(let [g,h,t] of bucket){
 if([u,v].some(a=>[g,h].some(b=>a.X===b.X&&a.Y===b.Y)))continue;
 const x=[u,v,neg(g),neg(h)],d=new Set(x.map(a=>a.slope)).size,key=x.map(a=>a.X+":"+a.Y).sort().join("|");
 let good=seen.get(key);
 if(good===undefined){good=false;
  for(let i=0;i<4&&!good;i++)for(let j=0;j<4&&!good;j++)if(i!==j){
   let [a,b]=[0,1,2,3].filter(s=>s!==i&&s!==j);
   good=curv(x[i],x[j],neg(x[a]),neg(x[b]))||curv(x[i],x[j],neg(x[b]),neg(x[a]));
  }
  seen.set(key,good);
 }
 ck((d===4||d===3)&&good||d===1&&!good,"all nonparallel rows good");
 count[d]++;weight[d]+=w*t;
}
ck(seen.size===15650&&count[4]===283440&&count[3]===177000&&count[1]===8880,"full residue census");
const WG=Q(weight[4]+weight[3],den**4n),WP=Q(weight[1],den**4n);
ck(lt(WG,Q(2883429,10**6))&&lt(WP,Q(17843,10**6)),"weighted tag caps");

const fac=[1,1,2,6,24,120,720],letter="ABCDX",tar=[1,1,1,1,2];
function allB(v,fn,i=0,w=[]){if(i===v.length){fn(w.slice());return;}
 for(let j=0;j<=v[i];j++){w.push(j);allB(v,fn,i+1,w);w.pop();}}
function words(v,fn,w=""){if(!v.some(Boolean)){fn(w);return;}
 for(let i=0;i<v.length;i++)if(v[i]){v[i]--;words(v,fn,w+letter[i]);v[i]++;}}
const adjacent=[],crossed=[];
for(let gap=0;gap<5;gap++){
 let c="ABCD".slice(0,gap)+"X"+"ABCD".slice(gap),adj={},cross={};
 allB(tar,b=>{
  let a=tar.map((v,i)=>v-b[i]),l=a.reduce((x,y)=>x+y), nu=1440*(l%2?-1:1)/(fac[l]*b.reduce((x,v)=>x*fac[v],1));
  ck(Number.isInteger(nu),"integer scaled coefficient");
  let suff=[...c].map(j=>j.repeat(b[letter.indexOf(j)])).join("");
  words(a.slice(),pref=>{
   let w=pref+suff,i=w.indexOf("A"),ord=(w.slice(i)+w.slice(0,i)).replaceAll("X","");
   let inside=w.slice(w.indexOf("X")+1,w.lastIndexOf("X"));
   if(!inside.length||inside.length===4){adj[ord]=(adj[ord]??0)+2*nu;return;}
   let inc=[...inside].sort().join(""), exc=[..."ABCD"].filter(x=>!inc.includes(x)).join("");
   // Both actual paired orientations share the raw |c|^2 and give complementary subsets.
   for(let k of [inc,exc]) {let key=ord+":"+k;cross[key]=(cross[key]??0)+nu;}
  });
 });
 let l1=z=>Object.values(z).reduce((s,v)=>s+Math.abs(v),0);
 adjacent.push(l1(adj));crossed.push(l1(cross));
}
ck(JSON.stringify(adjacent)===JSON.stringify([2880,6240,6480,6240,2880]),"adjacent word masses");
ck(JSON.stringify(crossed)===JSON.stringify([11280,12720,12960,12720,11280]),"crossed word masses");
ck(Q(crossed.reduce((x,y)=>x+y),720)[0]===254n&&Q(crossed.reduce((x,y)=>x+y),720)[1]===3n,"sum crossed factor");

const p=41n,N=p**34n,R=p**33n,P=p**16n,S=P*P,H=10n**80n,k=H*H/(42000n*N*N),m=5n*k;
ck(m<5n*S,"literal interval below coarse period");
let L=add(Q(2n*k,P),Q(4)),good=mul(Q(k),add(add(sq(L),Q(p*P*61n**2n)),mul(Q(16n*p*61n),L)));
let par=prod([Q(2n*k*k),add(add(Q(1),Q(641n*k,S)),Q(1n,P))]);
let C=mul(Q(1,24),add(mul(good,WG),mul(par,WP)));
let B=prod([Q(10n*p**23n),add(Q(127),Q(m+4n,5n*R))]),oppS=Q(oppMass,2n*4000n**2n),beta6=Q(N**6n,H**6n);
let adj=prod([beta6,Q(9),Q(m),oppS,C]),cross=prod([beta6,Q(254,3),B,oppS,C]),total=add(adj,cross);
ck(lt(adj,Q(1865861,10n**22n))&&lt(cross,Q(1086,10n**24n))&&lt(total,Q(1866,10n**19n)),"strict literal contribution bounds");
return {exact:total,count,census:seen.size,wGood:rat(WG),wParallel:rat(WP),adjacent,crossed,
        adjacentBound:rat(adj),crossedBound:rat(cross),totalBound:rat(total)};
})();

const balancedOppositeResidual = (() => {
const ck=(b,s)=>{if(!b)throw Error(s)};
const p0=41, md=x=>(x%p0+p0)%p0, iv=Array.from({length:p0},(_,x)=>{
 if(!x)return 0;for(let i=1;i<p0;i++)if(md(i*x)===1)return i;throw Error("inverse");
});
const abs=n=>n<0n?-n:n,gcd=(a,b)=>{a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a;};
const Q=(a,b=1)=>{a=BigInt(a);b=BigInt(b);ck(b>0n,"positive denominator");let g=gcd(a,b);return [a/g,b/g]};
const add=(a,b)=>Q(a[0]*b[1]+a[1]*b[0],a[1]*b[1]),mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),
  lt=(a,b)=>a[0]*b[1]<b[0]*a[1],prod=xs=>xs.reduce(mul,Q(1)),sq=a=>mul(a,a),
  rat=a=>Number(a[0]*10n**41n/a[1])/1e41;
const isq=n=>{if(n<2n)return n;let x=1n<<BigInt((n.toString(2).length+1)>>1);for(;;){let y=(x+n/x)>>1n;if(y>=x)return x;x=y}};
const scale=10n**6n,den=4000n*scale, R4=k=>({0:4,1:2,6:-1,7:-2,8:-1})[Math.abs(k)]??0;
let tags=[],rawN=0,oppMass=0n;
for(let a=-1;a<=1;a++)for(let b=-9;b<=9;b++){
 let t=R4(b),re=a?-3*t:2000*(Math.abs(b)===7)+100*t-400*(b===0),im=a?-4*a*t:5*(R4(b+1)-R4(b-1));
 if(!re&&!im)continue;
 rawN++;oppMass+=BigInt(re*re+im*im);
 let n=BigInt(re*re+im*im)*scale**2n,h=isq(n),weight=h+(h*h<n?1n:0n),x=a,y=b,q=md(a*a-2*b*b);
 for(let j=0;j<5;j++){
  let X=md(x+17*y),Y=md(x-17*y);
  ck(X&&Y&&md(X*Y)===q,"split units");
  tags.push({X,Y,q,slope:md(Y*iv[X]),weight});
  [x,y]=[md(3*x+4*y),md(2*x+3*y)];
 }
}
ck(rawN===32&&oppMass===6603300n&&tags.length===160,"native raw rails");
ck(new Set(tags.map(x=>x.X+":"+x.Y)).size===150,"distinct split values");
const raw=[];for(let a=-1;a<=1;a++)for(let b=-9;b<=9;b++){
 const t=R4(b),re=a?-3*t:2000*(Math.abs(b)===7)+100*t-400*(b===0),im=a?-4*a*t:5*(R4(b+1)-R4(b-1));
 if(re||im)raw.push([a,b]);
}
const step=([x,y])=>[3*x+4*y,2*x+3*y],back=([x,y])=>[3*x-4*y,-2*x+3*y];
let aliases={0:0,1:0,"-1":0};
for(let u of raw)for(let v of raw){
 let x=u.slice();
 for(let j=0;j<5;j++){
  if(!md(x[0]-v[0])&&!md(x[1]-v[1])){
   let c=[[-1,back(u)],[0,u],[1,step(u)]].filter(([e,z])=>z.every((q,l)=>q===v[l])&&(e+5)%5===j);
   ck(c.length===1,"all literal raw aliases exhaust tag overlap");aliases[c[0][0]]++;
  }
  x=step(x);
 }
}
ck(aliases[0]===32&&aliases[1]===2&&aliases[-1]===2,"aliases by exact offset");
ck(new Set(raw.map(([u,v])=>u*u-2*v*v)).size===12&&new Set(tags.map(x=>x.q)).size===12,"exact norm classes");
const neg=v=>({...v,X:md(-v.X),Y:md(-v.Y)}),op=(a,b)=>!md(a.X+b.X)&&!md(a.Y+b.Y);
const buckets=Array.from({length:p0*p0},()=>[]);
for(let u of tags)for(let v of tags)buckets[p0*md(u.X+v.X)+md(u.Y+v.Y)].push([u,v,u.weight*v.weight]);
let count={},W={};
for(let bucket of buckets)for(let [u,v,w] of bucket)for(let [g,h,t] of bucket){
 let x=[u,v,neg(g),neg(h)],pair=[1,2,3].find(i=>op(x[0],x[i])&&op(...x.filter((_,j)=>j!==0&&j!==i)));
 if(pair===undefined)continue;
 let slopes=new Set(x.map(a=>a.slope)).size,norms=new Set(x.map(a=>a.q)).size;
 ck((slopes===1||slopes===2)&&(norms===1||norms===2),"pairable residue shapes");
 let key=(slopes===1?"parallel":"mixed")+(norms===1?"Eq":"Uneq");
 count[key]=(count[key]??0)+1;W[key]=(W[key]??0n)+w*t;
 ck(x.some((v,i)=>i!==0&&i!==pair&&!op(x[0],v)),"primitive source partition");
}
ck(count.parallelEq===900&&count.parallelUneq===5880&&count.mixedEq===9000&&count.mixedUneq===80520,"pairable tagged census");
let Weq=Q(W.parallelEq,den**4n),Wune=Q(W.parallelUneq,den**4n);
ck(lt(Weq,Q(1230403,1000000))&&lt(Wune,Q(93318,1000000)),"paired-residue weights");
const p=41n,N=p**34n,R=p**33n,H=10n**80n,k=H**2n/(42000n*N*N),m=5n*k;
ck(k+1n<p**30n,"shallow actual first-root shift cannot recur within cut");
let Ceq=prod([Q(4n*(k+1n),R),Q(681n*k*k+k*p**17n)]);
let Cdeep=add(Q(2n*k*(p**3n+k),p**3n),prod([Q(2n*k,R),Q(561n*k*k+k*p**17n)]));
let Cs=[];for(let s=1;s<=3;s++){
 let P=p**BigInt(Math.floor((33-s)/2)),L=add(Q(2n*k,P),Q(4)),M=2n*p**BigInt(s+1);
 ck(lt(L,Q(P)),"short high intervals");
 Cs.push(mul(Q(k),add(add(mul(sq(L),Q(1n,p**BigInt(s-1))),Q(M*P*61n**2n)),mul(Q(16n*M*61n),L))));
}
let Cune=Cs.reduce(add,Cdeep), beta6=Q(N**6n,H**6n),opp=Q(oppMass,2*4000**2),
  countBound=mul(Q(1,24),add(mul(Q(1230403,1000000),Ceq),mul(Q(93318,1000000),Cune)));
let total=prod([beta6,opp,Q(27n*m),countBound]);
ck(lt(total,Q(2015,10n**21n)),"opposite-residue remainder");
ck(lt(add(total,Q(1866,10n**19n)),Q(1887,10n**19n)),"combined balanced-doubleton unpaired remainder");
let norm=x=>rat(mul(x,Q(1n,k*k)));
return {exact:total,aliases,count,W:[rat(Weq),rat(Wune)],eq:norm(Ceq),deep:norm(Cdeep),
        shallow:Cs.map(norm),unequal:norm(Cune),total:rat(total)};
})();

const assert=(ok,why)=>{if(!ok)throw new Error(why)};
const abs=n=>n<0n?-n:n;
function gcd(a,b){a=abs(a);b=abs(b);for(;b;)[a,b]=[b,a%b];return a;}
function Q(a,b=1){a=BigInt(a);b=BigInt(b);assert(b!==0n,"denominator");if(b<0n){a=-a;b=-b;}const g=gcd(a,b);return [a/g,b/g];}
const add=([a,b],[c,d])=>Q(a*d+b*c,b*d),neg=([a,b])=>[-a,b],sub=(a,b)=>add(a,neg(b)),
      mul=([a,b],[c,d])=>Q(a*c,b*d),lt=([a,b],[c,d])=>a*d<b*c,
      prod=(...xs)=>xs.reduce(mul,Q(1)),sq=a=>mul(a,a),pow=(a,j)=>[a[0]**BigInt(j),a[1]**BigInt(j)];
function fixed([a,b],digits,ceil){
  const n=a*10n**BigInt(digits);
  let u=n/b;
  if(n%b!==0n) {
    if(ceil&&n>0n)u+=1n;
    if(!ceil&&n<0n)u-=1n;
  }
  const s=String(abs(u)).padStart(digits+1,'0');
  return (u<0n?'-':'')+s.slice(0,-digits)+'.'+s.slice(-digits);
}
const p=41n,N=p**34n,k=10n**160n/(42000n*N*N),m=5n*k,beta6=Q(N**6n,10n**480n);
const S=Q(6603300,2n*4000n**2n),w=Q(56,4000n**2n);
const choose2=x=>x*(x-1n)/2n, Q2=Q(choose2(m)),Q3=Q(m*(m-1n)*(m-2n)/6n);
const B0=prod(Q(10n*p**23n),add(Q(127),Q(m+4n,5n*p**26n)));
const D0=add(mul(Q2,B0),prod(Q(m*m),add(Q(1),Q(m,5n*p**7n))));
const C5=Q((m-4n)*choose2(m-2n)),D5=sub(mul(Q(3),Q3),C5);
assert(D5[0]===3n*(m-2n)**2n&&D5[1]===1n,"paired physical endpoint/overlap count");
const pairedLead=prod(Q(4),sq(w),S,C5),pairedError=prod(sq(w),S,add(mul(Q(36),D0),mul(Q(44,3),D5)));
const pairedLower=neg(mul(beta6,add(pairedLead,pairedError)));
const pairedUpper=neg(mul(beta6,sub(pairedLead,pairedError)));
assert(lt(Q(-8533,10n**27n),pairedLower)&&lt(pairedUpper,Q(-8527,10n**27n)),"strict paired-five interval and sign");

const unpaired=add(add(balancedNoOpposite.exact,balancedOppositeResidual.exact),unbalancedDouble.exact);
assert(lt(unpaired,Q(2662108,10n**22n)),"all exactly-five unpaired error");
const fiveLow=sub(pairedLower,unpaired),fiveHigh=add(pairedUpper,unpaired);
assert(lt(Q(-2662108,10n**22n),fiveLow)&&lt(fiveHigh,Q(2662108,10n**22n)),"entire exactly-five directed interval");

// Directed TRACE-1008 formula constants, not rounded table entries.
const A6=pow(Q(1151,1000),6);
const threeHi=mul(beta6,add(prod(Q(-4),pow(S,3),Q3),add(prod(Q(12),pow(S,3),D0),prod(Q(243,2),A6,Q2))));
const C4=Q((m-1n)*choose2(m-2n)),D4=sub(mul(Q(3),Q3),C4);
const fourHi=mul(beta6,add(prod(Q(4),w,sq(S),C4),
  add(prod(w,sq(S),add(mul(Q(36),D0),mul(Q(44,3),D4))),
      prod(Q(6400,9),A6,add(prod(Q(2n*p**17n),Q2),prod(Q(m*m),add(Q(1),Q(m,5n*p**7n))))))));
assert(lt(add(threeHi,fourHi),Q(-98802046,10n**22n)),"public directed TRACE-1008 3+4 upper");
const combined=add(add(threeHi,fourHi),fiveHigh);
assert(lt(combined,Q(-96139,10n**19n)),"strict combined 3+4+5 upper");
const render={
  scope:"N=41^34; global unweighted sixth coefficient; exactly five dates and directed 3+4+5 upper",
  k:String(k),m:String(m),
  pairedFive:[fixed(pairedLower,30,false),fixed(pairedUpper,30,true)],
  balancedNoOppositeUpper:fixed(balancedNoOpposite.exact,30,true),
  balancedOppositeResidualUpper:fixed(balancedOppositeResidual.exact,30,true),
  unbalancedDoubleUpper:fixed(unbalancedDouble.exact,30,true),
  unpairedFiveUpper:fixed(unpaired,30,true),
  fullFive:[fixed(fiveLow,30,false),fixed(fiveHigh,30,true)],
  combinedThreeFourFiveUpper:fixed(combined,30,true),
  certificate:"PASS"
};
console.log(JSON.stringify(render,null,2));
