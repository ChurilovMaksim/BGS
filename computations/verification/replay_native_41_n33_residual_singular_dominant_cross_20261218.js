"use strict";
// Exact primitive E-singular/regular dominant Gram crossing by source/target incidence.
const pp=41,mod=x=>((x%pp)+pp)%pp,H=[1,37,16,18,10],id=x=>Math.min(...H.map(g=>mod(g*x)));
const inv=Array.from({length:pp},(_,i)=>i?[...Array(pp).keys()].find(j=>mod(i*j)===1):0);
const rr=b=>({0:4,1:2,6:-1,7:-2,8:-1}[Math.abs(b)]??0),a=[];
const gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return a;};
const isqrt=x=>{if(!x)return 0n;let y=1n<<BigInt(Math.ceil(x.toString(2).length/2));for(;;){const k=(y+x/y)>>1n;if(k>=y)return y;y=k;}};
const sc=10n**8n;
for(let l=-1;l<=1;l++)for(let b=-9;b<=9;b++){
  const x=l?-3*rr(b):2000*+(Math.abs(b)===7)+100*rr(b)-400*+(b===0);
  const y=l?-4*l*rr(b):5*(rr(b+1)-rr(b-1));if(!x&&!y)continue;
  a.push({u:mod(-l-17*b),K:mod(29*(l*l-2*b*b)),dom:!l&&Math.abs(b)===7,w:(isqrt(BigInt(x*x+y*y)*sc*sc)+4000n)/4000n});
}
const top=a.filter(x=>x.dom),res=a.filter(x=>!x.dom);
let L=1n;for(let j=1n;j<=200n;j++)L=L*j/gcd(L,j);
const caps=[];
for(const J of [100,200]){
 let pos=0n,nb=0;
 for(const e of res){
  const r=mod(-e.K*inv[4]),src=id(-e.u*inv[2]),tgt=id(e.u*inv[2]);
  for(let h=-J;h<=J;h++)if(h){
   const U=[];
   for(const b of top)for(let y=1;y<pp;y++){
     if(mod(b.K*y*y+(h+b.K)*y-r)||!mod(2*b.K*y+h+b.K))continue;
     const s0=id(b.u*y);
     const t0=y===pp-1?100+id(b.u*inv[mod(h-b.K)]):id(b.u*(y+1));
     U.push({s:s0,t:t0});
   }
   let cnt=0; for(const a1 of U)for(const a2 of U)if(a1.s===tgt&&a2.s===src&&a1.t===a2.t)cnt++;
   nb+=cnt;pos+=BigInt(cnt)*e.w*(L/BigInt(Math.abs(h)));
  }
 }
 // Per eligible branch: .45² kappa (s sqrt N) /(2 pi p^(3/2)).
 const n=pos*2025n*5646613n*680457347073n*100000n*1000000n;
 const d=L*sc*10000n*100000000n*1000000000000n*2n*314159n*41n*6403124n;
 if(6403124n**2n>=41n*1000000n**2n)throw Error("sqrt p lower");
 const lowerN=41n**99n;if(lowerN>=680457347073n**2n*10n**136n)throw Error("s sqrt N upper");
 const cap=J===100?960n:1090n;if(n*100000000n>=cap*d)throw Error("strict E singular versus regular dominant bound");
 caps.push({J,cases:nb,harmonic:Number(pos*10n**14n/(L*sc))/1e14,bound:Number(n*10n**15n/d)/1e15});
}

const clean=[],signedH=new Set([...H,...H.map(x=>pp-x)]);
for(let R=1;R<pp;R++){
 const roots=Array.from({length:pp-2},(_,j)=>j+2).filter(z=>mod(-98*z-R*(z-1)**2)===0);
 // a.K = 29 C. A residual mode is singular iff 4 R + C vanishes (in this scaled R).
 if(!roots.length||signedH.has(roots[0])||res.some(e=>mod(4*29*R+e.K)===0))continue;
 const ports=new Set(roots.flatMap(z=>[id(37*inv[z-1]),id(-37*inv[z-1])]));
 if(ports.size!==4)throw Error("active labels are four primitive ports");
 clean.push(R);const r=mod(29*R);
 for(let h=0;h<pp;h++){
  const U=[];
  for(const d of top)for(let y=1;y<pp;y++){
   if(mod(d.K*y*y+(h+d.K)*y-r)||!mod(2*d.K*y+h+d.K))continue;
   U.push([id(d.u*y),y===pp-1?100+id(d.u*inv[mod(h-d.K)]):id(d.u*(y+1))]);
  }
  for(let i=0;i<U.length;i++)for(let j=i+1;j<U.length;j++)
   if(U[i][0]===U[j][0]&&U[i][1]===U[j][1]&&ports.has(U[i][0]))
     throw Error("unmatched Gram cannot contribute to the active diagonal");
 }
}
if(clean.toString()!=="3,6,8,9,12,13,22,24,25,27,29,35,36,40")throw Error("literal active center list");
console.log(JSON.stringify({caps,clean}));

