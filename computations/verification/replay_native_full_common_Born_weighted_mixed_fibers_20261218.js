(()=>{
const assert=(a,s)=>{if(!a)throw Error(s);};
const p=41n,N=p**33n,T=5n*p**32n,K=2n**40n;
const mod=(x,q)=>((x%q)+q)%q, abs=x=>x<0n?-x:x;
function vp(x){let k=0;x=abs(x);if(!x)return Infinity;while(x%p===0n){x/=p;k++;}return k;}
function inv(a,q){let n=q,x=0n,y=1n;a=mod(a,q);while(a){let d=n/a;[n,a]=[a,n%a];[x,y]=[y,x-d*y]}if(n!==1n)throw Error("inverse");return mod(x,q);}
function pow(x,n,q){let y=1n;x=mod(x,q);while(n){if(n&1n)y=y*x%q;x=x*x%q;n>>=1n;}return y;}
const rr=b=>({0:4,1:2,6:-1,7:-2,8:-1}[Math.abs(b)]||0), raw=[];
let rho=17n;
for(let k=1n;k<33n;k++){const q=p**k;rho+=q*mod((2n-rho*rho)/q*inv(2n*rho,p),p);}
assert(mod(rho*rho-2n,N)===0n,"sqrt");
const c=inv(2n*rho,N),lambda=3n+2n*rho;
const H=Array.from({length:5},(_,k)=>pow(lambda,BigInt(k),p));
for(let l=-1;l<=1;l++)for(let b=-9;b<=9;b++){
 const re=l?-3*rr(b):2000*(Math.abs(b)===7)+100*rr(b)-400*(b===0);
 const im=l?-4*l*rr(b):5*(rr(b+1)-rr(b-1));
 if(!re&&!im)continue;
 const v=BigInt(l*l-2*b*b),
       X=mod(-BigInt(l)-rho*BigInt(b),N),Y=mod((-BigInt(l)+rho*BigInt(b))*c,N);
 assert(mod(X*Y-c*v,N)===0n&&X%p&&Y%p,"norm and unitality");
 raw.push({v,X,Y});
}
assert(raw.length===32,"32 marks");
const norms=[...new Set(raw.map(a=>a.v))];
assert(norms.length===12,"12 norms");
const nc=[0,0,0];
for(const a of norms)for(const b of norms)for(const c of norms){
 const disc=(c-a-b)**2n-4n*a*b;
 const v=vp(disc);
 assert(v===0||v===1||!Number.isFinite(v),"no moderately multiple nonzero native fiber");
 nc[Math.min(2,v)]++;
}
const q9=p**9n,m9=p**24n,l9=pow(lambda,T/q9,N);
assert((l9-1n)%m9===0n,"p^9 log derivative");
const b9=(l9-1n)/m9;
let min=q9, num=0,ninv=0;
for(const a of raw)for(const b of raw){
 const A=mod(a.X*b.Y,N), B=mod(a.Y*b.X,N);
 const iA=inv(A,N);
 const invp=[-1n,0n,1n].some(j=>{
    const z=pow(lambda,mod(j,T),N),zi=inv(z,N);
    return !mod(a.X*z+b.X,N)&&!mod(a.Y*zi+b.Y,N);
 });
 const divided=H.some(z=>!mod(a.X*z+b.X,p)&&!mod(a.Y+z*b.Y,p));
 assert(divided===invp,"all divided outputs come from exact inverse pairs");
 const z0=H.find(z=>mod(z*z*A-B,p)===0n);
 if(invp){ninv++;assert(a.v===b.v,"inverse norms");continue;}
 if(z0===undefined)continue;
 num++;
 let z=z0;
 for(let i=1n;i<9n;i++){
  const q=p**i;
  z+=q*mod((mod(B*iA,N)-z*z)/q*inv(2n*z,p),p);
 }
 assert(mod(z*z*A-B,q9)===0n,"critical Hensel root");
 const f=mod(b9*A*z,q9);
 const center=f<=q9/2n?f:q9-f;
 if(center<min)min=center;
}
assert(num===316&&ninv===36,"pair classification");
assert(min===2092077489946n&&min>K,"all aligned critical slopes exceed K");
const kn=N*N*T,kd=10n**160n,sn=N,sd=10n**80n;
const epn=kn*sn*p*p*2n*1151n**3n*29n*100000n, epd=kd*sd*1000n**3n*314159n;
assert(epn*10n**22n<epd,"weighted E × mixed norm-fiber cross");
const mn=kn*p*1151n**2n*29n*1325n*100000n,
      md=kd*1000n**2n*100000n*314159n;
assert((mn*10n**26n)**2n<md*md*T,"weighted M × primitive cross");
assert(531325n*10n**46n<N,"deepest-strip rank sqrt");
assert(400n*45n**2n*(41n*kn)*5879n*100000n<100n**2n*100n*5n*kd*1000n*314159n,"matched deep-strip op is below 1");
console.log({discriminantCounts:nc,criticalPairs:num,inversePairs:ninv,minimum:centerPrint(min),Eprim:"<1e-22",Mprim:"<1e-26"});
function centerPrint(x){return x.toString();}
return "PASS";
})();