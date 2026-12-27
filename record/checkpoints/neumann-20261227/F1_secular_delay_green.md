# A secular delay law at fixed strength: a bounded Hardy test, its density atom, and uniform nonnormal transfer

**Mathematical draft for review.** All measures, signs, factors of two, orders of limits and antecedents below are explicit. This is not a proof of BGS, a native Gibbs residual, or a Heisenberg-time estimate. No new claim number is assumed.

## 1. Objects and exact identities

Let U be any N-dimensional unitary matrix, p(z)=det(I-zU). Write its phases as 2πx_j/N. Take the random x-unfolded configuration Ξ_N=Σ_{j,ℓ}δ_{x_j+ℓN−X}, X uniform on [0,N). It is stationary of intensity one, with multiplicities allowed. Changing the sign of X in an integral causes no change; use the phase factor exp(−2πiu/N) when the observation is at u.

For d>0 set
\[
 B_{d,N}(z)=e^{-d/2}\frac{p(e^{d/(2N)}z)}{p(e^{-d/(2N)}z)}
       =\sum_{k\ge0}b_{k,N}(d)z^k,\qquad
 \nu_{d,N}=\sum_{k\ge0}|b_{k,N}(d)|^2\,\delta_{k/N}.
\]
This is a finite Blaschke product up to an immaterial constant of modulus one: the N zeros are at e^{-d/(2N)} times the conjugate eigenphases, the poles are their reciprocal conjugates, and the prefactor makes the modulus one on the circle. Repeated eigenphases give their multiplicities. Parseval and the winding integral for \(\bar B zB'\) give
\[
 \nu_{d,N}([0,\infty))=1,\quad \nu_{d,N}(\{0\})=e^{-d},
 \quad \int t\,d\nu_{d,N}(t)=1 .
\tag{1}
\]
All are exact, even for degenerate U. The first-moment bound implies tightness, not uniform integrability of the first moment. This is the radial-zero Blaschke product of TRACE1138 (up to phase), not the flat-seed Clark return of TRACE1599: our zero-delay mass is e^{-d}, not zero; the winding identities themselves are standard.

For s>0, s≠d, put a=|s−d|/(4π), b=(s+d)/(4π) and
\[
 G_{a,b}(x)=\log\frac{x^2+b^2}{x^2+a^2},\qquad h_{a,b}(x)=1-e^{-G_{a,b}(x)}
   =\frac{b^2-a^2}{x^2+b^2}.
\]
Parseval on the radius e^{-s/(2N)} and periodization give the exact identity
\[
 \mathcal L\nu_{d,N}(s)
  =\mathbb E\exp[-\langle G_{a,b},\Xi_N\rangle].
\tag{2}
\]
Indeed each factors' squared modulus, with its normalizing constant e^{-d/N}, equals the ratio of \(\sin^2(\pi(x_j-u)/N)+\sinh^2(\pi a/N)\) to the same expression with b. For (s−d)<0, the squared sinh is unchanged. The logarithm of its reciprocal is the periodization of G: differentiate the periodic log in b, use the Fourier coefficients of the periodic Poisson kernel, and integrate from a to b (or use the sine product). With transform convention \(\hat f(\xi)=\int e^{-2\pi i x\xi}f(x)dx\), one has \(\widehat G(\xi)=(e^{-2\pi a|\xi|}-e^{-2\pi b|\xi|})/|\xi|\) off zero and \(\widehat G(0)=2\pi(b-a)\). At s=d, the identity follows by continuity of the Laplace transform; no proof below requires passing a singular log through vague convergence.

**Theorem A (unconditional weak-subsequence identification and exact infrared atom).** If Ξ_{N_j} converges locally weakly to Ξ, then for every fixed d>0, ν_{d,N_j} converges weakly on [0,∞) to a uniquely determined probability ν_d[Ξ]. Its Laplace transform is the RHS of (2) with Ξ, for s>0, s≠d, with the value at d given by continuity. If ρ is the stationary ergodic-component intensity of Ξ, then
\[
 \nu_d[\Xi](\{0\})=\mathbb E e^{-d\rho}.
\tag{3}
\]
In particular, along that same subsequence both iterated lower and upper limits as η↓0 of \(\sum_{1\le k\le\eta N_j}|b_{k,N_j}(d)|^2\) equal \(\mathbb E e^{-d\rho}-e^{-d}\). All d together recover the entire law of ρ by Laplace uniqueness. For one d>0, zero excess is equivalent to ρ=1 a.s., including possible loss of limiting intensity. This conclusion by itself does not identify a unit-density point process.

*Proof.* The weak limit is stationary and has intensity ≤1 by nonnegative compact approximations/Fatou. For each fixed a,b, uniformly before and after the limit the expected G tail outside [−R,R] is bounded by \(\int_{|x|>R}G(x)dx=O_{a,b}(R^{-1})\). Truncate with a continuous compact cutoff, use boundedness/Lipschitz continuity of exp(−t) on t≥0, then pass R→∞. Thus (2) identifies the Laplace transform on a dense set; (1) gives tightness. For s>d, write \(G_{a,b}=2\pi\int_a^b P_u\,du\), \(P_u(x)=u/[\pi(x^2+u^2)]\); here \(b-a=d/(2\pi)\). The pointwise ergodic theorem for stationary random measures gives \(\Xi([-L,L])/(2L)\to\rho\) a.s. One can deduce it from Birkhoff for the continuous translation flow by applying it to the count averaged over a unit interval; enclosing boxes with endpoints shifted by one gives the same limit. For each realization with that limit, \(P_u*\Xi(0)\to\rho\) as u→∞: integration by parts of the radial kernel in R expresses the average as a mixture of the symmetric box averages, with probability weights \(2R[-P'_u(R)]dR\). These weights have the scaling form u^{-1}q(R/u)dR and vanish on fixed compact scales; the contribution from bounded R is \(o(1)\) even if an atom occurs at the origin (use local finiteness to bound \(\int_0^M -P'_u(R)\Xi([-R,R])dR\)). The large-R averages are uniformly close to ρ after choosing M. Hence \(G*\Xi(0)\to d\rho\) and bounded convergence as s→∞ gives (3). The iterated cutoff identity follows by Portmanteau at continuity points η↓0 and (1); strict Jensen and Eρ≤1 give equality only at ρ=1. ∎

## 2. Explicit half-line Green kernel under a density mixture

Suppose, as a separate antecedent, that conditional on ρ the limiting process is the stationary determinantal Sine process of intensity ρ, with ρ=0 meaning the vacuum. This condition follows under the precisely stated line/circular residual hypotheses of TRACE1576/1584; neither residual follows from this draft. Put
\[
 F_{d,s}(\rho)=\frac{s^2e^{-d\rho}-d^2e^{-s\rho}}{s^2-d^2}
\quad(s\ne d),\qquad F_{d,d}(\rho)=e^{-d\rho}(1+d\rho/2).
\]
**Theorem B.** \(\mathcal L\nu_d(s)=\mathbb E F_{d,s}(\rho)\), and as probability measures on the half-line
\[
 \nu_d=\mathbb E\!\left[e^{-d\rho}\delta_0+
   \tfrac d2(e^{-d|t-\rho|}-e^{-d(t+\rho)})\,1_{t>0}\,dt\right].
\tag{4}
\]
The continuous density \(q_d\) determines the mixing measure on (0,∞) by the distribution identity \((I-d^{-2}\partial_t^2)q_d=\operatorname{Law}(\rho)|_{(0,\infty)}\). Its missing probability mass gives the atom of the mixing law at zero (alternatively use (3)). Formula (4) is the exponential-time Brownian Dirichlet resolvent on the half-line, with killed mass assigned to the atom at zero.

*Proof.* The Sine kernel is the Fourier projection onto an interval of length ρ. Its multiplicative functional \(E\prod(1-h(x))\) is the determinant of \(I-K_c\) on [0,ρ], \(K_c(x,y)=c e^{-\gamma|x-y|}\), \(c=\pi(b^2-a^2)/b,\ \gamma=2\pi b\); positive trace class, with norm ≤\(\|h\|_\infty<1\). This follows by the determinantal generating functional, convolution and Sylvester's determinant identity. Here is a direct finite-dimensional evaluation with no appeal to a ratios formula. Write \(K_c=V+UW\), where \(V(x,y)=c(e^{-\gamma(x-y)}-e^{\gamma(x-y)})1_{y<x}\), \(U(x)=ce^{\gamma x}\), \(Wg=\int_0^\rho e^{-\gamma y}g(y)dy\). The Volterra V is trace class: it is \(-2\gamma c\) times the product of the causal Hilbert–Schmidt integral operators with kernels \(e^{\gamma(x-y)}1_{y<x}\) and \(e^{-\gamma(x-y)}1_{y<x}\), respectively. It is quasinilpotent (bounded triangular kernel, factorial decay of powers) and det(I−V)=1. Consequently det(I−K_c)=1−W(I−V)^{-1}U. For the solution of \(g=Vg+U\), put \(L(x)=\int_0^x e^{-\gamma(x-y)}g(y)dy\), \(R(x)=e^{\gamma x}(1-\int_0^x e^{-\gamma y}g(y)dy)\). Then g=c(L+R) and
\[
 (L,R)'^\top=M(L,R)^\top,\quad M=\begin{pmatrix}-\gamma+c&c\\-c&\gamma-c\end{pmatrix},
 \quad(L(0),R(0))=(0,1).
\]
In particular det(I−K_c)=e^{-γρ}(e^{ρM})_{22}. Since \(M^2=(2\pi a)^2I\),
\[
 F(\rho)=e^{-2\pi b\rho}
     \left[\cosh(2\pi a\rho)+\frac{a^2+b^2}{2ab}\sinh(2\pi a\rho)\right].
\tag{5}
\]
Inserting a,b yields \(F_{d,s}\) for either order of s,d and its continuous diagonal limit. Direct Laplace integration of the displayed density in (4), split at t=ρ, gives \(F_{d,s}\); positivity, total mass and the inversion statement follow at once, the latter by the delta jump in the first derivative of \(e^{-d|t-\rho|}\). ∎

**Single positive statistic.** Choose d=1,s=3. Then \(a=1/(2\pi), b=1/\pi\), \(r_a=e^{-1/N},r_b=e^{-2/N}\), and
\[
 D_N=e^{-1}\int_0^{2\pi}
 \left|\frac{p(e^{-1/N+i\theta})}{p(e^{-2/N+i\theta})}\right|^2
  \frac{d\theta}{2\pi},\quad F(\rho)=(9e^{-\rho}-e^{-3\rho})/8 .
\tag{6}
\]
The function F is strictly decreasing on [0,∞) and strictly convex (second derivative \(9(e^{-\rho}-e^{-3\rho})/8>0\) for ρ>0). Jensen, Eρ≤1 and (5) imply \(E F(\rho)\ge F(1)\) with equality exactly for ρ=1 a.s. If *every* subsequential spectral law is a Sine-density mixture (e.g. correct Gibbs residual), then weak unit Sine convergence occurs iff \(\limsup_N D_N\le(9/e-e^{-3})/8\). The latter is a single **uncomputed native scalar**. By Parseval it is equivalent to bounding the limiting superior of \(\sum_{k>0}|[z^k]\{p(e^{-1/N}z)/p(e^{-2/N}z)\}|^2\) by \((1-e^{-2})/8\). This condition gives no unbounded pair statistics without a separate tail/UI assertion. The marked-DPP generalization and sharp stability are in the companion draft.

**Exact link to the original pair statistic, not an interchange.** On the finite disk,
\[
 \log B_{d,N}(z)=-d/2-2\sum_{k\ge1}\sinh(dk/(2N))\,
          \frac{\operatorname{Tr}U^k}{k}z^k
\]
as a germ at zero. Thus \(\partial_d b_{k,N}|_{d=0}=-N^{-1}\operatorname{Tr}U^k\) for k≥1. For the canonical compactly supported w away from zero (in fact any such bounded test),
\[
 V_N(w)=\lim_{d\downarrow0}d^{-2}\int w(t)\,d\nu_{d,N}(t)
 \quad\text{for each fixed }N.
\tag{7}
\]
Only finitely many k occur at fixed N. On the mixture side, \(d^{-2}\) times (4)'s density converges to \(E\min(t,\rho)\): the exact integrand is \(e^{-d\max(t,\rho)}\sinh(d\min(t,\rho))/d\le\min(t,\rho)\). Finite-N differentiation followed by N→∞ and N→∞ followed by d↓0 need not commute. With density one, an actual uniform interchange on w would give 8/3, and no such bound is asserted here.

## 3. Uniform stability against a nonnormal physical approximation

For **fixed** \(0<a<b\), define, for any matrix A and angular phase \(|\zeta|=1\),
\[
 h_A(\zeta)=2\pi(b-a)-\log\left|
 \det(I-r_a\zeta A)/\det(I-r_b\zeta A)\right|^2,\qquad r_c=e^{-2\pi c/N}.
\]
This section always uses positive a,b. For the weak-spectral convergence criterion (6) use d=1,s=3, so its physical statistic is the average of \(e^{-h_U}\).

**Theorem C.** Constants depend only on a,b. If \(U\) is unitary, not assumed simple, \(E=B-U,\delta=\|E\|_{\rm op}\) and \(N\delta\le\epsilon_{a,b}\), then all determinants above are nonzero and for every \(\zeta\)
\[
 |h_B(\zeta)-h_U(\zeta)|\le C_{a,b}N\delta\,h_U(\zeta).
\tag{8}
\]
Both sides h are nonnegative if \(\epsilon_{a,b}\) is sufficiently small. In particular for every finite number of centers and every choice of weights \(t_j\ge0\), without a bound even on \(\sum t_j\),
\[
 \left|e^{-\sum_j t_jh_B(\zeta_j)}-e^{-\sum_jt_jh_U(\zeta_j)}\right|
       \le C'_{a,b}N\delta.
\tag{9}
\]
The same bound holds for averages. The genuine native forward corrected primitive matrix from the cited O(N^{-2}) physical approximation (specify its SCM reference/remainder on integration, e.g. TRACE765/1144) therefore incurs O(N^{-1}) uniformly on every such nonnegative probe. This is a relative log estimate even on anomalously crowded windows, and does *not* state the raw determinant ratio, phase, or spectral statistic equals its CUE value.

*Proof.* Let \(A_t=U+tE\), \(R_c(t)=(I-r_c\zeta A_t)^{-1}\). If \(\delta<(1-r_a)/2\), the Neumann factor around the normal U has norm ≤2 and \(\|R_c(t)\|_{HS}\le 2\|R_c(0)\|_{HS}\). Since \(r_aR_a-r_bR_b=(r_a-r_b)R_aR_b\) by elementary resolvent algebra, Jacobi's formula and the trace Hölder inequality imply
\[
 |h_{A_t}'|\le 8\delta |r_a-r_b|
       \|R_a(0)\|_{HS}\|R_b(0)\|_{HS}.
\]
For \(S_j=\sin^2(\arg(\zeta\lambda_j)/2)\), \(A_j=S_j+\sinh^2(\pi a/N), B_j=S_j+\sinh^2(\pi b/N)\),
\(\|R_a(0)\|_{HS}^2=(4r_a)^{-1}\sum A_j^{-1}\) and likewise for b. Uniformly \(B_j/A_j\le C_{a,b}\). The positive exact identity \(h_U=\sum\log(B_j/A_j)\ge[\sinh^2(\pi b/N)-\sinh^2(\pi a/N)]\sum B_j^{-1}\) (use \(-\log(1-x)\ge x\)) bounds the product of HS norms by \(C_{a,b}N^2 h_U\). Now \(|r_a-r_b|\le C/N\). Integration proves (8). Weighted nonnegative sums preserve its relative error. For \(T=\sum_jt_jh_U\) and \(\epsilon=C N\delta<1/2\), the absolute exponential difference is at most \(\epsilon T e^{-(1-\epsilon)T}\le2\epsilon/e\). ∎

**Optional complete bounded hierarchy.** For the fixed pair (a,b) of (6), the joint mixed moments of all \(e^{-(G*\Xi_N)(q)}\), q rational, determine the full weak point law; the Sine target is the Fredholm determinant of \(I-\sqrt H K_{\sin}\sqrt H\), \(H(x)=1-\prod_j(1-h(x-q_j))^{n_j}\), nonnegative integer \(n_j\). The forward implication is bounded convergence with uniform intensity-tail truncation. For the converse use tightness of unit-intensity periodic configurations, compact Hausdorff moment determinacy on [0,1]^k, then a.s. continuity of \(G*\Xi\) (uniform compact tails follow from weighted integrability) and injectivity. To see the last statement, the difference \(\mu\) of two such measures has \(\int (1+x^2)^{-1}d|\mu|<\infty\). If \(G*\mu=0\), divide by \(\hat G\ne0\) on a smooth compact Fourier support disjoint from zero. Fubini with the resulting Schwartz functions is valid since \(G*|\psi|(x)\le C_\psi(1+x^2)^{-1}\). Thus \(\hat\mu\) is supported at zero, \(\mu\) is polynomial times Lebesgue measure, weighted integrability leaves only a constant, and \(\int G>0\) forces it to vanish. The positive-measure finite-weight domain is Borel in the vague space, each convolution evaluation Borel, and the Borel injective map to the product rational evaluations has Borel inverse on its image. This optional statement is an exact characterization, **not** a proof of any unevaluated native higher ratio.

**Boundary checks.** A randomly shifted rigid clock has ρ=1 and zero excess in (3) but not the Sine process. Its value in (6) is \(e^{-1}+(1-e^{-1})^2 e^{-3}/(1-e^{-4})\), strictly below F(1). A unit Poisson process has \(D=e^{-3/4}>F(1)\). A probabilistic mixture of these two can match F(1) without being Sine. Thus the single-threshold test needs the structural hypothesis (or independent higher ratio information); moment loss in the native full pair statistic remains possible.


## 5. Exact discrete half-line Green kernel for the finite Haar comparison

This comparison is about **Haar-distributed U(N)**, not the literal pin. For \(q=e^{-d/N}\) and every \(k\ge1\),
\[
 \mathbb E_{\rm CUE}|b_{0,N}(d)|^2=q^N,\qquad
 \mathbb E_{\rm CUE}|b_{k,N}(d)|^2=
 \frac{1-q}{1+q}\left(q^{|N-k|}-q^{N+k}\right).
\tag{10}
\]
This is the discrete Dirichlet Green kernel on the half-line started at site N, with killed mass \(q^N\) assigned to zero. It gives the exact comparison law at **all delays**, not an extrapolation from finite numerics.

*Proof.* Write \(A=|s-d|/(2N), B=(s+d)/(2N),v=e^{-B}\). For s≠d, the Haar eigenangle process is the circle projection onto the consecutive modes \(0,\ldots,N-1\). Its multiplicative determinant for the symbol \((\cosh A-\cos\theta)/(\cosh B-\cos\theta)\) is
\(\det(I-y K_N(v))\), \(K_N(v)_{ij}=v^{|i-j|}\), \(y=(\cosh B-\cosh A)/\sinh B\). This follows by the CUE projection kernel, equivalently integrating the joint density using the Vandermonde/Andréief identity. For \(N\ge2\), \(K_N(v)^{-1}\) equals \((1-v^2)^{-1}\) times a tridiagonal matrix with endpoint diagonal 1, interior diagonal \(1+v^2\), and off-diagonals \(-v\); \(\det K_N(v)=(1-v^2)^{N-1}\), by the elementary adjacent elimination. Hence
\[
 \det(I-y K_N(v))
 =\frac{v^N}{1-v^2}\left[U_N(\cosh A)-2v U_{N-1}(\cosh A)
                      +v^2 U_{N-2}(\cosh A)\right],
\]
where \(U_m(\cosh A)=\sinh((m+1)A)/\sinh A\). Indeed the associated tridiagonal continuant has diagonal \(2\cosh A\), endpoint reductions by v, and off-diagonals −1; expanding the two endpoint changes gives the formula. For N=1 the same expression with \(U_{-1}=0\) agrees directly with \(1-y\). Expanding the hyperbolic functions gives
\[
 e^{-NB}\left[\cosh(NA)+
     \frac{\cosh B\cosh A-1}{\sinh B\sinh A}\sinh(NA)\right]
 =
 \frac{\sinh^2(s/(2N))e^{-d}-\sinh^2(d/(2N))e^{-s}}
      {\sinh^2(s/(2N))-\sinh^2(d/(2N))}.
\]
Either side has the appropriate continuous value when s=d. With \(z=e^{-s/N}\), this is exactly
\[
 q^N+\frac{(1-q)^2 z}{1-qz}\sum_{j=0}^{N-1}q^{N-1-j}z^j .
\tag{11}
\]
But by (1)–(2) the same quantity is \(\sum_{k\ge0}z^k\mathbb E|b_{k,N}|^2\). Expand the geometric series: for \(m=\min(k,N)\), coefficient k≥1 equals
\((1-q)^2 q^{N+k-2m}(1-q^{2m})/(1-q^2)\), proving (10). The formula tends as a rescaled measure to (4) at ρ=1. It also recovers the finite Haar pair identity \(\mathbb E|\operatorname{Tr}U^k|^2=\min(k,N)\) by the coefficient derivative at d↓0 with N,k fixed. One may justify this latter differentiation directly: at fixed N,k the coefficient is a polynomial in the traces through k times analytic functions of d, bounded uniformly on the compact group for bounded d. This finite identity, Haar ratios and semiseparable Toeplitz/Fredholm techniques have established precursors; no priority is asserted. ∎


## 6. Literal matched W6 contribution and the signed native gap

One can **compute one entire contribution** to the native positive Hardy observable, not just its Haar target: use main [TRACE1208](https://github.com/ChurilovMaksim/BGS/blob/91d25a6b39052faefd2650cfec09c28cf475b730/mathematics/fixed-map/native_exact_w6_primitive_matched_determinant_ratio.md) §§1–3. For each fixed \(s>d>0\) (this restriction matters for staying strictly inside the disk in the antecedent), use its denominator variables \(A=B=e^{-(s+d)/(2N)}\) and numerator variables \(C=D=e^{-(s-d)/(2N)}\). Its actual full W6 **identical-primitive multiplicity-matched ratio sector** at these microscopic offsets is \(Z_{\rm matched}=R(1+O_{s,d}(N^{-1}))\), \(R=(1-AD)(1-BC)/[(1-AB)(1-CD)]\). Constants can depend on fixed offsets; the estimate does not include uniformity down to \(s=d\). Therefore the normalized actual matched contribution equals
\[
 e^{-d}Z_{\rm matched}
   =\frac{s^2e^{-d}}{s^2-d^2}+O_{s,d}(N^{-1}).
\]
Define \(\mathscr R_N(s,d)=\mathcal L\nu_{d,N}(s)-e^{-d}Z_{\rm matched}\) by this **difference of two well-defined quantities**; do not make an absolute-convergence claim about a termwise complementary orbit expansion near radius one. If the literal weak law tends to unit Sine, Theorems A and B require
\[
 \mathscr R_N(s,d)\longrightarrow-\frac{d^2e^{-s}}{s^2-d^2}.
\]
Thus for \(s=3,d=1\), the actual missing contribution is \(-e^{-3}/8\), not zero. Under the extra verified weak-limit class premise in Theorem B or the marked-multiplier theorem, even the one-sided upper threshold \(\limsup\mathscr R_N(3,1)\le-e^{-3}/8\) selects full weak unit Sine. There is no existing estimate of this actual remaining contribution here. The finite Haar reference and its difference from the matched rational kernel are already present abstractly at the Riemann–Siegel seam in TRACE1208 §3; **do not claim their mere algebraic difference as new**. The implication for a one-sided bounded positive observable selecting the entire weak law and for the delay measure uses the present analysis. It never projects an actual microscopic matched error through the uncontrolled half-degree seam.

