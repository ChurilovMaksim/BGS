# Two consecutive native macro kicks have an explicit forbidden common chord

**Claim:** BGS-TRACE-1150.

**Scope.** The actual symbol and fixed \(\tau=10^{-80}\), original zero-character \(N=41^n\). This is an actual finite-lag signed operator estimate through a prescribed pair of native winding dates, with **smooth** chord weight predicates. It shows a substantive contrast to the one-kick coherent norm obstruction: one macro aperture can retain a full coherent packet, but a specific two-kick triple of apertures cannot. No hard middle projection, positive trace bound, or complete winding conclusion is inferred.

## 1. Uniform explicit two-date phase certificate

Use the original torus coordinates and \(e(t)=\exp(2\pi i t)\). Write \(g(q,p)=\cos(14\pi q)+h(q,p)\) with the actual symbol
\[
 h=r(q)/10+r(q)\sin(2\pi q)/100+r(q+1/2)\cos(2\pi p-\alpha_0)/100-1/10,
 \qquad r(q)=(1-\cos(14\pi q))(1+\cos(2\pi q)),
\]
\(\cos\alpha_0=-3/5,\ \sin\alpha_0=4/5\). Let \(a=(4/17,4/17)\), \(b=La=(-4/17,4/17)\), and let \(\Delta_v g(z)=g(z+v)-g(z)\). Then
\[
 \inf_{z\in\mathbb T^2}
 \max\left(\|\nabla\Delta_a g(z)\|_\infty,\|\nabla\Delta_b g(Lz)\|_\infty\right)>10^{-3}.
\tag{1}
\]
Here is a finite rational certificate and its analytic justification. Set \(z=(q,p)\), \(q'=3q-4p\bmod1\), and choose lifts \(p=(3q-q'+k)/4,\ p'=(q-3q'+3k)/4,\ k=0,1,2,3\) modulo 1. For either chord v the derivative of the main \(\Delta_v\cos(14\pi q)\) has magnitude amplitude \(28\pi|\sin(7\pi v_q)|\ge78\). Its centers of zeros are \(q_i=(i+1/2)/14-v_q/2\), \(0\le i<14\). In the signed local form the main derivative is \(B_i\sin(14\pi(q-q_i))\), \(B_i=28\pi(-1)^i\sin(7\pi v_q)\).

Direct differentiation gives
\[
 |h_q|<12.4,\quad |h_{qq}|<555,\quad |h_{qp}|<6.4,\quad |h_{pp}|<1.6.
\]
Indeed \(|r|\le4,\ |r'|\le32\pi,\ |r''|\le114(2\pi)^2\); the same holds for \(r(q+1/2)\), and substituting in the three product derivatives yields these bounds. Thus the remainder \(R_i=\partial_q\Delta_v h\) has \(|R_i|\le25\), and its \((q,q')\) gradient absolute sum is \(<1124\) after substituting \(p\) or \(p'\) (the two slopes in each are \(.75,.25\) in some order). If both q-derivative residuals are \(\le10^{-3}\), the two lifts lie in one rectangle about their centers of radius \(.008\); \(\arcsin(25.001/78)<14\pi\cdot.008\). On that rectangle for each k, the map
\[
 (q,q')\mapsto
 (q_i,q'_j)+(14\pi)^{-1}
    \left(\arcsin(-R_i/B_i),\arcsin(-R'_j/B'_j)\right)
\]
maps the rectangle to itself and has sup contraction \(<.36\), by \(1124/(14\pi\cdot78\sqrt{1-(25/78)^2})<.36\). It has a unique simultaneous q-stationary point. For an approximate point in that rectangle whose q-residuals are \(\le e_0\le10^{-3}\), subtracting the arcsine of \(f_i/B_i-R_i/B_i\) gives distance to the true stationary point \(<.00052e_0\). The p-residual max changes by \(<16\) times this distance, by the two derivative bounds just above.

The companion BigInt replay below examines all \(14^2\cdot4=784\) rectangles, proposes points by ordinary floating iteration, then **independently checks the residual** \(<10^{-7}\) and the max p-residual \(> .0026\) using integers. It returns min \(.0026443638165\ldots\), max checked q-residual \(1.673\cdot10^{-9}\). The strict thresholds, not those decimal extrema, are the proof. Thus at exact q-stationary points the max p-residual exceeds .002599; at any point with q-residuals \(\le10^{-3}\), it is still \(>.00259\). This proves (1); all other points already satisfy the claimed bound (only the strict infimum margin is not needed, and follows by repeating with q threshold .0011, which fits the same rectangle and all inequalities).

## 2. Transfer to actual fixed \(\tau\)

Uniform finite-mode derivative bounds and integration of the kick ODE give \(C_\tau(z)=z+\tau X_g(z)+O(10^7\tau^2)\), \(X_g=-J\nabla g/(2\pi)\), in lifted coordinates. Constants are uniform for translates. The second actual kick source is \(LC_\tau(z)\), which differs from \(Lz\) by \(O(10^4\tau)\); inserting that into the second \(\nabla\Delta_b g\) produces only \(O(10^9\tau)\) error using the bounded Hessian. Thus if the first input chord is \(a\), it cannot leave that kick still equal to \(a\) *and* have the next input/output bare chord equal to \(b\). In fact at least one of the two exact kick-displacement discrepancies is \(\ge 10^{-5}\tau\), when evaluated at the indicated bare chord and at the actual source for each kick. If the first output chord is merely sufficiently close to \(a\), the actual second input chord differs from \(b\) by at most the bare \(\|L\|\) factor times that error. By uniform Lipschitz bounds for the true maps, there is a fixed \(\delta_\tau>0\) (e.g. shrink a constant times \(10^{-8}\tau\)) such that no exact physical trajectory pair has chord within \(4\delta_\tau\) of each of the three prescribed chords \(L^{-1}a,a,b\) at successive vertices. This holds also for sufficiently close perturbations of the prescribed initial bare chord, by continuity. All chords are separated from zero. The literal rational chord belongs to \(G_m\) for each \(8\mid m\), since L has period 8 on its mod-17 representative; the pre-kick direction at the earlier vertex is \(L^{-1}a\). Thus this is a native winding geometry, not an artificial sequence of independent kicks.

## 3. Smooth exact chord gating, and its limited signed consequence

In the two-copy Hilbert space, Hilbert–Schmidt Weyl coefficient multiplication by the smooth function \(f(J^{-1}v/N)\) is exactly the operator \(\sum_k \widehat f(k)\operatorname{Ad}V_k\), with consistent sign convention. Indeed each conjugation is diagonal in v with the appropriate chord character. Under the doubled Weyl quantization this is the smooth symbol \(f(x-y)\), up to a single convention sign which is fixed by the same character. Fix three smooth nonnegative cutoff multipliers \(B_i\) of this form, supported inside the respective \(\delta_\tau\)-balls and equal to one on the half-size balls. Let \(T=\operatorname{Ad}U_N\). Then
\[
          \|B_2 T B_1 T B_0\|\le C_\tau/N .
\tag{2}
\]
Indeed left multiply by \(T^{-2}\) and apply fixed-time Egorov to the two conjugated operators; the two-copy symbol factors are \(f_i((F^i x)-(F^i y))\) for \(i=0,1,2\). Their product vanishes identically by §2. Exact doubled finite Weyl products have an \(O(N^{-1})\) norm product remainder for fixed smooth symbols, by \(|e^{i\theta}-1|\le|\theta|\) and absolutely summing weighted Fourier coefficients in four variables. Fixed-time Egorov likewise follows from finite Weyl sine commutators and unitary Duhamel, separately for both copies (symbol weights fixed). The constants depend on the tiny fixed support radii but not on N. No \(\hbar\)-dependent semiclassical calculus for discontinuous masks is assumed. The estimate applies uniformly to a small fixed neighborhood of the prescribed direction, using the same apertures reduced if needed.

In the recentered affine winding transfer all three weights are supported in signed integer radii \(O(\delta_\tau N+1)\) about zero. This is inside the common aperture and makes every involved jump \(O(\delta_\tau N+1)\ll J_0\) at large N. Changing the three finite Weyl basis representatives to the affine ones supplies the exact unitary row/column phase gauges, telescoping through the middle multiplier. Thus (2), up to \(O(e^{-cN})\), holds for these lifted-cut blocks with the exact winding phases. Their phases are not replaced by the classical first-order phase: that phase was used only to prove empty joint classical support for the norm bound.

If one has edge- and vertex-disjoint prescribed occurrences of this local bare chord geometry, the exact cut transfer can be split per such block as \(Q=S+(Q-S)\), where \(S\) is the soft weighted product in (2). The complementary block keeps the factor \(1-f_0f_1f_2\) on each path, so this is not counting or assuming any positivity. For a winding direction with \(r\) nonzero digits there are at most \(64r\) such macro occurrences by the already audited macro Green bound. Keeping the terms with at least \(K r\log\log(2N)/\log(2N)\) selected blocks, fixed large \(K\), gives aggregate \(\exp[-cN\log\log(2N)/\log(2N)]\) over all eligible dense directions: finite aperture dimension \(O(N^2)\), split costs at most \(2^{64r}\), each selected block \(C_\tau/N\), complementary norm \((1+\delta_N)^2+C_\tau/N\), and direction count \(\le\exp(2r\log\log(2N))\) with \(r\gtrsim N/\log N\). This is only this **new soft triple selection**, not a statement that the previously surviving paths necessarily hit its apertures. In particular (2) does not follow for a hard intermediate projector by replacing it with a dominating smooth multiplier; hard chord edges can diffract in the conjugate center slot. The result requires no arbitrary source-root Boolean filtering, no unproved relation to earlier signed intersections of hard masks, and no removal of a changed dynamics. Generic opposite-sign dense winding remains open.

## 4. Replay source and independently maintained integer verifier

Run as one plain JavaScript file. A separately implemented, maintained Python replay of the same integer acceptance inequalities is [here](../../computations/verification/verify_actual_two_kick_forbidden_macro_chord.py); it also checks the exact mod-17 period. Ordinary and optimized runs both pass all 784 cells. The ordinary floating proposals are never trusted for the certificate. For the BigInt fixed-point trigonometric functions, the Machin identity for \(\pi\) and alternating arctan tails after 100 terms give an error below \(10^{-55}\) at scale \(10^{60}\). Range reduce the exact fixed-point input turns to \([-1/2,1/2)\), and use the cosine/sine Taylor polynomial through degree 48. The real-variable remainder is \(\le4^{49}/49!<10^{-32}\); recursive fixed-point term perturbations are each \(<10^{-53}\) by the factor bound \(4/j\), and the subsequent sums and products yield absolute error \(<10^{-20}\) for each checked gradient entry including the finite rational rounding of \(a,q,p\). This is much smaller than the strict stated acceptance margins; use the weaker exact thresholds \(1.0001\cdot10^{-7}\) and \(.00259999\) for the real values on replay acceptance if desired.

```javascript

function gD(q,p){
 let u=2*Math.PI*q,v=2*Math.PI*p, c=Math.cos(u),cn=Math.cos(7*u),s=Math.sin(u),sn=Math.sin(7*u);
 let r=(1-cn)*(1+c),rp=2*Math.PI*(7*sn*(1+c)-(1-cn)*s);
 let h=(1+cn)*(1-c),hp=2*Math.PI*(-7*sn*(1-c)+(1+cn)*s);
 let ct=(-3*Math.cos(v)+4*Math.sin(v))/5,st=(-3*Math.sin(v)-4*Math.cos(v))/5;
 return [-14*Math.PI*sn+rp/10+(rp*s+2*Math.PI*r*c)/100+hp*ct/100,-2*Math.PI*h*st/100];
}
function diff(q,p,a,b){let v=gD(q+a,p+b),w=gD(q,p);return [v[0]-w[0],v[1]-w[1]]}
function L(a,b){return [3*a-4*b,-2*a+3*b]}
function roots(a,b,iters=100){
 let [aa,bb]=L(a,b); let out=[];
 for(let i=0;i<14;i++)for(let j=0;j<14;j++)for(let k=0;k<4;k++){
 let q0=(i+.5)/14-a/2, z0=(j+.5)/14-aa/2, q=q0,z=z0;
 let base1=28*Math.PI*Math.cos(i*Math.PI)*Math.sin(7*Math.PI*a),base2=28*Math.PI*Math.cos(j*Math.PI)*Math.sin(7*Math.PI*aa);
 for(let t=0;t<iters;t++){
   let p=(3*q-z+k)/4,p2=-2*q+3*p;
   let d1=diff(q,p,a,b)[0],d2=diff(z,p2,aa,bb)[0];
   let h1=d1-base1*Math.sin(14*Math.PI*(q-q0)),h2=d2-base2*Math.sin(14*Math.PI*(z-z0));
   q=q0+Math.asin(-h1/base1)/(14*Math.PI);z=z0+Math.asin(-h2/base2)/(14*Math.PI);
 }
 let p=(3*q-z+k)/4,p2=-2*q+3*p; let v1=diff(q,p,a,b),v2=diff(z,p2,aa,bb);
 out.push({i,j,k,q,z,g:Math.max(Math.abs(v1[1]),Math.abs(v2[1])),r:Math.max(Math.abs(v1[0]),Math.abs(v2[0]))})
 }
 return out;
}
const Q=10n**60n;
function atinv(d){
 let s=0n,k=BigInt(d);
 for(let i=0n;i<100n;i++) {let v=Q/((2n*i+1n)*k);s+=(i%2n===0n?v:-v);k*=BigInt(d)*BigInt(d);}
 return s;
}
const PI=16n*atinv(5)-4n*atinv(239), PI2=2n*PI;
const mul=(x,y)=>x*y/Q, A=4n*Q/17n;
function CS(f){
 let y=(f+Q/2n)%Q;if(y<0n)y+=Q; y-=Q/2n;
 let x=mul(PI2,y), c=Q,s=0n,t=Q;
 for(let j=1n;j<=48n;j++){
   t=mul(t,x)/j;
   let m=j%4n;
   if(m===0n)c+=t;else if(m===1n)s+=t;else if(m===2n)c-=t;else s-=t;
 }
 return [c,s];
}
function GD(q,p) {
 let [c,s]=CS(q),[cn,sn]=CS(7n*q),[cv,sv]=CS(p);
 let r=mul(Q-cn,Q+c),rp=mul(PI2,7n*mul(sn,Q+c)-mul(Q-cn,s)),
     h=mul(Q+cn,Q-c),hp=mul(PI2,-7n*mul(sn,Q-c)+mul(Q+cn,s));
 let ct=(-3n*cv+4n*sv)/5n,st=(-3n*sv-4n*cv)/5n;
 return [-7n*mul(PI2,sn)+rp/10n+(mul(rp,s)+mul(PI2,mul(r,c)))/100n+mul(hp,ct)/100n,
         -mul(PI2,mul(h,st))/100n];
}
function DD(q,p,a,b){
 let x=GD(q+a,p+b),y=GD(q,p);return [x[0]-y[0],x[1]-y[1]];
}
const abs=x=>x<0n?-x:x;
function verify(points){
 let min=Q,max=0n,ab=Q;
 for(const row of points) {
  let {i,j,k}=row;
  const den=10n**12n,q=BigInt(Math.round(row.q*1e12))*Q/den,z=BigInt(Math.round(row.z*1e12))*Q/den;
  let c1=(2n*BigInt(i)+1n)*Q/28n-A/2n,c2=(2n*BigInt(j)+1n)*Q/28n+A/2n;
  if(abs(q-c1)>Q*7n/1000n||abs(z-c2)>Q*7n/1000n)throw Error('wrong cell');
  let p=(3n*q-z+BigInt(k)*Q)/4n,p2=(q-3n*z+3n*BigInt(k)*Q)/4n;
  const [v1,v2]=DD(q,p,A,A),[u1,u2]=DD(z,p2,-A,A);

  if(abs(v1)>=Q/10n**7n||abs(u1)>=Q/10n**7n)throw Error('large residual');
  let b1=abs(v2),b2=abs(u2),bb=b1>b2?b1:b2;
  if(bb<=26n*Q/10000n)throw Error('gap fails');
  if(bb<min)min=bb;if(abs(v1)>max)max=abs(v1);if(abs(u1)>max)max=abs(u1);
 }
 return {checks:points.length,min:Number(min)/Number(Q),maxResidual:Number(max)/Number(Q)};
}
console.log(verify(roots(4/17,4/17,25)));

```
