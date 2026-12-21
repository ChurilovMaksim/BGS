console.log(JSON.stringify((()=>{
const S=10n**36n, N=41n**33n, p=41;
const ck=(b,s)=>{if(!b)throw Error(s)};
function fl(a,b){ck(b>0n,"den");return a>=0n?a/b:-((-a+b-1n)/b)}
function ce(a,b){return-fl(-a,b)}
function F(a,b=1){a=BigInt(a);b=BigInt(b);return[fl(a*S,b),ce(a*S,b)];}
const add=(...x)=>x.reduce(([a,b],[c,d])=>[a+c,b+d],[0n,0n]);
const neg=x=>[-x[1],-x[0]],sub=(x,y)=>add(x,neg(y));
const mul=(...a)=>a.reduce(([l,h],[x,y])=>{let u=[l*x,l*y,h*x,h*y].sort((a,b)=>a<b?-1:a>b?1:0);return[fl(u[0],S),ce(u[3],S)]},[S,S]);
const div=(a,b)=>{ck(b[0]>0n,"positive divisor");return mul(a,[fl(S*S,b[1]),ce(S*S,b[0])]);};
const pow=(a,n)=>Array.from({length:n},()=>a).reduce((x,y)=>mul(x,y),F(1));
const lo=(v,a,b=1)=>ck(v[0]>F(a,b)[1],"lower "+a+"/"+b),up=(v,a,b=1)=>ck(v[1]<F(a,b)[0],"upper "+a+"/"+b);
const D0=F(41,5);
const show=a=>[Number(a[0]*10n**14n/S)/10**14,Number(a[1]*10n**14n/S)/10**14];
const md=(a,b)=>(a%b+b)%b;
function atanRecip(d){let s=F(0);for(let n=0;n<28;n++)s=add(s,F(n%2?-1:1,BigInt(2*n+1)*BigInt(d)**BigInt(2*n+1)));return add(s,[0n,F(1,57n*BigInt(d)**57n)[1]])}
const Pi=mul(F(4),sub(mul(F(4),atanRecip(5)),atanRecip(239)));
lo(Pi,31415926535897932384626433832795n,10n**31n);
up(Pi,31415926535897932384626433832796n,10n**31n);
const fc=n=>Array.from({length:n},(_,i)=>BigInt(1+i)).reduce((a,b)=>a*b,1n);
ck(22n**50n*S<7n**50n*fc(50),"cosine remainder");
let C=Array(p).fill(0).map((_,r)=>{
 const z=mul(Pi,F(2*Math.min(r,p-r),p)),zz=mul(z,z);
 let ans=F(1),y=F(1);
 for(let n=1;n<=24;n++){y=div(mul(y,zz),F(2*n*(2*n-1)));ans=add(ans,n%2?neg(y):y);}
 return add(ans,[-1n,1n]);});
function B2(x){return add(pow(x,2),neg(x),F(1,6))}
function B3(x){return mul(x,sub(x,F(1,2)),sub(x,F(1)));}
const Aenv=k=>{
 const n=md(10086-20*k,820), x=F(n,820);
 return sub(div(mul(F(128),B2(x)),pow(D0,2)),
   div(mul(F(256),add(B3(F(md(41+n,820),820)),B3(F(md(41-n,820),820)))),mul(F(3),pow(D0,3))));
};
const E=[1,2,3,9,11,13,14,16,18,24,25,26,29,30,32,33,35,36,38,39], R=[0,6,7,17,22,34];
function gram(A,B){
 let s=F(0);
 for(let k=0;k<p;k++){
  const mu=add(F(1),mul(F(3,8),Aenv(k)),F(-1,10n**20n));lo(mu,9,10);
  let u=F(0);for(let a of A)for(let b of B)u=add(u,C[md(k*(a-b),p)]);
  s=add(s,div(u,mu));
 }
 return div(s,mul(F(p*p),D0));
}
let G=[gram(E,E),gram(R,R),gram(E,R)];
up(G[0],60390,10n**6n);up(G[1],17956,10n**6n);up(G[2],229,10n**6n);
let cE=F(100,1681),cR=F(30,1681);
const se=F(983,1000), sr=F(978,1000);
const AE=sub(div(mul(F(2),se),cE),div(mul(F(60390,10n**6n),pow(se,2)),pow(cE,2))),
 AR=sub(div(mul(F(2),sr),cR),div(mul(F(17956,10n**6n),pow(sr,2)),pow(cR,2))),
 X=div(mul(F(229,10n**6n),se,sr),mul(cE,cR));
lo(AE,16);lo(AR,55);lo(X,0);up(AE,100);up(AR,100);up(X,1);
let pp=F(3141593,10n**6n),tc=mul(F(2),pow(pp,2)),bc=mul(F(93,100),F(2),pp);
let fe=[F(800,1681),neg(mul(bc,F(1614,10n**5n))),neg(mul(tc,F(1721,10n**6n)))];
let fr=[sub(F(141,1681),add(F(2610,N),F(204,1000000))),F(0),neg(mul(tc,F(898,10n**6n)))];
function at(a,t){return add(...a.map((v,i)=>mul(v,pow(t,i))))}
let eMin=at(fe,F(7,4)),rMax=at(fr,F(5,4));
lo(eMin,20,100);lo(at(fr,F(7,4)),28,1000);up(rMax,57,1000);
lo(sub(mul(add(AE,X),eMin),mul(add(AR,X),rMax)),3,10);
function prod(a,b){let w=Array.from({length:a.length+b.length-1},()=>F(0));for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)w[i+j]=add(w[i+j],mul(a[i],b[j]));return w;}
let pe=prod(fe,fe),pr=prod(fr,fr),px=prod(fe,fr);
let P=pe.map((a,i)=>add(mul(AE,a),mul(AR,pr[i]),mul(F(-2),X,px[i])));
function integra(a,L,U){return add(...a.map((v,i)=>mul(v,div(sub(pow(U,i+1),pow(L,i+1)),F(i+1)))));}
let val=add(integra(prod(P,[F(400),F(-640),F(256)]),F(5,4),F(3,2)),
             integra(prod(P,[F(784),F(-896),F(256)]),F(3,2),F(7,4)));
lo(sub(val,F(100000,N)),32185,10000);
lo(mul(F(2),mul(bc,F(5,4)),sub(mul(AE,eMin),mul(X,rMax)),sub(F(8,3),F(32,3n*N*N))),127);
lo(mul(bc,F(5,4),F(274,1000)),2);
return {G:G.map(show),waterfill:show(sub(mul(add(AE,X),eMin),mul(add(AR,X),rMax))),lowFrozen:show(sub(val,F(100000,N)))};
})(),null,2));
