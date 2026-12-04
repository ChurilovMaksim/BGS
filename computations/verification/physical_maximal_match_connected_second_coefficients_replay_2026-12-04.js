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
for(const Q of [flat,exact])for(const [m,t,s,v] of [[6,2,0,0],[7,2,0,0],[8,3,1,0],[8,3,0,1],[10,4,1,1],[10,4,0,2]])for(const [a,b] of [[0,0],[m-1,2],[2,m-1]]){
 let ie=Z;
 const P=Q.map(r=>r.map(z=>mul(z,cj(z)))),K=Q.map((r,i)=>r.map((v,j)=>mul(v,P[i][j])));
 const marks=[[a,b,t,0],[(a+t-s)%m,(b+m-t+v)%m,t,0]];
 for(const ea of [0,1])for(const eb of [0,1]){
  const truth=direct(Q,m,[[marks[0][0],marks[0][1],t,ea],[marks[1][0],marks[1][1],t,eb]]);
  const L=pw(P,t-s-v-eb),H=pw(P,t-s-v-ea),X=pw(Q,m-2*t+s-ea),Y=pw(Q,m-2*t+v-eb),Ks=pw(K,s+eb),Kv=pw(K,v+ea);
  let val=Z;
  for(let i=0;i<2;i++)for(let j=0;j<2;j++)for(let h=0;h<2;h++)for(let w=0;w<2;w++){
   val=plus(val,prod([Kv[j][i],cj(Ks[w][h]),L[h][j],H[i][w],X[i][j],cj(Y[h][w])]));
  }
  if(!eq(val,truth))throw Error('opposite-order epsilon network '+[m,t,s,v,a,b,ea,eb]);
  if(Q===flat){
   const qq=pw(Q,m-2*t+s+v),p=plus(qq[0][0],qq[1][1]);
   const leading=scale(mul(p,cj(p)),2n**BigInt(2*t-2*(s+v)-2-ea-eb));
   if(!eq(leading,truth))throw Error('flat J leading');
  }
  ie=plus(ie,(ea+eb)%2?neg(truth):truth);++networks;
 }
 if(!eq(ie,direct(Q,m,marks,true)))throw Error('predecessor IE');
 if(s===0&&v===0)++adjacent;++maximal;
}
for(const m of [4,5,6,7,8,9,10])for(const h of [1,2,3,4]){
 if(2*h>m||2*(m-h)>12)continue;
 for(const a of [0,Math.floor(m/2),m-1])for(const b of [0,Math.floor(m/2),m-1]){
  const marks=Array.from({length:h},(_,j)=>[(a+2*j)%m,(b+2*(h-1-j))%m,1,0]);
  const z=direct(flat,m,marks,true);
  if(!eq(z,Z))throw Error('isolated J not annihilated '+[m,h,a,b]);
  ++disjoint;
 }
}
console.log(JSON.stringify({assignments,networks,maximal,adjacent,disjoint}));
if(assignments!==89424||networks!==144||maximal!==36||adjacent!==12||disjoint!==144)throw Error('second-coefficient replay coverage');
