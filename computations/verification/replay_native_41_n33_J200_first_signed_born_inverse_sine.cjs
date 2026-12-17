// Exact interval arithmetic and the actual n=33 native inverse-sine mode-zero guard.
const p=41n,N=p**33n,T=5n*p**32n;
const ck=(b,n)=>{if(!b)throw Error(n)};
const mod=(a,q)=>((a%q)+q)%q;
function pow(a,n,q){let t=1n;a=mod(a,q);while(n){if(n&1n)t=t*a%q;a=a*a%q;n>>=1n}return t}
function inv(a,q){let n=q,t=0n,s=1n;a=mod(a,q);while(a){let d=n/a;[n,a]=[a,n-d*a];[t,s]=[s,t-d*s]}ck(n===1n,"inverse");return mod(t,q)}
const Q=10n**55n;
function floor(n,d){ck(d>0n,"denominator");return n>=0n?n/d:-((-n+d-1n)/d)}
const ceil=(n,d)=>-floor(-n,d);
function v(n,d=1n){n=BigInt(n);d=BigInt(d);return [floor(Q*n,d),ceil(Q*n,d)]}
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],sub=(a,b)=>[a[0]-b[1],a[1]-b[0]];
function mul(a,b){let t=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]].sort((x,y)=>x<y?-1:x>y?1:0);return [floor(t[0],Q),ceil(t[3],Q)]}
function rt(x){if(x===0n)return 0n;let a=1n<<BigInt((x.toString(2).length+1)>>1);for(;;){let b=(a+x/a)>>1n;if(b>=a)return a;a=b;}}
function sqrt(a){ck(a[0]>=0n,"root");return [rt(a[0]*Q),rt(a[1]*Q)+1n]}
function sq(a){let u=mul(a,a);return [u[0]<0n?0n:u[0],u[1]]}
const over=(a,b)=>{ck(b[0]>0n,"positive interval");return mul(a,[floor(Q*Q,b[1]),ceil(Q*Q,b[0])])};
let rho=17n;
for(let j=1;j<33;j++){let q=p**BigInt(j);rho+=q*mod(((2n-rho*rho)/q)*inv(2n*rho,p),p)}
ck(mod(rho*rho-2n,N)===0n,"square root");
const lam=mod(3n+2n*rho,N),rr=b=>({0:4,1:2,6:-1,7:-2,8:-1}[Math.abs(b)]||0);
const raw=[];
for(let ell=-1;ell<=1;ell++)for(let b=-9;b<=9;b++){
  let c=ell===0?2000*(Math.abs(b)===7)+100*rr(b)-400*(b===0):-3*rr(b);
  let d=ell===0?5*(rr(b+1)-rr(b-1)):-4*ell*rr(b);
  if(c||d){let X=mod(BigInt(-ell)-rho*BigInt(b),N),Y=mod((BigInt(ell)-rho*BigInt(b))*inv(-2n*rho,N),N);
  raw.push({ell,b,X,Y,C:mod(X*Y,N),amp:mul(v(1,4000),sqrt(v(c*c+d*d)))});}}
ck(raw.length===32,"native marks");
function beta(r){let q=p**BigInt(33-r),x=pow(lam,5n*p**BigInt(32-r),N)-1n;ck(x%q===0n,"Cartan top character");return x/q}
function cent(x,q){x=mod(x,q);return x<=q/2n?x:q-x}
function Hroot(b,r,z0){let m=p,z=z0;for(let j=1;j<r;j++){ck((b-z*z)%m===0n,"Hensel input");z+=m*mod((b-z*z)/m*inv(2n*z,p),p);m*=p;}return mod(z,m)}
const pi_lo=v(3141592653589793n,10n**15n),pi_hi=v(3141592653589794n,10n**15n),pi=[pi_lo[0],pi_hi[1]], twopi=mul(v(2),pi);
const jj=[],G={};let S=v(0);
for(let j=-200;j<=200;j++)if(j){G[j]=over(v(1,j>0?j:-j),twopi);if(j<0)G[j]=[-G[j][1],-G[j][0]];jj.push(j);S=add(S,sq(G[j]));}
function correlation(q,b){
 let qa=Number(q),g=Array.from({length:qa},()=>v(0));
 for(const j of jj){let i=(j%qa+qa)%qa;g[i]=add(g[i],G[j]);}
 const k=Number(mod(b,q));let r=v(0);
 for(let i=0;i<qa;i++)r=add(r,sq(sub(g[i],g[(i+k)%qa])));
 return r
}
let invR=v(0),invPrimitive=v(0),invDivided=v(0),invDividedOther=v(0),regR=v(0),iCount=0,rCount=0,hits=[0,0,0],overlaps=0;
for(const a of raw)for(const b of raw){
 const amp=mul(a.amp,b.amp),q1=p,q2=p*p,q3=p**3n;
 const inverse=[-1n,0n,1n].some(k=>mod(a.X*pow(lam,mod(k,T),N)+b.X,N)===0n&&mod(a.Y*pow(lam,mod(-k,T),N)+b.Y,N)===0n);
 if(inverse){
  ++iCount;
  ck(cent(2n*beta(3)*b.C,q3)>400n,"exact cos annihilation, depths 2..30");
  const e1_hit=cent(2n*beta(2)*b.C,q2)<=400n;overlaps+=e1_hit?1:0;
  let e1=mul(v(e1_hit?4:2),S);
  // Center lag possibly ±1: e_T(-jell*) changes L² alias by ≤(2L/sqrt q+2sqrt q)/T.
  // Combined with commutator multiplier ≤2, bound the squared-norm perturb on these q by 1e-49.
  let edge=add(add(correlation(q2,2n*beta(2)*b.C),correlation(q1,2n*beta(1)*b.C)),v(1,10n**49n));
  let a2=add(mul(v(4),S),mul(v(8),add(add(e1,mul(v(58),S)),edge)));
  invR=add(invR,mul(amp,sqrt(a2)));
  invPrimitive=add(invPrimitive,mul(amp,sqrt(mul(v(4),S))));
  // The unweighted depth-zero base on the nonprimitive progression has proportion 1/5,
  // and plain Parseval since its length p^32 exceeds 2J. This part is orthogonal to primitive outputs.
  const eDiv=add(mul(v(4,5),S),mul(v(8),add(add(e1,mul(v(58),S)),edge)));
  invDivided=add(invDivided,mul(amp,sqrt(eDiv)));
  if(!(a.ell===0&&b.ell===0&&a.b===-b.b&&Math.abs(a.b)===7)) invDividedOther=add(invDividedOther,mul(amp,sqrt(eDiv)));
 }else{
  let a2=mul(v(8),S),ratio=mod(b.X*a.Y*inv(a.X*b.Y,N),N);
  let z0=[0n,1n,2n,3n,4n].map(j=>pow(lam,j,p)).find(z=>mod(z*z-ratio,p)===0n);
  if(z0!==undefined){
    ++rCount;let z=Hroot(ratio,3,z0),freq=mod(beta(3)*a.X*b.Y*z,q3);
    for(let k=1;k<=3;k++){
      let q=p**BigInt(k),L=jj.filter(j=>mod(BigInt(j)-freq,q)===0n||mod(BigInt(j)+freq,q)===0n);
      hits[k-1]+=L.length;
      let w=v(0);for(let j of L)w=add(w,sq(G[j]));
      a2=add(a2,mul(v(164,5),w));
    }
  }
  regR=add(regR,mul(amp,sqrt(a2)));
 }}
ck(iCount===36&&rCount===316&&hits[0]===6188&&hits[1]===296&&hits[2]===0,"native counts and all deeper tangent exclusion");
const energy=mul(v(N*N*T,2n*10n**160n),add(invR,regR));
const orthogonalEnergy=mul(v(N*N*T,2n*10n**160n),sqrt(add(sq(add(regR,invPrimitive)),sq(invDivided))));
const quartic=mul(v(1,2),sq(orthogonalEnergy));
ck(orthogonalEnergy[1]<v(81166,1000000)[0],"strict first-period signed Born cap");
const dom=raw.find(a=>a.ell===0&&a.b===7),dominantSq=add(mul(v(2,5),S),mul(v(8),add(mul(v(60),S),add(correlation(p*p,2n*beta(2)*dom.C),correlation(p,2n*beta(1)*dom.C)))));
const dominantLower=mul(v(N*N*T,2n*10n**160n),sub(mul(v(405,1000),sqrt(dominantSq)),invDividedOther));
const offsiteFourthLower=mul(v(1,2),sq(dominantLower));
ck(dominantLower[0]>v(711,10000)[1]&&offsiteFourthLower[0]>v(252,100000)[1],"dominant divided inverse lower");
ck(energy[1]<v(97901,10n**6n)[0]&&orthogonalEnergy[1]<v(819,10000)[0]&&quartic[1]<v(334,100000)[0],"strict signed inverse gain");
const out=(typeof console==="undefined"?text:console.log);
out(JSON.stringify({iCount,rCount,hits,overlaps,energy:(Number(energy[1])/Number(Q)).toPrecision(13),orthogonalEnergy:(Number(orthogonalEnergy[1])/Number(Q)).toPrecision(13),pureOffsiteFourthUpper:(Number(quartic[1])/Number(Q)).toPrecision(13),pureOffsiteFourthLower:(Number(offsiteFourthLower[0])/Number(Q)).toPrecision(13)}));
