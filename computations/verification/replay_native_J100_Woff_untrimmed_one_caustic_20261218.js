"use strict";
// Standalone Node.js native phase-residue norm upper only; no native trace evaluation.
const p=41n,E=16, PP=[1n]; for(let j=1;j<=E+1;j++)PP.push(PP[j-1]*p);const Z=PP[E],ZM=PP[E+1];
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
   const e={r,s:m2(r+h),h,a,b,w,type};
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
let RTwo=null,WF=null,WL=null;
const SS=pp*LN*(NV+1)*3;
const R2base=(r,a,b)=>((r*pp+a)*pp+b)*P2;
const Wbase=(h,v,d)=>((h+HJ)*(NV+1)*3+v*3+d)*pp;
if(parts!=="center"){
 RTwo=new Uint32Array(pp*pp*pp*P2);
 for(let r=0;r<pp;r++)for(let a=0;a<pp;a++)for(let b=0;b<pp;b++){
  const rs=sparseR[r*pp+a].rows,ls=sparseR[(r+a)%pp*pp+b].rows, j=R2base(r,a,b);
  for(let u=0;u<D;u++)for(let g=0;g<rs[u].length;g+=2){
   const v=rs[u][g],w=rs[u][g+1];
   for(let f=0;f<ls[v].length;f+=2){
    const d=j+u*D+ls[v][f],q=RTwo[d]+w*ls[v][f+1];
    if(q>=2**32)throw Error('two product integer overflow');
    RTwo[d]=q;
   }
  }
 }
 // Exact double indexing; stored Float32 upper via 1+2^-21 dominates every summand/round here.
 WF=new Float32Array(SS);WL=new Float32Array(SS);
 const fac=1+2**-21;
 // Accumulation into Float32 has at most 5 harmonic summands per residue.
 for(let h=-HJ;h<=HJ;h++)for(let v=1;v<=NV;v++){
  for(let u=Math.max(-HJ,v-h-HJ);u<=Math.min(HJ,v-h+HJ);u++){
   const z=v-h-u,d=(h!==0)+(u!==0)+(z!==0)-1;
   const k=Wbase(h,v,d)+mp(u);
   WF[k]=(WF[k]+ww(h,u,z,v))*fac;
   WL[k]=(WL[k]+ww(u,z,h,v))*fac;
  }
 }
}
const out=new Float64Array(3*(NV+1)*P2), Gram=new Float64Array(9);
const td=(v,d,a,b)=>(v*3+d)*P2+a*D+b;
const trace=[];
const start=Date.now(),endR=PP2;
for(let r=0;r<endR;r++){
 out.fill(0);
 if(parts!=="center"){
  // Causal first factor.
  for(const e of C[r])for(let v=1;v<=NV;v++){
   const hp=e.h, sr=e.s%pp, nc=mp(v-hp);
   for(let d=0;d<3;d++){
    const j=Wbase(hp,v,d),o=td(v,d,e.a,0);
    for(let u=0;u<pp;u++){const f=WF[j+u];if(!f)continue;
     const w=f*e.w, q=R2base(sr,u,mp(nc-u))+e.b*D;
     for(let z=0;z<D;z++)out[o+z]+=w*RTwo[q+z];
    }
   }
  }
  // Causal last factor.
  for(let v=1;v<=NV;v++)for(const e of CT[m2(r+v)]){
   const hp=e.h, sr=r%pp, nc=mp(v-hp);
   for(let d=0;d<3;d++){
    const j=Wbase(hp,v,d),o=td(v,d,0,e.b);
    for(let u=0;u<pp;u++){const f=WL[j+u];if(!f)continue;
     const w=f*e.w, q=R2base(sr,u,mp(nc-u))+e.a;
     for(let z=0;z<D;z++)out[o+z*D]+=w*RTwo[q+z*D];
    }
   }
  }
 }
 if(parts!=="ends"){
  for(let a=-HJ;a<=HJ;a++){
   const B=sparseR[r%pp*pp+mp(a)].cols;
   for(const e of C[m2(r+a)]){
    const j=e.h,rs=e.s%pp, col=B[e.a];if(!col.length)continue;
    for(let c=Math.max(-HJ,1-a-j);c<=HJ;c++){
     const row=sparseR[rs*pp+mp(c)].rows[e.b];if(!row.length)continue;
     const v=a+j+c,d=(a!==0)+(j!==0)+(c!==0)-1,f=ww(a,j,c,v)*e.w;
     if(!f)continue;
     const off=td(v,d,0,0);
     for(let g=0;g<col.length;g+=2)for(let q=0;q<row.length;q+=2){
      out[off+col[g]*D+row[q]]+=f*col[g+1]*row[q+1];
     }
    }
   }
  }
 }
 for(let v=1;v<=NV;v++)for(let d=0;d<3;d++)for(let e=d;e<3;e++){
  const x=td(v,d,0,0),y=td(v,e,0,0);
  let sc=0;for(let j=0;j<P2;j++)sc+=out[x+j]*out[y+j];
  Gram[d*3+e]+=sc;
 }
}
if(41n**99n>=680457347073n**2n*10n**136n)throw Error("strict simple Gaussian scale");
const amp=.680457347073;
const global=(1+1e-6)*2*5/(pp*pp)*(amp**6)/(2*3.14159265)**6/Number(M0)**6;
const G=Array.from({length:3},(_,i)=>Array.from({length:3},(_,j)=>Gram[Math.min(i,j)*3+Math.max(i,j)]*global));
const gramCaps=[[3.883e-12,7.552e-13,1.143e-11],[7.552e-13,3.571e-10,1.461e-10],[1.143e-11,1.461e-10,6.598e-9]];
if(!G.every((row,i)=>row.every((v,j)=>v>=0&&v<gramCaps[i][j])))throw Error("strict rational enclosing Gram entries");
let cost=0;
for(let j=0;j<1024;j++){
 const u=j/1024,v=(j+1)/1024;
 const prior=Math.hypot(.153+.007293+.028*(1-u*u),2.159*v);
 let g=0;for(let a=0;a<3;a++)for(let b=0;b<3;b++)g+=G[a][b]*v**(a+b);
 cost+=24/1024*prior*Math.sqrt(g);
}
if(!Number.isFinite(cost)||cost>=.00116)throw Error("strict one-caustic k12 upper");
console.log(JSON.stringify({parts,endR,seconds:(Date.now()-start)/1000,G,cost}));
