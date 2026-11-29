"use strict";
const r=205,T=3*r,Q=10n**10n, p=3141592653589793n,P=10n**15n,K=10;
let u=1n,v=0n;for(let i=0;i<r;i++) [u,v]=[u+2n*v,u+v];const N=7n*u, N2=2n*N;
const mod=(x,n)=>(x%n+n)%n;
const R=k=>({0:4,1:2,6:-1,7:-2,8:-1}[Math.abs(k)]??0);
const S=[];
if(process.argv.length!==2)throw Error("no arguments expected");
for(let l=-1;l<=1;l++)for(let k=-9;k<=9;k++){
 const a=l===0?(Math.abs(k)===7?2000:0)+100*R(k)-(k===0?400:0):-3*R(k);
 const b=l===0?-5*(R(k-1)-R(k+1)):-4*l*R(k);
 if(a||b){const sign=(l*k+l)%2?-1:1;S.push([BigInt(3*l+2*k),BigInt(l+3*k),BigInt(sign*a),BigInt(sign*b)]);}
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
let lagbound=0n;
for (const [d,row] of data){
 const out=new Map();
 for(const [i,j,ar,ai] of row){
  const x=labels[0][i][0]+labels[d][j][0],y=labels[0][i][1]+labels[d][j][1],a=x%N,b=y%N;
  const sign=(a*(y/N)+b*(x/N)+N*(y/N)*(x/N))%2n?-1n:1n,key=a*N+b;
  const val=out.get(key);
  if(val){val[0]+=sign*ar;val[1]+=sign*ai;}else out.set(key,[sign*ar,sign*ai]);
 }
 lagbound+=BigInt(T-d)*up([...out.values()].reduce((s,[a,b])=>s+a*a+b*b,0n));
}

const B=new Map();
for(let j=0;j<T;j++)for(let w=0;w<S.length;w++){
 const [x,y]=labels[j][w],a=x%N,b=y%N,[,,c,d]=S[w];
 const sg=(a*(y/N)+b*(x/N)+N*(y/N)*(x/N))%2n?-1n:1n,key=a*N+b;
 const [f,g]=B.get(key)??[0n,0n];
 B.set(key,[f+sg*c,g+sg*d]);
}
const normB=[...B.values()].reduce((u,[a,b])=>u+a*a+b*b,0n);
const SCALE=Q*4000n**2n;
check(normB===12031360620n && 10000n*normB<2743n**2n*4000n**2n,"generator norm <27.43");
check(lagbound===503150164233816852585n && lagbound<3145n*SCALE,"rounded lag sum <3145");
const D=10n**80n, Pairs=BigInt(T*(T-1)/2);
check(Pairs*2000n*583n**92n*10n<u*100n**92n*71n,"omitted lags <7.1");
check(4n*Pairs*1151n**2n*1000n<Q*1000n**2n,"rounding <0.001");
check(S.reduce((sum,[,,a,b])=>sum+up((a*a+b*b)*10n**12n),0n)*1000n
    <1151n*4000n*10n**6n,"literal coefficient mass");
const factorial=n=>{let a=1n;for(let j=2n;j<=n;j++)a*=j;return a;};
check(10n*(p+1n)<32n*P,"Taylor argument");
check(16n**21n*10n**16n<4n*10n**21n*factorial(21n),"Taylor remainder");
check(2n*16n**2n<6n*10n**2n,"Taylor recurrence contraction");
check(u*100000n<1473n*D,"literal coupling");
const deltaN=2n*1473n*2743n*1000n+1473n**2n*3153n, deltaD=2n*100000n**2n;
check(deltaN*1000n<747n*deltaD,"normalized return distance <0.747");
check((22n*BigInt(T))**2n*1000n<6n*(7n*N)**2n,"sinc >0.999");
check((2n*1000n**2n-747n**2n)*999n>36n*4n*1000n**2n*1000n/100n,"void >0.36");
console.log(JSON.stringify({L:String(N), T, normB:String(normB), lagbound:String(lagbound), scope:"exact finite arithmetic"}));
