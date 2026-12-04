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

let cases=0,epsilonRep=0,mixed=0,countTests=0,subsetTests=0;
for(const [m,t,s,v,perm,ux,uy] of [
 [10,2,[0,0],[0,0],[0,1],0,0],
 [10,2,[0,0],[0,0],[1,0],9,7],
 [11,2,[0,0],[0,0],[1,0],3,7],
 [15,2,[0,0,0],[0,0,0],[2,0,1],14,13],
 [16,2,[0,0,0],[0,0,0],[1,2,0],0,8],
 [14,3,[1,0],[0,0],[0,1],9,13],
 [14,3,[0,0],[0,1],[1,0],6,12],
 [18,4,[1,0],[0,1],[0,1],16,17]
]){
 const h=s.length,S=[...s,...v].reduce((a,b)=>a+b,0),x=[],y=[];
 let a=ux,b=uy;
 for(let i=0;i<h;i++){x.push(a%m);a+=2*t+1-s[i]}
 const inv=Array.from({length:h},(_,j)=>perm.indexOf(j));
 for(let j=0;j<h;j++){y.push(b%m);b+=2*t+1-v[inv[j]]}
 const marks=[];
 for(let i=0;i<h;i++){marks.push([x[i],(y[perm[i]]+t-v[i])%m,t,0]);marks.push([(x[i]+t-s[i])%m,y[perm[i]],t,0]);}
 let tmp=Z;const Q=pw(flat,m-2*t*h+S),p=plus(Q[0][0],Q[1][1]);
 for(let e=0;e<1<<(2*h);e++){
   const ecount=marks.reduce((s,_,j)=>s+((e>>j)&1),0);
   const v0=direct(flat,m,marks.map((c,j)=>[...c.slice(0,3),(e>>j)&1]));
   if(!eq(v0,scale(mul(p,cj(p)),2n**BigInt(2*t*h-2*h-2*S-ecount))))throw Error('dimer resummation ε');
   tmp=plus(tmp,ecount%2?neg(v0):v0);++epsilonRep;
 }
 if(!eq(tmp,direct(flat,m,marks,true)))throw Error('dimer maximal sum');
 ++cases;
}
for(const [m,a,b] of [[8,0,1],[9,1,1],[10,9,3]]){
 const marks=[[a,b+2,2,0],[a+2,b,2,0],[a+5,b+5,2,0]].map(([x,y,t,e])=>[x%m,y%m,t,e]);
 if(!eq(direct(flat,m,marks,true),Z))throw Error('singleton beside interacting dimer');
 ++mixed;
}
const ch=(n,k)=>{if(k<0||k>n)return 0n;let v=1n;for(let i=1;i<=k;i++)v=v*BigInt(n+1-i)/BigInt(i);return v};
for(let m=4;m<=17;m++)for(let L=3;L<=7;L++)for(let h=1;h*L<=m;h++){
 let count=0;
 for(let z=0;z<1<<m;z++){const s=[];for(let i=0;i<m;i++)if((z>>i)&1)s.push(i);if(s.length!==h)continue;++subsetTests;if(s.every((v,i)=>(s[(i+1)%h]-v+m)%m>=L||h===1))++count;}
 if(BigInt(count)*BigInt(h)!==BigInt(m)*ch(m-h*L+h-1,h-1))throw Error('cyclic composition count');
 ++countTests;
}
console.log(JSON.stringify({assignments,cases,epsilonRep,mixed,countTests,subsetTests}));
if(assignments!==619664||epsilonRep!==224||mixed!==3||countTests!==133||subsetTests!==36736)throw Error('dimer replay coverage');
