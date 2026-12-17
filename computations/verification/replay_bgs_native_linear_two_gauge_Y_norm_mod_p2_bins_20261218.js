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

function scan(J, capNumerator){
 const L=2*J;
 let A=0n,Ainv=0n,divsum=0n;for(let v=1;v<=L;v++){for(let h=-J;h<=J;h++)if(h&&Math.abs(v-h)<=J){const d=BigInt(h*h*v*v);A+=2n*(S/d+1n);Ainv+=2n*((S*BigInt(4+40*(v%41===0)))/(5n*d)+1n);if(v%41===0)divsum+=16n*(S/d+1n);}}
 function B(t){
  const sums=[0n,0n];
  for(let k=1;k<=E;k++){
   const q=PP[k],theta=mod(t.th,q),rho=mod(t.rh,q);
   if(q===41n){const a=Number(theta),c=Number(rho);for(let v=-L;v<=L;v++)if(v){
    const lo=Math.max(-J,v-J),hi=Math.min(J,v+J);
    for(let j=0;j<2;j++){const d=j?-c:c,r=((v*a+d-lo)%41+41)%41;
      for(let h=lo+r;h<=hi;h+=41)if(h)sums[j]+=S/BigInt(h*h*v*v)+1n;}
   }}
   else for(let v=-L;v<=L;v++)if(v){const lo=Math.max(-J,v-J),hi=Math.min(J,v+J),x=BigInt(v)*theta;
    for(let j=0;j<2;j++){const d=j?-rho:rho;let h=mod(x+d,q);if(h>q/2n)h-=q;if(h&&h>=lo&&h<=hi){const f=Number(h);sums[j]+=S/BigInt(f*f*v*v)+1n;}}
   }
  }
  if(sums[0]!==sums[1])throw Error("signed raw Weyl alias masses must match exactly after paired outputs");
  return sums[0]+sums[1];
 }


 const by=Array(1682).fill(0n);
 for(const t of pairs){
  const u=t.kind==="tan"?(41n*B(t))/5n+1n:0n;
  for(const [cl,w] of Object.entries(t.co)){const c=+cl;
   const val=t.kind==="inv"?(c===0?divsum:(A*BigInt(w))/LLOW+1n):(c===t.tc0?u:(A*BigInt(t.wt[c]))/LLOW+1n);
   by[t.kind==='inv'&&c===0?1681:c]+=t.w*(isqrt(val*S)+1n);
  }
 }
 const z=isqrt(by.reduce((a,b)=>a+b*b,0n))+1n;
 const denominator=100000000n*628n**2n*4000n**2n*W*W*S;
 const factor=5646613n*10000n;
 if(z*factor*100000n>=BigInt(capNumerator)*denominator)throw Error("invariant Y guard");const seamGap=J===100?368999n:369999n;if(z*factor*100000000n>=seamGap*denominator)throw Error("exact seam headroom");
 console.log({J,cap:Number(z*factor)/Number(denominator),strictUpper:capNumerator/100000, largest:by.map(v=>Number(v*factor)/Number(denominator)).sort((a,b)=>b-a).slice(0,12)});
}
scan(100,369);scan(200,370);