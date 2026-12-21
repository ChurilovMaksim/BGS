console.log(JSON.stringify((()=>{
const S=10n**28n,P=41n,N=P**33n;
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
function rt(n){if(n<2n)return n;let a=1n<<BigInt((n.toString(2).length+1)>>1);for(;;){let b=(a+n/a)>>1n;if(b>=a)return a;a=b;}}
function sqrt(a){if(a[0]<0n)throw Error("sqrt");return[rt(a[0]*S),1n+rt(a[1]*S)]}
const show=a=>[Number(a[0]*10n**13n/S)/10**13,Number(a[1]*10n**13n/S)/10**13];
const abs=a=>{let u=a[1]>-a[0]?a[1]:-a[0],l=a[0]>=0n?a[0]:a[1]<=0n?-a[1]:0n;return[l,u]};
const D=F(41,5),pi=[F(3141592653589793n,10n**15n)[0],F(3141592653589794n,10n**15n)[1]],K=F(56467,1000000);
const A=div(F(64),pow(pi,2));
const fc=n=>Array.from({length:n},(_,i)=>BigInt(1+i)).reduce((a,b)=>a*b,1n);
ck(22n**36n*10n**19n<7n**36n*fc(36),"trig remainder");
const md=(a,b)=>(a%b+b)%b;
let T=[];
function trig(n){const k=md(n,2000); if(T[k])return T[k]; let h=k>1000?k-2000:k;
 const z=mul(pi,F(h,1000)),z2=pow(z,2);
 let C=F(1),y=F(1),Si=z,v=z;
 for(let j=1;j<=17;j++){y=div(mul(y,z2),F((2*j-1)*(2*j)));v=div(mul(v,z2),F((2*j)*(2*j+1))); C=add(C,j%2?neg(y):y);Si=add(Si,j%2?neg(v):v);}
 const e=F(1,10n**19n)[1];return T[k]=[add(Si,[-e,e]),add(C,[-e,e])];};
function a(n){if(n===0)return F(8,3);let u=F(n,500),[ss,cc]=trig(n);return div(mul(A,sub(F(1),div(mul(F(2),ss),mul(pi,u)))),pow(u,2));}
function ap(n){let u=F(n,500),[ss,cc]=trig(n);return mul(A,sub(div(mul(F(6),ss),mul(pi,pow(u,4))),div(add(F(2),cc),pow(u,3))));}
function app(n){let u=F(n,500),[ss,cc]=trig(n);
 return mul(A,add(div(mul(pi,ss),mul(F(2),pow(u,3))),div(mul(F(6),add(F(1),cc)),pow(u,4)),neg(div(mul(F(24),ss),mul(pi,pow(u,5))))));}
up(abs(ap(4100)),33861,1000000);up(abs(ap(8200)),403,100000);
up(a(4100),94126,1000000);up(a(8200),23560,1000000);
up(add(a(2600),a(4100)),307,1000);
up(add(a(6700),a(8200)),59,1000);
let ap52=0n, app72=0n, ap134=0n,app134=0n,ap730=0n;
for(let n=2600;n<=15000;n++){let p1=abs(ap(n))[1],q=0n;
 if(n>=3600&&n<=4600||n>=6700)q=abs(app(n))[1];
 if(p1>ap52)ap52=p1;
 if(n>=3650&&p1>ap730)ap730=p1;
 if(n>=3600&&n<=4600&&q>app72)app72=q;
 if(n>=6700&&p1>ap134)ap134=p1;
 if(n>=6700&&q>app134)app134=q;
}
// Derivative-of-explicit-form bounds on [5.2,infty), [7.2,infty), [13.4,infty).
function B2u(u){return mul(A,add(div(mul(F(1,2),pi),pow(u,3)),div(F(12),pow(u,4)),div(F(24),mul(pi,pow(u,5)))));}
function B3u(u){return mul(A,add(div(mul(F(1,4),pow(pi,2)),pow(u,3)),div(mul(F(9,2),pi),pow(u,4)),div(F(60),pow(u,5)),div(F(120),mul(pi,pow(u,6)))));}
up(B2u(F(52,10)),25,100);up(B3u(F(72,10)),15,100);up(B3u(F(134,10)),2,100);
up(add([0n,ap52],F(25,100000)),622,10000);
up(add([0n,ap730],F(25,100000)),5,100);
up(add([0n,app72],F(15,100000)),245,10000);
up(add([0n,ap134],F(25,100000)),52,10000);
// Use smaller second-derivative tail cap on the q=2 grid.
up(B2u(F(134,10)),1,100);up(add([0n,ap134],F(1,100000)),5,1000);
up(add([0n,app134],F(2,100000)),4,1000);
up(B2u(F(30)),2,1000);up(div(F(25),pow(F(30),3)),1,1000);
up(add(F(622,10000),mul(F(94126,1000000),div(pi,F(8)))),1,10);
up(add(F(5,1000),mul(F(23560,1000000),div(pi,F(8)))),144,10000);
up(add(F(245,20000),mul(F(124,1000),F(94126,1000000))),24,1000);
up(add(F(4,2000),mul(F(124,1000),F(23560,1000000))),5,1000);
let gridMin=9n*S;
for(let x=500;x<=1500;x+=5){
 for(let sig of [-1,1]){
  const m=Math.max(Math.abs(4100+sig*x),2600),u=F(x,500);
  let gg=abs(sub(a(m),mul(a(4100),a(x),F(3,8))));
  let diff=sub(add(mul(F(33861,1000000),u),mul(F(24,1000),pow(u,2))),gg);
  if(diff[0]<gridMin)gridMin=diff[0];
 }
}
lo([gridMin,gridMin],53,10000); // Lipschitz < .3, nearest grid point within .005
up(add(a(2600),a(4100)),317,1000); // RHS at |x|=3 exceeds .317
const a0=F(1018,1000);
up(mul(div(D,mul(F(2),pi)),add(mul(F(9,10),sqrt(mul(D,K))),F(102750,1000000),F(62543,1000000))),1018,1000);
// Remainder fold groups can use these outward coefficient sums in thousandths of 1/1e6.
let ccFold=Array(41).fill(null).map(()=>F(0));let rawCount=0,domCount=0;
const R0=b=>({0:4,1:2,6:-1,7:-2,8:-1}[Math.abs(b)]||0);
for(let l=-1;l<=1;l++)for(let b=-9;b<=9;b++){
 const x=l?-3*R0(b):2000*(Math.abs(b)===7)+100*R0(b)-400*(b===0);
 const y=l?-4*l*R0(b):5*(R0(b+1)-R0(b-1));
 if(!x&&!y)continue; rawCount++;
 const k=md(29*(l*l-2*b*b),41),r=md(-31*k,41);
 if(l===0&&Math.abs(b)===7){ck(r===34&&x===1800&&y===0,"dominant singular residue");domCount++;continue;}
 ccFold[r]=add(ccFold[r],div(sqrt(F(x*x+y*y)),F(4000)));
}
ck(rawCount===32&&domCount===2,"literal raw census");
let cSquare=add(...ccFold.map(x=>pow(x,2)));up(cSquare,15538,1000000);
up(F(N*N*5n*P**32n,10n**160n),56467,1000000);
up(mul(pow(div(D,mul(F(2),pi)),2),pow(add(F(7293,1000000),sqrt(div(mul(K,cSquare),F(P)))),2)),243,1000000);
let singularCount=div(F(2),mul(D,F(P**2n))),hiCount=add(div(F(322,10),mul(D,F(P**3n))),F(1,N));up(singularCount,146,1000000);up(hiCount,571,10n**7n);
let mStatic=add(F(146,1000000),F(571,10n**7n),div(F(243,1000000),pow(sub(F(235,100),a0),2)));
up(mStatic,341,1000000);
let a1=add(div(F(64*4,10),mul(D,F(P))),
 div(mul(F(64,10),F(707109,1000000)),mul(D,F(P))),
 sqrt(mul(singularCount,F(41),div(mul(pow(div(D,mul(F(2),pi)),2),F(81,100),K),F(P)))),
 sqrt(F(366,100000)));
 // Use the deliberately weaker coarse p-level rank in the singular trace estimate.
 up(a1,154,1000);

const cfg=[
 [[3,F(37,1000)]],
 [[2,F(125,10000)],[3,F(137,10000)],[4,F(145,10000)],[5,F(14,10000)]],
 [[2,F(39,1000)],[3,F(522,10000)],[4,F(47,10000)]],
 [[3,F(142,1000)],[4,F(18,1000)]]
];
const heads=[[F(33861,1000000),F(403,100000)],[F(24,1000),F(5,1000)],
             [F(1,10),F(144,10000)],[F(1048,1000),F(5,100)]];
function zTail(k){
 let s=F(0);for(let n=3n;n<=128n;n++)s=add(s,F(1,n**BigInt(k)));
 return add(s,F(1,BigInt(k-1)*128n**BigInt(k-1)));}
const tails=i=>add(...cfg[i].map(([m,c])=>mul(c,zTail(m))));
const sum=i=>add(...heads[i],tails(i));
const copy=(i,L)=>add(...cfg[i].map(([m,c])=>mul(c,F(1,L**BigInt(m)),
                                   add(F(2n**BigInt(m+1)),F(2n**BigInt(m),m-1)))));
const max_i=(i,la)=>add(mul(F(16),sum(i)),...Array.from({length:la},(_,j)=>mul(F(8),add(heads[i][0],copy(i,P**BigInt(j+1))))));
let hlin=mul(sqrt(div(F(17),mul(D,F(P)))), add(sqrt(mul(F(2),add(pow(heads[0][0],2),pow(heads[0][1],2),mul(pow(cfg[0][0][1],2),zTail(6))))),mul(sqrt(F(P)),copy(0,P))));
let linear=add(mul(F(32),sum(0),F(154,1000)),mul(F(16),hlin,F(233,1000)));
let wV02=add(mul(F(16),sum(1),pow(F(152707,1000000),2)),
  mul(F(8),F(2),sum(1),div(mul(F(2),K,pow(F(1151,1000),2)),F(P))));
let ast=mul(pow(div(D,mul(F(2),pi)),2),pow(add(sqrt(wV02),mul(sqrt(max_i(1,1)),F(25424,1000000))),2));
let aBase=pow(add(sqrt(div(mul(F(2),pow(F(16,10),2)),mul(D,F(P)))),sqrt(mul(F(16),F(366,100000)))),2);
let cov=mul(F(4),sum(1),add(mul(F(11,10),aBase),mul(F(11),F(16),pow(F(8,10),2),F(341,1000000))));
let covSlope=div(mul(F(4),sum(1),F(11),F(16),pow(F(8,10),2)),F(1926,1000));
let beta=mul(F(2),max_i(2,1),F(1614,100000));
let deep=mul(F(2),add(mul(F(16),F(1756,1000000),add(F(307,1000),F(59,1000),mul(F(23,100),F(395,1000)))),
  div(mul(F(16),F(1756,1000000),F(23,100),F(1645,1000)),F(P**2n)),
  div(mul(F(84,10),F(23,100),F(1645,1000)),F(P**4n))));
let ctr=div(mul(F(35),F(243,1000000)),F(416,1000));
up(max_i(3,2),35);up(covSlope,9);
let badStat=mul(F(194),F(341,1000000));
let Gpotential=add(mul(F(2),F(8),F(8,3)),mul(F(16),add(F(573,1000),mul(F(196,1000),F(645,1000)))),
  ...[1,2].map(j=>mul(F(8),add(F(8,3),div(mul(F(2),F(7),F(1645,1000)),pow(sub(mul(D,F(P**BigInt(j),2)),F(455,100)),2))))));
up(add(Gpotential,F(256,N)),97);
up(div(F(194),F(1926,1000)),101);
let total=add(linear,mul(F(2),ast),cov,beta,deep,ctr,badStat,F(3000,N));
up(total,547,1000);
return {linear:show(linear),ast2:show(mul(F(2),ast)),cov:show(cov),covSlope:show(covSlope),beta:show(beta),deep:show(deep),ctr:show(ctr),badStat:show(badStat),potential:show(Gpotential),total:show(total)};
})(),null,2));
