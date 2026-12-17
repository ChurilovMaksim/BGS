const text=(...xs)=>console.log(...xs.map(x=>typeof x==='string'?x:JSON.stringify(x)));
"use strict";
const p=41,N=41n**33n,T=5n*41n**32n;
function ck(x,s){if(!x)throw Error(s)}
const mod=(a,n)=>((a%n)+n)%n;const pow=(a,b,n)=>{let r=1n;for(a=mod(a,n);b>0n;b>>=1n,a=a*a%n)if(b&1n)r=r*a%n;return r};function inv(a,n){let [r,s,u,v]=[mod(a,n),n,1n,0n];while(s){let q=r/s;[r,s,u,v]=[s,r-q*s,v,u-q*v]}if(r!==1n)throw Error("unit");return mod(u,n)}
let rho=17n,step=41n;for(let i=1;i<33;i++){rho+=step*mod((2n-rho*rho)/step*inv(2n*rho,41n),41n);step*=41n}
const lam=mod(3n+2n*rho,N),pow5=pow(lam,5n,N);
const log=a=>{let b=mod(a-1n,N),p=1n,s=0n;for(let j=1n;j<=32n;j++){p=p*b%N;s+=p*inv(j,N)*(j%2n===1n?1n:-1n)}return mod(s,N)};
const eta=log(pow5)/41n;
const rr=b=>({0:4,1:2,6:-1,7:-2,8:-1}[Math.abs(b)]??0);
const raw=[];for(let l=-1;l<=1;l++)for(let b=-9;b<=9;b++){let c,d;if(l===0){c=2000*(Math.abs(b)===7)+100*rr(b)-400*(b===0);d=5*(rr(b+1)-rr(b-1));}else{c=-3*rr(b);d=-4*l*rr(b)}if(c||d){let u=mod(-BigInt(l)-rho*BigInt(b),N),v=mod((BigInt(l)-rho*BigInt(b))*inv(-2n*rho,N),N),u0=Number(u%41n);raw.push({u,v,c,d,l,b,top:l===0&&Math.abs(b)===7,C:Number(mod(u*v,41n)),u0})}}
const HH=Array.from({length:5},(_,i)=>Number(pow(lam,BigInt(i),41n)));
const invp=t=>Number(inv(BigInt(t),41n));
const tag=(u,v)=>Math.min(...HH.map(z=>41*(u*z%41)+(v*invp(z)%41)));
const tag2=(u,v)=>{
 const coarse=tag(Number(u%41n),Number(v%41n));
 return coarse*1681+Number(u*v%1681n);
};
const L2=Array.from({length:205},(_,d)=>pow(lam,BigInt(d),1681n));
const L2Inv=L2.map(z=>inv(z,1681n));
const pairs=[];let invcount=0,tcount=0;
for(const a of raw)for(const b of raw){
 const A=a.c*a.c+a.d*a.d,B=b.c*b.c+b.d*b.d,amp=Math.sqrt(A*B)/(4000**2);
 const invP=[inv(lam,N),1n,lam].some(z=>mod(a.u*z+b.u,N)===0n&&mod(a.v*inv(z,N)+b.v,N)===0n);
 const isoR=mod(b.u*a.v*inv(a.u*b.v,N),N), regularZ=HH.find(z=>z*z%p===Number(isoR%41n));
 let tang=null,ns=new Map();
 for(let j=0;j<205;j++){
  const k=tag2(mod(a.u*L2[j]+b.u,1681n),mod(a.v*L2Inv[j]+b.v,1681n));
  ns.set(k,(ns.get(k)??0)+1);
 }
 if(invP){invcount++;ck(ns.get(0)===41,"inverse circle");}
 else if(regularZ!==undefined){
  ck(!ns.has(0),"noninverse primitive");
  let z=BigInt(regularZ),P=41n;for(let j=1;j<16;j++){z+=P*mod((isoR-z*z)/P*inv(2n*z,41n),41n);P*=41n}
  const gx=z*a.u*inv(b.u,N)%N;ck((gx+1n)%41n!==0n,"regular denominator");
  const th=gx*inv(gx+1n,N)%N,rh=eta*(a.u*b.v*z+b.u*a.v*inv(z,N))*inv(2n,N)%N;
  const k=tag2(mod(a.u*z+b.u,1681n),mod(a.v*inv(z,N)+b.v,1681n));
  tang={k,th,rh};tcount++;
 }
 pairs.push({A,B,amp,invP,ns:[...ns],tang});
}
ck(invcount===36&&tcount===316,"raw classes");

const J=200,Q=10n**28n,Plo=3141592653589793n,Pden=10n**15n;
const ceildiv=(a,b)=>a===0n?0n:(a-1n)/b+1n;
function isqrt(x){
 if(x<=1n)return x;
 let g=1n<<BigInt(Math.ceil(x.toString(2).length/2));
 while(true){let k=(g+x/g)>>1n;if(k>=g)return g;g=k}
}
const upRoot=x=>{let k=isqrt(x);return k*k===x?k:k+1n};
const upQsq=x=>upRoot(x*Q);
const kapNum=5n*N**3n,kapDen=41n*10n**160n;
for(const r of pairs)r.ampQ=ceildiv(upRoot(BigInt(r.A)*BigInt(r.B)*Q*Q),4000n**2n);
const U=new Map();
for(const {ns,ampQ,invP} of pairs)for(const [k,f] of ns)if(k!==0){
 const u=upQsq(ceildiv(Q*BigInt((invP?4:8)*f),205n));
 U.set(k,(U.get(k)??0n)+ceildiv(ampQ*u,Q));
}
const US=Array.from(U.values()).reduce((a,b)=>a+b*b,0n);
const wd=(ν,h,typ)=>{
 if(h===ν)return [1n,BigInt(h*h)];
 const a=ν-h,l=(typ==="o"?2:4);
 return [BigInt((a-h)**2),BigInt((l*a*h)**2)];
};
function mode(nu,typ){
 if(typ==="d"&&nu>J)return 0n;
 const allow=typ==="d"?[nu]:Array.from({length:400},(_,i)=>i<200?i-200:i-199).filter(h=>(typ==="b" ||h!==nu)&&Math.abs(nu-h)<=J);
 const ind=new Map();let S=0n,Sl=0n;
 for(const h of allow){const [x,y]=wd(nu,h,typ);const u=ceildiv(Q*x,y);ind.set(h,u);S+=u;Sl+=Q*x/y;}
 const ds=new Map();let div=0n;
 for(const {ampQ,ns,tang,invP} of pairs){
  let imp=0n;
  if(tang){
   let q=1n;
   for(let j=1;j<=16;j++){q*=41n;
    for(const sgn of [1n,-1n]){
     let hh=-200n+mod(BigInt(nu)*tang.th+sgn*tang.rh+200n,q);
     while(hh<=200n){imp+=ind.get(Number(hh))??0n;hh+=q;}
    }
   }
   if(imp>0n){
    const f=BigInt(ns.find(([k,f])=>k===tang.k)[1]), u=upQsq(ceildiv(8n*f*S+164n*imp*41n,205n)), v=isqrt((8n*f*Sl/205n)*Q);
    ck(u>=v,"positive correction");
    ds.set(tang.k,(ds.get(tang.k)??0n)+ceildiv(ampQ*(u-v),Q));
   }
  }
  if(invP&&nu%p===0)div+=ceildiv(ampQ*upQsq(ceildiv(164n*S,5n)),Q);
 }
 const sr=upQsq(S);
 const squared=ceildiv(S*US,Q)+Array.from(ds).reduce((a,[k,d])=>a+ceildiv(2n*sr*U.get(k)*d,Q)+d*d,div*div);
 const sq=upRoot(squared);
 return ceildiv(kapNum*Pden*sq,kapDen*2n*Plo);
}
let os=0n,ds=0n,bs=0n,ks=0n,bsLow=0n,ksLow=0n;
const modes=[];
for(let n=1;n<=400;n++){
 let o=mode(n,"o"),d=mode(n,"d"),b=mode(n,"b");modes.push(b);
 os+=2n*o*o;ds+=2n*d*d;bs+=2n*b*b;
 ks+=2n*ceildiv((b*Pden)**2n,(2n*Plo*BigInt(n))**2n);
 if(n<=3){bsLow+=2n*b*b;ksLow+=2n*ceildiv((b*Pden)**2n,(2n*Plo*BigInt(n))**2n)}
}
const cap=(x,m,s)=>x<Q*BigInt(m)/10n**BigInt(s);
const zero=81166n*Q/10n**6n;
const C_o=upRoot(os+4n*zero*zero), C_d=upRoot(ds), B=upRoot(bs+zero*zero), Boff=upRoot(bs), K2=upRoot(ks), Blow=upRoot(bsLow), Klow=upRoot(ksLow);
const k=44003n*Q/10n**6n,R3=ceildiv(k*(ceildiv(2n*C_o,3n)+C_d),Q);
const A2=ceildiv(kapNum*6603188n*Q*Q,kapDen*4000n**2n);
const K2err=ceildiv(K2*(2n*upRoot(A2+B*B+2n*Q*Q/10n**21n)+Boff),Q);
ck(cap(C_o,359735,6)&&cap(C_d,21147,6)&&cap(B,181113,6)&&cap(Boff,161907,6),"refined HS caps");
ck(cap(K2,365573,8)&&cap(Blow,27739,6)&&cap(Klow,352933,8)&&cap(R3,114835,7)&&cap(K2err,232372,8),"refined skew caps");
const dec=x=>Number(x)/Number(Q);
text(["PASS refined combined commutator",dec(C_o),dec(C_d),dec(B),dec(Boff),dec(K2),dec(Blow),dec(Klow),dec(R3),dec(K2err)]);
const Eps=9100n*Q/10n**6n,e0=6804n*Q/10n**6n,cub=Q/10n**21n,cut=115n*Q/10n**27n;
function qLoss(M){
 let kept=0n,hi2=0n,hiK2=0n;
 for(let j=1;j<=400;j++){
  const a=modes[j-1]; if(j<=M)kept+=2n*a*a;
  else{hi2+=2n*a*a;hiK2+=2n*ceildiv((a*Pden)**2n,(2n*Plo*BigInt(j))**2n);}
 }
 const d=ceildiv(A2+zero*zero+kept+2n*cub*Q,2n*Q);
 const hi=upRoot(hi2),kh=upRoot(hiK2);
 const r2=ceildiv(kh*(2n*upRoot(A2+B*B+2n*cub*Q)+hi),Q);
 const sn=upRoot(2n*d*Q-d*d);
 let loss=d+r2+R3+e0+cut+ceildiv(Eps*sn,Q)+ceildiv((Q-d)*Eps*Eps,2n*Q*Q);
 return {M,d,r2,loss};
}
let ch=Array.from({length:51},(_,j)=>qLoss(j)).sort((a,b)=>a.loss<b.loss?-1:1);
ck(cap(qLoss(3).loss,3585,5),"three-shell phase q1 > .96415");
text(ch.slice(0,5).map(x=>[x.M,dec(x.d),dec(x.r2),dec(x.loss)]));
text("R=3",dec(qLoss(3).loss));
