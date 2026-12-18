"use strict";
// Exact finite quadruplet sewing and integer geometry only; no native computation.
const ck=(b,m)=>{if(!b)throw Error(m)};
const P=1009,n=2,mod=(a,p=P)=>(a%p+p)%p;
function pow(x,k){let r=1;if(k<0){x=pow(x,P-2);k=-k;}while(k){if(k&1)r=r*x%P;x=x*x%P;k>>=1;}return r;}
function root(o){for(let x=2;x<P;x++){const y=pow(x,(P-1)/o);if(pow(y,o)===1&&Array.from({length:o-1},(_,i)=>i+1).every(j=>pow(y,j)!==1))return y;}throw Error("root");}
const z7=root(7),vec=(n,f)=>Array.from({length:n},(_,i)=>f(i));
function one(d,ex){return vec(n,x=>[mod(x+d,n),pow(z7,ex[x])]);}
function adj(A){const B=[];for(let i=0;i<n;i++){const [j,c]=A[i];B[j]=[i,pow(c,-1)];}return B;}
function spell(A,B){return vec(n,i=>{const [q,s]=B[i],[r,t]=A[q];return[r,s*t%P];});}
function trace(A){return mod(A.reduce((z,[x,c],i)=>z+(x===i?c:0),0));}
function ord(k){return vec(k/4,j=>[4*j,4*j+3,4*j+2,4*j+1]).flat();}
function successors(k){
 const order=ord(k),eta=[];
 for(let i=0;i<k;i++)eta[order[i]]=order[(i+1)%k];
 const sig=vec(k,i=>(i+1)%k);
 const quot=vec(k,j=>eta[mod(j-1,k)]);
 return [sig,eta,quot];
}
function cycles(p){
 const seen=Array(p.length).fill(false),out=[];
 for(let x=0;x<p.length;x++)if(!seen[x]){
  const q=[];for(let y=x;!seen[y];y=p[y]){seen[y]=true;q.push(y);}out.push(q);
 }
 return out;
}
let rewires=0,finiteSew=0,nonzero=0;
for(let k=4;k<=120;k+=4){
 const [sig,eta,quot]=successors(k), v=cycles(quot);
 ck(v.length===k/2&&v.every(c=>c.length===2),"exact two-cycle quotient on each number of quartets");
 for(let i=0;i<k;i++){
  const pi=4*Math.floor(i/4)+mod(i+2,4);
  ck(eta[i]===sig[pi]&&eta[i]!==sig[i],"lower successor relation and all genuine cuts");
 }
 rewires++;
}
for(const k of [4,8])for(let q=0;q<45;q++){
 const [sig,eta,quot]=successors(k);
 const A=vec(k,j=>one(mod(q+j+j*j,n),vec(n,i=>(q+j+i*(1+j))%7)));
 const B=vec(k,j=>one(mod(q*q+j*j+iBit(q,j),n),vec(n,i=>(q*(i+1)+i*i+j)%7)));
 function iBit(q,j){return (q>>(j%5))&1;}
 const C=vec(k,j=>spell(adj(B[j]),A[j]));
 let exact=0;
 // Sum all identified row indices after taking the independent exact scalar pair-covariances.
 for(let mask=0;mask<(1<<k);mask++){
  let t=1;
  for(let i=0;i<k;i++){
   const r=(mask>>eta[i])&1,v=(mask>>sig[i])&1,[a,c]=C[i][v];
   if(r!==a){t=0;break;}t=t*c%P;
  }
  exact=mod(exact+t);
 }
 const invEta=vec(k,j=>eta.indexOf(j));
 let assembled=1;
 for(const loop of cycles(quot)){
  let pr=one(0,[0,0]);for(const r of loop)pr=spell(pr,C[invEta[r]]);
  assembled=mod(assembled*trace(pr));
 }
 ck(exact===assembled,"exact sewn fixed boundary contraction equals product of k/2 loop traces");
 if(exact)nonzero++;
 finiteSew++;
}
ck(nonzero>=10,"conditional loop validation includes nonzero cases");
function raw(m,x,j){
 const k=x.length,p=[], pinv=[],offs=[], lens=[];
 let t=j;
 for(let i=0;i<k;i++)lens[i]=mod(x[(i+1)%k]-x[i],m);
 ck(lens.every(d=>d>0)&&lens.reduce((a,b)=>a+b)===m,"closed positive-length upper arcs");
 for(const u of ord(k)){
  offs[u]=mod(t-x[u],m);
  for(let l=0;l<lens[u];l++)p[mod(x[u]+l,m)]=mod(t+l,m);
  t+=lens[u];
 }
 for(let z=0;z<m;z++)pinv[p[z]]=z;
 return {p,pinv,offs,lens,x,j};
}
const dist=(a,b,m)=>Math.min(mod(a-b,m),mod(b-a,m));
function rank(m,es){
 const roots=vec(m,i=>i),find=i=>{while(i!==roots[i])i=roots[i];return i;};let k=0;
 for(const [a,b] of es){const u=find(a),v=find(b);if(u!==v){roots[u]=v;k++;}}
 return k;
}
let geo=0,repeated=0,near=0,cross=0,fold=0,bands=0;
for(const k of [4,8,12,16,20,24]){
 const m=240*k,L=Math.ceil(m/88),M=m-2*L;
 for(const a of [0,1,Math.floor(M/4),Math.floor(M/2),Math.floor(3*M/4),M-1,M]){
  const [u,G]=a>=M-a?[L,a]:[2*L+a,M-a], A=Math.floor(L/2),B=L+a+Math.floor(L/2);
  for(let q=0;q<13;q++){
   const cells=vec(k-2,i=>{
    const j=i+1,w=G/(k-1);
    return Math.round(u+j*w+(((q+3*j)%7)-3)*w/50);
   });
   const x=[A,B,...cells].sort((a,b)=>a-b);
   ck(x[0]===A&&x.includes(B),"labeled protected cuts remain in original order");
   const eligible=[2,3,6,12,24].filter(s=>m%s===0);
   const adjust=(a>=M-a?1:3);
   while(eligible.some(s=>mod(x[3]-x[1],m/s)===0))x[adjust]++;
   const j=mod(23*q+19,m),v=raw(m,x,j);
   const jumps=vec(m,t=>t).filter(t=>mod(v.p[t]-t,m)!==mod(v.p[mod(t-1,m)]-mod(t-1,m),m));
   ck(jumps.length===k&&x.every(t=>jumps.includes(t)),"every raw quartet cut is genuine despite nonadjacent repeat offsets");
   if(new Set(v.offs).size<k)repeated++;
   for(let p=0;p<k;p+=4){
    const d=v.offs[p],l=v.lens;
    ck(v.offs[p+1]===mod(d+l[p+2]+l[p+3],m)&&v.offs[p+2]===mod(d+l[p+3]-l[p+1],m)&&v.offs[p+3]===mod(d-l[p+1]-l[p+2],m),"exact quartet offsets");
   }
   ck(mod(v.offs[1]-v.offs[2],m)===mod(x[3]-x[1],m),"first-quartet fold residue gate");
   for(const s of eligible){
    ck(mod(v.offs[1]-v.offs[2],m/s)!==0,"adjustable cut excludes fold congruence");
    for(const d of [mod(v.offs[1],m/s),mod(v.offs[2],m/s)]){
     ck(v.p.filter((u,t)=>mod(u-t,m/s)!==d).length>=Math.min(v.lens[1],v.lens[2]),"one long mismatched block remains");
    }
    fold++;
   }
   for(const d of new Set(v.offs)){
    const dif=v.p.filter((u,t)=>mod(u-t,m)!==d).length;
    ck(dif>=4*G/15-2*k,"whole forward-match hole budget stays away");
   }
   for(const j of [0,1,m-1,mod(q*7,m)])ck(v.p.filter((u,t)=>u===mod(j-t,m)).length<=2*k,"reverse matches bounded by two per block");
   for(const start of [0,L+a])for(const d of [0,1,m-1,...new Set(v.offs)]){
    const e=vec(L,i=>start+i).map(t=>[t,v.pinv[mod(t+d,m)]]).filter(([u,v])=>u!==v);
    ck(e.length>=Math.ceil(L/4)&&rank(m,e)*2>=e.length,"mandatory protected-window mismatch and collision rank");
    bands++;
   }
   // Shift different quartets independently, preserving the repeated offset set, not just one common cyclic translation.
   const sh=vec(k/4,i=>mod(q+i*i,5)-2), y=x.slice();
   for(let i=0;i<k;i++){const owner=(i===0?k/4-1:Math.floor((i-1)/4));y[i]+=sh[owner];}
   const alt=raw(m,y,mod(j+sh[k/4-1],m));
   const e=v.p.map((p,t)=>p===alt.p[t]?null:[t,v.pinv[alt.p[t]]]).filter(Boolean);
   if(e.length){
    ck(e.length<=2*k,"independent quartet shifts differ only locally");
    ck(e.every(([u,vv])=>x.some(c=>dist(c,u,m)<=2)&&x.some(c=>dist(c,vv,m)<=2)),"near comparisons confined to collars on both raw sides");
    near++;
   }
   const yshort=[A,Math.round(u+G/2),B].sort((a,b)=>a-b);
   const r=[];
   {let prev=yshort[0],root=j;
    const lens=vec(3,i=>mod(yshort[(i+1)%3]-yshort[i],m));
    for(const i of [0,2,1]){for(let t=0;t<lens[i];t++)r[mod(yshort[i]+t,m)]=mod(root+t,m);root+=lens[i];}
    ck(v.p.filter((x,t)=>r[t]!==x).length>=.15*Math.min(...lens,...v.lens),"different jump counts cannot be Hamming-close");
    cross++;
   }
   geo++;
  }
 }
}
ck(repeated>0&&near>0,"nonvacuous repeated-offset collar tests");
console.log("PASS exact quartet successor products and conditioned loop contractions:",rewires,finiteSew,"nonzero:",nonzero);
console.log("PASS quartet integer geometry, repeated offsets, near collars, different-count separation, fold gates, window gates:",geo,repeated,near,cross,fold,bands);
