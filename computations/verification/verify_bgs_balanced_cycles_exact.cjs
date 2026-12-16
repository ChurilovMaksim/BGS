/* node computations/verification/verify_bgs_balanced_cycles_exact.cjs
   Finite exact rational algebra only. No semiclassical, physical-Gibbs or
   analytic-regularity claim is certified by this replay. */
"use strict";
let checks=0;
const need=(b,msg)=>{++checks;if(!b)throw Error(msg);};
function gcd(a,b){if(a<0n)a=-a;while(b!==0n){const t=a%b;a=b;b=t;}return a;}
class Q {
  constructor(a,b=1n){a=BigInt(a);b=BigInt(b);if(!b)throw Error("zero divisor");
    if(b<0n){a=-a;b=-b;}const g=gcd(a,b);this.a=a/g;this.b=b/g;}
  add(y){return new Q(this.a*y.b+y.a*this.b,this.b*y.b);}
  neg(){return new Q(-this.a,this.b);}
  sub(y){return this.add(y.neg());}
  mul(y){return new Q(this.a*y.a,this.b*y.b);}
  div(y){return new Q(this.a*y.b,this.b*y.a);}
  sq(){return this.mul(this);}
  eq(y){return this.a===y.a&&this.b===y.b;}
  le(y){return this.a*y.b<=y.a*this.b;}
  abs(){return new Q(this.a<0n?-this.a:this.a,this.b);}
}
const q=(a,b)=>new Q(a,b),zero=q(0),one=q(1);
const absMax=(a,b)=>a.abs().le(b.abs())?b.abs():a.abs();
function det(M){
  const n=M.length;M=M.map(r=>r.slice());let d=one;
  for(let i=0;i<n;++i){
    const j=M.findIndex((r,k)=>k>=i&&r[i].a!==0n);
    if(j<0)return zero;
    if(j!==i){[M[i],M[j]]=[M[j],M[i]];d=d.neg();}
    const p=M[i][i];d=d.mul(p);
    for(let k=i+1;k<n;++k){const f=M[k][i].div(p);for(let l=i+1;l<n;++l)M[k][l]=M[k][l].sub(f.mul(M[i][l]));}
  }return d;
}
// Normalized projective model rho(u,s)=(1+us)^-2. Its mean density
// between u=a,b is exactly [(1+as)(1+bs)]^-1, with either orientation.
// exp(j(b,s)-j(a,s))=(1+bs)/(1+as); the chart covariance is exact.
let projective=0;
for(let aa=-9;aa<=9;++aa)for(let bb=-9;bb<=9;++bb)if(aa!==bb)
for(let ss=-9;ss<=9;++ss){
  const a=q(aa,31),b=q(bb,31),s=q(ss,37),l=q(29,5);
  const x=one.add(a.mul(s)),y=one.add(b.mul(s));
  if(ss){
    const measured=one.div(x).sub(one.div(y)).div(s.mul(b.sub(a)));
    need(measured.eq(one.div(x.mul(y))),"projective density average");
    need(measured.sq().eq(one.div(x.sq().mul(y.sq()))),"geometric mean / mean");
  }
  need(one.add(a.mul(l).mul(s.div(l))).eq(x),"u-s covariance a");
  need(one.add(b.mul(l).mul(s.div(l))).div(x).eq(y.div(x)),"oriented row-area covariance");
  ++projective;
}
// Conditional simplex-area Jacobian: (P,y_1...y_{r-1},z)->(v,J),
// divide its absolute determinant by prod v_i. Scaled density is exact.
let simplex=0;
for(let r=2;r<=12;++r)for(let j=1;j<=13;++j){
  const N=Array.from({length:r},(_,i)=>BigInt(1+(j*(i+3))%29));
  const A=N.reduce((a,b)=>a+b,0n),y=N.map(a=>q(a,A));
  const P=q(3*j+1,19),d=q(2,7),z=y.map((_,i)=>q((i%2?1:-1)*(i+j),13));
  const D=Array.from({length:2*r},()=>Array(2*r).fill(zero));
  for(let i=0;i<r;++i){
    D[i][0]=y[i];D[r+i][r+i]=d.sq().mul(y[i]);
    for(let h=0;h<r-1;++h){const dy=q(i===h?1:i===r-1?-1:0);
      D[i][h+1]=P.mul(dy); D[r+i][h+1]=d.sq().mul(z[i]).mul(dy);}
  }
  const normalized=det(D).abs().div(y.reduce((a,b)=>a.mul(P.mul(b)),one));
  let expected=one;for(let i=0;i<r;++i)expected=expected.mul(d.sq());
  need(normalized.eq(expected.div(P)),"simplex volume");
  ++simplex;
}
// Homogeneous reference trial product bound. v_i is very skew, previous
// signed gap sum a may cancel or be larger than any one raw gap.
let trials=0;
for(let i=2;i<=10;++i)for(let t=0;t<45;++t){
  const d=q(1,1000),v=Array.from({length:i},(_,h)=>d.div(q(2n**BigInt((t*(h+3)+7*h)%37))));
  let a=zero,R=zero;
  for(let h=0;h<i-1;++h){R=absMax(R,v[h]);a=a.add((h+t)%2?v[h].neg():v[h]);}
  const own=v[i-1],J=own.mul(d).mul(q(2));
  for(let p=0;p<=10;++p){
    const vT=R.mul(q(p,10)).add(own.mul(q(10-p,10)));
    const sT=J.mul(q(2)).div(vT);
    for(const sgn of [q(-1),q(1)]){
      const U=absMax(a,a.add(sgn.mul(vT)));
      need(U.mul(sT).le(q(4*i).mul(d.sq())),"skew trial product limit");
      ++trials;
    }
  }
}
// Concrete mixed cycle timing, repeated nonadjacent offsets.
let timings=0;
for(let n=1;n<=120;++n){
  const c=[1,2,3,4,0],sigma=[1,2,0,3,4],t=c.map(j=>sigma[j]);
  const l=[40*n,20*n,17*n,13*n,10*n],a=[0,0,0,1,0],b=[0,0,1,0,0],m=100*n+1;
  const times=(p,g)=>{const s=Array(5);let x=0,j=0;
    for(let h=0;h<5;++h){s[j]=x;x+=l[j]+g[j];j=p[j];}
    need(x===m&&j===0&&s.every(Number.isFinite),"length or chronology");return s;};
  const S=times(c,a),T=times(t,b),o=S.map((v,i)=>v-T[i]);
  need(o.join(",")===[0,-40*n-1,20*n,20*n-1,20*n].join(","),"offset formula");
  need(t.every((j,i)=>o[j]!==o[i]),"adjacent offsets");
  for(let i=0;i<5;++i){
    const j=c[i],D=b[i]-a[i];
    need((o[t[i]]-o[i]-S[t[i]]+S[j]+D)%m===0,"raw net invariant");
  }++timings;
}
// Exact finite pulse telescoping (piecewise linear test, NOT the Gevrey
// Fourier proof), alone and with arbitrary sublattice deletions.
const psi=P=>P.le(one)?zero:q(2).le(P)?one:P.sub(one);
let pulses=0;
for(let j=1;j<=40;++j){
  let P=q(j,10000000000n),sum=zero,kept=zero;
  for(let d=0;d<32;++d){
    const Pnext=P.mul(q(30-(j+d)%5,5)),inc=psi(Pnext).sub(psi(P));
    need(zero.le(inc),"positive pulse");
    sum=sum.add(inc);if((j+d)%3)kept=kept.add(inc);P=Pnext;
  }
  need(sum.eq(one)&&kept.le(one),"pulse telescope");++pulses;
}
// Two balanced three-cycles plus two nonzero-delay singletons, with
// independent slides in all four components and a genuinely reordered target.
let independentSlides=0;
for(let n=1;n<=120;++n){
  const c=[1,2,3,4,5,6,7,0],sig=[1,2,0,4,5,3,6,7],t=c.map(j=>sig[j]);
  const l=[30,16,14,12,10,8,6,4].map(x=>x*n);
  const a=[0,0,0,0,0,0,1,0],b=[0,0,0,0,0,1,0,0],m=100*n+1;
  const times=(p,g)=>{const s=Array(8);let x=0,j=0;
    for(let i=0;i<8;++i){s[j]=x;x+=l[j]+g[j];j=p[j];}
    need(x===m&&j===0&&s.every(Number.isFinite),"mixed cycle chronology");return s;};
  const S=times(c,a),T=times(t,b),o=S.map((v,i)=>v-T[i]);
  need(o.join(",")===[0,-54*n-1,16*n,6*n,28*n,16*n,16*n-1,16*n].join(","),"mixed repeated offsets");
  for(let u=-2;u<=2;++u)for(let v=-2;v<=2;++v)for(let w=-1;w<=1;++w)for(let x=-1;x<=1;++x){
    const e=[u,u,u,v,v,v,w,x].map(y=>y*n);
    const mod=y=>((y%m)+m)%m;
    for(let i=0;i<8;++i){
      const len=l[i]+e[c[i]]-e[i];
      need(len>0&&mod(S[c[i]]+e[c[i]]-S[i]-e[i])===mod(len+a[i]),"source independent slide");
      need(mod(T[t[i]]+e[t[i]]-T[i]-e[i])===mod(len+b[i]),"target independent slide");
      need(o[i]===S[i]+e[i]-(T[i]+e[i]),"independent slide offset");
    }
    ++independentSlides;
  }
}
console.log(JSON.stringify({checks,projective,simplex,trials,timings,pulses,independentSlides}));
