"use strict";
// Standalone Node.js scalar replay: directed integer arithmetic and raw residue catalogue only.
// No physical computation, no native matrices/traces, no W575.
const J=Number(process.argv[2]||200);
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
const BN=p*p, LLOW=5n*p, H2=[];
for(let z=1n,j=0n;j<LLOW;j++,z=mod(z*lam,BN)) H2.push(z);
if(new Set(H2).size!==205)throw Error("exact low norm subgroup");
const inv2z=new Map(H2.map(z=>[z,inv(z,BN)]));
const pairs=[];let ic=0,tc=0;
for(const a of marks)for(const b of marks){
 const co={};for(const z of H2){const n=Number(mod(BigInt(a.C+b.C)+a.u*b.v*z+b.u*a.v*inv2z.get(z),BN));co[n]=(co[n]??0)+1;}
 const w=a.a*b.a, tag=Math.abs(a.b)===7&&a.l===0&&Math.abs(b.b)===7&&b.l===0?"top":"mixed";
 if(a.C===b.C&&H.has(mod(-b.u*inv(a.u,p),p))){if(co[0]!==41||Object.values(co).reduce((a,b)=>a+b,0)!==205)throw Error("entire divided bin has one modp class");ic++;pairs.push({w,tag,kind:"inv",co});continue;}
 const r=mod(b.u*a.v*inv(a.u*b.v)),z0=[...H].find(z=>mod(z*z-r,p)===0n);
 const multiplicity=new Map();
 function reducedOutput(z){return [mod(a.u*z+b.u,p),mod(a.v*inv(z,p)+b.v,p)];}
 for(const y of H){
  const y2=mod(r*inv(y,p),p);
  let m=1;
  if(H.has(y2)&&y2!==y){
   const [a0,b0]=reducedOutput(y),[a1,b1]=reducedOutput(y2);
   if((!a0&&!b0)||(!a1&&!b1))throw Error("nonprimitive regular reduced output");
   if(a0!==0n&&a1!==0n){
    const g=mod(a1*inv(a0,p),p);
    if(H.has(g)&&mod(g*b1-b0,p)===0n)m=2;
   }else if(a0===0n&&a1===0n&&H.has(mod(b0*inv(b1,p),p)))m=2;
  }
  multiplicity.set(y,m);
 }
 const wt={};
 for(const z of H2){
  const n=Number(mod(BigInt(a.C+b.C)+a.u*b.v*z+b.u*a.v*inv2z.get(z),BN));
  wt[n]=(wt[n]??0)+multiplicity.get(mod(z,p));
 }
 if(z0===undefined){pairs.push({w,tag,kind:"plain",co,wt});continue;}
 tc++;
 const z=lift(r,z0),u=mod(a.u*z);
 if(mod(u+b.u,p)===0n)throw Error("nonunit regular");
 pairs.push({w,tag,kind:"tan",co,wt,tc0:Number(mod(BigInt(a.C+b.C)+a.u*b.v*z+b.u*a.v*inv(z,BN),BN)),th:mod(u*inv(u+b.u)),rh:mod(cEta*a.u*b.v*z)});
}
if(ic!==36||tc!==316||mod(cEta,1681n)!==29n||pairs.length!==1024)throw Error('catalog guard');
for(const t of pairs)if(t.kind==="tan"){
 if(t.co[t.tc0]!==41||Object.entries(t.co).some(([bin,c])=>Number(bin)!==t.tc0&&Number(bin)%41===t.tc0%41))throw Error("critical norm bin exactly tangent class");
}



const piL=314159265n, piD=100000000n;
function v_p(n){let v=0n;for(n=BigInt(n);n%p===0n;n/=p)v++;return v;}
function makeTail(L){
 const min=BigInt(L+1),maxSupport=1n<<80n;
 if(2n*maxSupport>=PP[E])throw Error("unexpected alias cutoff");
 const N=41n**33n, T=5n*41n**32n;
 const ksB=[0n,0n,0n],invB=[0n,0n,0n];
 for(let v=1;v<=L;v++){
   let row=0n;
   for(let h=L+1;h<=L+v;h++)row+=3n*S/BigInt(h*h)+1n;
   // Full positive tail <= 1/L, by monotone integral. Negative symmetric.
   row+=2n*S/BigInt(L)+1n;
   ksB[0]+=2n*row;invB[0]+=16n*v_p(v)*row;
   {const q=row/BigInt(v*v)+1n;ksB[2]+=2n*q;invB[2]+=16n*v_p(v)*q;if(v>J){ksB[1]+=2n*q;invB[1]+=16n*v_p(v)*q;}}
 }
 function exactUpper(t){
   const u=[0n,0n,0n];
   for(let k=1;k<=E;k++){
     const q=PP[k],theta=mod(t.th,q),rho=mod(t.rh,q),rr=2n*min+q;
     for(let v=1;v<=L;v++){
       const vv=BigInt(v),V=vv*theta,maxh=min+vv-1n;
       let twice=0n;
       for(let j=0;j<2;j++){
         const c=mod(V+(j?-rho:rho),q);
         const a=min+mod(c-min,q), b=min+mod(-c-min,q);
         // All h in the class beyond both signs of L are included. Exact true finite
         // support sits inside this extension; directed upper of all positive terms.
         // Integral for k≥1 from a+q/2 follows from convexity on midpoint cells.
         if(a<=maxSupport) twice+=(S/(a*a)+1n)+(2n*S/(q*(2n*a+q))+1n);
         if(b<=maxSupport) twice+=(S/(b*b)+1n)+(2n*S/(q*(2n*b+q))+1n);
         for(let h=a;h<=maxh;h+=q)twice+=3n*S/(h*h)+1n;
       }
       u[0]+=twice;
       {const q=twice/BigInt(v*v)+1n;u[2]+=q;if(v>J)u[1]+=q;}
     }
   }
   // One sign on the full symmetric +/- v domain equals both signs on v>0.
   return u.map(x=>2n*p*x/5n+1n);
 }
 const bins=Array.from({length:3},()=>Array(1682).fill(0n));
 for(const t of pairs){
   const tant=t.kind==="tan"?exactUpper(t):[0n,0n,0n];
   for(const [cl,m] of Object.entries(t.co)){
     const c=Number(cl),div=t.kind==="inv"&&c===0;
     for(let i=0;i<3;i++){
       const v=t.kind==="inv"?(div?invB[i]:(ksB[i]*BigInt(m))/LLOW+1n):(c===t.tc0?tant[i]:(ksB[i]*BigInt(t.wt[c]))/LLOW+1n);
       bins[i][div?1681:c]+=t.w*(isqrt(v*S)+1n);
     }
   }
 }
 const result=bins.map((bb,i)=>{
   const d=i===0?1n:2n,z=isqrt(bb.reduce((a,b)=>a+b*b,0n))+1n;
   const den=100000000n*(2n*piL)**d*4000n**2n*W*W*S;
   const fac=5646613n*piD**d;
   const num=z*fac;
   return {num,den,upper:Number(num)/Number(den)};
 });
 return result;
}

function vr(v){let a=0n;for(v=BigInt(v);v%p===0n;v/=p)a++;return a;}
function scan(L){
 const maxnu=2*L, R=BigInt(L);
 const f=Array.from({length:2*L+1},(_,j)=>Math.abs(j-L)>J?S/BigInt((j-L)*(j-L))+1n:0n);
 const pref=Array(2*L+2).fill(0n), pref41=Array(2*L+42).fill(0n);
 for(let i=0;i<=2*L;i++){pref[i+1]=pref[i]+f[i];pref41[i+41]=pref41[i]+f[i];}
 const sum=(a,b)=>a>b?0n:pref[b+L+1]-pref[a+L];
 const sum41=(a,b,res)=>{
  const i=a+((res-a)%41+41)%41;
  if(i>b)return 0n;
  const j=b-((b-res)%41+41)%41;
  return pref41[j+L+41]-pref41[i+L];
 };
 const dirs=[[-L,-J-1],[J+1,L]];
 const rows=Array(maxnu+1);
 const all=[0n,0n,0n],div=[0n,0n,0n];
 function accumulate(v,x,y,bb,comp){
   const z=v>J?(4n*x+y)/BigInt(v*v)+1n:0n;
   const r=[x,y,z];
   for(let i=0;i<3;i++)bb[i]+=comp*r[i];
 }
 for(let v=1;v<=maxnu;v++){
  const low=[],high=[];
  for(const [a,b] of dirs){
   const A=Math.max(a,v-L),B=Math.min(b,v+L);
   if(A>B)continue;
   const C=Math.max(A,v-J),D=Math.min(B,v+J);
   if(C<=D){low.push([C,D]);if(A<C)high.push([A,C-1]);if(D<B)high.push([D+1,B]);}
   else high.push([A,B]);
  }
  rows[v]=[low,high];
  const x=low.reduce((a,[i,j])=>a+sum(i,j),0n),y=high.reduce((a,[i,j])=>a+sum(i,j),0n);
  accumulate(v,x,y,all,2n);
  accumulate(v,x,y,div,16n*vr(v));
 }
 function tan(t){
  const out=[0n,0n,0n];
  for(let k=1;k<=E;k++){
   const q=PP[k],th=mod(t.th,q),rh=mod(t.rh,q);
   for(let v=1;v<=maxnu;v++){
    const [low,high]=rows[v];
    let x=0n,y=0n;
    if(k===1){
       const a=Number(th),b=Number(rh),d=v*a;
       for(const [i,j] of low)x+=sum41(i,j,d+b)+sum41(i,j,d-b);
       for(const [i,j] of high)y+=sum41(i,j,d+b)+sum41(i,j,d-b);
    }else{
       const d=BigInt(v)*th;
       for(const [I,y0] of [[low,0],[high,1]])for(const [i,j] of I){
        const a=BigInt(i), b=BigInt(j);
        let x1=0n;
        for(const r of [d+rh,d-rh])for(let h=a+mod(r-a,q);h<=b;h+=q)x1+=f[Number(h)+L];
        if(y0===0)x+=x1;else y+=x1;
       }
    }
    accumulate(v,x,y,out,1n);
   }
  }
  return out.map(w=>2n*p*w/5n+1n);
 }
 const bins=Array.from({length:3},()=>Array(1682).fill(0n));
 for(const t of pairs){
  const tg=t.kind==="tan"?tan(t):[0n,0n,0n];
  for(const [cl,m] of Object.entries(t.co)){
   const c=Number(cl),dv=t.kind==="inv"&&c===0;
   for(let i=0;i<3;i++){
    const v=t.kind==="inv"?(dv?div[i]:(all[i]*BigInt(m))/LLOW+1n):(c===t.tc0?tg[i]:(all[i]*BigInt(t.wt[c]))/LLOW+1n);
    bins[i][dv?1681:c]+=t.w*(isqrt(v*S)+1n);
   }
  }
 }
 return bins.map((b,i)=>{
  const d=i===2?2n:1n, z=isqrt(b.reduce((a,v)=>a+v*v,0n))+1n;
  const num=z*5646613n*100n**d,den=100000000n*628n**d*4000n**2n*W*W*S;
  return {num:num.toString(),den:den.toString(),upper:Number(num)/Number(den)};
 });
}

function val(n){let v=0n;for(n=BigInt(n);n%p===0n;n/=p)v++;return v;}
function cuts(J,cutlist,signs=cutlist.map(_=>1)){
 if(cutlist.some(c=>c<2*J))throw Error("disjoint cutoff required");
 const sorted=[...cutlist].sort((a,b)=>a-b);
 if(signs.length!==cutlist.length||signs.some(s=>Math.abs(s)!==1))throw Error("bad signs");
 for(let i=0;i<cutlist.length;i++)for(let j=i+1;j<cutlist.length;j++)if(signs[i]===signs[j]&&Math.abs(cutlist[i]-cutlist[j])<=J)throw Error("same-sign straddling set not disjoint");
 const X=2,S0=BigInt(J);
 const rows=Array.from({length:J+1},()=>null);
 const all=[0n,0n],dv=[0n,0n];
 function directed(v,h){
  const vn=BigInt(v),a=h-vn;
  return [S*vn*vn/(h*h*a*a)+1n,S/(h*h*a*a)+1n];
 }
 for(let v=1;v<=J;v++){
  const row=rows[v]=Array.from({length:cutlist.length},()=>[]);
  const used=new Set();
  for(let k=0;k<cutlist.length;k++){
   const cut=cutlist[k];
   for(let h=cut+1;h<=cut+v;h++){
    const m=cutlist.reduce((a,S,j)=>a+((S<h&&h<=S+v)?signs[j]:0),0);
    if(Math.abs(m)>1)throw Error("nonunit signed overlap");
    const w=m!==0&&!used.has(h)?directed(v,BigInt(h)):[0n,0n];used.add(h);row[k].push(w);
    for(let i=0;i<X;i++){all[i]+=2n*w[i];dv[i]+=16n*val(v)*w[i];}
   }
  }
 }
 function tancalc(t){
  const u=[0n,0n];
  for(let k=1;k<=E;k++){
   const q=PP[k],theta=mod(t.th,q),rho=mod(t.rh,q);
   for(let v=1;v<=J;v++){
    const V=BigInt(v)*theta;
    for(let j=0;j<2;j++){
     const r=V+(j?-rho:rho);
     for(let i=0;i<cutlist.length;i++){
      const min=BigInt(cutlist[i]+1),end=BigInt(cutlist[i]+v);
      for(let h=min+mod(r-min,q);h<=end;h+=q){
       const d=rows[v][i][Number(h-min)];
       for(let a=0;a<X;a++)u[a]+=d[a];
      }
     }
    }
   }
  }
  return u.map(v=>2n*p*v/5n+1n);
 }
 const bins=Array.from({length:X},()=>Array(1682).fill(0n));
 for(const t of pairs){
   const tg=t.kind==="tan"?tancalc(t):[0n,0n];
   for(const [cl,m] of Object.entries(t.co)){
    const c=Number(cl),div=t.kind==="inv"&&c===0;
    for(let i=0;i<X;i++){
     const v=t.kind==="inv"?(div?dv[i]:(all[i]*BigInt(m))/LLOW+1n):(c===t.tc0?tg[i]:(all[i]*BigInt(t.wt[c]))/LLOW+1n);
     bins[i][div?1681:c]+=t.w*(isqrt(v*S)+1n);
    }
   }
 }
 const result=bins.map((bb,i)=>{
   const d=BigInt(i+1),z=isqrt(bb.reduce((a,b)=>a+b*b,0n))+1n;
   const den=100000000n*(2n*piL)**d*4000n**2n*W*W*S;
   const fac=5646613n*piD**d;
   const num=z*fac;
   return {num,den,upper:Number(num)/Number(den)};
 });
 return result;
}


const Wpath={400:[65536,4096,400],600:[92672,6144,600],800:[110208,8192,800],1200:[19456,1200],2000:[27552,2000]};
const direct200=[38944,2048,200];
function enc(a){return a.map(z=>[String(z.num),String(z.den)]);}
function result(L){
 let base=Wpath[L],short,delta;
 if(!base||!(100===J||200===J))throw Error("certified model");
 const bb=base.slice(0,-1);
 if(J===200){
   short=[...direct200.slice(0,-1)];
   delta=cuts(J,[...base,...short],[...base.map(_=>1),...short.map(_=>-1)]);
 }else{
   // Comparison is to the APPENDED short model in this case, so no path-conversion delta.
   short=base;delta=[{num:0n,den:1n},{num:0n,den:1n}];
 }
 return {L,J,
   Bdirect:enc(makeTail(L)),Bcuts:enc(cuts(L,bb)),products:enc(scan(L)),
   delta:enc(delta),Jdirect:enc(makeTail(J)),Jcuts:enc(cuts(J,short))};
}
const width=Number(process.argv[3]||2000);
if(![100,200].includes(J)||width<=J)throw Error("usage: node replay.js [100|200] [400|600|800|1200|2000]");
process.stdout.write(JSON.stringify(result(width))+"\n");
