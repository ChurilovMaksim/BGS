
const result={
  semantics:"all contacts, full actual balanced scalar only; finite n=30,31,32",
  w1Clock: (()=>{const Q=(a,b=1n)=>{if(b<0n){a=-a;b=-b}let u=a<0n?-a:a,v=b;while(v)[u,v]=[v,u%v];return [a/u,b/u]};
const plus=([a,b],[c,d])=>Q(a*d+b*c,b*d),neg=([a,b])=>[-a,b],mul=([a,b],[c,d])=>Q(a*c,b*d),sub=(a,b)=>plus(a,neg(b)),div=([a,b],[c,d])=>Q(a*d,b*c),cmp=([a,b],[c,d])=>a*d-c*b;
const z=Q(0n),one=Q(1n),two=Q(2n), min=(a,b)=>cmp(a,b)<0n?a:b,max=(a,b)=>cmp(a,b)>0n?a:b,sq=x=>mul(x,x),cube=x=>mul(x,sq(x));
function isqrt(n){if(n<2n)return n;let x=1n<<BigInt((n.toString(2).length+1)>>1);while(1){let y=(x+n/x)>>1n;if(y>=x)return x;x=y}}
const scale=10n**7n;
function sd([p,q],hi=false){let s=isqrt(p*scale*scale/q);return Q(s+BigInt(hi),scale)}
const cumScale=10n**8n;
let cum=0n;
for(let i=0n;i<1000n;i++){
 let l=Q(i,20n),r=Q(i+1n,20n),p=plus(one,sq(l)),pr=plus(one,sq(r));
 let W=min(Q(16n),plus(div(Q(1153n),p),div(Q(4801n),mul(p,sd(p)))));
 let t=mul(l,Q(5n,82n)), d=plus(t,Q(1n,328n)); // step 1/20 times 5/82=1/328
 let s3=mul(sq(t),t),s5=mul(s3,sq(t)),s7=mul(s5,sq(t)),s9=mul(s7,sq(t));
 let over=min(one,plus(sub(plus(sub(d,div(s3,Q(6n))),div(s5,Q(120n))),div(s7,Q(5040n))),div(s9,Q(362880n))));
 let G2=min(sq(Q(97n,50n)),min(div(pr,Q(64n)),mul(sq(Q(41n,40n)),plus(sq(Q(115n,1000n)),mul(Q(3544n,1000n),sq(over))))));
 let [u,v]=div(mul(W,G2),Q(20n));cum+=(cumScale*u+v-1n)/v;
}

const R=50n, k=Q(5n,41n), fprime=plus(Q(2n*1153n,R**3n),Q(3n*4801n,R**4n));
const tail=plus(mul(sq(Q(41n,40n)),plus(
  mul(plus(one,sq(Q(886n,1000n))),plus(Q(1153n,R),Q(4801n,2n*R**2n))),
  mul(Q(1772n,1000n),div(fprime,sq(k))))),Q(4n,100n));
const budget=div(plus(Q(cum,cumScale),tail),Q(157n,50n));

if(cmp(budget,Q(124417n,1000n))>=0n)throw Error("clock");
const rows=[];
for(let [n,c] of [[30n,Q(1345n,10n**12n)],[31n,Q(353n,10n**9n)]]){
 const x=mul(mul(mul(Q(21n,5n),Q(1804n,35n)),Q(8n*n+1n)),c);
 const r=mul(div(x,sub(one,mul(Q(97n,50n),x))),budget);
 const cap=n===30n?Q(874n,100000n):Q(2459n,1000n);
 if(cmp(plus(r,Q(1n,10n**13n)),cap)>=0n)throw Error("first-return cap");
 const raw=n===30n?Q(2172712406n,10n**8n):Q(2172481347n,10n**8n);
 const g=n===30n?Q(21718n,1000n):Q(19265n,1000n),d=n===30n?Q(19638n,1000n):Q(17185n,1000n);
 if(cmp(sub(raw,cap),g)<=0n||cmp(sub(sub(raw,cap),Q(208n,100n)),d)<=0n)throw Error("nonlinear floors");
 rows.push({ n:String(n), H_upper_floor_1e12:String(r[0]*10n**12n/r[1]) });
}
return { J_floor_1e12:String(budget[0]*10n**12n/budget[1]), rows };})(),
  n32LobeCount: (()=>{const Q=(a,b=1n)=>{if(b<0n){a=-a;b=-b}let u=a<0n?-a:a,v=b;while(v)[u,v]=[v,u%v];return [a/u,b/u]};
const plus=([a,b],[c,d])=>Q(a*d+b*c,b*d),neg=([a,b])=>[-a,b],mul=([a,b],[c,d])=>Q(a*c,b*d),sub=(a,b)=>plus(a,neg(b)),div=([a,b],[c,d])=>Q(a*d,b*c),cmp=([a,b],[c,d])=>a*d-c*b;
const z=Q(0n),one=Q(1n),two=Q(2n), min=(a,b)=>cmp(a,b)<0n?a:b,max=(a,b)=>cmp(a,b)>0n?a:b,sq=x=>mul(x,x),cube=x=>mul(x,sq(x));
function isqrt(n){if(n<2n)return n;let x=1n<<BigInt((n.toString(2).length+1)>>1);while(1){let y=(x+n/x)>>1n;if(y>=x)return x;x=y}}

const p=41n,n=32n,N=p**n,T=5n*N/p,c=Q(965n,10n**7n),a=Q(5n,246n),b=Q(5n,82n);
let left=c,same=z;
const counts=[[8n*n+1n,1n]];
for(let j=n-1n;j>=0n;--j)counts.push([8n*(j+1n),T/p**j-(T/p**(j+1n)||1n)]);
for(const [d,cc] of counts){
 if(cc===0n) continue;
 const q=min(left,mul(Q(cc*d,2n*N),a));
 same=plus(same,div(mul(q,Q(2n*(d-1n))),a)); left=sub(left,q);
}
const k=4n,R=Q(82n,5n);
const maxLow=div(Q(32n*(k+1n)),sub(one,b)), maxHigh=plus(div(Q(64n*41n,40n),sub(one,b)),Q(16n*(n-1n)+2n,10n));
let extra=1n;
for(let j=1n;j<n;++j)extra+=8n*T/p**(j>k?j:k);
const cross=plus(mul(max(maxLow,maxHigh),c),Q(640n*extra,N));
const total=plus(same,cross); if(cmp(total,Q(174282n,10n**6n))>=0n)throw Error('finite lobe count');
return {upper_floor_1e12:String(total[0]*10n**12n/total[1]), safe_bound:'0.174282'};
})(),
  n32Radial: (()=>{const Q=(a,b=1n)=>[BigInt(a),BigInt(b)],add=(...xs)=>xs.reduce(([a,b],[c,d])=>Q(a*d+b*c,b*d),Q(0n)),
mul=(...xs)=>xs.reduce(([a,b],[c,d])=>Q(a*c,b*d),Q(1n)),opp=([a,b])=>[-a,b], sub=(a,b)=>add(a,opp(b)),div=([a,b],[c,d])=>Q(a*d,b*c),lt=([a,b],[c,d])=>a*d<c*b;
const fac=n=>Array.from({length:n},(_,i)=>BigInt(i+1)).reduce((a,b)=>a*b,1n),pw=([a,b],n)=>Q(a**BigInt(n),b**BigInt(n));
const s=Q(7,2),Y=1000n,N=41n**30n,delta=Q(1,10000),B=Q(71329,10000),M=Q(133,50);
const ck=(b,s)=>{if(!b)throw Error(s)};
const ca=add(Q(1,2),div(mul(B,s,sub(Q(1),div(s,Q(N)))),add(pw(s,2),Q(1,100))));
const H=sub(Q(1),div(Q(1),ca));
ck(lt(Q(6057,10000),H),"positive Poisson H");
const ex=add(...Array.from({length:19},(_,j)=>div(pw(Q(21,4),j),Q(fac(j)))));
ck(lt(Q(10000,53),ex),"e^5.25");
const tv=add(Q(32),Q(8n*Y,3));
ck(lt(mul(div(tv,Q(N)),add(Q(1),Q(Y*Y,80))),sub(Q(8,3),M)),"centered clock floor");
const t=Q(223,100000);
ck(lt(div(mul(Q(2),s),mul(Q(157,50),Q(Y))),t),"Cauchy tail");
const mismatch=sub(sub(sub(Q(6057,10000),Q(53,10000)),mul(Q(2),t)),Q(2,10000));
ck(lt(Q(5957,10000),mismatch),"phase moment");
const J=div(mul(pw(add(Q(1),delta),2),add(div(Q(1),s),div(s,Q(80)))),M);
const gain=div(pw(Q(5957,10000),2),mul(Q(2),J));
ck(lt(Q(143,100),gain),"Schur norming deficit");
const full=sub(Q(2114292525,10n**8n),Q(1457,100));
ck(lt(Q(657,100),full)&&lt(Q(449,100),sub(full,Q(208,100))),"actual n32 floors");
return Object.fromEntries(Object.entries({H,J,gain,full}).map(([k,[a,b]])=>[k+'_floor_1e12',String(a*10n**12n/b)]));})(),
  n32Boole: (()=>{const Q=(a,b=1n)=>{if(b<0n){a=-a;b=-b}let u=a<0n?-a:a,v=b;while(v)[u,v]=[v,u%v];return [a/u,b/u]};
const plus=([a,b],[c,d])=>Q(a*d+b*c,b*d),neg=([a,b])=>[-a,b],mul=([a,b],[c,d])=>Q(a*c,b*d),sub=(a,b)=>plus(a,neg(b)),div=([a,b],[c,d])=>Q(a*d,b*c),cmp=([a,b],[c,d])=>a*d-c*b;
const z=Q(0n),one=Q(1n),two=Q(2n),max=(a,b)=>cmp(a,b)>0n?a:b,sq=x=>mul(x,x),cube=x=>mul(x,sq(x));
const pilo=Q(157n,50n), pihi=Q(22n,7n), wcost=Q(965n,10n**7n), dmax=Q(257n), lamLo=mul(Q(82n,5n),pilo), lamHi=mul(Q(82n,5n),pihi);
const same=div(mul(mul(mul(two,lamHi),dmax),wcost),cube(pilo));
const collapsed=div(mul(mul(Q(16n),dmax),wcost),sq(pilo));
const regular=div(mul(mul(Q(8n),Q(8401n,1000n)),Q(5n,3n)),sq(lamLo));
if(!(cmp(same,Q(83n,1000n))<0n&&cmp(collapsed,Q(41n,1000n))<0n&&cmp(regular,Q(43n,1000n))<0n))throw Error("far weighted classes");
let R=Q(10n**6n), tail=mul(Q(56n,5n),plus(div(Q(35n),sq(R)),div(Q(7n,5n),R)));
if(cmp(tail,Q(1n,10000n))>=0n)throw Error("far remainder");
function far(u){return plus(Q(1n,10000n),mul(mul(Q(1001n,1000n),u),plus(div(Q(124n,1000n),sub(one,sq(div(u,pilo)))),div(Q(43n,1000n),sub(one,sq(div(u,Q(25n))))))));}
const cut=Q(7n,10n),cot=Q(1n,10n**6n);
function gg(y){return sub(sub(div(Q(57n,8n),y),far(y)),plus(cut,cot))}
function trig(a){
 let c=z,s=z,x=one,f=1n;
 for(let j=0;j<=32;j++){
   let term=div(x,Q(f)),mod=j%4;
   if(mod===0)c=plus(c,term);
   if(mod===1)s=plus(s,term);
   if(mod===2)c=sub(c,term);
   if(mod===3)s=sub(s,term);
   x=mul(x,a);f*=BigInt(j+1);
 }
 if(cmp(div(x,Q(f)),Q(1n,10n**8n))>=0n)throw Error("Taylor tail");
 return [c,s];
}
const step=Q(1n,400n), scale=10n**8n;
let cumul=0n;
for(let j=0n;j<700n;j++){
 let l=plus(Q(21n,20n),mul(Q(j),step)),r=plus(l,step),g=gg(r);
 if(cmp(g,z)<=0n)throw Error("negative g");
 if(cmp(l,Q(21n,10n))<0n&&cmp(g,Q(2n))<=0n)throw Error("branch early");
 // otherwise alpha_l >= 3.15 > pi, automatically exceeding 2 atan(.5/g)
 let cw=mul(Q(3n,2n),l),[cs,sn]=trig(cw),den=plus(sq(g),Q(1n,4n));
 let hr=div(sub(sq(g),Q(1n,4n)),den),hn=div(g,den);
 let top = plus(max(cs,plus(mul(hr,cs),mul(hn,sn))),plus(Q(2n,10n**8n),mul(Q(3n,2n),step)));
 let [p,q]=mul(step,max(z,sub(one,top)));cumul+=scale*p/q;
}
let bad=div(Q(174282n,10n**6n),mul(two,cut));
let improvement=mul(Q(13n,5n),div(sub(Q(cumul,scale),mul(two,bad)),pihi));
if(cmp(improvement,Q(207078n,100000n))<=0n)throw Error("inside gain used by disjoint composition");
return {inside_gain_lower_floor_1e12:String(improvement[0]*10n**12n/improvement[1]), integral_lower_1e8:String(cumul)};})(),
  n32Disjoint: (()=>{const Q=(a,b=1n)=>{if(b<0n){a=-a;b=-b}let u=a<0n?-a:a,v=b;while(v)[u,v]=[v,u%v];return [a/u,b/u]};
const plus=([a,b],[c,d])=>Q(a*d+b*c,b*d),neg=([a,b])=>[-a,b],mul=([a,b],[c,d])=>Q(a*c,b*d),sub=(a,b)=>plus(a,neg(b)),div=([a,b],[c,d])=>Q(a*d,b*c),cmp=([a,b],[c,d])=>a*d-c*b;
const z=Q(0n),one=Q(1n),two=Q(2n),max=(a,b)=>cmp(a,b)>0n?a:b,sq=x=>mul(x,x),cube=x=>mul(x,sq(x));
const pilo=Q(157n,50n), pihi=Q(22n,7n), wcost=Q(965n,10n**7n), dmax=Q(257n), lamLo=mul(Q(82n,5n),pilo), lamHi=mul(Q(82n,5n),pihi);
const same=div(mul(mul(mul(two,lamHi),dmax),wcost),cube(pilo));
const collapsed=div(mul(mul(Q(16n),dmax),wcost),sq(pilo));
const regular=div(mul(mul(Q(8n),Q(8401n,1000n)),Q(5n,3n)),sq(lamLo));
if(!(cmp(same,Q(83n,1000n))<0n&&cmp(collapsed,Q(41n,1000n))<0n&&cmp(regular,Q(43n,1000n))<0n))throw Error("far weighted classes");
let R=Q(10n**6n), tail=mul(Q(56n,5n),plus(div(Q(35n),sq(R)),div(Q(7n,5n),R)));
if(cmp(tail,Q(1n,10000n))>=0n)throw Error("far remainder");
function far(u){return plus(Q(1n,10000n),mul(mul(Q(1001n,1000n),u),plus(div(Q(124n,1000n),sub(one,sq(div(u,pilo)))),div(Q(43n,1000n),sub(one,sq(div(u,Q(25n))))))));}
const cut=Q(7n,10n),cot=Q(1n,10n**6n);
function gg(y){return sub(sub(div(Q(57n,8n),y),far(y)),plus(cut,cot))}
function trig(a){
 let c=z,s=z,x=one,f=1n;
 for(let j=0;j<=32;j++){
   let term=div(x,Q(f)),mod=j%4;
   if(mod===0)c=plus(c,term);
   if(mod===1)s=plus(s,term);
   if(mod===2)c=sub(c,term);
   if(mod===3)s=sub(s,term);
   x=mul(x,a);f*=BigInt(j+1);
 }
 if(cmp(div(x,Q(f)),Q(1n,10n**8n))>=0n)throw Error("Taylor tail");
 return [c,s];
}
const step=Q(1n,400n), scale=10n**9n, M=Q(133n,50n), rhoBudget=Q(10001n,10000n);
const poiss=x=>div(Q(7n),plus(Q(49n,4n),sq(x)));
let sumA=0n,sumB=0n;
for(let j=0n;j<700n;j++){
 let l=plus(Q(21n,20n),mul(Q(j),step)),r=plus(l,step),a=mul(Q(3n,2n),l),[co,si]=trig(a);
 let u=mul(step,mul(poiss(l),plus(plus(sub(one,co),Q(1n,10n**8n)),mul(Q(3n,2n),step))));
 let v=mul(step,div(mul(sq(poiss(r)),plus(one,div(sq(l),Q(80n)))),M));
 sumA+=(scale*u[0]+u[1]-1n)/u[1]; sumB+=scale*v[0]/v[1];
}
let on=div(mul(rhoBudget,Q(sumA,scale)),pilo),
out=mul(sq(rhoBudget),sub(div(plus(Q(2n,7n),Q(7n,160n)),M),div(Q(sumB,scale),pihi)));
let gap=sub(Q(5957n,10000n),on);
let gain=div(sq(gap),mul(two,out));
if(cmp(gap,z)<=0n||cmp(gain,Q(20145n,100000n))<=0n)throw Error('outside');
if(cmp(plus(gain,Q(207078n,100000n)),Q(2272n,1000n))<=0n)throw Error('joint');
return Object.fromEntries(Object.entries({on,out,gap,gain}).map(([k,[a,b]])=>[k+'_floor_1e12',String(a*10n**12n/b)]));})(),
};
(() => {
  const N=41n**30n, denom=10n**8n;
  // e^(1501/1000)<50/11, using degree ten and the positive geometric remainder.
  const Q=(a,b=1n)=>[a,b],mul=([a,b],[c,d])=>Q(a*c,b*d),add=([a,b],[c,d])=>Q(a*d+b*c,b*d),lt=([a,b],[c,d])=>a*d<c*b;
  let sum=Q(1n),u=Q(1n),b=Q(1501n,1000n);
  for(let i=1n;i<=10n;i++){u=mul(u,Q(b[0],b[1]*i));sum=add(sum,u);}
  u=mul(u,Q(b[0],b[1]*11n));sum=add(sum,mul(u,Q(12000n,10499n)));
  if(!lt(sum,Q(50n,11n)) || !(500n<N-1n))throw Error('stationary cap');
  const data = [
   ['30',2172712406n,874000n,2171800000n,1963800000n],
   ['31',2172481347n,245900000n,1926500000n,1718500000n],
   ['32',2114292525n,1372800000n,741490000n,533490000n]
  ];
  result.output=[];
  for(const [n,V,Hu,Ru,Au] of data){
   if(!(V-Hu>Ru&&V-Hu-208000000n>Au))throw Error('final directed lower');
   result.output.push({n,raw_lower_1e8:String(V),signed_H_upper_1e8:String(Hu),
     full_R_lower_1e8:String(Ru),all_nonzero_R_lower_1e8:String(Au)});
  }
})();
console.log(JSON.stringify(result,null,2));
