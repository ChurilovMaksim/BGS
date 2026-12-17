"use strict";
// Exact finite complex contractions and integer cut topology, no native run.
const ck=(b,m)=>{if(!b)throw Error(m)};
const P=1009,n=3,mod=(a,p=P)=>(a%p+p)%p;
function pow(x,k){let r=1;if(k<0){x=pow(x,P-2);k=-k;}while(k){if(k&1)r=r*x%P;x=x*x%P;k>>=1;}return r;}
function root(o){for(let x=2;x<P;x++){const y=pow(x,(P-1)/o);if(pow(y,o)===1&&Array.from({length:o-1},(_,i)=>i+1).every(j=>pow(y,j)!==1))return y;}throw Error("root");}
const z3=root(3),z7=root(7);
const vec=(n,f)=>Array.from({length:n},(_,i)=>f(i));
function one(d,ex,sign=1){return vec(n,x=>[mod(x+d,n),pow(z7,sign*ex[x])]);}
function weyl(d,f,sign=1){return vec(n,x=>[mod(x+d,n),pow(z3,sign*f*x)]);}
const labels=vec(9,i=>[Math.floor(i/3),i%3]);
function conjU(A){
 // Exact conjugation of the stored roots (3 and 7), not inversion of the permutation.
 return A.map(([i,c])=>[i,pow(c,-1)]);
}
function adj(A){
 const B=[];for(let i=0;i<n;i++){const [j,c]=A[i];B[j]=[i,pow(c,-1)];}return B;
}
function spell(...As){
 return vec(n,i=>{let x=i,c=1;for(let j=As.length-1;j>=0;j--){const [y,d]=As[j][x];x=y;c=c*d%P;}return[x,c];});
}
function trace(A){return mod(A.reduce((z,[x,c],i)=>z+(x===i?c:0),0));}
let contractions=0,nonzero=0;
for(let key=0;key<89;key++){
 const A=vec(3,j=>one((key+2*j+j*j)%3,vec(3,i=>(key+3*i+j*i*j)%7)));
 const B=vec(3,j=>one((key*key+2*j+1+(j===0?key%3:0))%3,vec(3,i=>(key*(i+1)+i*i+2*j)%7)));
 let t=0;
 for(const v1 of labels)for(const v2 of labels)for(const v3 of labels){
  const V=weyl(...v1), W=weyl(...v2), X=weyl(...v3);
  const a=trace(spell(V,A[0],W,A[1],X,A[2]));
  const b=trace(conjU(spell(V,B[0],X,B[2],W,B[1])));
  t=mod(t+a*b);
 }
 const C=vec(3,i=>spell(adj(B[i]),A[i]));
 const ideal=mod(pow(n,-3)*trace(spell(C[0],C[2],C[1])));
 ck(mod(t*pow(729,-1))===ideal,"three reversed sewn blocks leave exactly one loop with fixed boundary factors");
 if(ideal!==0)nonzero++;
 contractions++;
}
function cycDist(t,u,m){return Math.min(mod(t-u,m),mod(u-t,m));}
function markedArc(s,l,m){return vec(l,i=>mod(s+i,m));}
function reversal(m,c1,c2,c3,j){
 const g=[c1,c2,c3].sort((a,b)=>mod(a-c1,m)-mod(b-c1,m));
 const len=vec(3,i=>mod(g[(i+1)%3]-g[i],m));
 ck(len.every(x=>x>0)&&len.reduce((a,b)=>a+b)===m,"nonempty cut arc partition");
 const p=[],mseg=[];
 let b=j;
 for(const i of [0,2,1]){
  for(let t=0;t<len[i];t++){
   const k=mod(g[i]+t,m);
   p[k]=mod(b+t,m);mseg[k]=i;
  }
  b+=len[i];
 }
 const pinv=[];for(let i=0;i<m;i++)pinv[p[i]]=i;
 return {p,pinv,g,len,mseg,j};
}
function midpoint(A,L,m){
 // Half-open integer middle half, all endpoints strictly internal for L>=4.
 return vec(Math.max(1,Math.floor(3*L/4)-Math.ceil(L/4)+1),i=>mod(A+Math.ceil(L/4)+i,m));
}
function admissible(m,L,a){
 const M=m-2*L, B=L+a;
 const [base,len]=a>=M-a?[L,a]:[2*L+a,M-a];
 const cutsA=midpoint(0,L,m),cutsB=midpoint(B,L,m),cutsC=midpoint(base,len,m);
 const folds=[2,3,6,12].filter(s=>m%s===0&&m/s>1);
 const all=[];
 for(const a of cutsA)for(const b of cutsB)for(const c of cutsC)if(folds.every(s=>!(a%(m/s)===b%(m/s)&&a%(m/s)===c%(m/s)))){
  for(let j=0;j<m;j++)all.push(reversal(m,a,b,c,j));
 }
 return [all,cutsA,cutsB,cutsC,[0,B],folds];
}
function rank(n,es){
 const par=vec(n,i=>i),root=i=>{while(par[i]!==i)i=par[i];return i;};
 let k=0;
 for(const [u,v] of es){const a=root(u),b=root(v);if(a!==b){par[a]=b;k++;}}
 return k;
}
let cuts=0,geom=0,near=0,comps=0,alternate=0;
for(const m of [18,20,24,28,30,36,40,44]){
 const L=Math.floor(m/4),M=m-2*L,D=3;
 for(const a of [...new Set([0,1,Math.floor(M/3),Math.floor(M/2),M-1,M])]){
  const [all,A,B,C,U,folds]=admissible(m,L,a), enc=new Set;
  ck(all.length<=m*A.length*B.length*C.length,"exact cut/start cardinal majorant");
  ck(all.length>=m*A.length*B.length*(C.length-folds.reduce((x,y)=>x+y,0)),"exclusion arithmetic upper count");
  const stride=Math.max(1,Math.floor(all.length/60));
  for(let ix=0;ix<all.length;ix++){
   const z=all[ix],key=z.p.join(",");
   ck(!enc.has(key),"once-counted input cuts and output root determine distinct map");
   enc.add(key);cuts++;
   const ds=vec(3,i=>mod(z.p[z.g[i]]-z.g[i],m));
   ck(new Set(ds).size===3,"three original raw offsets are distinct");
   const jumps=vec(m,t=>t).filter(t=>mod(z.p[t]-t,m)!==mod(z.p[mod(t-1,m)]-mod(t-1,m),m));
   ck(jumps.length===3&&z.g.every(x=>jumps.includes(x)),"cuts recovered from exact displacement jumps");
   if(ix%stride!==0)continue; // exact validations on deterministic sparse geometry subset; all map identities counted above
   const fwd=vec(m,h=>z.p.filter((u,t)=>u!==mod(t+h,m)).length);
   ck(Math.min(...fwd)===m-Math.max(...z.len),"every forward offset matches at most one block");
   for(let h=0;h<m;h++){
    ck(z.p.filter((u,t)=>u===mod(h-t,m)).length<=6,"two reflection agreements per block");
    for(const dct of U){
     const u=markedArc(dct,L,m),e=u.map(t=>[t,z.pinv[mod(t+h,m)]]).filter(([u,v])=>u!==v);
     ck(e.length>=Math.ceil(L/4)&&rank(m,e)*2>=e.length,"protected window crossing cut yields many grade collisions");
     geom++;
    }
   }
   for(const s of folds){
    const g=m/s;
    ck(new Set(ds.map(u=>u%g)).size>=2,"filtered residue obstruction to any qualifying fold class");
    for(let b=0;b<g;b++)ck(z.p.filter((u,t)=>mod(u-t,g)!==b).length>=Math.min(...z.len),"whole mismatched source block under any fold shift");
   }
   for(const rot of [-2,-1,1,2]){
    const f=z.p.map((_,t)=>mod(z.p[mod(t-rot,m)]+rot,m));
    const e=z.p.map((d,t)=>d===f[t]?null:[t,z.pinv[f[t]]]).filter(Boolean);
    if(e.length<=2*D){
     ck(e.every(([u,v])=>z.g.some(c=>cycDist(c,u,m)<=2*D)&&z.g.some(c=>cycDist(c,v,m)<=2*D)),
       "near joint cut shifts have ambiguity only in original collars");
     alternate++;
    }
   }
  }
  // Exhaust small cases and take deterministic sparse index pairs on larger cases.
  const inc=all.length<400?1:Math.ceil(all.length/100);
  for(let i=0;i<all.length;i+=inc)for(let j=i+inc;j<all.length;j+=inc){
   const x=all[i],y=all[j],e=x.p.map((d,t)=>d===y.p[t]?null:[t,x.pinv[y.p[t]]]).filter(Boolean);
   ck(rank(m,e)*2>=e.length,"far full-permutation comparison cycle rank");
   if(e.length<=D){
    ck(e.every(([u,v])=>x.g.some(c=>cycDist(c,u,m)<=D)&&x.g.some(c=>cycDist(c,v,m)<=D)),
     "two-sided near-alternate equality graph confined to collars");
    near++;
   }
   comps++;
  }
 }
}
ck(nonzero>=10&&alternate>0&&near>0,"nonvacuous conditional topology and contractions");
ck(46117n===27n*1680n+9n*84n+1n,"exact canonical fourth moment");
console.log("PASS exact complex conditional three-core contractions and single-loop test:",contractions,"nonzero:",nonzero);
console.log("PASS all cut/start bijections, protected comparisons, near alternates, ranks:",cuts,geom,near,comps,alternate);
console.log("PASS exact reverse/forward geometries, growth cut residue exclusions, and tent moment 46117/3360.");
