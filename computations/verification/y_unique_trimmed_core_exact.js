'use strict';
// Run with Node.js 18+; no packages.
// Independent exact arithmetic test of heavy/trimmed-compound physical directed tapes.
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

const L=4,R0=1; // a=1, R0+1 integer edge threshold; finite analogue of the theorem.
const hist={fixtures:0,heavyHeavy:0,heavyLight:0,triple:0,quad:0,nested:0,originalWrap:0,rotated:0,
 selectedMasks:0,markedJBridge:0,centerHeavy:0,dualCentered:0,maxFreeze:0,rawTerms:0,shortGap:0,noJ:0,rootChecks:0};
function comps(s,w,m){
 const hit=Array(m).fill(0);
 for(let j=0;j<s.length;j++)for(let u=0;u<s[j];u++)hit[rp(w[j]+u,m)]++;
 const gap=hit.findIndex(x=>!x);
 if(gap<0)return null;
 const d=seq(s.length).map(j=>rp(w[j]-gap-1,m)), e=seq(s.length).map(j=>d[j]+s[j]-1);
 if(e.some(x=>x>=m-1))throw Error("bad cut");
 const gr=[], oo=seq(s.length).sort((a,b)=>d[a]-d[b]||a-b);
 for(const i of oo){
  const old=gr.at(-1), A=d[i]+1,B=e[i]-1;
  if(old&&A<=old.right){old.right=Math.max(old.right,B);old.ids.push(i)}
  else gr.push({left:A,right:B,ids:[i]});
 }
 const a=d.slice(),b=e.slice();
 for(const g of gr){
  a[g.ids[0]]=g.left-1;b[g.ids[0]]=g.right+1;
  const debt=ss(g.ids.map(j=>s[j]-1))-(g.right-g.left+2);
  if(debt<(R0+1)*(g.ids.length-1))throw Error("tree incidence budget");
  const cl=new Set(g.ids), st=[g.ids[0]];
  for(let u=0;u<st.length;u++)for(const j of g.ids)if(!st.includes(j)&&Math.min(e[st[u]],e[j])-Math.max(d[st[u]],d[j])>=R0+1)st.push(j);
  if(st.length!==cl.size)throw Error("incorrect trim comp");
  g.a=g.left-1;g.b=g.right+1;g.heavy=g.ids.length>1;
 }
 for(let i=0;i<gr.length;i++)for(let j=i+1;j<gr.length;j++)
  if(gr[i].b-gr[j].a>R0 || j>i+1&&gr[i].b>=gr[j].a)throw Error("outside geometry not light");
 return {d,e,gr,hit,gap};
}

function rootCheck(X){
 const {p,m,co,bx,s,gr,d,e,gs,Y,xg,actualY,marked,chunks,unmarked,sel,ports,tt,heavyFactors,isE,want}=X;
 const xidx=j=>rp(j,bx), gi=new Map(), nodes=[];
 for(const v of chunks){
  let z={u:v[0],v:v.at(-1),root:false};
  for(const j of v)gi.set(j,z);
  nodes.push(z);
 }
 for(const j of unmarked){const z={u:j,v:j,root:true};gi.set(j,z);nodes.push(z);}
 const ordinary=new Set(unmarked.map(j=>gr[j].ids[0])), nv=[...ports].sort((a,b)=>a-b),
    YMat=gs.map(g=>mp(adj(U),g)), fs=Array(m).fill(0), fixedValue=(f)=>nv.includes(f)?fs[f]:(()=>{throw Error("body read outside frozen labels")})();
 const lightCenter=unmarked.length?mx(()=>iv(n)):I;
 const xFlight=j=>xg[j]<0?mx((a,b)=>Q(2,-xg[j])[b][a]):mp(U,xg[j]);
 const fPin=(start,end)=>mx((a,b)=>+(a===fixedValue(start)&&b===fixedValue(end)));
 const edgePins=[];
 for(const j of seq(bx)){
  if(sel[j]&&!gr[j].heavy&&!gr[xidx(j+1)].heavy)edgePins.push(fpair(Q(2,-xg[j]),gr[xidx(j+1)].a,gr[j].b));
  if(isE(j)){
    let l=gr[j].a+Math.max(0,-xg[xidx(j-1)]),r=gr[j].b-Math.max(0,-xg[j]);
    edgePins.push(fpair(mp(CE,r-l),l,r));
  }
 }
 if(nv.length>12)return;
 const pairValue=f=>f.vals[f.vars.reduce((v,j,i)=>v+n**i*fixedValue(j),0)];
 let got=0;
 const nLight=seq(bx).filter(j=>!gr[j].heavy&&!isE(j)).length;
 for(const a of alphabet(nv.length)){
  for(let j=0;j<nv.length;j++)fs[nv[j]]=a[j];
  let val=pow(iv(n),nLight);
  for(const f of heavyFactors)val=mul(val,pairValue(f));
  for(const f of edgePins)val=mul(val,pairValue(f));
  if(!val)continue;
  if(!unmarked.length){
   for(const z of nodes)val=mul(val,xFlight(z.v)[fixedValue(gr[z.v].b)][fixedValue(gr[xidx(z.v+1)].a)]);
   for(const j of seq(p))val=mul(val,YMat[j][fixedValue(d[Y[j]])][fixedValue(e[j])]);
  }else{
   const ff=[];
   for(const root of unmarked){
    const j=gr[root].ids[0];let b=j, a=root, y=YMat[j], x=xFlight(a);
    while(!ordinary.has(Y[b])){
     const u=Y[b];y=mm(YMat[u],mm(fPin(e[u],d[u]),y));b=u;
    }
    while(!gi.get(xidx(a+1)).root){
     const w=gi.get(xidx(a+1));
     x=mm(x,mm(fPin(gr[w.u].a,gr[w.v].b),xFlight(w.v)));
     a=w.v;
    }
    ff.push(fpair(mm(y,x),Y[b],gr[xidx(a+1)].ids[0]));
   }
   val=mul(val,net(ff));
  }
  got=add(got,val);
 }
 if(got!==want)throw Error("rooted heavy shortening "+JSON.stringify([s,xg,want,got,unmarked,chunks]));
 hist.rootChecks++;
}

function test(s,starts,gs,order,rotate,checkRoot=false){
 const p=s.length,m=ss(s)+ss(gs)-p,w=starts.map(x=>rp(x+rotate,m)), q=comps(s,w,m);
 if(!q||!q.gr.some(z=>z.heavy))return null;
 const {d,e,gr}=q,bx=gr.length;
 const yStart=[];{let c=0;for(const j of order){yStart[j]=c;c+=s[j]-1+gs[j]}}
 const yMate=Array(2*m).fill(0);for(let i=0;i<m;i++)yMate[i]=m+i;
 for(const j of seq(p))for(let t=0;t<s[j];t++){
  let k=rp(yStart[j]+t,m);
  if(yMate[k]<m)throw Error("not y unique");
  yMate[k]=d[j]+t;
 }
 const raw=[];
 for(const j of seq(m)){raw.push(fpair(U,j,(j+1)%m));raw.push(fpair(mx((a,b)=>bar(U[a][b])),yMate[j],yMate[(j+1)%m]));}
 const want=net(raw);
 const multiplicity=seq(m).map(e0=>seq(p).filter(j=>d[j]<=e0&&e0<e[j]).length),
       hw=seq(m).map(e0=>gr.some(c=>c.heavy&&c.a<=e0&&e0<c.b)),
       xg=gr.map((o,i)=>i+1<bx?gr[i+1].a-o.b:gr[0].a+m-o.b),
       Y=cyc(order), actualY=seq(p).map(j=>fpair(mp(adj(U),gs[j]),d[Y[j]],e[j]));
 let total=0;
 hist.fixtures++;hist.originalWrap+=+seq(p).some(j=>w[j]+s[j]>m);hist.rotated+=+(rotate!==0);
 hist.triple+=+multiplicity.some(k=>k>=3);hist.quad+=+multiplicity.some(k=>k>=4);
 hist.nested+=+seq(p).some(i=>seq(p).some(j=>i!==j&&d[i]<=d[j]&&e[i]>=e[j]));
 hist.heavyHeavy+=+gr.some((c,j)=>c.heavy&&gr[(j+1)%bx].heavy&&xg[j]<0);
 hist.heavyLight+=+gr.some((c,j)=>c.heavy!==gr[(j+1)%bx].heavy&&xg[j]<0);
 hist.shortGap+=+xg.some(h=>h===0);
 const lights=seq(bx).filter(j=>!gr[j].heavy), lightPos=new Map(lights.map((j,i)=>[j,i]));
 for(let mask=0;mask<2**lights.length;mask++){
  const isE=j=>lightPos.has(j)&&(mask>>lightPos.get(j)&1), isA=j=>gr[j].heavy||isE(j),
        sel=seq(bx).map(j=>xg[j]<0&&(isA(j)||isA((j+1)%bx))),
        ix=j=>rp(j,bx), marked=seq(bx).filter(j=>isA(j)||sel[ix(j-1)]||sel[j]),
        unmarked=seq(bx).filter(j=>!marked.includes(j));
  if(sel.every(Boolean))throw Error("impossible selected ring");
  const tt=[], heavyFactors=[], ports=new Set(marked.flatMap(j=>gr[j].ids.flatMap(i=>[d[i],e[i]])));
  hist.selectedMasks++;hist.markedJBridge+=+marked.some(j=>!isA(j)&&sel[j]&&sel[ix(j-1)]);
  hist.centerHeavy+=+marked.some(j=>isE(j)&&(gr[ix(j-1)].heavy&&xg[ix(j-1)]<0||gr[ix(j+1)].heavy&&xg[j]<0));
  hist.dualCentered+=+marked.some(j=>isE(j)&&xg[ix(j-1)]<0&&xg[j]<0);
  hist.maxFreeze=Math.max(hist.maxFreeze,ports.size);hist.noJ+=+(!unmarked.length);
  if(marked.flatMap(j=>gr[j].ids).length>2*gr.filter(g=>g.heavy).reduce((n,g)=>n+g.ids.length,0)+3*lights.filter(isE).length)throw Error("too many marked strips");
  // Independently recover connected anchored groups and check inverse boundary gate.
  const chunks=[];
  for(const j of marked)if(!sel[ix(j-1)]){
   let c=[j];while(sel[c.at(-1)])c.push(ix(c.at(-1)+1));chunks.push(c);
  }
  if(chunks.flat().length!==marked.length)throw Error("missing selected group");
  for(const j of seq(bx))if(!sel[j]&&xg[j]<0&&(isA(j)||isA(ix(j+1))))throw Error("escaped anchor gate");
  // The interval tape below is rebuilt from per-edge multiplicity, not from the trim image.
  // Every internal multiplicity switch on a heavy-covered segment must occur at a marked original role.
  for(let u=0;u<m;u++){
   if(!hw[u])continue;
   if(!ports.has(u)&&(!hw[rp(u-1,m)]||multiplicity[u]!==multiplicity[rp(u-1,m)]))throw Error("unfrozen heavy switch");
   if(!ports.has(u))continue;
   let v=u+1;
   while(v<m&&hw[v]&&multiplicity[v]===multiplicity[u]&&!ports.has(v))v++;
   if(!ports.has(v))throw Error("missing heavy exit");
   const f=fpair(Q(multiplicity[u],v-u),u,v);tt.push(f);heavyFactors.push(f);
  }
  for(const j of seq(bx)){
   const ng=ix(j+1), pg=ix(j-1), f=gr[j];
   if(!f.heavy){
    let left=f.a+Math.max(0,-xg[pg]),right=f.b-Math.max(0,-xg[j]);
    if(left>=right)throw Error("light center too short");
    tt.push(fpair(isE(j)?mp(CE,right-left):mx(()=>iv(n)),left,right));
   }
   if(xg[j]>0)tt.push(fpair(mp(U,xg[j]),f.b,gr[ng].a));
   if(xg[j]<0&&!f.heavy&&!gr[ng].heavy)
    tt.push(fpair(Q(2,-xg[j]),gr[ng].a,f.b));
  }
  // This is exactly the original centered-label polynomial after freeze-and-sum.
  const thisMask=net(tt.concat(actualY));
  if(checkRoot)rootCheck({p,m,bx,s,gr,d,e,gs,Y,xg,actualY,marked,chunks,unmarked,sel,ports,tt,heavyFactors,isE,want:thisMask});
  total=add(total,thisMask);
 }
 if(total!==want)throw Error("heavy raw / exact attached tape mismatch "+JSON.stringify({s,w,gs,order,total,want,gr,d,e}));
 hist.rawTerms+=raw.length;
 return total;
}
const cases=[
 [[5,10,5,6,4],[26,0,2,3,8],[1,1,1,1,1],[0,2,4,1,3]],
 [[8,7,8,7,4],[0,2,7,9,16],[1,1,1,1,1],[0,3,1,4,2]],
 [[8,7,5,8,7,4],[0,2,7,10,12,21],[1,1,1,1,1,1],[0,2,1,3,5,4]],
 [[10,8,7,8,5],[3,4,4,3,18],[1,1,2,1,1],[1,0,4,3,2]],
 [[7,5,4,7,6],[0,1,6,12,13],[2,1,1,1,1],[2,3,0,1,4]],
 [[7,5,4,5,4],[0,1,6,10,13],[1,2,1,1,1],[2,0,4,1,3]]
];
for(const [s,w,g,y] of cases){
 let a=test(s,w,g,y,0,true), b=test(s,w,g,y,17);
 if(a===null||b===null||a!==b)throw Error("missing or tilted named geometry");
}
let seed=0xfa337891;
const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return Math.floor(seed/4294967296*n)};
for(let it=0;it<45;it++){
 const p=3+rnd(4),s=seq(p).map(()=>4+rnd(5)),gs=seq(p).map(()=>1+rnd(2)),m=ss(s)+ss(gs)-p,
   w=seq(p).map(()=>rnd(m)),oo=seq(p);
 for(let j=p-1;j>0;j--){let a=rnd(j+1);[oo[a],oo[j]]=[oo[j],oo[a]]}
 test(s,w,gs,oo,0);
}
for(const k of ["heavyHeavy","heavyLight","triple","quad","nested","rotated","markedJBridge","centerHeavy","dualCentered","shortGap","noJ"])if(!hist[k])throw Error("no "+k+" fixture");
console.log(JSON.stringify(hist,null,2));
