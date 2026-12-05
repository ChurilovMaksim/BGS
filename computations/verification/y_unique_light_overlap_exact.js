'use strict';
// Run with Node.js 18+; no packages.
// Independent exact arithmetic test of the y-unique equality tape with actual marked light-edge shortening.
// Pairs a+b*i in F_1009[i]/(i^2+1), with formal adjoint conjugation i -> -i.
// Physical positions are clock indices; the independent alphabet has dimension 2.
const p=1009,n=2;
const md=x=>((x%p)+p)%p;
const enc=(a,b)=>md(a)+p*md(b), re=x=>x%p, im=x=>Math.floor(x/p);
const add=(x,y)=>enc(re(x)+re(y),im(x)+im(y));
const neg=x=>enc(-re(x),-im(x)), bar=x=>enc(re(x),-im(x));
const mul=(x,y)=>enc(re(x)*re(y)-im(x)*im(y),re(x)*im(y)+im(x)*re(y));
function pow(x,k){let a=1;while(k){if(k%2)a=mul(a,x);x=mul(x,x);k=Math.floor(k/2)}return a}
const iv=x=>pow(md(x),p-2);
const seq=n=>Array.from({length:n},(_,i)=>i);
const mx=f=>seq(n).map(i=>seq(n).map(j=>f(i,j)));
const I=mx((i,j)=>+(i===j));
const mm=(A,B)=>mx((i,j)=>seq(n).reduce((s,k)=>add(s,mul(A[i][k],B[k][j])),0));
const adj=A=>mx((i,j)=>bar(A[j][i]));
const i=enc(0,1), s=iv(5), U=[[mul(3,s),mul(enc(0,4),s)],[mul(4,s),mul(enc(0,-3),s)]];
if(JSON.stringify(mm(U,adj(U)))!==JSON.stringify(I))throw Error("not unitary");
const PP=new Map();
function Q(k,j){
 let key=k+","+j;
 if(PP.has(key))return PP.get(key);
 let a=mx((u,v)=>mul(U[u][v],pow(bar(U[u][v]),k)));
 for(let i=1,b=a;i<j;i++)a=mm(a,b);
 PP.set(key,a);return a;
}
function* alphabet(s){
 const a=Array(s).fill(0);
 if(!s){yield a;return}
 while(true){
  yield a;
  let j=0;while(j<s&&++a[j]===n)a[j++]=0;
  if(j===s)return;
 }
}

const PM=Q(1,1), CE=mx((a,b)=>add(PM[a][b],enc(-iv(n),0)));
const mp=(M,k)=>{let A=I;while(k--)A=mm(A,M);return A};
const cyc=a=>{let z=[];for(let i=0;i<a.length;i++)z[a[i]]=a[(i+1)%a.length];return z};
const inverse=a=>{let z=[];a.forEach((x,i)=>z[x]=i);return z};
const ss=a=>a.reduce((r,x)=>r+x,0);
const rp=(x,m)=>((x%m)+m)%m;
function fpair(M,a,b){
 const vars=a===b?[a]:[a,b];
 return {vars, vals:Array.from(alphabet(vars.length),t=>M[t[0]][a===b?t[0]:t[1]])};
}
function net(factors){
 const active=new Set(factors.flatMap(t=>t.vars));
 while(active.size){
  let v,c=null,st=1e9;
  for(const w of active){
   const z=[...new Set(factors.filter(q=>q.vars.includes(w)).flatMap(t=>t.vars))];
   if(z.length<st){v=w;c=z;st=z.length}
  }
  const local=factors.filter(q=>q.vars.includes(v)), remain=factors.filter(q=>!q.vars.includes(v));
  const index=c.filter(u=>u!==v), vars=[v,...index], evals=local.map(f=>f.vars.map(u=>vars.indexOf(u))), vv=[];
  for(const t of alphabet(index.length)){
   let s=0;
   for(let j=0;j<n;j++){
    const tt=[j,...t];let p=1;
    for(let k=0;k<local.length;k++){
     let u=0;for(let q=0;q<evals[k].length;q++)u+=tt[evals[k][q]]*n**q;
     p=mul(p,local[k].vals[u]);
    }
    s=add(s,p);
   }
   vv.push(s);
  }
  remain.push({vars:index,vals:vv});factors=remain;active.delete(v);
 }
 return factors.reduce((a,q)=>mul(a,q.vals[0]),1);
}
const checkCount={geometry:0,mask:0,zeroJ:0,zeroE:0,closedX:0,twoSidedE:0,markBridge:0,xTypeE:0,xTypeJ:0,signedTimes:0};
function fixture(s,ho,go,xo,yo,raw,L=4){
 const p=s.length, al=cyc(xo), ga=cyc(yo), pre=inverse(al), dx=ss(s)-p+ss(ho), dy=ss(s)-p+ss(go);
 if(dx!==dy)return null;
 const m=dx, xStart=[],yStart=[];
 {let u=0,v=0;for(const j of xo){xStart[j]=u;u+=s[j]-1+ho[j]}for(const j of yo){yStart[j]=v;v+=s[j]-1+go[j]}}
 if(raw===true){
  checkCount.geometry++;
  const Y0=seq(m).map(j=>j+m), du=adj(U), gf=[], conjug=mx((a,b)=>bar(U[a][b]));
  for(const j of seq(p))for(let t=0;t<s[j];t++){
   let u=rp(yStart[j]+t,m),v=rp(xStart[j]+t,m);if(Y0[u]<m)throw Error("overlapping y");
   Y0[u]=v;
  }
  for(const j of seq(m)){
   gf.push(fpair(U,j,(j+1)%m));gf.push(fpair(conjug,Y0[j],Y0[(j+1)%m]));
  }
  var rawTotal=net(gf);
 }
 const Y=go.map(h=>mp(adj(U),h)),
       X=ho.map(h=>h<0?mx((a,b)=>Q(2,-h)[b][a]):mp(U,h));
 const cL=seq(p).map(j=>ho[pre[j]]<0?2*pre[j]+1:2*j),
       cR=seq(p).map(j=>ho[j]<0?2*al[j]:2*j+1),
       cLen=seq(p).map(j=>s[j]-1+Math.min(0,ho[pre[j]])+Math.min(0,ho[j]));
 if(cLen.some(x=>x<1))throw Error("improper central segment");
 let total=0, allFlat=0, paired=0;
 for(let mask=0;mask<2**p;mask++){
  if(raw===false&&mask)break;
  const isE=j=>(mask>>j)&1,
    sel=seq(p).map(j=>ho[j]<0&&(isE(j)||isE(al[j]))),
    isMarked=j=>isE(j)||sel[j]||sel[pre[j]],
    marked=seq(p).filter(isMarked), free=seq(p).filter(j=>!isMarked(j));
  if(raw===true){
   checkCount.mask++;checkCount.zeroJ+=+(!free.length);checkCount.zeroE+=+(mask===0);
   checkCount.closedX+=+sel.every(Boolean);
   checkCount.twoSidedE+=+seq(p).some(j=>isE(j)&&ho[j]<0&&ho[pre[j]]<0);
   checkCount.markBridge+=+seq(p).some(j=>!isE(j)&&sel[j]&&sel[pre[j]]);
  }
  const cent=seq(p).map(j=>isE(j)?mp(CE,cLen[j]):mx(()=>iv(n))), ff=[];
  for(const j of seq(p)){ff.push(fpair(X[j],2*j+1,2*al[j]));ff.push(fpair(Y[j],2*ga[j],2*j+1));ff.push(fpair(cent[j],cL[j],cR[j]));}
  const a=net(ff);
  if(raw===true){
   const groups=[], groupIx=[];
   if(sel.every(Boolean)){groups.push(xo.slice());for(const j of xo)groupIx[j]=0}
   else for(const j of marked){
    if(sel[pre[j]])continue;
    let c=[j];while(sel[c.at(-1)])c.push(al[c.at(-1)]);
    for(const w of c){if(groupIx[w]!==undefined)throw Error("duplicate x group");groupIx[w]=groups.length}
    groups.push(c);
   }
   if(groups.length>seq(p).filter(isE).length||marked.some(j=>groupIx[j]===undefined))throw Error("marker count/incomplete x groups");
   for(const j of seq(p)){
    if(sel[j] && groupIx[j]!==groupIx[al[j]])throw Error("broken x constraint");
    if(!sel[j] && ho[j]<0 && (isE(j)||isE(al[j])))throw Error("escaped E guard");
   }
   let reduced=0, fixed=Array(2*p).fill(0), fc=marked.flatMap(j=>[2*j,2*j+1]),
    rootScale=pow(iv(n),free.length), isMarkedSet=new Set(marked);
   for(const v of alphabet(fc.length)){
    for(let j=0;j<fc.length;j++)fixed[fc[j]]=v[j];
    let c=rootScale;
    for(const j of marked)c=mul(c,cent[j][fixed[cL[j]]][fixed[cR[j]]]);
    if(!c)continue;
    if(!free.length){
     for(const j of seq(p)){
      c=mul(c,X[j][fixed[2*j+1]][fixed[2*al[j]]]);
      c=mul(c,Y[j][fixed[2*ga[j]]][fixed[2*j+1]]);
     }
     reduced=add(reduced,c);continue;
    }
    const f=[];
    for(const j of free){
     let a=j,b=j, cx=X[j], cy=Y[j];
     if(isMarkedSet.has(al[j])){
      const isGPlus=isE(al[j]);
      if(isGPlus&&ho[j]<0)throw Error("ordinary-root E gate");
      if(isGPlus)checkCount.xTypeE++;else checkCount.xTypeJ++;
     }
     while(isMarkedSet.has(al[a])){
      let w=al[a];
      if(w===groups[groupIx[w]][0]&&isE(w)&&ho[a]<0)throw Error("head boundary");
      cx=mm(cx,mx((r,s)=>r===fixed[2*w]&&s===fixed[2*w+1]?1:0));
      if(w===groups[groupIx[w]].at(-1)&&isE(w)&&ho[w]<0)throw Error("tail boundary");
      cx=mm(cx,X[w]);a=w;
     }
     while(isMarkedSet.has(ga[b])){
      let w=ga[b];
      cy=mm(Y[w],mm(mx((r,s)=>r===fixed[2*w+1]&&s===fixed[2*w]?1:0),cy));b=w;
     }
     f.push(fpair(mm(cy,cx),ga[b],al[a]));
    }
    reduced=add(reduced,mul(c,net(f)));
   }
   if(reduced!==a)throw Error("marked shortening mismatch "+JSON.stringify([s,ho,go,xo,yo,mask,a,reduced]));
  }
  total=add(total,a);
  if(free.every(j=>ho[j]>0? (s[j]===L&&Math.min(ho[j],go[j])===1):true))paired=add(paired,a);
  if(!mask)allFlat=a;
 }
 if(raw===true&&rawTotal!==total)throw Error("full physical phase mismatch "+JSON.stringify([s,ho,go,xo,yo,total,rawTotal]));
 return raw==='signed'?[total,paired]:allFlat;
}
const fixtures=[
 [[4,4,4],[-1,-1,5],[1,1,1],[0,1,2],[0,2,1]],
 [[4,4,4,4],[-1,-1,-1,7],[1,1,1,1],[0,1,2,3],[0,2,1,3]],
 [[4,5,4,4,5],[-1,-1,0,2,6],[1,2,1,1,1],[0,1,2,3,4],[0,3,1,4,2]],
 [[4,4,4,4,4],[-1,-1,-1,2,6],[1,1,1,1,1],[0,1,2,3,4],[0,2,4,1,3]],
 [[4,4,4,4,4],[-1,0,-1,1,6],[1,1,1,1,1],[0,1,2,3,4],[0,1,3,2,4]],
 [[4,4,4],[-1,3,1],[1,1,1],[0,1,2],[0,1,2]],
 [[4,4,4,4,4],[-1,-1,2,-1,6],[1,1,1,1,1],[0,1,2,3,4],[4,2,0,3,1]],
];
for(const [s,x,y,a,b] of fixtures){if(ss(x)!==ss(y))throw Error('unequal fixture clock');fixture(s,x,y,a,b,true);}
function* cmp(T,K,lo){
 if(K===0){if(T===0)yield [];return}
 for(let s=lo;s<=T-(K-1)*lo;s++)for(const rest of cmp(T-s,K-1,lo))yield [s,...rest];
}
for(const [p,L,ym,ymirror] of [[2,4,10,false],[3,4,13,false],[3,4,13,true]]){
 const xo=seq(p), yo=ymirror?[0,2,1]:seq(p);
 let a=0,b=0;
 for(let em=0;em<2**p;em++){
  const s=seq(p).map(j=>L+((em>>j)&1)), gap=ym-ss(s)+p, sg=(-1)**ss(s.map(v=>v-L));
  for(const ho of cmp(gap,p,-1))for(const go of cmp(gap,p,1)){
   let [u,v]=fixture(s,ho,go,xo,yo,'signed',L);a=add(a,sg>0?u:neg(u)); b=add(b,sg>0?v:neg(v));
  }
 }
 if(a!==b)throw Error("raw signed width vs min-one mismatch "+JSON.stringify([p,L,ym,a,b]));
 checkCount.signedTimes++;
}
if(!checkCount.xTypeE||!checkCount.xTypeJ||!checkCount.twoSidedE||!checkCount.zeroJ||!checkCount.markBridge)throw Error("incomplete marked scope");
console.log(JSON.stringify(checkCount,null,2));
