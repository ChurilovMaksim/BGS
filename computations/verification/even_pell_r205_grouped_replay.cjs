"use strict";
/**
 * Exact-integer replay for the single even Pell r=205 certificate.
 * No numerical diagonalization. Floats are used for display only.
 */
const r=205,T=2*r,Q=10n**10n, p=3141592653589793n,P=10n**15n,K=10;
let u=1n,v=0n;for(let i=0;i<r;i++) [u,v]=[u+2n*v,u+v];const N=2n*u, N2=2n*N;
const mod=(x,n)=>(x%n+n)%n;
const R=k=>({0:4,1:2,6:-1,7:-2,8:-1}[Math.abs(k)]??0);
const S=[];
for(let l=-1;l<=1;l++)for(let k=-9;k<=9;k++){
 const a=l===0?(Math.abs(k)===7?2000:0)+100*R(k)-(k===0?400:0):-3*R(k);
 const b=l===0?-5*(R(k-1)-R(k+1)):-4*l*R(k);
 if(a||b){const sign=l*k%2?-1:1;S.push([BigInt(l),BigInt(k),BigInt(sign*a),BigInt(sign*b)]);}
}
const check=(p,msg)=>{if(!p)throw Error(msg)};
check(S.length===32,"support");
function atanBounds(z,terms,H){
 let lo=0n,hi=0n;
 for(let j=0;j<terms;j++){
  const k=BigInt(2*j+1), a=H/(k*z**k);
  if(j%2){lo-=a+1n;hi-=a;}else{lo+=a;hi+=a+1n;}
 }
 const k=BigInt(2*terms+1);
 check(k*z**k>H,"arctangent tail");
 return [lo-1n,hi+1n];
}
const H=10n**25n;
const [alo,ahi]=atanBounds(5n,20,H), [blo,bhi]=atanBounds(239n,8,H);
check(16n*alo-4n*bhi>(p-1n)*H/P&&16n*ahi-4n*blo<(p+1n)*H/P,"pi bracket");
check(50n*(p-1n)>157n*P && 7n*(p+1n)<22n*P,"CUE pi bounds");
const factorial = n => {
  let f=1n;
  for(let j=2n;j<=n;j++)f*=j;
  return f;
};
// Taylor argument at most 1.6; bound magnitudes and truncation independently.
check(10n*p < 32n*P,"Taylor argument");
check(16n**21n*10n**16n < 4n*10n**21n*factorial(21n),"Taylor remainder");
check(2n*16n**2n < 6n*10n**2n,"Taylor recurrence contraction");
const labels=[S.map(([l,k])=>[mod(l,N2),mod(k,N2)])];
for(let j=1;j<T;j++)labels.push(labels.at(-1).map(([x,y])=>[(3n*x+4n*y)%N2,(2n*x+3n*y)%N2]));
const sqrt=n=>{if(n<2n)return n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){let y=(x+n/x)/2n;if(y>=x)return x;x=y;}};
const up=n=>{let x=sqrt(n);return x+(x*x<n?1n:0n)};
function trig(D){
 D=mod(D+N,N2)-N;
 if(D>N/2n)D=N-D;else if(D<-(N/2n))D=-N-D;
 const sign=D<0n?-1n:1n;
 const x=Q*p*(D*sign)/(P*N), DEN=10n**26n;
 const X=x*DEN/Q;
 let term=X, A=X;
 for(let j=1;j<=9;j++){term=-(term*X*X/(DEN*DEN*BigInt(2*j*(2*j+1))));A+=term;}
 return sign*(2n*A*Q/DEN);
}
const good=d=>(r-1)/2-Math.min(d%r,(r-d%r)%r)<K;
const data=new Map();
for(let d=1;d<T;d++)if(good(d)){
 const row=[];
 for(let i=0;i<S.length;i++)for(let j=0;j<S.length;j++){
  const [l,k,a,b]=S[i],[, ,c,e]=S[j],[z,w]=labels[d][j],f=trig(l*w-k*z);
  if(f)row.push([i,j,f*(a*e+b*c),f*(b*e-a*c)]);
 }
 data.set(d,row);
}
function node(lo,mid,hi){
 const out=new Map();let pairs=0;
 for(const [d,row] of data)for(let i0=Math.max(mid-d,lo);i0<Math.min(mid,hi-d);i0++){
  pairs++;
  const X=labels[i0],Y=labels[i0+d];
  for(const [i,j,ar,ai] of row){
   const x=X[i][0]+Y[j][0],y=X[i][1]+Y[j][1],a=x%N,b=y%N;
   const sign=(a*(y/N)+b*(x/N))%2n?-1n:1n,key=a*N+b;
   const val=out.get(key);
   if(val){val[0]+=sign*ar;val[1]+=sign*ai;}else out.set(key,[sign*ar,sign*ai]);
  }
 }
 const norm=up([...out.values()].reduce((s,[a,b])=>s+a*a+b*b,0n));
 return {lo,mid,hi,pairs,norm:String(norm),value:Number(norm)/Number(Q*4000n**2n),terms:out.size};
}
const report=[];function tree(lo,hi){if(hi-lo<=((r-1)/2-K+1))return;const mid=(lo+hi)>>1;report.push(node(lo,mid,hi));tree(lo,mid);tree(mid,hi);}
tree(0,T);
const expectedNodes=[
 [0,205,410,"106589870676790039"],
 [0,102,205,"3095118334093261376"],
 [0,51,102,"227416361489097573"],
 [102,153,205,"314936700012070301"],
 [205,307,410,"3095118334093261376"],
 [205,256,307,"227416361489097573"],
 [307,358,410,"314936700012070301"],
];
check(JSON.stringify(report.map(({lo,mid,hi,norm})=>[lo,mid,hi,norm]))===
      JSON.stringify(expectedNodes),"signed tree node norms");
const B=new Map();
for(let j=0;j<T;j++)for(let w=0;w<S.length;w++){
 const [x,y]=labels[j][w],a=x%N,b=y%N,[,,c,d]=S[w];
 const sg=(a*(y/N)+b*(x/N))%2n?-1n:1n,key=a*N+b;
 const [f,g]=B.get(key)??[0n,0n];
 B.set(key,[f+sg*c,g+sg*d]);
}
const normB=[...B.values()].reduce((u,[a,b])=>u+a*a+b*b,0n);
const normC=report.reduce((u,o)=>u+BigInt(o.norm),0n);
const D=10n**80n;
const pairs=BigInt(T*(T-1)/2);
const pow=(x,y)=>x**BigInt(y);
check(N===2944526683380919503120045324143464689759319604691740932931188867064918378479282n,"dimension");
check(ceilSqrtMass()*1000n<1151n*4000n*10n**6n,"mass");
check(normB===5413230000n&&100n*normB<184n**2n*4000n**2n,"return sum");
check(normC===7381532661865648539n,"commutator nodes");
check(1000n*normC<46135n*Q*4000n**2n,"truncated commutator bound");
check(pairs*2000n*pow(583n,92)<2n*N*pow(100n,92),"commutator tail");
check(4n*pairs*1151n**2n*1000n<Q*1000n**2n,"rounding");
check(N*100000n<2945n*D,"coupling");
check(2n*2945n*184n*100000n+2945n**2n*49n*10n<2n*564n*100000n**2n*10n/1000n,"delta");
check(22n*410n*100n<7n*N,"sinc argument");
check((2n*1000n**2n-564n**2n)*999n>4n*420n*1000n**2n,"void");
function ceilSqrtMass(){
 return S.reduce((sum,[,,a,b])=>sum+up((a*a+b*b)*10n**12n),0n);
}
console.log({ N: String(N), normB: String(normB), normC: String(normC), nodes: report.map(({ lo, mid, hi, norm }) => [lo, mid, hi, norm]) });
