(()=>{
// Exact arithmetic for the mixed Born directional derivative at the literal n=33.
// This is a coarse 41-residue support census, not a matrix or native trace.
const assert=(c,s)=>{if(!c) throw Error(s)};
const p=41,mod=(a,q=p)=>(a%q+q)%q;
const inv=[0];for(let a=1;a<p;a++) inv[a]=Array.from({length:p-1},(_,i)=>1+i).find(b=>mod(a*b)===1);
const rho=Array.from({length:p},(_,i)=>17+p*i).find(x=>mod(x*x-2,p*p)===0);
const lambda=3+2*rho, eta=(Array.from({length:5}).reduce((x)=>mod(x*lambda,p*p),1)-1)/p;
assert(Number.isInteger(eta),"eta");
const g=mod(eta*inv[mod(2*rho)]);
const H=Array.from({length:5},(_,i)=>mod(lambda**i));
assert(g===29&&H.join(",")==="1,37,16,18,10","split constants");
const C=Array(p).fill(-1);let ncos=0;
for(let u=1;u<p;u++) if(C[u]<0){for(const w of H) C[mod(u*w)]=ncos;ncos++;}
assert(ncos===8,"cosets");
const rr=b=>({0:4,1:2,6:-1,7:-2,8:-1}[Math.abs(b)]||0), marks=[];
for(let l=-1;l<=1;l++) for(let b=-9;b<=9;b++){
 const re=l?-3*rr(b):2000*(Math.abs(b)===7)+100*rr(b)-400*(b===0);
 const im=l?-4*l*rr(b):5*(rr(b+1)-rr(b-1));
 if(!re&&!im)continue;
 let w=0; const wsq=25*(re*re+im*im);
 while(4*w*w<wsq)w++;
 const norm=l*l-2*b*b;
 marks.push({u:mod(-l-17*b),a:w,top:l===0&&Math.abs(b)===7,K:mod(g*norm)});
}
assert(marks.length===32,"physical marks");
const top=marks.filter(x=>x.top);
assert(top.length===2&&top.every(x=>x.K===28&&x.a===4500),"dominant scale");
function roots(r,h,m){
 const K=m.K,L=mod(h+K),dm=mod(L*L+4*K*r),o=[];
 for(let y=0;y<p;y++)if(mod(K*y*y+L*y-r)===0){
  // A singular y=0 cannot be any active old source (true even if its raw sum is nonzero).
  if(y===0&&dm===0) continue;
  const s=y===0?8+C[mod(m.u*inv[L])]:C[mod(m.u*y)];
  // A singular y=-1 cannot have the active old target depth. Both factors must be singular;
  // all their shallower targets can be paired by a conservative wildcard.
  const t=y===p-1?(dm===0?16+K:8+C[mod(m.u*inv[mod(h-K)])]):C[mod(m.u*(y+1))];
  assert(s>=0&&s<16&&t>=0&&t<16+p,"port labels");
  o.push({s,t,a:m.a,top:m.top,sg:dm===0});
 }
 return o;
}
const gd=[226,510,745,913];
const A=Array.from({length:4},()=>Array(p).fill(0));
const B=Array.from({length:4},()=>Array(p).fill(0));
const sc=[33682639,36744697,39806755,42868814]; // centers times 10^7.
function f(n){let x=1n;for(let i=2n;i<=BigInt(n);i++)x*=i;return x;}
const Q=10n**27n,dd=10000000n;
for(let j=0;j<4;j++){
 const m=BigInt(sc[j]),k=11n+BigInt(j);
 const ss=100n**2n*5n*100000000n;
 assert((m-20n)**2n*ss<k*k*45n**2n*41n*5646612n*dd*dd&&
        (m+20n)**2n*ss>k*k*45n**2n*41n*5646613n*dd*dd,"exact w interval");
 let s=0n;for(let b=0;b<30;b++){
  const e=2*b+1,t= m**BigInt(e)*Q/(dd**BigInt(e)*f(e));
  s+=(b%2?-t:t);
 }
 assert(5n**61n*Q<f(61),"sin tail");
 const a=(s<0n?-s:s)+30n+1n+2n*Q/1000000n;
 assert(a*1000n<BigInt(gd[j])*Q,"safe sine gate");
}
const topStructure=[0,0,0,0]; // inactive, two ports, four ports, exact singular.
for(let r=0;r<p;r++){
 const U=top.flatMap(m=>roots(r,0,m));
 const nt=new Set(U.flatMap(z=>[z.s,z.t])).size;
 assert([0,2,4].includes(nt),"top matching");
 const sing=r===mod(-top[0].K*inv[4]);
 if(sing)topStructure[3]++; else topStructure[nt/2]++;
 const gate=Array.from({length:16},()=>Array.from({length:16},()=>[0,0,0,0]));
 for(const x of U)gate[x.s][x.t]=gate[x.t][x.s]=nt===4?gd:[1000,1000,1000,1000];
 if(sing){
  const c0=C[mod(-top[0].u*inv[2])],c1=C[mod(top[0].u*inv[2])];
  assert(c0!==c1,"singular top distinct ports");
  gate[c0][c1]=gate[c1][c0]=[1000,1000,1000,1000];
 }
 for(let h=0;h<p;h++){
  const U1=marks.flatMap(m=>roots(r,h,m));
  for(const a of U1)for(const b of U1)if(a!==b&&!a.sg&&!b.sg&&!(a.top&&b.top)&&a.t===b.t){
   for(let j=0;j<4;j++){
    const t=a.a*b.a*gate[a.s][b.s][j];A[j][h]+=t;if(a.t>=16)B[j][h]+=t;
   }
  }
 }
}
assert(topStructure.join()==="20,4,16,1","top census");
function gcd(a,b){while(b){let m=a%b;a=b;b=m;}return a;}
let L=1n;for(let h=1n;h<=200n;h++)L=L*h/gcd(L,h);
const den=L*1000n*10000n*10000n;
const numer=[],singOld=[],show=(a,b)=>Number(a*10n**12n/b)/1e12;
const expected=[1743670,2815886,3703106,4337374];
// Using strict pi>3.14159 and exact kappa. Derivative test rounds outwards.
const kp=41n**66n*(5n*41n**32n), kd=10n**160n;
// Deepest exceptional source/target strips: four p^8 roots total by q=p^16 modal mass.
const dnum=14n*4n*kp*1151n**2n*5879n*100000n;
const dden=kd*1000n**3n*314159n*41n**8n;
assert(dnum*10n**12n<dden,"exceptional old strip contribution");
const lim=[3799,6962,10069,12789];
assert(5646612n*kd<kp*100000000n&&kp*100000000n<5646613n*kd,"literal kappa");
for(let j=0;j<4;j++){
 let A0=0n,B0=0n;
 for(let h=1;h<=200;h++){
  assert(Number.isSafeInteger(A[j][mod(h)]+A[j][mod(-h)]),"integer census");
  A0+=BigInt(A[j][mod(h)]+A[j][mod(-h)])*(L/BigInt(h));
  B0+=BigInt(B[j][mod(h)]+B[j][mod(-h)])*(L/BigInt(h));
 }
 
 const e0=A0*kp*BigInt(11+j)*100000n,e1=den*kd*2n*314159n*41n;
 
 assert(e0*10000000000n+e1<e1*BigInt(lim[j])*10000n,"regular mixed derivative plus matched Bessel slack");
 numer.push([show(A0,den),show(e0,e1)]);singOld.push(show(B0,den));
}
console.log({split:g,topStructure,incidence:numer,wildcard:singOld});
return lim;
})();