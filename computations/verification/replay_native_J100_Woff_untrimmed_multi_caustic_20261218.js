"use strict";
// Standalone Node.js native phase-residue norm upper only; no native trace evaluation.
const p=41n,E=23, PP=[1n]; for(let j=1;j<=E+1;j++)PP.push(PP[j-1]*p);const Z=PP[E],ZM=PP[E+1];
const mod=(a,m=Z)=>((a%m)+m)%m;
const inv=(x,m=Z)=>{let r=mod(x,m),v=m,a=1n,b=0n;while(v){const c=r/v;[r,v]=[v,r%v];[a,b]=[b,a-c*b];}if(r!==1n)throw Error("nonunit");return mod(a,m);};
const lift=(rhs,z,n=E)=>{z=BigInt(z);for(let t=1;t<n;t++){const q=PP[t];const diff=mod(z*z-rhs,q*p);if(diff%q)throw Error("wrong lift");z+=q*mod(-(diff/q)*inv(2n*z,p),p);}return z;};const sq2=lift(2n,17,E+1),lam=3n+2n*sq2;const eta_t=(mod(lam**5n,ZM)-1n)/p;
let eta=0n;for(let a=1;a<=E;a++){let d=BigInt(a),t=PP[a-1]*eta_t**BigInt(a);while(d%p===0n){d/=p;t/=p;}eta=mod(eta+(a%2?1n:-1n)*t*inv(d));}const cEta=mod(eta*inv(2n*sq2));
const H=new Set([1n,37n,16n,18n,10n]);
const rr=b=>({0:4,1:2,6:-1,7:-2,8:-1}[Math.abs(b)]??0);
const S=10n**22n, W=10n**12n;function isqrt(x){if(x===0n)return 0n;let q=1n<<BigInt(Math.ceil(x.toString(2).length/2));for(;;){const s=(q+x/q)>>1n;if(s>=q)return q;q=s;}}
const marks=[];for(let l=-1;l<=1;l++)for(let b=-9;b<=9;b++){
 const x=l?-3*rr(b):2000*+(Math.abs(b)===7)+100*rr(b)-400*+(b===0);
 const y=l?-4*l*rr(b):5*(rr(b+1)-rr(b-1));
 if(x||y)marks.push({l,b,a:isqrt(BigInt(x*x+y*y)*W*W)+1n,u:mod(BigInt(l)+sq2*BigInt(b)),v:mod(BigInt(l)-sq2*BigInt(b)),C:l*l-2*b*b});
}

const HJ=100,pp=41,PP2=1681,LN=201,D=17,P2=D*D,NV=3*HJ;
const mp=x=>(((x%pp)+pp)%pp), m2=x=>(((x%PP2)+PP2)%PP2);
const reps=[...new Set(Array.from({length:pp-1},(_,i)=>Math.min(...[...H].map(z=>Number(z)* (i+1)%41))))].sort((a,b)=>a-b);
const port=new Int32Array(41);for(let i=1;i<pp;i++){const r=Math.min(...[...H].map(z=>Number(z)*i%41));port[i]=reps.indexOf(r);}
const M0=1n<<13n;
const Rb=new Uint32Array(pp*pp*P2), C=Array.from({length:PP2},()=>[]), CT=Array.from({length:PP2},()=>[]);
const testMode=undefined;
for(const raw of marks){
 const u=Number(mod(-raw.u,p)),K2=Number(mod(cEta*BigInt(raw.C),p*p)),K=K2%pp;
 const x=raw.l?-3*rr(raw.b):2000*+(Math.abs(raw.b)===7)+100*rr(raw.b)-400*+(raw.b===0);
 const y=raw.l?-4*raw.l*rr(raw.b):5*(rr(raw.b+1)-rr(raw.b-1));
 const w=Number((isqrt(BigInt(x*x+y*y)*M0*M0)+4000n)/4000n);
 if(w<1)throw Error("amplitude ceiling");
 const pInv=Array.from({length:41},(_,i)=>i?Number(inv(BigInt(i),p)):0);
 for(let h=0;h<pp;h++)for(let j=0;j<pp;j++){
   if(!mp(2*K*j+h+K))continue;
   const r=mp(K*j*j+(h+K)*j);
   let a,b;
   if(j===0){a=8+port[mp(u*pInv[mp(h+K)])];b=port[u];}
   else if(j===40){a=port[mp(-u)];b=8+port[mp(u*pInv[mp(h-K)])];}
   else{a=port[mp(u*j)];b=port[mp(u*(j+1))];}
   Rb[(r*pp+h)*P2+a*D+b]+=w;
 }
 for(let h=-HJ;h<=HJ;h++){
   const yc=mp(-(h+K)*pInv[mp(2*K)]);
   const r=m2(-m2((h+K2)*(h+K2))*Number(inv(BigInt(4*K2),p*p)));
   let a,b,type=0;
   if(yc===0){a=16;b=port[u];type=1;}
   else if(yc===40){a=port[mp(-u)];b=16;type=1;}
   else{a=port[mp(u*yc)];b=port[mp(u*(yc+1))];}
   if(testMode==='prim'&&type)continue;
   if(testMode==='old'&&!type)continue;
   
   let cap=12.806249, bval=0;
   if(type){
    const K3=Number(mod(cEta*BigInt(raw.C),p*p*p));
    let g=yc===0?h+K3:h-K3;
    if(g%(41**3)===0||g%41!==0)throw Error("native old caustic depth");
    bval=g%(41**2)?1:2;cap=bval===1?14.317822:91.678788;
    if(cap*cap<5*(g%(41**2)?41:1681))throw Error("cap rounding");
   } else if(cap*cap<4*41)throw Error("cap rounding");
   
   const km=mod(cEta*BigInt(raw.C),PP[22]);
   const hm=BigInt(h), crit=mod(-((hm+km)**2n)*inv(4n*km,PP[22]),PP[22]);
   if(Number(crit%(41n*41n))!==r)throw Error("critical center lift for higher moments");
   const e={r,s:m2(r+h),h,a,b,w,type,cap,bval,crit,crit4:Number(crit%PP[4])};
   C[r].push(e); CT[e.s].push(e);
 }
}
const sparseR=Array.from({length:pp*pp},(_,i)=>{
 const rows=Array.from({length:D},()=>[]),cols=Array.from({length:D},()=>[]);
 for(let a=0;a<D;a++)for(let b=0;b<D;b++){
  const w=Rb[i*P2+a*D+b];if(w){rows[a].push(b,w);cols[b].push(a,w);}
 }
 return {rows,cols};
});
const parts="all";
const EL=Array.from({length:LN},()=>new Int32Array(LN)), F=Array.from({length:LN},()=>new Int32Array(LN));
for(let a=-HJ;a<=HJ;a++)for(let b=-HJ;b<=HJ;b++){
 let n=0,d=1;
 if(a===0){if(b){n=1;d=b*b;}}
 else if(b===0){n=-1;d=a*a;}
 else if(a+b){n=a-b;d=a*b*(a+b);}
 EL[a+HJ][b+HJ]=n;F[a+HJ][b+HJ]=d;
}
function ww(a,b,c,nu){
 const i=a+HJ,j=b+HJ,k=c+HJ,d=F[i][j],f=F[j][k];
 return Math.abs(EL[j][k]*d-EL[i][j]*f)/(Math.abs(d*f)*nu);
}



const prof=Array.from({length:3},(_,b)=>{
 const a=Array(12).fill(0n),need=b+1;
 for(let j=need;j<=10;j++)a[j]=j===need?4n*PP[j]:4n*(PP[j]-PP[j-1]);
 a[11]=PP[11+b]-4n*PP[10];
 return a;
});
const dm=10n**12n,mcache=new Map();let rareDeep=0,largeMoment=0;
function multicap(u){
 const deep=(A,B)=>{
  const [a,o]=A,[b,j]=B;
  if((a.crit4-b.crit4+j-o)%(41**4)!==0)return 1;
  const d=a.crit-b.crit+BigInt(j-o);
  let v=2;while(v<11&&d%PP[2*(v+1)]===0n)v++;
  return v;
 };
 const m=u.length;if(m<2)return 1;
 const d12=deep(u[0],u[1]),d13=m===3?deep(u[0],u[2]):0,d23=m===3?deep(u[1],u[2]):0;
 const [i,j,k=0]=u.map(([e])=>e.bval);
 if(m===3&&Math.min(d12,d13,d23)>1)rareDeep++;
 const key=((i*9+j*3+k)*12+d12)*144+d13*12+d23;
 if(mcache.has(key))return mcache.get(key);
 let w=0n;
 if(m===2){
  for(let a=i+1;a<=11;a++)for(let b=j+1;b<=11;b++)if(Math.min(a,b)<=d12)w+=prof[i][a]*prof[j][b]*PP[22-2*Math.max(a,b)];
  if(d12===1&&i===0&&j===0)w=w<8n*p*p*PP[20]?w:8n*p*p*PP[20];
 }else{
  for(let a=i+1;a<=11;a++)for(let b=j+1;b<=11;b++)for(let c=k+1;c<=11;c++)if(Math.min(a,b)<=d12&&Math.min(a,c)<=d13&&Math.min(b,c)<=d23){
   w+=prof[i][a]*prof[j][b]*prof[k][c]*PP[22-2*Math.max(a,b,c)];
  }
 }
 const val=w?Number(isqrt(w*dm*dm/(PP[20]*p))+1n)/Number(dm):0;
 mcache.set(key,val);largeMoment=Math.max(largeMoment,val);
 return val;
}
function capAny(U){
 const old=[]; const base=[];
 for(const x of U)(x[0].type?old:base).push(x);
 let v=0;
 for(let mask=0;mask<2**old.length;mask++){
  const u=base.slice();let fac=1,ma=1;
  for(let i=0;i<old.length;i++){
   const [x,r]=old[i];
   if(mask>>i&1)u.push(old[i]);
   else {fac*=x.cap;ma=Math.max(ma,x.cap);}
  }
  v+=u.length?fac*multicap(u):fac/ma;
 }
 return v;
}
function cap2(e,f,b){return capAny([[e,0],[f,e.h+b]]);}
function cap3(e,f,g){return capAny([[e,0],[f,e.h],[g,e.h+f.h]]);}
const modeN="all";
const Out=new Float64Array(3*(NV+1)*P2), Gram=new Float64Array(9);
const adj=Array.from({length:PP2},(_,i)=>{const r=Array.from({length:D},()=>[]);for(const e of C[i])r[e.a].push(e);return r;});
const td=(v,d,a,b)=>(v*3+d)*P2+a*D+b;
const T0=Date.now(),endR=PP2;
for(let r=0;r<endR;r++){
 Out.fill(0);
 if(modeN!=="three"){
  // Two caustics at slots 0,1.
  for(const e of C[r])for(const f of adj[e.s][e.b]){
   const a=e.h,b=f.h,q0=a+b, t=e.w*f.w*cap2(e,f,0);
   for(let c=Math.max(-HJ,1-q0);c<=HJ;c++){
    const row=sparseR[(f.s%pp)*pp+mp(c)].rows[f.b];if(!row.length)continue;
    const v=q0+c,d=(a!==0)+(b!==0)+(c!==0)-1,z=ww(a,b,c,v)*t,o=td(v,d,e.a,0);
    for(let j=0;j<row.length;j+=2)Out[o+row[j]]+=z*row[j+1];
   }
  }
  // Two caustics at slots 1,2.
  for(let a=-HJ;a<=HJ;a++){
   const col0=sparseR[(r%pp)*pp+mp(a)].cols;
   for(const e of C[m2(r+a)]){
    const col=col0[e.a];if(!col.length)continue;
    for(const f of adj[e.s][e.b]){
     const b=e.h,c=f.h,v=a+b+c;if(v<1)continue;
     const d=(a!==0)+(b!==0)+(c!==0)-1,z=ww(a,b,c,v)*e.w*f.w*cap2(e,f,0),o=td(v,d,0,f.b);
     for(let j=0;j<col.length;j+=2)Out[o+col[j]*D]+=z*col[j+1];
    }
   }
  }
  // Two caustics separated by one regular slot.
  for(const e of C[r]){
   const a=e.h,rs=e.s%pp;
   for(let b=-HJ;b<=HJ;b++){
    const row=sparseR[rs*pp+mp(b)].rows[e.b];
    for(let j=0;j<row.length;j+=2)for(const f of adj[m2(e.s+b)][row[j]]){
     const c=f.h,v=a+b+c;if(v<1)continue;
     const d=(a!==0)+(b!==0)+(c!==0)-1,z=ww(a,b,c,v)*e.w*f.w*cap2(e,f,b);
     Out[td(v,d,e.a,f.b)]+=z*row[j+1];
    }
   }
  }
 }
 if(modeN!=="two"){
  // Three caustics; test linear kernel exactly before multiplying cap factors.
  for(const e of C[r])for(const f of adj[e.s][e.b])for(const g of adj[f.s][f.b]){
    const a=e.h,b=f.h,c=g.h,v=a+b+c;if(v<1)continue;
    const z=ww(a,b,c,v);if(!z)continue;
    const d=(a!==0)+(b!==0)+(c!==0)-1;
    const sup=cap3(e,f,g);
    Out[td(v,d,e.a,g.b)]+=z*e.w*f.w*g.w*sup;
  }
 }
 for(let v=1;v<=NV;v++)for(let d=0;d<3;d++)for(let e=d;e<3;e++){
  const x=td(v,d,0,0),y=td(v,e,0,0);
  let sc=0;for(let j=0;j<P2;j++)sc+=Out[x+j]*Out[y+j];
  Gram[d*3+e]+=sc;
 }
}
if(41n**99n>=680457347073n**2n*10n**136n)throw Error("strict simple Gaussian scale");
const amp=.680457347073;
const global=(1+1e-6)*2*5/(pp*pp)*(amp**6)/(2*3.14159265)**6/Number(M0)**6;
const G=Array.from({length:3},(_,i)=>Array.from({length:3},(_,j)=>Gram[Math.min(i,j)*3+Math.max(i,j)]*global));
const gramCaps=[[1.0269e-8,4e-13,3.5e-12],[4e-13,7.44e-12,1.806e-10],[3.5e-12,1.806e-10,0.0000011477]];
if(!G.every((row,i)=>row.every((v,j)=>v>=0&&v<gramCaps[i][j])))throw Error("strict rational enclosing Gram entries");
let cost=0;
for(let j=0;j<1024;j++){
 const u=j/1024,v=(j+1)/1024;
 const prior=Math.hypot(.153+.007293+.018131*(1-u*u),2.159*v);
 let g=0;for(let a=0;a<3;a++)for(let b=0;b<3;b++)g+=G[a][b]*v**(a+b);
 cost+=24/1024*prior*Math.sqrt(g);
}
if(!Number.isFinite(cost)||cost>=.01448||rareDeep!==56)throw Error("strict two/three caustic k12 upper or exceptional catalogue");
console.log(JSON.stringify({mode:modeN,endR,seconds:(Date.now()-T0)/1000,G,cost,nkeys:mcache.size,rareDeep,largeMoment}));
