(()=>{
const p=41n,N=p**33n,T=5n*p**32n,Q=10n**56n;
function fd(n,d){if(d<=0n)throw "den";return n>=0n?n/d:-((-n+d-1n)/d)}
const cd=(n,d)=>-fd(-n,d);
const F=(n,d=1n)=>{n=BigInt(n);d=BigInt(d);return [fd(n*Q,d),cd(n*Q,d)];};
const add=(...xs)=>xs.reduce((a,b)=>[a[0]+b[0],a[1]+b[1]],[0n,0n]);
const sub=(a,b)=>[a[0]-b[1],a[1]-b[0]];
function mul(...xs){let a=[Q,Q];for(const b of xs){let x=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]].sort((x,y)=>x<y?-1:x>y?1:0);a=[fd(x[0],Q),cd(x[3],Q)];}return a;}
function div(a,b){if(b[0]<=0n)throw "nonpos";return mul(a,[fd(Q*Q,b[1]),cd(Q*Q,b[0])]);}
function rt(x){if(x<2n)return x;let a=1n<<BigInt((x.toString(2).length+1)>>1);for(;;){let b=(a+x/a)>>1n;if(b>=a)return a;a=b;}}
function sqrt(a){if(a[0]<0n)throw "neg";return [rt(a[0]*Q),rt(a[1]*Q)+1n]}
const sq=a=>mul(a,a),aB=F(1151,1000),pi=F(3141592653589793n,10n**15n),S=F(1,12),kap=F(N*N*T,10n**160n),G=2n**40n,sig=F(66037,160000),dom=F(405,1000);
const sq2pi=mul(F(4),sq(pi));
const mod=(a,q)=>((a%q)+q)%q;
function pow(a,n,q){let t=1n;a=mod(a,q);while(n){if(n&1n)t=t*a%q;a=a*a%q;n>>=1n}return t}
function inv(a,q){let n=q,t=0n,s=1n;a=mod(a,q);while(a){let d=n/a;[n,a]=[a,n-d*a];[t,s]=[s,t-d*s]}if(n!==1n)throw "inv";return mod(t,q)}
let r=17n;for(let j=1;j<33;j++){let q=p**BigInt(j);r+=q*mod((2n-r*r)/q*inv(2n*r,p),p);}
const lam=mod(3n+2n*r,N),unit=inv(-2n*r,N),R=[];
const rr=b=>({0:4,1:2,6:-1,7:-2,8:-1}[Math.abs(b)]||0);
for(let a=-1;a<=1;a++)for(let b=-9;b<=9;b++){let c=a===0?2000*(Math.abs(b)===7)+100*rr(b)-400*(b===0):-3*rr(b);let d=a===0?5*(rr(b+1)-rr(b-1)):-4*a*rr(b);if(c||d){let X=mod(-BigInt(a)-r*BigInt(b),N),Y=mod((BigInt(a)-r*BigInt(b))*unit,N);R.push({a,b,X,Y,C:mod(X*Y,N),amp:div(sqrt(F(c*c+d*d)),F(4000)),isDom:a===0&&Math.abs(b)===7});}}
function beta(k){let q=p**BigInt(33-k),x=pow(lam,5n*p**BigInt(32-k),N)-1n; if(x%q)throw 'beta';return x/q}
const max=(x,y)=>x[1]<y[1]?y:x;
const min=(x,y)=>x[1]<y[1]?x:y;
function arm(res,q,H0=4096n,L0=0n){
 let x=L0+1n+mod(res-(L0+1n),q),v=F(0);
 for(;x<=H0;x+=q)v=add(v,F(1,x*x));
 return add(v,F(1,x*x),F(1,q*x));
}
function regBound(L0){
 const SS=L0===0n?S:div(F(2,L0),sq2pi);
 let m=F(0), d=F(0), rnum=0;
 for(const a of R)for(const b of R){
  const I=[-1n,0n,1n].some(k=>mod(a.X*pow(lam,mod(k,T),N)+b.X,N)===0n&&mod(a.Y*pow(lam,mod(-k,T),N)+b.Y,N)===0n);
  if(I)continue;
  const ratio=mod(b.X*a.Y*inv(a.X*b.Y,N),N);
  let z=[0n,1n,2n,3n,4n].map(j=>pow(lam,j,p)).find(z=>mod(z*z-ratio,p)===0n);
  let a2=mul(F(8),SS);
  if(z!==undefined){rnum++;
   for(let k=1;k<9;k++){
    let q0=p**BigInt(k);if(k>1){let prev=q0/p;z+=prev*mod((ratio-z*z)/prev*inv(2n*z,p),p);}
    const f=mod(beta(k)*a.X*b.Y*z,q0);
    const bound=div(mul(F(2),add(arm(f,q0,4096n,L0),arm(mod(-f,q0),q0,4096n,L0))),sq2pi);
    a2=add(a2,mul(F(164,5),bound));
   }
  }
  const part=mul(kap,F(1,2),a.amp,b.amp,sqrt(a2));
  if(a.isDom&&b.isDom)d=add(d,part);else m=add(m,part);
 }
 return {m,d,rnum};
}
function invBound(H,A){
 let S0=H===0n?S:div(F(2,H),sq2pi),I=[];
 for(let e=1;e<=32;e++){
  let q=p**BigInt(33-e),f=e>=5&&e<=24?2:4;
  // e=5..24: d=9 cosine exactly annihilates; no aliases q≥p^9.
  let cap=H===0n?S0:min(S0,div(F(q,(H+1n)**2n),sq2pi));
  I.push(mul(F(f),cap));
 }
 const prim=mul(kap,A,sqrt(S0));
 const divided=mul(kap,A,F(1,2),sqrt(mul(F(41,5),add(...I))));
 const per=I.map(x=>mul(kap,A,F(1,2),sqrt(mul(F(41,5),x))));
 return {prim,divided,per};
}
function show(x){return Number(x[1])/Number(Q)}
function run(H){
 const Reg=regBound(H),I=invBound(H,dom),Im=invBound(H,sub(sig,dom)),X={J:Number(H),n:Reg.rnum,regDom:show(Reg.d),regMix:show(Reg.m),invDomPrim:show(I.prim),invDomDiv:show(I.divided),invMixPrim:show(Im.prim),invMixDiv:show(Im.divided),InvDomDeep:show(I.per[31])};
 X.Rprim=show(add(Reg.d,I.prim));X.Bmix=show(sqrt(add(sq(add(Reg.m,Im.prim)),sq(Im.divided))));
 X.MixPrim=show(add(Reg.m,Im.prim));
 return X;
}

const full=run(0n),r200=run(200n),I=invBound(200n,dom),RF=regBound(0n),RT=regBound(200n),IM=invBound(0n,sub(sig,dom));
const act=div(F(2),sqrt(F(1681,5)));
const dsum=add(...I.per.map((x,e)=>mul(x,sqrt(F(1,p**BigInt(Math.min(e,13)))))));
const sinD=mul(act,dsum);
function strict(x,n,d){if(!(x[1]<F(n,d)[0]))throw "strict tail bound";}
strict(sinD,1351,10n**7n);strict(add(RT.d,I.prim),928,10n**6n);
strict(I.divided,4788,10n**6n);strict(I.per[31],333,10n**6n);
strict(add(RF.m,IM.prim),12326,10n**6n);strict(IM.divided,1693,10n**6n);
strict(sqrt(add(sq(add(RF.m,IM.prim)),sq(IM.divided))),12442,10n**6n);
const IT=invBound(200n,sub(sig,dom));const mixTail=sqrt(add(sq(add(RT.m,IT.prim)),sq(IT.divided)));strict(mixTail,713,10n**6n);console.log({mixedSignedTail:show(mixTail)});
strict(IM.per[31],361,10n**6n);console.log({mixedDepth32:show(IM.per[31])});const J=100n,dom100=invBound(J,dom),mix100=invBound(J,sub(sig,dom)),A100=regBound(J);
const P100=add(A100.d,dom100.prim,A100.m,mix100.prim),D100=add(dom100.divided,mix100.divided);
const total100=sqrt(add(sq(P100),sq(D100)));
strict(total100,7292,10n**6n);
console.log({b0J100Primitive:show(P100),b0J100Divided:show(D100),b0J100Full:show(total100),b0DomJ100Prim:show(add(A100.d,dom100.prim)),b0DomJ100Div:show(dom100.divided),b0MixJ100:show(sqrt(add(sq(add(A100.m,mix100.prim)),sq(mix100.divided))))});
return "PASS";

})();