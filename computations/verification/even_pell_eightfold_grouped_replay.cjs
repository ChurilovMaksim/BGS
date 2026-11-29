const scratch = new Map();
const store = (key, value) => scratch.set(key, value);
const load = key => scratch.get(key);
const text = value => console.log(value);
const input = [[-1,-8,3,-4],[-1,-7,-6,8],[-1,-6,3,-4],[-1,-1,6,-8],[-1,0,-12,16],[-1,1,6,-8],[-1,6,3,-4],[-1,7,-6,8],[-1,8,3,-4],[0,-9,0,-5],[0,-8,-100,-10],[0,-7,1800,0],[0,-6,-100,10],[0,-5,0,5],[0,-2,0,10],[0,-1,200,20],[0,1,200,-20],[0,2,0,-10],[0,5,0,-5],[0,6,-100,-10],[0,7,1800,0],[0,8,-100,10],[0,9,0,5],[1,-8,3,4],[1,-7,-6,-8],[1,-6,3,4],[1,-1,6,8],[1,0,-12,-16],[1,1,6,8],[1,6,3,4],[1,7,-6,-8],[1,8,3,4]];
store("support", input);


function replay(r=203,g=8){
 const S=load("support"), W=S.length,H=W*W,Q=1000000, q=BigInt(Q), C=4000n**2n*q, Cn=Number(C);
 const assert=(x,m)=>{if(!x)throw Error(m)};
 const mod=(x,n)=>(x%n+n)%n;
 const sqrt=n=>{if(n<2n)return n;let x=1n<<BigInt((n.toString(2).length+1)>>1);for(;;){const y=(x+n/x)/2n;if(y>=x)return x;x=y}};
 const up=n=>{const s=sqrt(n);return s+(s*s<n?1n:0n)};
 let u=1n,v=0n;for(let j=0;j<r;j++) [u,v]=[u+2n*v,u+v];
 const N=BigInt(g)*u, Z=2n*N, G=2*g, mask=G-1, T=g*r;
 const A=[S.map(([x,y])=>[mod(BigInt(x),Z),mod(BigInt(y),Z)])];
 const step=([x,y],m)=>[(3n*x+4n*y)%m,(2n*x+3n*y)%m];
 for(let j=1;j<=T;j++)A.push(A[j-1].map(w=>step(w,Z)));
 assert(A[0].every(([x,y],p)=>x===A[T][p][0]&&y===A[T][p][1]),"scalar period support");
 let X=1n,Y=0n;
 for(let j=0;j<T;j++){[X,Y]=step([X,Y],Z);if(j+1<T)assert(X!==1n||Y!==0n,"proper period");}
 assert(X===1n&&Y===0n,"matrix period");
 const choose=([x,y],n)=>Number((x%BigInt(n))*BigInt(n)+y%BigInt(n));
 const sa=A.map(row=>row.map(w=>choose(w,G)));
 const sm=Array.from({length:G*G},(_,k)=>{const x=k>>Math.log2(G),y=k&mask;return (3*x+4*y&mask)*G+(2*x+3*y&mask);});
 const shifts=[Array.from({length:G*G},(_,i)=>i)];for(let i=1;i<=g;i++)shifts.push(shifts.at(-1).map(z=>sm[z]));
 assert(shifts[g].every((x,i)=>x===i),"small-module order");
 const labelClass=S.map(([l,k])=>l!==0?2:k%2?1:0);
 function relativeShift(k,d,want){
  const [x0,y0]=A[k][d], [x,y]=A[0][d];
  assert(x0%N===x%N&&y0%N===y%N,"shift residue");
  const parity=Number((x*((y0-y)/N)+y*((x0-x)/N))&1n);
  assert(parity===want,"shift sign");
 }
 for(let i=0;i<W;i++) {
  const z=labelClass[i];
  if(z===0)relativeShift(g/4*r,i,0);
  if(z===1)relativeShift(g/4*r,i,1);
  if(z===2)relativeShift(g/2*r,i,1);
 }
 // first-order signed aggregation over the full period
 const B=new Map();
 for(let j=0;j<T;j++)for(let i=0;i<W;i++){
  const [x,y]=A[j][i],a=x%N,b=y%N,key=a*N+b;
  const sg=(a*(y/N)+b*(x/N))&1n?-1:1;
  const p=B.get(key)??[0,0];p[0]+=sg*S[i][2];p[1]+=sg*S[i][3]; B.set(key,p);
 }
 const bs=[...B.values()].reduce((s,[a,b])=>s+BigInt(a)**2n+BigInt(b)**2n,0n);
 assert(bs===BigInt(r)*(g===8?1945600n:7782400n),"first order");
 const nodes=[]; const row=(a,b,c,d,x=-1,y=-1,z=1)=>[a,b,c,d,x,y,z];
 function add(mult,terms,id){nodes.push({mult,terms,id});}
 const k=g*r/4;
 add(1,[row(0,2*k,0,2*k,0,2,-2)],"top");
 add(2,[row(0,k,0,k,0,1,-2),row(0,k,k,2*k,0,2),row(0,k,0,k,0,2,-1),
        row(0,k,k,2*k,1,2),row(0,k,0,k,1,2), row(0,k,k,2*k,2,2)],"second");
 function sub(m,reps){
  if(m<=Math.ceil(r/3))return;
  const a=m>>1;
  add(reps,[row(0,a,a,m)],String(m));sub(a,reps);sub(m-a,reps);
 }sub(k,4);
 const ref=Array.from({length:T},()=>Array.from({length:9},()=>[]));
 let pairWt=0;
 for(let n=0;n<nodes.length;n++) for(const [a,b,c,d,x,y,z] of nodes[n].terms) {
  pairWt+=nodes[n].mult*Math.abs(z)*(b-a)*(d-c);
  for(let lag=c-b+1;lag<d-a;lag++){
   const lo=Math.max(a,c-lag),hi=Math.min(b,d-lag);
   if(lo>=hi)continue;
   for(let i=0;i<3;i++)for(let j=0;j<3;j++) if((x<0||i===x)&&(y<0||j===y))
   ref[mod(lag,T)][i*3+j].push([n,lo,hi,z]);
  }
 }
 function arctanBracket(d,m,F){
  let lo=0n,hi=0n;
  for(let j=0;j<m;j++){const k=BigInt(2*j+1),a=F/(k*d**k);if(j%2){lo-=a+1n;hi-=a;}else{lo+=a;hi+=a+1n;}}
  const k=BigInt(2*m+1);assert(k*d**k>F,"arctan tail");
  return [lo-1n,hi+1n];
 }
 const pi=3141592653589793n,P=10n**15n,F=10n**18n, PF=10n**25n;
 const [a,b]=arctanBracket(5n,20,PF),[c,d]=arctanBracket(239n,8,PF);
 assert(16n*a-4n*d>(pi-1n)*PF/P&&16n*b-4n*c<(pi+1n)*PF/P,"pi bracket");
 let f21=1n;for(let i=1n;i<=21n;i++)f21*=i;
 assert(8n**21n*10n**16n<4n*5n**21n*f21,"sine remainder");
 const scache=new Map();
 function sine(a){
  a=mod(a,Z);
  if(a>N)a-=Z;
  const sign=a<0n?-1:1;
  if(a<0n)a=-a;
  if(2n*a>N)a=N-a;
  if(7n*q*a<N)return 0;
  let s=scache.get(a);
  if(s===undefined){
   const x=pi*a*F/(P*N);
   let w=x, p=x;
   for(let i=1;i<=9;i++){w=-w*x*x/(F*F*BigInt(2*i*(2*i+1)));p+=w;}
   s=Number(2n*q*p/F);
   scache.set(a,s);
  }return s*sign;
 }
 const buckets=new Map();
 let vectors=0,tmpl=0;
 for(let h=0;h<r;h++)for(let i=0;i<W;i++)for(let j=0;j<W;j++){
  const [l,k,a,b]=S[i],[,,c,e]=S[j], cls=labelClass[i]*3+labelClass[j];
  const terms=[];
  const rr=a*e+b*c,ii=b*e-a*c;
  for(let lag=h;lag<T;lag+=r){
   const uses=ref[lag][cls];if(!uses.length)continue;
   const f=sine(BigInt(l)*A[lag][j][1]-BigInt(k)*A[lag][j][0]);
   if(!f)continue;
   const z=((l+(sa[lag][j]>>Math.log2(G)))&mask)*G+((k+sa[lag][j])&mask);
   // Choosing the same overall commutator sign for all terms suffices.
   terms.push([z,f*rr,f*ii,uses]);tmpl++;
  }
  if(!terms.length)continue;
  const x=mod(BigInt(l)+A[h][j][0],u),y=mod(BigInt(k)+A[h][j][1],u);
  const sig=mod(x*x-2n*y*y,u),bucket=buckets.get(sig)??[];
  bucket.push([x,y,terms]);if(bucket.length===1)buckets.set(sig,bucket);
  vectors++;
 }
 text({r,g,T,N:String(N),bs:String(bs),buckets:buckets.size,tmpl,vectors,phases:scache.size});
 const sums=nodes.map(()=>0n), counts=nodes.map(()=>0);
 const normPerSig=nodes.map(()=>0n);
 const inverse=Array.from({length:G},(_,i)=>i).find(i=>(i*Number(u%BigInt(G))&mask)===1);
 const XR=nodes.map(()=>new Float64Array(r*g*g)), YR=nodes.map(()=>new Float64Array(r*g*g)),
 touched=nodes.map(()=>new Int32Array(r*g*g)), used=nodes.map(()=>new Uint8Array(r*g*g));
 let nOrbits=0,exceptional={};
 for(const bucket of buckets.values()){
  const byResidue=new Map(),orbits=[],sumThis=nodes.map(()=>0n);
  for(const [x,y,terms] of bucket){
   const key=x*u+y;let slot=byResidue.get(key);
   if(slot===undefined){
    const orb={x,y,p:0,entries:[]};orbits.push(orb);
    let X=x,Y=y;
    do{
     byResidue.set(X*u+Y,[orb,orb.p++]);
     [X,Y]=step([X,Y],u);
    }while(X!==x||Y!==y);
    assert(r%orb.p===0,"orbit length");
    if(orb.p!==r)exceptional[orb.p]=(exceptional[orb.p]??0)+1;
    slot=[orb,0];
   }
   slot[0].entries.push([slot[1],terms]);
  }
  nOrbits+=orbits.length;
  for(const {x,y,p,entries} of orbits){
   const f=Number(x%BigInt(G)),e=Number(y%BigInt(G));
   const key=shifts.map(sh=>sh.map(w=>{
    const X=w>>Math.log2(G),Y=w&mask;
    const a=(X-f)*inverse&mask,b=(Y-e)*inverse&mask;
    const sign=((X&1)*(b>=g)+(Y&1)*(a>=g))&1;
    return [((a&(g-1))*g)+(b&(g-1)),sign?-1:1];
   }));
   const L=nodes.map(()=>0);
   for(const [s,terms] of entries)for(const [z,a,b,uses] of terms)for(const [n,lo,hi,m] of uses){
    const u1=XR[n],u2=YR[n],t=touched[n],f=used[n];
    let i=(lo+s)%p;
    for(let j=lo;j<hi;j++){
     const [off,sg]=key[(j-i)&(g-1)][z],idx=i*g*g+off;
     if(!f[idx]){f[idx]=1;t[L[n]++]=idx;}
     u1[idx]+=m*sg*a;u2[idx]+=m*sg*b;
     assert(Number.isSafeInteger(u1[idx])&&Number.isSafeInteger(u2[idx]),"integer accumulation");
     if(++i===p)i=0;
    }
   }
   for(let n=0;n<nodes.length;n++)for(let j=0;j<L[n];j++){
    const i=touched[n][j],a=XR[n][i],b=YR[n][i];
    sumThis[n]+=BigInt(a)**2n+BigInt(b)**2n;
    if(a||b)counts[n]++;
    XR[n][i]=0;YR[n][i]=0;used[n][i]=0;
   }
  }
  for(let n=0;n<nodes.length;n++)sums[n]+=sumThis[n];
 }
 const sum=nodes.reduce((s,o,i)=>s+BigInt(o.mult)*up(sums[i]),0n);
 const err=2*pairWt*1.151**2/Q;
 const total=Number(sum)/Cn+err,t=Number(N)/1e80;
 const report={r,g,N:String(N),t,bs:String(bs), nOrbits,exceptional,pairWt,
   nodeResults:nodes.map(({mult,id},i)=>({id,mult,count:counts[i],sq:String(sums[i]),norm:Number(up(sums[i]))/Cn})),
   sum:String(sum),err,total,delta2:total*t*t/2,delta1:t*Math.sqrt(Number(bs))/4000};
 store("report-"+r+"-"+g,report);
 text(report);
}

function quickCert(){
 const r=203, g=8, T=g*r, I=10n**6n, M=4000n, I2=10n**3n;
 const check=(b,s)=>{if(!b)throw Error(s)};
 const mod=(a,m)=>(a%m+m)%m;
 const ceil=(a,b)=>(a+b-1n)/b;
 function root(n){
   if(!n)return 0n;
   let h=1n;while(h*h<n)h*=2n;
   let l=0n;while(h-l>1n){const m=(l+h)/2n;if(m*m>=n)h=m;else l=m;}
   return h;
 }
 let u=1n,v=0n;
 for(let i=0;i<203;i++)[u,v]=[u+2n*v,u+v];
 const N=8n*u;
 // Contract the raw Fourier series using Laurent convolution.
 const R=new Map();
 for(const [k,a] of [[0,2],[-7,-1],[7,-1]])for(const [l,b] of [[0,2],[-1,1],[1,1]])
   R.set(k+l,(R.get(k+l)??0)+a*b);
 const W=[];
 for(let x=-1;x<=1;x++)for(let y=-9;y<=9;y++){
   const get=k=>R.get(k)??0;
   const a=x===0?2000*(Math.abs(y)===7)+100*get(y)-400*(y===0):(-1)**(Math.abs(y)%2)*(-3)*get(y);
   const b=x===0?5*(get(y+1)-get(y-1)):(-1)**(Math.abs(y)%2)*(-4)*x*get(y);
   if(a||b)W.push([BigInt(x),BigInt(y),root(BigInt(a*a+b*b)*I2**2n),a,b,x!==0?'P':y%2?'O':'E']);
 }
 check(W.length===32,"support");
 function step(x,y,m){return [mod(3n*x+4n*y,m),mod(2n*x+3n*y,m)];}
 const A=[W.map(([x,y])=>[x,y])];
 for(let j=1;j<T;j++)A.push(A.at(-1).map(([x,y])=>step(x,y,2n*N)));
 const B=new Map(), ByClass={E:new Map(),O:new Map(),P:new Map()};
 for(let j=0;j<T;j++)for(let i=0;i<W.length;i++){
   const [x,y]=A[j][i],a=mod(x,N),b=mod(y,N);
   const s=((a*((y-b)/N)+b*((x-a)/N))&1n)?-1:1;
   const k=a*N+b;
   for(const map of [B,ByClass[W[i][5]]]){
    const [x,y]=map.get(k)??[0,0];map.set(k,[x+s*W[i][3],y+s*W[i][4]]);
   }
 }
 const norm2=map=>[...map.values()].reduce((s,[a,b])=>s+BigInt(a*a+b*b),0n);
 check(norm2(B)===394956800n&&norm2(ByClass.O)===0n&&norm2(ByClass.P)===0n,"signed return");
 const pp=A[7][W.findIndex(([x,y])=>x===1n&&y===0n)].map(x=>mod(x,u));
 const qq=A[29][W.findIndex(([x,y])=>x===1n&&y===0n)].map(x=>mod(x,u));
 const fixed=(x,y,[a,b])=>((a-1n)*x+2n*b*y)%u===0n&&(b*x+(a-1n)*y)%u===0n;
 const periods=new Map(), templates=[];
 for(let h=0;h<r;h++)for(let i=0;i<W.length;i++)for(let j=0;j<W.length;j++){
   const [x,y]=W[i], [a,b]=A[h][j], l=mod(x+a,u),k=mod(y+b,u);
   const sig=mod(l*l-2n*k*k,u), p=(!l&&!k)?1:fixed(l,k,pp)?7:fixed(l,k,qq)?29:r;
   templates.push([sig,p]);
 }
 const hsn=(k,p)=>{
   const key=k*256+p;let a=periods.get(key);
   if(a===undefined){const u=Math.floor(k/p),v=k%p;a=root(I**2n*BigInt(u*u*p+(2*u+1)*v));periods.set(key,a);}
   return a;
 };
 const totalNorms=[], Q=W.length;
 function entry(k0,k1,j0,j1,w1,w2){
   const G=new Map();
   for(let d=j0-k1+1;d<j1-k0;d++){
    const j=Math.min(k1,j1-d)-Math.max(k0,j0-d);
    const row=A[(d+T)%T], off=Q*Q*((d+T)%r);
    for(let p=0;p<Q;p++)for(let q=0;q<Q;q++){
     const [x,y,a,,,c]=W[p], [,,b,,,e]=W[q];
     if(w1&&w1!==c||w2&&w2!==e)continue;
     const [X,Y]=row[q];let D=mod(x*Y-y*X,N);
     if(2n*D>N)D=N-D;
     if(!D)continue;
     let w=ceil(44n*I*D,7n*N);
     if(w>2n*I)w=2n*I;
     const [sig,per]=templates[off+Q*p+q];
     G.set(sig,(G.get(sig)??0n)+a*b*w*hsn(j,per));
    }
   }
   return ceil(root([...G.values()].reduce((n,x)=>n+x*x,0n))*1000n,M*M*I**2n*I2**2n);
 }
 function node(mult,k0,k1,j0,j1,w1,w2){
   const val=entry(k0,k1,j0,j1,w1,w2);
   totalNorms.push([mult,k0,k1,j0,j1,w1,w2,String(val)]);
   return BigInt(mult)*val;
 }
 let K=node(2,0,4*r,0,4*r,'E','P')
    +node(4,0,2*r,0,2*r,'E','O')
    +node(2,0,2*r,0,2*r,'E','P')+node(2,0,2*r,2*r,4*r,'E','P')
    +node(2,0,2*r,0,2*r,'O','P')+node(2,0,2*r,2*r,4*r,'O','P')
    +node(2,0,2*r,2*r,4*r,'P','P')
    +node(4,0,r,r,2*r)
    +node(8,0,101,101,r)
    +node(8,0,50,50,101)
    +node(8,0,51,51,102);
 const tden=10n**80n;
 // Each remaining pair has ordinary lag at most 50. Bound 2sin by 2000*6^50/N.
 const tail=BigInt(T*(T-1)/2)*2000n*6n**50n;
 check(tail*10n**12n<N,"short pair error");
 K+=1n; // norm sum in thousandths
 const prec=10n**5n, slope=10041n; 
 check(N*N*norm2(B)*prec**2n<slope*slope*(M*tden)**2n,"first order slope");
 const delta=1+Number((2n*1000n*tden*tden*slope+N*N*K*prec)/(2n*1000n*tden*tden))/Number(prec)-1;
 text({norms:totalNorms, K:String(K),delta, N:String(N), B:String(norm2(B))});
 return {K:String(K),N:String(N),B:String(norm2(B))};
}

function direct(ids=[0,1,2,3,4,5]){
 const C=4000n, Q=1000000n, J=10n**18n, r=203, T=1624;
 const A0=[];const polys=[[0,2],[-7,-1],[7,-1]], polyt=[[0,2],[-1,1],[1,1]];
 const R=k=>polys.reduce((s,[l,a])=>s+polyt.reduce((t,[m,b])=>t+(l+m===k?a*b:0),0),0);
 for(let l=-1;l<=1;l++)for(let k=-9;k<=9;k++){
   const x=l===0?2000*(Math.abs(k)===7)+100*R(k)-400*(k===0):-3*R(k)*(-1)**Math.abs(k);
   const y=l===0?5*(R(k+1)-R(k-1)):-4*l*R(k)*(-1)**Math.abs(k);
   if(x||y)A0.push({l:BigInt(l),k:BigInt(k),x,y,c:l!==0?"P":k%2?"O":"E"});
 }
 let u=1n,v=0n;
 for(let i=0;i<r;i++)[u,v]=[u+2n*v,u+v];
 const N=8n*u,N2=2n*N,bits=BigInt(N.toString(2).length);
 const mod=(a,n)=>{const z=a%n;return z<0n?z+n:z;};
 const labels=[A0.map(({l,k})=>[mod(l,N2),mod(k,N2)])];
 for(let i=1;i<T;i++)labels.push(labels.at(-1).map(([a,b])=>[(3n*a+4n*b)%N2,(2n*a+3n*b)%N2]));
 const cache=new Map();
 function f(D){
   D=mod(D,N2);let sign=1;
   if(D>N){D=N2-D;sign=-1;}
   if(2n*D>N)D=N-D;
   if(7n*Q*D<N)return 0;
   let a=cache.get(D);
   if(a===undefined){
    const x=3141592653589793n*D*1000n/N;
    let p=x,t=x;
    for(let j=1n;j<=9n;j++){t=(-t*x*x)/(J*J*2n*j*(2n*j+1n));p+=t;}
    a=Number(2n*p*Q/J);cache.set(D,a);
   }
   return sign*a;
 }
 const tree=[
  [[0,812,0,812,"E","P",-2]],
  [[0,406,0,406,"E","O",-2],[0,406,406,812,"E","P",1],[0,406,0,406,"E","P",-1],
   [0,406,406,812,"O","P",1],[0,406,0,406,"O","P",1],[0,406,406,812,"P","P",1]],
  [[0,203,203,406]],[[0,101,101,203]],[[0,50,50,101]],[[0,51,51,102]]
 ];
 const prec=labels.map(row=>row.map(([a,b])=>[a>=N?a-N:a,b>=N?b-N:b,a>=N?1:0,b>=N?1:0]));
 const buckets=tree.map(()=>new Map());
 for(const j of ids) {
  const tab=buckets[j];
  for(const [a,b,c,d,type1,type2,m=1] of tree[j])for(let lag=c-b+1;lag<d-a;lag++){
   const L=Math.max(a,c-lag),R=Math.min(b,d-lag);
   if(L>=R)continue;
   const h=(lag+T)%T, row=labels[h];
   for(let p=0;p<A0.length;p++){
    const c1=A0[p];if(type1&&type1!==c1.c)continue;
    for(let q=0;q<A0.length;q++){
     const c2=A0[q];if(type2&&type2!==c2.c)continue;
     const [x,y]=row[q], s=f(c1.l*y-c1.k*x);
     if(!s)continue;
     const lx=mod(c1.l+x,u),ly=mod(c1.k+y,u),signature=mod(lx*lx-2n*ly*ly,u);
     const pool=tab.get(signature)??[];
     pool.push([L,R,lag,p,q,m*s*(c1.x*c2.y+c1.y*c2.x),m*s*(c1.y*c2.y-c1.x*c2.x)]);
     if(pool.length===1)tab.set(signature,pool);
    }
   }
  }
  let squared=0n,count=0;
  for(const items of tab.values()){
   let absolute = 0n;
   for(const [lo,hi,,,,re,im] of items)
    absolute += BigInt(hi-lo)*BigInt(Math.max(Math.abs(re),Math.abs(im)));
   if(absolute>=2n**53n)throw Error("exact accumulation range");
   const out=new Map();
   for(const [lo,hi,d,p,q,re,im] of items)for(let i=lo;i<hi;i++){
    const [x,y,a,b]=prec[i][p], [X,Y,c,dq]=prec[i+d][q];
    let x0=x+X,y0=y+Y,ax=a+c,ay=b+dq;
    if(x0>=N){x0-=N;ax++;}
    if(y0>=N){y0-=N;ay++;}
    const neg=(Number(x0&1n)*ay+Number(y0&1n)*ax)&1;
    const key=(x0<<bits)+y0;
    const rr=neg?-re:re,ii=neg?-im:im;
    const v=out.get(key);
    if(v){v[0]+=rr;v[1]+=ii;}
    else out.set(key,[rr,ii]);
   }
   for(const [a,b] of out.values()) {
    if(!Number.isSafeInteger(a)||!Number.isSafeInteger(b))throw Error("rounding");
    if(a||b)count++;
    squared+=BigInt(a)**2n+BigInt(b)**2n;
   }
  }
  text({index:j,squared:String(squared),count,signatures:tab.size});
  store("direct-"+j,[String(squared),count]);
 }
}

function finalChecks(squares,shortSum){
 const check=(p,s)=>{if(!p)throw Error(s)};
 const root=n=>{let x=1n<<BigInt((n.toString(2).length+1)>>1);while(true){const y=(x+n/x)/2n;if(y>=x)return x+BigInt(x*x<n);x=y;}};
 const D=10n**80n, Q=10n**6n, T=1624n, K=4000n;
 let u=1n,v=0n;
 for(let i=0;i<203;i++)[u,v]=[u+2n*v,u+v];
 const N=8n*u;check(u*u-2n*v*v===-1n,"Pell norm");
 let G=0n;const mult=[1,2,4,8,8,8];
 for(let i=0;i<mult.length;i++)G+=BigInt(mult[i])*root(BigInt(squares[i]));
 check(G===21645720832948966n,"signed norm sum");
 const I=1000n;
 const major=(x,A)=>root(BigInt(x)*A*A);
 const mass=4n*major(10100,Q)+4n*major(25,Q)+2n*major(40400,Q)+(3600n+20n+160n)*Q;
 check(mass*I<1151n*K*Q,"full coefficient mass");
 check((4n*major(10100,Q)+20n*Q)*I<106n*K*Q,"E mass");
 check((4n*major(25,Q)+2n*major(40400,Q)+3600n*Q)*I<1006n*K*Q,"O mass");
 const E=106n,O=1006n,P=40n,A=1151n;
 const W=2n*812n**2n*E*P+2n*406n**2n*(2n*E*O+2n*E*P+2n*O*P+P*P)
   +(4n*203n**2n+8n*(101n*102n+50n*51n+51n*51n))*A*A;
 check(W===487908236684n,"mass-weighted pairs");
 check(1001n*W*I<489n*I**3n*Q,"phase rounding < .489");
 check(T*(T-1n)/2n*2000n*6n**50n*10n**12n<N,"tail < 1e-12");
 const L=K*K*Q;
 check((G*I+489n*L)*10n**9n+L<1353348n*L*10n**9n,"commutator sum < 1353.348");
 check(1353348n*N*N*10n**5n<27633n*2n*I*D*D,"return chord error < .27633");
 const B=394956800n;
 check(N*N*B*10n**12n<100402n**2n*K*K*D*D,"first-order arc < .100402");
 const h=13861n,H=100000n;
 check(2n*(6n*h*H*H-h**3n)>27633n*6n*H*H,"twice sine half-angle");
 // .377622 = .100402 + .277220.
 const a=377622n,F=10n**6n, aD=720n*F**6n, aN=360n*a*a*F**4n-30n*a**4n*F*F+a**6n;
 check(22n*T*10000n<7n*N,"sinc");
 const pLo=3141592n,pHi=3141593n,J=10n**6n,b=35733n,M=100000n,q=J*M;
 const bD=362880n*q**8n*M;
 const bN=b*(60480n*(pLo*b)**2n*q**6n-3024n*(pHi*b)**4n*q**4n
              +72n*(pLo*b)**6n*q**2n-(pHi*b)**8n);
 check(bN*aD*10n**8n>bD*(aN*10n**8n+aD),"void > .64267");
 const quick=BigInt(shortSum), c=54352n;
 check(2n*I*D*D*10041n+N*N*quick*10n**5n<c*2n*I*D*D,"independent return chord < .54352");
 const b2=46500n;
 const n2=b2*(60480n*(pLo*b2)**2n*q**6n-3024n*(pHi*b2)**4n*q**4n
              +72n*(pLo*b2)**6n*q**2n-(pHi*b2)**8n);
 check(n2*2n*10n**10n>bD*(c*c+200n),"independent void > .535");
 const iD=9n*60n*5n**6n;
 const mono=k=>3n**k*(iD/(9n*k*5n**k));
 const lower=2n*(9n*(mono(1n)-mono(2n))-30n*(mono(3n)-mono(4n))+25n*(mono(5n)-mono(6n)));
 check(625n*(iD-lower)===238n*iD,"finite CUE variance");
 return {N:String(N),G:String(G),bound:".64267",independent:".535",CUE:"119/625"};
}

replay();
const report = load("report-203-8");
const quick = quickCert();
const squares = report.nodeResults.slice(0,6).map(x=>x.sq);
direct();
for (let i=0;i<squares.length;i++){
 const [square,count] = load("direct-"+i);
 if(square!==squares[i] || count!==report.nodeResults[i].count) throw Error("direct replay "+i);
}
console.log(finalChecks(squares,quick.K));
