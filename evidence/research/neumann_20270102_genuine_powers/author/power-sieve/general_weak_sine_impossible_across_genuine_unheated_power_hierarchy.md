# Weak Sine₂ is incompatible with a finite family of genuine powers of any one spectrum

Let \(U\) be **any** \(N\)-dimensional unitary, multiplicities allowed, and use only one uniform observation origin for each law. There is an explicit fixed list of positive integers \(k\le 4096^2\), explicit bounded continuous local tests (one per \(k\) and a tail test at \(k=1\)), and \(\varepsilon>0\) independent of \(N,U\), such that
\[
  \max_{\text{listed tests }(k,H)}
   \left|\mathbb E H(\xi^X_{U^k})-\mathbb E H(\mathrm{Sine}_2)\right|
       \ \ge\ \varepsilon.                                                     \tag{1}
\]
This holds at **every dimension**, also for random \(U\) independent of the observing origin after averaging. In particular on no subsequence of the original fixed-strength \(U_{41^n}=\exp(i10^{-80}41^n A_{41^n})M_{41^n}\) can **all** these unmarked, unheated genuine iterates have weak unit Sine₂ limits. If the original \(k=1\) weak limit is Sine₂, some fixed \(k>1\) and fixed test must then fail along an infinite subsequence. There is no identification of \(k=1\) as the failing member, no need to change the dynamics or choose a boundary condition, and no implication for the value \(8/3\) of its distinguished canonical tent. Non-independent couplings between the original remote windows, and even rare prelimit crowds carrying unbounded second moments, are fully allowed.

## 1. Cyclic origin lanes, without independence

Unfold the original angles \(x_a\) on the length-\(N\) circle and periodize them on the line. Set \(B=4096,\ P=\mathrm{lcm}(1,\ldots,B)\), \(b_d=\mu(d)\) for \(1\le d\le B\), where \(\mu\) is the arithmetic Möbius function; \(S=\sum_d|b_d|=2491\). The tested powers are all \(k=\mathrm{lcm}(d,e)\) with \(b_db_e\ne0\), thus \(k\mid P,\ k\le B^2\); the bound on the number of powers, not the huge auxiliary lane count \(P\), is at most \(B^2\). For a single \(X\) uniform modulo \(N\), let
\[
 \xi_j=\sum_{a,r\in\mathbb Z\ {\rm(periods)}}\delta_{x_a-X-jN/P+rN},
                 \qquad j\in\mathbb Z/P\mathbb Z,
\]
where the label \(a\) ranges once over the \(N\) eigenangles and only \(r\) ranges over integers. For \(l\mid P\), define \(\eta_{l,j}\) by pushing \(\sum_{h<l}\xi_{j+hP/l}\), \(h=0,\ldots,l-1\), forward by the dilation \(y\mapsto ly\). This is **exactly** the line-periodized spectrum of \(U^l\) seen at the uniform origin \(l(X+jN/P)\bmod N\): for each original label the periods after dilation are \((lr-h)N\), all integer periods exactly once. No coprimality with \(N\), assumption about disjoint eigenvalues, or limit approximation enters. In particular the \(P\) lanes are not independent samples.

On cyclic vectors put \(Q_d z_j=d^{-1}\sum_{h<d}z_{j+hP/d}\), with normalized counting inner product. These are commuting self-adjoint orthogonal projections and \(Q_dQ_e=Q_{\mathrm{lcm}(d,e)}\): subgroup sums are uniform on the generated subgroup, each point having \(\gcd(d,e)\) presentations. For \(f\in C_c(\mathbb R;\mathbb C)\) of integral zero put \(Z_j=\langle f,\xi_j\rangle\), \(Y_{l,j}=Q_l Z_j=l^{-1}\langle f(\cdot/l),\eta_{l,j}\rangle\). Exactly, for every realization,
\[
 0\le \left\|\sum_{d\le B}b_d Q_d Z\right\|^2
       =\sum_{d,e} b_db_e\,P^{-1}\sum_j |Y_{\mathrm{lcm}(d,e),j}|^2 .        \tag{2}
\]
This identity also holds multiplied by a common nonnegative event indicator. Replacing the cyclic lanes by independent samples is neither assumed nor in general legitimate.

For unit-intensity Sine₂ the centered linear statistic has variance
\(\int|\widehat f(u)|^2 s(u)\,du,\ s(u)=\min(|u|,1)\), with Fourier convention \(e^{-2\pi iux}\). This follows from diagonal intensity one, factorial pair density \(1-(\sin(\pi y)/(\pi y))^2\) and the triangular Fourier transform of squared sinc. Hence the *individual* Sine reference variance for \(Y_{l,j}\) is \(\int |\widehat f(u)|^2 l^{-1}s(u/l)\,du\). The full hypothetical reference value in (2) is therefore \(\int|\widehat f(u)|^2 D_B(u)\,du\), with
\[
 D_B(u)=\sum_{d,e\le B}\frac{\mu(d)\mu(e)}{\mathrm{lcm}(d,e)}
                               s(u/\mathrm{lcm}(d,e)).                         \tag{3}
\]
We will show it is strictly negative. This is a general necessary compatibility test on weak limits with finite count moments: the corresponding projected second moments must be positive as a quadratic form in **arbitrary** divisor coefficients when all the true power processes converge to their proposed laws. In that qualitative argument take a joint subsequential limit of the finitely many tight origin lanes; finite superposition, dilation and compact tests commute with vague convergence. In the limit each proposed marginal has finite required moments, so (2) applies there. This does not pass unbounded moments through weak prelimit convergence. Below the stronger finite bounded separation is proved directly.

## 2. A rational obstruction to the joint sine ramp

Write \(J_2(g)=g^2\prod_{p\mid g}(1-p^{-2})\), so \(\sum_{g|r} J_2(g)=r^2\). Put \(R_B=\sum_{g\le B}J_2(g)(\sum_{g\mid d,\ d\le B}\mu(d)/d^2)^2\); this equals \(\sum_{d,e\le B}\mu(d)\mu(e)/\mathrm{lcm}(d,e)^2\) by that divisor identity. For integers \(1\le t\le B\) the exact reduction is
\[
 D_B(t)=tR_B+\sum_{a<t}\mu(a)(a-t)/a^2.                                     \tag{4}
\]
Indeed when \(\mathrm{lcm}(d,e)=a<t\) all its divisors are within the cutoff, and \(\sum_{\mathrm{lcm}(d,e)=a}\mu(d)\mu(e)=\mu(a)\): the sum over \(a\mid r\) on each side is \((\sum_{d\mid r}\mu(d))^2=\mathbf1_{r=1}\). At \(t=19\) the second term is \(-1505498101301/130310230050\), and \(0.60800792585<R_B<0.60800792587\). In particular
\[
 -0.001034< D_B(19)<-0.001033<-1/1000 .                                      \tag{5}
\]
For reproducibility the outward interval for \(R_B\) can be checked without any transcendental evaluation or pair-level sampling: start \(J_2(g)=g^2\), for each prime \(p\le B\) multiply entries at multiples of \(p\) by \((p^2-1)/p^2\); set \(q_d=\mu(d)(P/d)^2\). Then \(P^4 R_B=\sum_{g=1}^B J_2(g)(\sum_{g\mid d}q_d)^2\) is one nonnegative integer sum. The exact numerical gate replays its rational endpoints. For orientation only the infinite-cutoff expression would replace \(R_B\) by \(6/\pi^2\); (5) uses **only** the finite integer identity.

The slope of \(D_B\) is bounded by \(\sum_{d,e}1/\mathrm{lcm}(d,e)^2<8\), since grouping \(d=ga,e=gb\), \(g=\gcd(d,e)\), bounds the sum by \(\zeta(2)^3<8\) even after dropping \(\gcd(a,b)=1\). Take the **one fixed compactly supported** wave
\[
 L=10^6,\quad f(y)=\sqrt{3/(2L)}(1-|y|/L)_+ e^{2\pi i19y}.
\]
It has \(\int f=0\) because \(19L\) is a nonzero integer, \(\int|f|^2=1\), and \(\int |u-19||\widehat f(u)|^2du\le3/L\). For the last bound, the transform of the tent is \(L\,\mathrm{sinc}^2(\pi L(u-19))\) before the normalization, with \(\mathrm{sinc}(x)=\sin(x)/x\). Split the absolute first moment of its fourth-power envelope at \(|L(u-19)|=1\), using \(\min(1,|L(u-19)|^{-4})\). Thus (3) tested by this physical-space compact wave is \(<-\delta\) with \(\delta=9/10000\).

## 3. Bounded finite tests: eliminating invisible exceptional crowds

Put \(h(y)=(1-|y|/L)_+\), \(K=15(1+2L)^4\),
\[
 M=\left\lceil\sqrt{2S^2 K(1+16P)/\delta}\right\rceil,\qquad
 \varepsilon=\delta/[2S^2(1+P)M^2].
\]
The bounded continuous test to use on the \(l\)-th power is
\[
 H_l(\eta)=\min\{1,\ |l^{-1}\langle f(\cdot/l),\eta\rangle|^2/M^2\};
\]
on the original include also \(H_0(\eta)=\min\{1,(2\langle h,\eta\rangle/M-1)_+\}\), where the subscript zero names a tail test, not a zeroth power. Supports \([-lL,lL]\) are fixed independent of dimension. For Sine₂ the count \(C\) on an interval of length \(v\) has \(\mathbb E C^4\le15(1+v)^4\), by the order-\(j\) factorial bounds \(v^j\) through \(j=4\), as the unit-diagonal projection Gram determinants are at most one. Since \(|f|\le h\), for every \(l\ge1\) the reference fourth moment of \(l^{-1}\langle f(\cdot/l),\eta\rangle\) is at most \(K\). Consequently the difference of its reference second moment and \(M^2\mathbb E_{\rm sine}H_l\) is at most \(K/M^2\), and \(\mathbb E_{\rm sine}H_0\le16K/M^4\).

Let \(A\) be the single cyclically invariant event that \(\langle h,\xi_j\rangle\le M\) on **every** actual lane. On \(A\), \(|Y_{l,j}|\le M\) for every \(l,j\). Without any independence, \(\Pr(A^c)\le P\,\mathbb E H_0(\xi_0)\). Multiply (2) by \(1_A\); each restricted summand differs from its *unrestricted capped* expectation by at most \(M^2\Pr(A^c)\) after the normalized lane average. Write \(E\) for the largest absolute discrepancy of the listed bounded tests against Sine₂. The uncapped Sine reference of (2) is \(<-\delta\), so these estimates and \(\sum_{d,e}|b_db_e|=S^2\) give
\[
 0\le-\delta+S^2\{K(1+16P)/M^2+(1+P)M^2 E\}.
\]
This is (1). In particular prelimit second count moments may diverge; neither paired Sine nor uniform integrability of any finite-array count is a hidden premise.

**Prior and physical boundary.** Rains, [*Images of eigenvalue distributions under power maps*, Theorem 1.3](https://arxiv.org/abs/math/0008079), gives the precise law for powers of an **input Haar unitary** as a union of independent smaller circular unitary spectra. The native source 0931de62 (inherited compatible Bloch return grid) proves superposition/Poisson limits by a separately proved comparison of the *whole sampled spectrum* to Haar. Neither hypothesis holds for a single deterministic cold spectrum known only via its local marginals. Formula (2) uses the exact same-origin geometry instead of a Haar or independent-window assumption. For the actual Haar hierarchy the correctly powered structure functions are \(s_l(v)=\min(l|v|,1)\); the hypothetical kernel in (3) then becomes \(\min(|u|,1)/\mathrm{lcm}(d,e)\), which **is** positive semidefinite by subgroup projections or the usual divisibility indicator Gram. A Poisson local law for all powers is likewise compatible (iid uniform phases already have iid uniform marginals after each power). No assertion that this is a first theorem in the literature; no physical assumption here makes an unknown remote joining independent. A family of exact iterates carries a common time-root symmetry. The conclusion is a real obstruction to unrestricted simultaneous Sine₂ across time samplings, not an obstruction to BGS for a single desymmetrized, primitive physical map.
