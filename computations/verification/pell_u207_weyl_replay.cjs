console.log((()=>{
const r=207;
let N=1n, pell=0n;
for (let i=0;i<r;i++) [N,pell]=[N+2n*pell,N+pell];
const mod=x=>{x%=N; return x<0n?x+N:x};
const step=([x,y])=>[mod(3n*x+4n*y),mod(2n*x+3n*y)];
const key=([x,y])=>x+N*y;
const R=new Map([[0,4],[1,2],[-1,2],[6,-1],[-6,-1],[7,-2],[-7,-2],[8,-1],[-8,-1]]);
const modes=[];
for(let k=-9;k<=9;k++){
  const a=R.get(k)??0;
  const base=2000*(Math.abs(k)===7)+100*a-400*(k===0);
  const imag=-5*((R.get(k-1)??0)-(R.get(k+1)??0));
  if(base||imag)modes.push([0,k,base,imag]);
  if(a)for(const l of [-1,1])modes.push([l,k,-3*a,-4*l*a]);
}
const orbits=[];
const labelMap=new Map();
for(const [l,k,a,b] of modes){
 let z=[mod(BigInt(l)),mod(BigInt(k))], K=key(z);
 if(labelMap.has(K)){
   const o=labelMap.get(K);
   o.a+=a; o.b+=b;
   continue;
 }
 const o={a,b,z,pts:[]};
 for(let j=0;j<r;j++){
   K=key(z);
   if(labelMap.has(K))throw Error("unexpected orbit relation");
   labelMap.set(K,o);o.pts.push(z);z=step(z);
 }
 if(key(z)!==key(o.z))throw Error("orbit did not return");
 orbits.push(o);
}
const t=Number(N)/1e80;
const s=2*t;
const half=(N+1n)/2n;
const frac=(x)=>Number(x)/Number(N);
function phase(exponent){
 let n=mod(exponent);
 if(2n*n>N)n-=N;
 const z=6.283185307179586*frac(n), zz=z*z;
 let c=1, si=z, u=1, v=z;
 for(let j=1;j<=17;j++){
   u=-u*zz/((2*j-1)*(2*j));
   v=-v*zz/((2*j)*(2*j+1));
   c+=u; si+=v;
 }
 return [c,si];
}

const exponents = Array.from({length:32},(_,i)=>i+1);
const vectors = exponents.map(e=>{
  const shift=BigInt(e)*(2n**200n);
  return orbits.map(o=>o.pts.map(([x,y])=>{
    const [re,im]=phase(-shift*x);
    return [1-re,-im];
  }));
});
const bins=new Map();
let patterns=0;
for(let a=0;a<orbits.length;a++){
  const [x,y]=orbits[a].z;
  for(let b=a;b<orbits.length;b++){
    const ord=(b===a)?((r+1)>>1):r;
    const ca=orbits[a], cb=orbits[b];
    const re=(ca.a*cb.a-ca.b*cb.b)/16e6;
    const im=(ca.a*cb.b+ca.b*cb.a)/16e6;
    for(let d=0;d<ord;d++){
      const [v,w]=cb.pts[d];
      const z=[mod(x+v),mod(y+w)];
      const Q=mod(z[0]*z[0]-2n*z[1]*z[1]);
      const k=key(z);
      const [pr,pi]=phase(half*(x*w-y*v));
      const scale=a===b&&d===0?1:2;
      const row={a,b,d,z,k,re,im,p:scale*pr,q:scale*pi};
      if(!bins.has(Q))bins.set(Q,[]);
      bins.get(Q).push(row);patterns++;
    }
  }
}
let nOrbits=0, labels=0, longestBin=0, ops=0, maxTerms=0;
const moments=exponents.map(e=>[0,0,0]);
for(const bucket of bins.values()){
  if(bucket.length>longestBin)longestBin=bucket.length;
  const starts=new Map();
  for(const row of bucket){
     if(!starts.has(row.k))starts.set(row.k,[]);
     starts.get(row.k).push(row);
  }
  while(starts.size){
    const starter=starts.values().next().value[0];
    let z=starter.z, k=starter.k, L=0;
    const list=[];
    do {
      if(starts.has(k)){
        for(const row of starts.get(k))list.push([row,L]);
        starts.delete(k);
      }
      z=step(z);k=key(z);L++;
      if(L>r)throw Error("orbit overflow");
    }while(k!==starter.k);
    if(r%L!==0)throw Error("bad output period");
    nOrbits++; labels+=L;ops+=r*list.length; maxTerms=Math.max(maxTerms,r*list.length/L);
    for(let m=0;m<vectors.length;m++){
      const dr=new Float64Array(L), di=new Float64Array(L);
      const values=vectors[m];
      for(const [row,e] of list){
        const {a,b,d,re,im,p,q}=row;
        const x=values[a], y=values[b];
        for(let i=0,j=d,k=e;i<r;i++){
          const [xr,xi]=x[i], [yr,yi]=y[j];
          const cr=p*(xr*yr-xi*yi)-q*(yi-xi);
          const ci=p*(xr*yi+xi*yr)+q*(yr-xr);
          dr[k]+=re*cr-im*ci;
          di[k]+=re*ci+im*cr;
          if(++j===r)j=0;
          if(++k===L)k=0;
        }
      }
      for(let k=0;k<L;k++){
        const val=dr[k]*dr[k]+di[k]*di[k];
        if(val>moments[m][2])moments[m][2]=val;
        moments[m][1]+=val;
      }
    }
  }
}
for(let m=0;m<vectors.length;m++){
 const values=vectors[m];
 for(let a=0;a<orbits.length;a++){
   const {a:re,b:im}=orbits[a];
   for(const [dr,di] of values[a])moments[m][0]+=(dr*dr+di*di)*(re*re+im*im)/16e6;
 }
}

const K=33;
let m2=0,m4=0;
for(let i=0;i<moments.length;i++){
  const w=K-i-1;
  m2+=w*moments[i][0];
  m4+=w*moments[i][1];
}
const s2=s*s;
m2*=2*s2/(K*(K-1));
m4*=2*s2*s2/(K*(K-1));
if (!Number.isFinite(m2) || !Number.isFinite(m4) || m2 <= 3.90784392 || m4 >= 45.9251528)
  throw Error("moment midpoint gate failed");
if (modes.length !== 32 || orbits.length !== 30 || r*orbits.length !== 6210)
  throw Error("unexpected orbit support for the error budget");
if (patterns !== 93165 || labels !== 19108999 || nOrbits !== 92315 || maxTerms !== 3105)
  throw Error("unexpected orbit inventory for the error budget");
const d=100000n,m2Lower=390774n,m4Upper=4592526n,gap=68702n,err=10732n,upper=72670n;
const low=32n*(379n*m2Lower*6250n-113n*m4Upper*1000n);
const den=33n*1000n*6250n*d;
if((gap+err)**2n*den>=low*d*d)throw Error("norm lower check failed");
if(d*d-gap*gap>=upper*upper)throw Error("trace upper check failed");
return {N:String(N),patterns,m2,m4,labels,nOrbits,maxTerms,ops};
})());
console.log((()=>{
const factorial=n=>{let x=1n;for(let i=2n;i<=n;i++)x*=i;return x;};
const D=100000n*factorial(20);
const c=[121n*D/1000n,113n*D/6250n-D/24n];
for(let l=2;l<=9;l++)c.push((l%2?-1n:1n)*D/factorial(2*l+2));
const choose=(n,k)=>{
 let v=1n;
 for(let i=0;i<k;i++)v=v*BigInt(n-i)/BigInt(i+1);
 return v;
};
const scale=252n*D*16n**9n;
let bound=scale, where=null;
for(let j=0n;j<336n;j++){
  const power=[];
  for(let l=0;l<=9;l++)power.push(c.slice(l).reduce((v,a,k)=>v+a*choose(k+l,l)*j**BigInt(k)*16n**BigInt(9-k-l),0n));
  for(let k=0;k<=9;k++){
    const b=power.slice(0,k+1).reduce((v,a,l)=>v+a*choose(k,l)*(252n/choose(9,l)),0n);
    if(b<bound){bound=b;where=[Number(j),k];}
  }
}
if(bound<=0n)throw Error("polynomial certificate failed");
return {minimumScaledBernstein:String(bound),scale:String(scale),where,bound:Number(bound)/Number(scale)};
})());
