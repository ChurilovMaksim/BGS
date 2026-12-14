# Sharp physical ordered arrival Gram (BGS-TRACE-730)

Scoped analytic proof with independent audit. Same literal odd-dimensional U=KM, K=exp(iNτA),
τ=10^-80, and ordinary-half symbol g as [TRACE-728, Q1a](physical_native_weyl_column_morse.md). Put
\(K_k=\sum_\ell\kappa_N(k,\ell)\mathsf W_N(k,\ell)\), \(U_k=K_k M\).
No independence among these matrices is assumed. Let \(e_j\) be the
position basis, \(P_j=e_je_j^*\).
The rows of every column satisfy
\(\|e_j^* U_k\|^2=p_N(k)\) exactly. More importantly the joint row Gram
obeys
\[
  \mathfrak g_N=\left\|\sum_k U_k^*P_j U_k\right\|
             \asymp_\tau N^{-1/2},                              \tag{R1}
\]
independent of j. In particular the entire graded arrival vector
\((e_j^*U_k v)_k\) has squared norm at most
\(\mathfrak g_N\|v\|^2\), for arbitrary, possibly U-dependent, v.

## R2. Exact reshaping

In the row at j and displacement \(\ell\bmod N\), the entry of \(K_k\)
equals \(e_N(kj)\) times its entry at row 0 and displacement \(\ell\).
This gives the row norm and, up to left diagonal phases, right
translation and M, the matrix of all arrival rows has entries
\(N^{-1}\sum_x K(x,x+\ell)e_N(-kx)\). By unitary Fourier transforms
in x and \(\ell\), its norm equals that of the matrix
\[
   N^{-1}L_\tau(q,p),\qquad
   L_s(q,p)= e(-Nqp)(K_s f_p)(x),\quad K_s=e^{isNA},\quad
   q=x/N,\quad p=y/N,\quad f_p(x)=e(px).
\]
Here \(e(u)=\exp(2\pi i u)\) and \(e_N(u)=e(u/N)\).
There is no N^(-1/2) in the definition of f. Thus (R1) concerns the
**square** of the operator norm of this normalized matrix.

## R3. Short-time mixed symbol

Write \(g=\sum_{\ell=0,\pm1}g_\ell(q)e(\ell p)\), including the
shift \(r(q+1/2)\) in the hopping term. The ordinary Weyl product gives
the exact difference equation
\[
 \partial_s L_s=iN\sum_{\ell}g_\ell(q+\ell/(2N))e(\ell p)
                       L_s(q+\ell/N,p),\qquad L_0=1 .
\]
On each fixed p grid column this is a skew-adjoint evolution. Solve
\[
 S_s=g(q,p+S_q/(2\pi)),\quad S|_{s=0}=0,\qquad
 B_s=v B_q+\tfrac12 (\partial_q v)B,\quad B|_{s=0}=1,
 \quad v=\tfrac1{2\pi}g_p(q,p+S_q/(2\pi)),
\]
using subscripts s for time derivatives; \(\partial_q v\) is total in q.
Then \(L_\tau=e^{iNS}B+O_{\ell^2_q}(N^{-1})\) in normalized grid norm
uniformly over p. Indeed Taylor expansion at either shift, after
removing \(e^{iNS}\), gives the factors
\(e^{i\ell S_q}(B+N^{-1}[\ell B_q+i\ell^2 S_{qq}B/2]+O(N^{-2}))\).
The midpoint factor contributes \(N^{-1}\ell g'_\ell/2\).
Terms of orders N and 1 are precisely phase and transport; the
\(O(N^{-1})\) residual gives the claim by unitary Duhamel. Thus
\(N^{-1}L_\tau\) differs from its phase-amplitude matrix by
\(O(N^{-1})\) in the usual unnormalized Frobenius norm.

Here are explicit existence and quantitative controls. The characteristics
\((Q_s,P_s)\) start at \((x,p)\) and move by
\((-g_p,g_q)/(2\pi)\); along them the phase slope is
\(S_q(s,Q_s,p)=2\pi(P_s-p)\). For complex coordinates of imaginary
parts \(<10^{-3}\), the support \(|k|\le9,|\ell|\le1\) and absolute
Fourier mass \(<2\) give speed \(<100\), each second partial of g
\(<10^4\), and row Lipschitz bound \(10^5\) for the field.
From initial strip \(5\cdot10^{-4}\), Picard iteration on
\(0\le s\le\tau\) is a contraction in a ball of radius \(100\tau\),
with displacement bounded by \(100s\). The derivative of the
displacement in initial x is at most \(10^6s\) on the strip
\(3\cdot10^{-4}\) by Cauchy. On \(|\Im q|,|\Im p|<10^{-4}\),
the equation \(x=q-(Q_s(x,p)-x)\) is a contraction in
\(|x-q|\le100s\). Periodicity and uniqueness give the real
diffeomorphism and holomorphic inverse there. The characteristic
action integral of \(g(q,p+\xi/(2\pi))+\xi\dot Q\) with
\(\xi=2\pi(P_s-p)\) gives the periodic phase: differentiating in
initial position leaves the endpoint term \(\xi\,dQ\) by Hamilton's
equations and zero initial slope, proving the displayed slope and
equation. The smooth transport uses the same characteristics.

At terminal coordinate q, integrating \(g_q\) along the trajectory
gives \(|S_q/s-g_q(q,p)|\le 10^7s\) on that complex strip, since
\(|Q_u-q|\le200s,\ |P_u-p|\le100s\). Cauchy on radius
\(5\cdot10^{-5}\), through three derivatives, gives
\[
 D=S_{qp}(\tau,\cdot)/\tau,\qquad
                  \|D-g_{qp}\|_{C^2}<10^{-45}.                      \tag{R4}
\]
Here and below C² uses maximum partials through order two.

## R5. Morse sublevels near zero

Use \(\theta=2\pi q,\ \varphi=2\pi p-\alpha_0\),
\(R=(1+\cos7\theta)(1-\cos\theta)\). Then
\(g_{qp}=-(2\pi)^2R'(\theta)\sin\varphi/100\).
Everywhere \(\max(|R'|,|R''|)\ge10^{-12}\): at the zeros of R
\(0,(2j+1)\pi/7\) one has \(R''\ge2\) by the elementary sine
bound, and \(|R'''|\le1+343+(216+512)/2=708\), so this is clear
within .001 of the zeros. Elsewhere \(R\ge
(2\cdot.001^2/\pi^2)(2\cdot.007^2/\pi^2)>1.9\cdot10^{-12}\).
Using \(R=4\cos^2(7\theta/2)\sin^2(\theta/2)\) gives
\((\log R)''\le-25\); where \(|R'|<R\) this implies
\(R''\le-24R\).

At a zero of D where its gradient vanishes, (R4) applied in
\(\theta,\varphi\) coordinates gives
\(|R'\sin\varphi|, |R'\cos\varphi|, |R''\sin\varphi|<10^{-44}\).
Hence \(|R'|<2\cdot10^{-44}\), \(|R''|\ge10^{-12}\) and
\(|\sin\varphi|\le10^{-32}\). The mixed derivative of D then
has magnitude \(>10^{-13}\), the two pure derivatives are
\(<10^{-28}\) and \(<10^{-43}\). Thus every critical zero is
a nonsingular saddle. Compactness, regular level charts and Morse
charts give
\[
               |\{|D|\le\delta\}|\ll_\tau \delta\log(2/\delta)
                   \quad(0<\delta<1).
\]
Indeed regular charts cost \(O(\delta)\); in saddle coordinates
integrate \(\min(C,C\delta/|u|)\) in u from the product normal
form, or complete the square as in TRACE-728 Q1c. Away from the
finite chart cover of the zero set \(|D|\) has a positive minimum.

## R6. Sharp discrete norm at the actual critical zeros

In fact the squared norm in (R1) satisfies
\[
                        \mathfrak g_N\asymp_\tau N^{-1/2}.          \tag{R6}
\]
It suffices first to bound the norm squared of the matrix
\(A(q,p)=N^{-1}B(q,p)e^{iNS(q,p)}\) on the grid, with phase and
amplitude at time \(\tau\) as in R3. We use ordinary Euclidean
operator norm and the \(O_\tau(N^{-1})\) operator error from R3.
All grids below can be lifted across a torus seam with mesh \(1/N\);
endpoints of partitions are assigned by half-open intervals.
All constants may depend on the fixed \(\tau\) and symbol.

**A second-difference bound.** For a real function f on a grid
interval of mesh \(1/N\) write
\(\Delta_i=N[f(x_i+1/N)-f(x_i)]\). Suppose
\(|\Delta_i|\le\pi\) and the successive differences have one sign
with magnitude at least \(0<\lambda\le1\). Then
\[
 \left|\sum_i a_i e^{iNf(x_i)}\right|
   \le C\lambda^{-1/2}
        \left(\max_i |a_i|+\sum_i|a_{i+1}-a_i|\right).             \tag{R7}
\]
Indeed the monotone increments with \(|\Delta_i|\le\sqrt\lambda\)
number at most \(1+2/\sqrt\lambda\). On either remaining run
\(1/(e^{i\Delta_i}-1)=-1/2-(i_{\rm im}/2)\cot(\Delta_i/2)\),
with \(i_{\rm im}^2=-1\), has supremum and total variation
\(O(\lambda^{-1/2})\). Telescope consecutive exponentials on the
run using this reciprocal; the last point or a singleton costs at
most the amplitude supremum. The same proof gives \(O(1)\) times
the amplitude norm if the increments are bounded away from zero
with uniformly bounded total variation instead.

**Rectangles.** For any axis-aligned rectangle with both sides
\(O(r)\), \(r\gtrsim N^{-1/4}\), where \(|D_q|\ge cr\) with constant
sign, compare two columns \(p,p'\) of the restricted matrix.
Put \(d=|p-p'|>0\) and \(f(q)=S(q,p)-S(q,p')\).
For \(q_i\) and the next two grid points in the rectangle,
\[
 \Delta_{i+1}-\Delta_i
   =N\tau\int_0^{1/N}\!\!\int_0^{1/N}\!\!\int_{p'}^p
        D_q(q_i+u+v,w)\,dw\,du\,dv .
\]
This has constant sign and magnitude at least \(c\tau r d/N\).
Also \(|\Delta_i|\le \tau\|D\|_\infty d<\pi\) by (R4), using
coordinate intervals of length at most one. The amplitude product
has bounded supremum and variation on any such interval. Thus
(R7) bounds each off-diagonal entry of the column Gram by
\(C_\tau N^{-3/2}(r d)^{-1/2}\). The diagonal is \(O_\tau(1/N)\).
Summing over \(d=k/N,\ 1\le k\le C Nr\), in both directions
gives \(O_\tau(N^{-1/2})\), since \(\sum_{k\le C Nr} k^{-1/2}
=O(\sqrt{Nr})\). The squared block norm has this same bound by
the row-sum test for the Hermitian Gram. Transposition proves it
also under \(|D_p|\ge cr\) with constant sign; the argument does
not assume S symmetric.

On a fixed rectangle with \(|D|\ge c>0\), use the same comparison.
Now \(c\tau d\le|\Delta_i|\le\pi\) and the total variation of the
increments is \(O_\tau(d)\) by bounded \(D_q\). The reciprocal
above has supremum and variation \(O_\tau(1/d)\). Telescoping
bounds off-diagonal Gram entries by \(O_\tau(N^{-2}/d)\), so
the squared block norm is \(O_\tau(\log(2N)/N)\).

**Decomposition.** All critical zeros of D are isolated and finite
by R5 and compactness. Around each choose a disjoint small coordinate
square, with center translated to \((0,0)\), and a fixed half-side
\(r_0\). The complement is partitioned into finitely many rectangles
of the preceding types with \(r=1\): at each point one of
\(D,D_q,D_p\) is nonzero, uniformly in the maximum on this compact
remainder. Cut at all square boundaries and subdivide sufficiently
finely by continuity. The finite sum of these operators has norm
\(O_\tau(N^{-1/4})\).

Inside each square use dyadic half-sides \(r=r_0 2^{-j}\) until
the remaining core has half-side between \(N^{-1/4}\) and
\(2N^{-1/4}\); bounded small dimensions can be absorbed into the
constants. Its squared Frobenius norm is \(O_\tau(N^{-1/2})\).
Each square annulus is the disjoint union of two vertical side
strips \(|q|\asymp r,\ |p|\le r\), obtained by subtracting
\([-r/2,r/2)\) from \([-r,r)\) in q, and two horizontal strips
\(|q|\le r/2,\ |p|\asymp r\) defined by the other difference in p.
Use the full half-open strips, not smooth or overlapping masks.
On this annulus \(|\nabla D|\gtrsim_\tau r\) by nonsingularity of
the Hessian at the center, after reducing \(r_0\).
Each strip may be partitioned into \(O_\tau(1)\) rectangles of
diameter sufficiently small compared with r, by bounded second
derivatives of D. On each, either \(|D_q|\) or \(|D_p|\) is
\(\gtrsim_\tau r\) with constant sign. Consequently the whole
vertical operator \(V_r\) of both side strips at that radius has
\(\|V_r\|^2\ll_\tau N^{-1/2}\), and likewise the horizontal one.
These subdivisions are only used to bound a single scale.

**Summing scales without a logarithm.** The vertical operators
have disjoint output row sets. For \(r'\le c_1 r\), \(c_1>0\)
sufficiently small, compare one row q of \(V_r\) and one row
\(q'\) of \(V_{r'}\) on the intersection of their p intervals,
which is one interval with \(|p|\le r'\). The center is a critical
zero and \(a=D_{qp}(0,0)\ne0\) in these translated coordinates by
R5. Uniformly on the intersection,
\[
 \int_{q'}^q D_p(u,p)\,du
       =\tfrac{a}{2}(q^2-q'^2)+O_\tau(r^3+rr').
\]
Indeed \(D_p(u,p)=a u+O_\tau(u^2+|p|)\).
Since \(|q|\ge r/2\), \(|q'|\le r'\), take \(r_0,c_1\) small so
this integral has one sign and magnitude \(\gtrsim_\tau r^2\)
even for opposite sides of the two annuli.
For \(f(p)=S(q,p)-S(q',p)\) this says that \(f''\) is \(\tau\)
times the displayed integral. The preceding second-difference
formula, now in p, gives a lower bound \(c_\tau r^2/N\) with
constant sign, and \(|\Delta_i|<\pi\) again.
Equation (R7) gives entries \(O_\tau(N^{-3/2}/r)\) for
\(V_r V_{r'}^*\). There are \(O(Nr)\) by \(O(Nr')\) possible
positions. Its Frobenius bound thus gives
\[
 \|V_r V_{r'}^*\|\ll_\tau N^{-1/2}\sqrt{r'/r}.
\]
For \(c_1 r<r'\le r\) use the individual block norms, increasing
the constant by \(c_1^{-1/2}\); interchange the radii by adjunction.
For \(V=\sum_r V_r\), the operator \(VV^*\) has exactly these
blocks on the disjoint output strips. Bounding each block by its
operator norm reduces the full norm upper bound to the scalar
matrix of block norms on the radius indices, by the triangle
inequality on each row space. Its row and column sums are
\(O_\tau(N^{-1/2})\) by the geometric series on dyadic scales.
The horizontal strips have disjoint input p sets; apply this
argument after transposing, with their q intervals now nested
and the same nonzero mixed derivative. The finite sum over the
two orientations, cores, exterior and centers proves the upper
bound in (R6).

**A physical saddle giving the reverse bound.** At \(q=0\),
\(R(0)=R'(0)=0\), so \(g_p(0,p)=0\) and \(g_q(0,p)\) is
independent of p. By the actual characteristic equations
\(Q_s(0,p)=0\), \(P_s(0,p)=p+s g_q(0,p)/(2\pi)\).
The initial-position inverse at terminal q equal to zero is
therefore zero itself, whence \(S_q(s,0,p)=s g_q(0,p)\).
In particular \(D(0,p)=D_p(0,p)=0\) identically.
By (R4), \(D_q(0,p)\) differs by less than \(10^{-45}\) from
\(-(2\pi)^3 R''(0)\sin\varphi/100\), where \(R''(0)=2\).
It changes sign, so there is a critical zero \((0,p_*)\).

In a square centered there of half-side \(r=cN^{-1/4}\),
remove the separate row and column phases using \(S(q,p_*)\)
and \(S(0,p)-S(0,p_*)\). The residual phase before multiplication
by N is
\[
 S(q,p)-S(q,p_*)-S(0,p)+S(0,p_*)
     =\tau\int_0^q\!\!\int_{p_*}^p D(u,v)\,dv\,du=O_\tau(r^4)
\]
because D and its first derivatives vanish at the center. For
small fixed c the multiplied phase has absolute value at most
\(\pi/3\). The amplitude B is bounded below by a positive constant
by its real scalar transport from one. There are \(\asymp Nr\)
rows and columns in the square. Testing the rephased submatrix
on normalized constant vectors gives norm \(\gtrsim_\tau r\)
by the positive real parts. The \(O_\tau(N^{-1})\) operator
error in R3 is negligible. Squaring proves the reverse bound.
For the finitely many remaining N the Gram has trace one, so
the constants can be adjusted. This proves (R6) for the actual
ordered arrival Gram only.
