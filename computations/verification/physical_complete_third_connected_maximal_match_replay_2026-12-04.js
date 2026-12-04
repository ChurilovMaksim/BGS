// Exact Gaussian-integer replay for maximal primal matches and reverse-touch ε corrections.
const Z=[0n,0n],O=[1n,0n],I=[0n,1n],eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
const plus=([a,b],[c,d])=>[a+c,b+d],neg=([a,b])=>[-a,-b],cj=([a,b])=>[a,-b],mul=([a,b],[c,d])=>[a*c-b*d,a*d+b*c];
const sum=x=>x.reduce(plus,Z),prod=x=>x.reduce(mul,O),scale=([a,b],n)=>[a*n,b*n];
const eye=[[O,Z],[Z,O]], mm=(A,B)=>A.map(row=>B[0].map((_,j)=>sum(row.map((v,i)=>mul(v,B[i][j])))));
const pw=(A,n)=>Array.from({length:n}).reduce(X=>mm(A,X),eye);
const flat=[[O,I],[I,O]], exact=[[[2n,1n],[1n,2n]],[[-1n,2n],[2n,-1n]]];
let assignments=0,networks=0,maximal=0,disjoint=0,adjacent=0;
function direct(Q,m,marks,excl=false){
 const ds=Array.from({length:2*m},(_,i)=>i), f=i=>{while(ds[i]!==i)i=ds[i];return i}, mod=j=>(j%m+m)%m;
 for(const [x,y,t,e] of marks){
  for(let j=-e;j<=t;j++)ds[f(mod(x+j))]=f(m+mod(y+j));
 }
 const roots=[...new Set(ds.map((_,i)=>f(i)))], index=ds.map((_,i)=>roots.indexOf(f(i)));
 let ret=Z;
 for(let a=0;a<2**roots.length;a++){
  const w=index.map(i=>(a>>i)&1);
  if(excl&&marks.some(([x,y])=>w[mod(x-1)]===w[m+mod(y-1)]))continue;
  const x=w.slice(0,m),y=w.slice(m);
  const ax=prod(x.map((v,i)=>Q[x[(i+1)%m]][v])), ay=prod(y.map((v,i)=>Q[y[(i+1)%m]][v]));
  ret=plus(ret,mul(ax,cj(ay)));++assignments;
 }
 return ret;
}

const other=[[O,I],[O,cj(I)]];
const trace=(Q,n)=>{const A=pw(Q,n);return plus(A[0][0],A[1][1])};
let triangleNets=0,triangleSums=0,branchNets=0,branchSums=0,forests=0,countTests=0,checkedPlacements=0;
for(const Q of [flat,other])for(const [G,t,s,r,u,a] of [[4,2,0,0,0,1],[4,3,1,0,0,2],[4,3,0,1,0,2],[4,3,0,0,1,3],[3,4,0,1,1,2]]){
 const m=3*t+G,b=G+s-a,x=[m-1,(m-1+t-s)%m,(m-1+2*t-s+a)%m],
 y=[2,(2+t+G+r+u)%m,(2+2*t+G+u)%m], marks=x.map((v,i)=>[v,y[i],t,0]);
 let agg=Z;
 for(let e=0;e<8;e++){
   const eps=marks.map((_,j)=>(e>>j)&1),en=eps.reduce((a,b)=>a+b,0);
   const v0=direct(Q,m,marks.map((v,i)=>[...v.slice(0,3),eps[i]]));
   const phase=prod([cj(trace(Q,G+r+u+s)),trace(Q,a+r),trace(Q,b+u)]);
   if(!eq(v0,scale(phase,2n**BigInt(3*t-2*(s+r+u)-3-en))))throw Error('same-order overlap epsilon trace');
   agg=plus(agg,en%2?neg(v0):v0);++triangleNets;
 }
 if(!eq(agg,direct(Q,m,marks,true)))throw Error('triangle predecessor');
 ++triangleSums;
}
for(const Q of [flat,other])for(const [G,t,sA,sB,sC,a] of [[4,2,0,0,0,2],[3,3,1,0,0,1],[3,3,0,1,0,2],[3,3,0,0,1,2],[3,4,0,1,1,2]]){
 const m=3*t+G,b=G+sB-a,x=[m-1,(m-1+t-sB)%m,(m-1+2*t-sB+a)%m];
 // y starts B→A→C, keeping A at 2.
 const y=[2,(2-t+sA+m)%m,(2+t-sC)%m];
 const marks=x.map((v,i)=>[v,y[i],t,0]),J=[[O,O],[O,O]];let agg=Z;
 for(let e=0;e<8;e++){
   const [eA,eB,eC]=marks.map((_,j)=>(e>>j)&1),en=eA+eB+eC,SA=sA+eA,SB=sB+eB,SC=sC+eC;
   const lo=Math.min(SB,SC),hi=Math.max(SB,SC),dif=hi-lo;
   const H=pw(Q,SA),B=pw(Q,dif),L=pw(J,lo),X=pw(Q,a-eC),Y=pw(Q,b-eA),V=pw(Q,G+sA+sC-eB);
   let val=Z;
   for(let i=0;i<2;i++)for(let j=0;j<2;j++)for(let k=0;k<2;k++)for(let l=0;l<2;l++)for(let u=0;u<2;u++)for(let v=0;v<2;v++){
     const dB=SB>=SC?i:j,dC=SC>=SB?i:j;
     val=plus(val,prod([H[v][u],SB>=SC?cj(B[j][i]):B[j][i],L[k][j],X[dC][v],Y[u][l],cj(V[dB][l])]));
   }
   const coeff=3*t-sA-hi-sB-SA-sC-3;
   val=scale(val,2n**BigInt(coeff));
   const v0=direct(Q,m,marks.map((v,i)=>[...v.slice(0,3),[eA,eB,eC][i]]));
   if(!eq(val,v0))throw Error('reverse branch overlap epsilon '+[G,t,sA,sB,sC,e]);
   agg=plus(agg,en%2?neg(v0):v0);++branchNets;
 }
 if(!eq(agg,direct(Q,m,marks,true)))throw Error('branch predecessor');
 ++branchSums;
}
const perms=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]];
function slot(m,t,x,y,eps){
 const ds=Array.from({length:2*m},(_,i)=>i), f=i=>{while(ds[i]!==i)i=ds[i];return i}, zz=new Set(), mod=j=>(j%m+m)%m;
 for(let i=0;i<3;i++)for(let j=-eps[i];j<=t;j++){
  const a=mod(x[i]+j),b=m+mod(y[i]+j);zz.add(a);zz.add(b);ds[f(a)]=f(b);
 }
 return [...new Set([...zz].map(f))].length;
}
for(const t of [9,11])for(const p of perms)for(let a=0;a<3;a++)for(let b=0;b<3;b++)for(let c=0;c<3;c++)for(let d=0;d<3;d++){
 const m=3*t+11, xr=[m-1,(m-1+t-a)%m,(m-1+2*t-a-b)%m], y=Array(3);
 y[p[0]]=2;y[p[1]]=2+t-c;y[p[2]]=2+2*t-c-d;
 const xc=[[0,1,a],[1,2,b]],yc=[[p[0],p[1],c],[p[1],p[2],d]];
 if(xc.some(q=>yc.some(v=>q[0]===v[0]&&q[1]===v[1]&&q[2]===v[2])))continue;
 for(let mask=0;mask<8;mask++){
  const eps=Array.from({length:3},(_,j)=>(mask>>j)&1),en=eps.reduce((s,v)=>s+v,0);
  const S=[...xc,...yc].reduce((z,[i,j,s])=>z+s+eps[j],0);
  if(S>=t-2)continue;
  if(slot(m,t,xr,y,eps)!==3*(t+1)+en-4-S)throw Error('four-contact slot-forest rank');
  ++forests;
 }
}
for(const [m,t] of [[10,2],[12,2],[13,3],[15,3]]){
 let same=0,rev=0;
 for(let a=0;a<m;a++)for(let b=a+1;b<m;b++)for(let c=b+1;c<m;c++){
  const x=[a,b,c];
  const xi=[(a-c+m)%m,b-a,c-b];if(xi.some(d=>d<t))continue;
  for(let u=0;u<m;u++)for(let v=u+1;v<m;v++)for(let w=v+1;w<m;w++)for(const p of perms){
   const y=p.map(i=>[u,v,w][i]), go=(i,j)=>(y[j]-y[i]+m)%m;
   const order=go(0,1)<go(0,2)?1:2;
   let yout=Array(3);for(let i=0;i<3;i++)yout[(i+order)%3]=go(i,(i+order)%3);
   if(yout.some(d=>d<t))continue;++checkedPlacements;
   if(xi.some((v,i)=>Number(v===t)+Number(yout[i]===t)!==1))continue;
   if(order===1)++same;else ++rev;
  }
 }
 if(same!==2*m*m*(m-3*t-1)||rev!==same)throw Error('pure touch counts '+[m,t,same,rev]);
 ++countTests;
}
console.log(JSON.stringify({assignments,triangleNets,triangleSums,branchNets,branchSums,forests,countTests,checkedPlacements}));
