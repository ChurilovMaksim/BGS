#!/usr/bin/env node
"use strict";
// Dependency-free deterministic dense replay of a normalized trace identity.
//   node replay_native_kick_tangent.js [--quick]   # 3x3 sign and t/s scaling
//   node replay_native_kick_tangent.js --native   # literal N=41, 220 decimals
// Optional native mode takes longer (dense BigInt products), no network/data files.
// Output: one JSON record; exit nonzero if a regression assertion fails.
// This is fixed-point numerical verification, not interval arithmetic or a W6 mask census.

const args=process.argv.slice(2);
if (args.length===1 && ["--help","-h"].includes(args[0])) {
  console.log("Usage: node replay_native_kick_tangent.js [--quick|--native]\n"+
    "  --quick (default): deterministic 3x3 sign and physical/scaled derivative check.\n"+
    "  --native: full original 41x41 map, literal tau=10^-80, 220 decimal digits.");
  process.exit(0);
}
if(args.length>1 || (args.length===1 && !["--quick","--native"].includes(args[0]))) {
  console.error("Expected --quick, --native or --help."); process.exit(2);
}
const mode=args[0]==="--native"?"native":"quick", dp=mode==="native"?220:120;
const S=10n**BigInt(dp);
const rat=(a,b=1)=>BigInt(a)*S/BigInt(b);
const dec=(e)=>10n**BigInt(dp+e);
const abs=a=>a<0n?-a:a;
const mul=(a,b)=>(a*b)/S;
const sci=(a,n=26)=>{if(!a)return "0";let v=abs(a).toString();return (a<0n?"-":"")+v[0]+"."+v.slice(1,n)+"e"+(v.length-1-dp);};
const atanInv=n=>{let a=BigInt(n),p=a,total=0n,k=0;for(;;k++,p*=a*a){let t=S/(p*BigInt(2*k+1));if(!t)break;total+=(k%2?-t:t)}return total};
const PI=16n*atanInv(5)-4n*atanInv(239), TAU=2n*PI;
const cis = x=>{ let x2=mul(x,x); let c=S,s=x,a=S,b=x;
for(let k=1;k<240;k++){a= -mul(a,x2)/BigInt((2*k-1)*(2*k));b= -mul(b,x2)/BigInt((2*k)*(2*k+1));c+=a;s+=b;if(!a&&!b)break;}
return [c,s];};
const root=(k,n)=>{let l=(k%n+n)%n; if(l>n/2)l-=n; return cis(TAU*BigInt(l)/BigInt(n));};
const zr=(n)=>({r:new Array(n*n).fill(0n),i:new Array(n*n).fill(0n),n});
const eye=(n)=>{let z=zr(n);for(let a=0;a<n;a++)z.r[a*n+a]=S;return z};
const add=(a,b)=>{let z=zr(a.n);for(let k=0;k<a.r.length;k++){z.r[k]=a.r[k]+b.r[k];z.i[k]=a.i[k]+b.i[k];}return z;};
const sub=(a,b)=>{let z=zr(a.n);for(let k=0;k<a.r.length;k++){z.r[k]=a.r[k]-b.r[k];z.i[k]=a.i[k]-b.i[k];}return z;};
const mm=(a,b)=>{let n=a.n,z=zr(n);let bt=zr(n);for(let j=0;j<n;j++)for(let k=0;k<n;k++){bt.r[j*n+k]=b.r[k*n+j];bt.i[j*n+k]=b.i[k*n+j];}
for(let j=0;j<n;j++){let off=j*n;for(let k=0;k<n;k++){let offb=k*n, rr=0n,ii=0n;for(let l=0;l<n;l++){
let ar=a.r[off+l],ai=a.i[off+l],br=bt.r[offb+l],bi=bt.i[offb+l];if(!ar&&!ai||!br&&!bi)continue;
rr+=ar*br-ai*bi;ii+=ar*bi+ai*br;}
z.r[off+k]=rr/S;z.i[off+k]=ii/S;}} return z;};
const ss=(a,x,y)=>{let z=zr(a.n);for(let k=0;k<a.r.length;k++){z.r[k]=(x*a.r[k]-y*a.i[k])/S;z.i[k]=(x*a.i[k]+y*a.r[k])/S;}return z;};
const star=(a)=>{let z=zr(a.n),n=a.n;for(let j=0;j<n;j++)for(let k=0;k<n;k++){z.r[k*n+j]=a.r[j*n+k];z.i[k*n+j]=-a.i[j*n+k];}return z};
const maxabs=(a)=>{let m=0n;for(let k=0;k<a.r.length;k++){const x=abs(a.r[k])+abs(a.i[k]);if(x>m)m=x;}return m;};
const nt=(a)=>{let r=0n,i=0n;for(let j=0;j<a.n;j++){r+=a.r[j*a.n+j];i+=a.i[j*a.n+j];}return [r/BigInt(a.n),i/BigInt(a.n)];};
const trprod=(a,b)=>{let r=0n,i=0n,n=a.n;for(let j=0;j<n;j++)for(let k=0;k<n;k++){let ar=a.r[j*n+k],ai=a.i[j*n+k];if(!ar&&!ai)continue;let br=b.r[k*n+j],bi=b.i[k*n+j];r+=ar*br-ai*bi;i+=ar*bi+ai*br;}return [r/(S*BigInt(n)),i/(S*BigInt(n))];};
const sqrtBig=x=>{let u=1n<<BigInt((x.toString(2).length+1)>>1);for(;;){let v=(u+x/u)>>1n;if(v>=u)return u;u=v;}};
const build=(n)=>{
let M=zr(n),A=zr(n),F=zr(n),co=Array.from({length:n},(_,k)=>root(k,n)), amp=S*S/sqrtBig(BigInt(n)*S*S);
let mod=k=>(k%n+n)%n;let i8=0;while(i8*8%n!==1)i8++;const i2=(n+1)/2;
for(let x=0;x<n;x++)for(let y=0;y<n;y++){let e=mod(-i8*(3*x*x-2*x*y+3*y*y));M.r[x*n+y]=mul(amp,co[e][0]);M.i[x*n+y]=mul(amp,co[e][1]);}
const r=x=>mul(S-co[mod(7*x)][0],S+co[mod(x)][0]);
for(let x=0;x<n;x++){
const rx=r(x);A.r[x*n+x]=co[mod(7*x)][0]+rx/10n+mul(rx,co[x][1])/100n-S/10n;
let u=x*n+mod(x+1),v=mod(x+1)*n+x,Q=r(x+i2);
A.r[u]=A.r[v]=-3n*Q/1000n;A.i[u]=-4n*Q/1000n;A.i[v]=4n*Q/1000n;}
let f=new Map(),addf=(k,l,a,b)=>{let x=f.get(k+","+l)||[0n,0n];f.set(k+","+l,[x[0]+a,x[1]+b]);};
let rk=new Map([[0,S],[1,S/2n],[-1,S/2n],[7,-S/2n],[-7,-S/2n],[6,-S/4n],[-6,-S/4n],[8,-S/4n],[-8,-S/4n]]);
addf(7,0,S/2n,0n);addf(-7,0,S/2n,0n);addf(0,0,-S/10n,0n);
for(let [k,u] of rk){addf(k,0,u/10n,0n);addf(k+1,0,0n,-u/200n);addf(k-1,0,0n,u/200n);
addf(k,1,-3n*u/1000n,-4n*u/1000n);addf(k,-1,-3n*u/1000n,4n*u/1000n);}
for(let [kl,[a,b]] of f){let [k,l]=kl.split(",").map(Number);for(let x=0;x<n;x++){let [p,q]=co[mod(k*(x+l*i2))],j=x*n+mod(x+l);F.r[j]+=(a*p-b*q)/S;F.i[j]+=(a*q+b*p)/S;}}
return [A,M,F];};
const small=()=>{let n=3,M=zr(n),A=zr(n),v=rat(1,1)*S/sqrtBig(3n*S*S);let ds=[cis(rat(17,100)),cis(rat(-9,100)),cis(rat(29,100))];
for(let j=0;j<n;j++){A.r[j*n+j]=rat(j-1,3);for(let k=0;k<n;k++){let [x,y]=root(j*k,n),[u,w]=ds[k];M.r[j*n+k]=mul(v,mul(x,u)-mul(y,w));M.i[j*n+k]=mul(v,mul(x,w)+mul(y,u));if(j<k){A.r[j*n+k]=A.r[k*n+j]=rat(2+j+k,21);A.i[j*n+k]=rat(1+j+2*k,19);A.i[k*n+j]=-A.i[j*n+k];}}}return[A,M];};
const expA=(A,x,nk)=>{let r=eye(A.n),p=r;for(let k=1;k<=nk;k++){p=ss(mm(p,A),0n,x/BigInt(k));r=add(r,p);}return r;};
const calc=(A,M,t,s,nk,weights)=>{
const n=A.n, U=mm(expA(A,t*BigInt(n)+s/BigInt(n),nk),M);
let Z=eye(n),v=0n,j=0n,wrong=0n;
let hi=Math.max(...weights.keys());
for(let m=1;m<=hi;m++){Z=mm(Z,U);let w=weights.get(m);if(!w) continue;
let [x,y]=nt(Z),[p,q]=trprod(A,Z);
let c=mul(w,mul(x,x)+mul(y,y));v+=c;
let d=mul(w,-2n*(mul(x,q)-mul(y,p)));wrong+=d;
d=d*BigInt(m)/BigInt(n);j+=d;
}
return {v,j,wrong,U};};
const f5=(a,b,c,d,h)=> (a-8n*b+8n*c-d)*S/(12n*h);
const f3=(b,c,h)=> (c-b)*S/(2n*h);
const nativeW=(n)=>{let w=new Map();for(let m=1;m<=2*n;m++){let a=BigInt(n)-2n*abs(BigInt(2*m-3*n));if(a>0n)w.set(m,rat(16n*a*a,BigInt(n*n)));}return w};
const experiment=(name,A,M,t,weights,ssmall,nk)=>{
let zero=calc(A,M,t,0n,nk,weights,true);let runs=[-2n,-1n,1n,2n].map(j=>calc(A,M,t,j*ssmall,nk,weights).v);
let fd=f5(...runs,ssmall), fd2=f3(runs[1],runs[2],ssmall);
let r={name,V:sci(zero.v,80),J:sci(zero.j,100),FD:sci(fd,100),FD5_minus_J:sci(fd-zero.j),FD3_minus_J:sci(fd2-zero.j),wrong_abs_sign:sci(-zero.j),wrong_without_m_over_N:sci(zero.wrong),U_unitarity:sci(maxabs(sub(mm(zero.U,star(zero.U)),eye(A.n)))),by:zero.by};
return {zero,r};};


const assert=(ok,msg)=>{if(!ok) throw new Error(msg);};
const fmt=(x,n=36)=>sci(x,n);
if(mode==="quick"){
  const [A,M]=small(), t=rat(137,1000), h=dec(-19), n=A.n;
  const w=new Map([[2,rat(5,7)],[3,rat(7,9)],[7,rat(13,10)]]);
  const x=calc(A,M,t,0n,70,w);
  const F=shifts=>shifts.map(ds=>calc(A,M,t,ds*h,70,w).v);
  const G=shifts=>shifts.map(dt=>calc(A,M,t+dt*h,0n,70,w).v);
  const grid=[-2n,-1n,1n,2n];
  const fd_s=f5(...F(grid),h), fd_t=f5(...G(grid),h), J_t=BigInt(n*n)*x.j;
  assert(x.j>0n && abs(x.j)>dec(-2),"sign signal not resolved");
  assert(abs(fd_s-x.j)<dec(-70),"scaled central derivative disagrees");
  assert(abs(fd_t-J_t)<dec(-66),"physical central derivative disagrees");
  assert(abs(x.j-x.wrong)>dec(-3),"omitting m/N was not detected");
  console.log(JSON.stringify({mode,decimal_places:dp,N:n,clocks:[2,3,7],
    weights:["5/7","7/9","13/10"],point_t:"0.137",
    finite_difference:"five-point central",step_s:fmt(h),step_t:fmt(h),
    J_s:fmt(x.j),J_t:fmt(J_t),fd_s_minus_J_s:fmt(fd_s-x.j),
    fd_t_minus_J_t:fmt(fd_t-J_t),wrong_sign:fmt(-x.j),wrong_no_m_over_N:fmt(x.wrong)}));
}else{
  const n=41,t=dec(-80),h=dec(-81),[A,M,F]=build(n),w=nativeW(n);
  const x=calc(A,M,t,0n,4,w), p=calc(A,M,t,h,4,w), q=calc(A,M,t,-h,4,w);
  const bare=calc(A,M,0n,0n,1,w), fd=f3(q.v,p.v,h);
  const deltaJ=x.j-bare.j, deltaV=x.v-bare.v;
  const errA=maxabs(sub(A,F)), errM=maxabs(sub(mm(M,star(M)),eye(n)));
  const errU=maxabs(sub(mm(x.U,star(x.U)),eye(n)));
  assert(maxabs(sub(A,star(A)))===0n && errA<dec(-200),"inconsistent generator assembly");
  assert(errM<dec(-200) && errU<dec(-200),"unitarity check failed");
  assert(abs(fd-x.j)<dec(-130),"literal derivative disagrees");
  assert(deltaJ < -dec(-76) && deltaJ > -2n*dec(-76),"literal coupling shift was lost");
  assert(deltaV < -5n*dec(-80) && deltaV > -7n*dec(-80),"literal energy shift was lost");
  console.log(JSON.stringify({mode,decimal_places:dp,N:n,tau:"1e-80",
    clocks:[...w.keys()],weight:"16 (1-4 |m/N-3/2|)_+^2",
    finite_difference:"three-point central",step_s:fmt(h),step_t:fmt(h/BigInt(n*n)),
    V:fmt(x.v,90),J_s:fmt(x.j,100),J_t:fmt(BigInt(n*n)*x.j),
    fd_s_minus_J_s:fmt(fd-x.j),J_literal_minus_J_zero:fmt(deltaJ,65),
    V_literal_minus_V_zero:fmt(deltaV,65),A_dual_assembly_max:fmt(errA),
    M_unitarity_max:fmt(errM),U_unitarity_max:fmt(errU)}));
}
