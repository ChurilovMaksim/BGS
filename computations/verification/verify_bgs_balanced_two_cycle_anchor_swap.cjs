/* node computations/verification/verify_bgs_balanced_two_cycle_anchor_swap.cjs
   Exact finite rational checks of normalized re-centering, quotient crossing,
   and reciprocal-deficit algebra. Not verification of physical regularity,
   physical Gibbs comparison, or the asymptotic signed theorem. */
"use strict";
let checks=0;
function insist(x,m){++checks;if(!x)throw Error(m);}
function gcd(a,b){if(a<0n)a=-a;while(b){[a,b]=[b,a%b];}return a;}
class R{
  constructor(a,b=1n){a=BigInt(a);b=BigInt(b);if(!b)throw Error("zero denominator");
    if(b<0n){a=-a;b=-b;}const g=gcd(a,b);this.a=a/g;this.b=b/g;}
  add(y){return new R(this.a*y.b+y.a*this.b,this.b*y.b);}
  neg(){return new R(-this.a,this.b);}
  sub(y){return this.add(y.neg());}
  mul(y){return new R(this.a*y.a,this.b*y.b);}
  div(y){return new R(this.a*y.b,this.b*y.a);}
  sq(){return this.mul(this);}
  cube(){return this.mul(this).mul(this);}
  eq(y){return this.a===y.a&&this.b===y.b;}
  le(y){return this.a*y.b<=y.a*this.b;}
}
const q=(a,b)=>new R(a,b),zero=q(0),one=q(1);
const phi=(x,y)=>one.add(x.mul(y)).sq();
// Generic *non-projective*, with orientation: rho=(1+xy)^2, J exact polynomial.
const j=(x,y)=>x.mul(y).add(x.sq().mul(y.sq()).div(q(2))).add(x.cube().mul(y.cube()).div(q(9)));
const densPrimitive=(x,s)=>x.add(x.sq().mul(s)).add(x.cube().mul(s.sq()).div(q(3)));
let rows=0,nonunit=0;
for(let ia=-8;ia<=8;++ia)if(ia)for(let ib=-8;ib<=8;++ib){
  const u=q(ia,19),s=q(ib,23),A=q(17+((ia+ib+40)%17),20);
  const old=phi(u,s),B=one.div(A.mul(old));
  const X=x=>A.mul(densPrimitive(x,s).sub(densPrimitive(u,s)));
  const Y=y=>B.mul(densPrimitive(y,u).sub(densPrimitive(s,u)));
  const uv=u.mul(s),mean=densPrimitive(u,s).div(u);
  const vprime=X(zero),sprime=Y(zero);
  insist((u.a<0n)===(vprime.a>0n),"unstable sign reversal");
  if(ib)insist((s.a<0n)===(sprime.a>0n),"stable sign reversal");
  const xD=x=>A.mul(phi(x,s)),yD=y=>B.mul(phi(u,y));
  const newrho=(x,y)=>phi(x,y).div(xD(x).mul(yD(y)));
  insist(newrho(zero,zero).eq(old),"swapped endpoint density");
  insist(newrho(u,zero).eq(one),"new stable axis");
  for(let t=0;t<=6;++t){
    const x=u.mul(q(t,6)),y=s.mul(q(6-t,6));
    insist(newrho(x,s).eq(one)&&newrho(u,y).eq(one),"axis normalizations");
    // Coordinate push-forward, exact Jacobian of the opposite row
    insist(newrho(x,zero).mul(xD(x)).eq(A.mul(old)),"cross log-volume row");
  }
  const newMean=A.mul(old).mul(u.neg()).div(vprime);
  const rold=one.add(uv).div(mean),rnew=one.add(uv).div(newMean);
  insist(rold.mul(rnew).eq(one),"reciprocal quotient");
  if(!rold.eq(one))++nonunit;
  // Integral with both chart axes reversed equals physical area by direct
  // oriented antiderivative; not merely equality of absolute values.
  const reverse=j(zero,zero).sub(j(u,zero)).sub(j(zero,s)).add(j(u,s));
  insist(reverse.eq(j(u,s)),"signed return rectangle");
  ++rows;
}
function pow(x,n){let out=one;for(let i=0;i<Math.abs(n);++i)out=out.mul(x);return n<0?one.div(out):out;}
const cross=(x,l)=>{let hit=null;
  for(let n=-10;n<=10;++n){const v=x.mul(pow(l,n));if(v.le(one)&&!v.mul(l).le(one)){
    if(hit!==null)throw Error("two crossings");hit=n;}}
  if(hit===null)throw Error("missing crossing");return hit;};
let quotient=0;
for(let a=25;a<=29;++a)for(let b=25;b<=29;++b)
for(let i=7;i<=37;++i)for(let j=7;j<=37;++j){
  const lA=q(a,5),lB=q(b,5),vA=q(i,17),vB=q(j,17);
  const sA=cross(vA,lA),sB=cross(vB,lB);
  const aAfterSwap=cross(vA.mul(pow(lA,sB)),lA);
  const bAfterSwap=cross(vB.mul(pow(lB,sA)),lB);
  insist(sB+aAfterSwap===sA&&sA+bAfterSwap===sB,"resection involution both rays");
  ++quotient;
}
let deficits=0;
for(let i=2;i<=20;++i)for(let j=2;j<=20;++j){
  const r=[q(i-1,i),q(j+1,j)];
  const W=[r[1].sq().sub(one),one.sub(r[0].sq())];
  const Wswap=W.map((w,k)=>w.mul(r[k].sq()));
  const rSwap=r.map(x=>one.div(x));
  const weighted=(w,x)=>w[0].mul(x[0]).add(w[1].mul(x[1]));
  insist(W[0].add(W[1]).eq(Wswap[0].add(Wswap[1])),"same opposite bare volume");
  insist(weighted(W,r).eq(weighted(Wswap,rSwap)),"actual symmetric flux");
  const lhs=weighted(W,r.map(x=>x.sub(one)));
  const rhs=weighted(W,r.map(x=>x.sub(one).sq())).neg().div(q(2));
  insist(lhs.eq(rhs)&&lhs.a<0n,"exact quadratic Radon–Nikodym deficit");
  ++deficits;
}
// Flat area cap phase boundary: exp(2*pi*i*N*J) has the same exact residue
// at both signed endpoints J=±M/N. This is a finite integer guard only.
let caps=0;
for(let N=3;N<=101;N+=2)for(let M=1;M<=33;++M){
  const left=q(-M,N).mul(q(N)),right=q(M,N).mul(q(N));
  insist(left.b===1n&&right.b===1n&&left.a===-right.a,"integer area-cap endpoint");
  ++caps;
}
console.log(JSON.stringify({checks,rows,nonunit,quotient,deficits,caps}));
