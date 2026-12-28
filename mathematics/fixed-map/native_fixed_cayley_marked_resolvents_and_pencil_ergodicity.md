# The literal Cayley pencil: two-sided marked resolvents, spectral transport and a sharp rank barrier

**Registry:** BGS-TRACE-2028. Scoped mathematical and finite verification; integrated exact-head checks remain required.

## 1. Actual frozen matrices and results

Use the zero-characteristic odd-dimensional family with \(K=\exp(iN\tau A_N)\), \(U=KM\), \(M=M_N\), \(\tau=10^{-80}\). There is **no** phase average or passive random-unitary replacement. Write \(\operatorname{tr}_N=\operatorname{Tr}/N\), let \(\phi\) denote the angle of \(M\), and set
\[
 d_\theta(\phi)=\tan((\theta-\phi)/2),\quad D_\theta=d_\theta(\arg M),
 \quad X=i(I-K)(I+K)^{-1}=\tan(N\tau A_N/2),\quad H_\theta=D_\theta-X .
\]
Cuts are admissible: \(-e^{i\theta}\notin\operatorname{spec}(M)\). The kick chart is finite: the native entries and eigenvalues of \(A_N\) are algebraic, whereas \((2j+1)\pi\) is transcendental and \(N\tau\) is rational. The exact Cayley identity of TRACE-1994 (6) relates nullities of \(H_\theta\) to actual eigenangles of \(U\); that algebraic identity needs only invertibility of the outside factors, not small tangent. We estimate the **actual Hermitian pencil**, not the individual crossing spacings.

Write \(F=f(\arg M), G=g(\arg M)\), where \(f,g\) are fixed bounded circle functions, continuous except possibly at finitely many points. Angle brackets mean the normalized integral \(d\phi/(2\pi)\), not a quantum expectation. For \(z,w\) in the upper half-plane and two possibly different cuts \(\theta,\vartheta\), set
\[
 a=(d_\theta-z-i)^{-1},\quad b=(d_\vartheta-w-i)^{-1},\qquad
 T=1+2ia,\quad S=1+2ib,\qquad
 R=(H_\theta-z)^{-1},\quad R'=(H_\vartheta-w)^{-1}.
\]
Every limit below is additive \(o(1)\), uniform over the admissible cuts, including sequences approaching a pole arbitrarily fast. A required extra cut condition for the weighted pencil is stated at its definition. The imaginary parts of \(z,w\) are **fixed** in the \(N\)-limit.

**One- and two-resolvent law.** On the actual matrices,
\[
\begin{aligned}
 \operatorname{tr}_N(FR)&=\langle f a\rangle+o(1),\\
 \operatorname{tr}_N(FRGR')&=\langle f g a b\rangle+o(1),\\
 \operatorname{tr}_N(FRG(R')^*)&=
 \langle f g a\bar b\rangle+
 \frac{4\langle f a\bar b\rangle\langle g a\bar b\rangle}
      {1-\langle T\bar S\rangle}+o(1).
\end{aligned}
\]
The term on the second line cannot simply be conjugated to get the third. The opposite-half-plane correction is generally nonzero. No input local law or resolvent self-consistency conjecture is used.

**Energy-resolved quantum ergodicity of the pencil.** For any fixed compact real interval \(J\), every orthonormal eigenbasis \(H_\theta\psi_j=E_j\psi_j\), and \(h_{\theta,E}=(1+(d_\theta-E)^2)^{-1}\), define
\(p_f(\theta,E)=\langle f h_{\theta,E}\rangle/\langle h_{\theta,E}\rangle\). Then
\[
  \frac1N\sum_{E_j\in J}
  |\langle\psi_j,F\psi_j\rangle-p_f(\theta,E_j)|^2\longrightarrow0 .
\]
Thus almost all pencil eigenvectors at macroscopic energies have a *nonflat* bare-angle profile. At zero its density is \(2\cos^2((\theta-\phi)/2)\). This averaged theorem does **not** condition on an individual exact zero or on a prespecified microscopic energy window; it does not assert QUE or a local spectral law of \(U\).

**Macroscopic sign compensation and the exact exceptional-rank law.** Put \(P=\mathbf1_{D_\theta<0}, Q=\mathbf1_{H_\theta<0}\). Then
\[
 \operatorname{tr}_N P(I-Q)\longrightarrow\tfrac18,\qquad
 \operatorname{tr}_N(I-P)Q\longrightarrow\tfrac18.
\]
Thus both unsigned cross-projection overlaps are extensive; their difference is only \(o(N)\) in ordinary trace, with no claimed order-one count estimate. They are overlaps of spectral subspaces, not a labeling of individual crossings. If also \(e^{i\theta}\notin\operatorname{spec}(M)\), set \(B_\theta=|D_\theta|^{-1/2}X|D_\theta|^{-1/2}\). Its empirical eigenvalue law converges to the *classical* ratio \(C_1/|C_2|\) for two independent standard Cauchy variables. Independence here describes a scalar distribution, not the physical matrices. In particular \(\#\{s_j(B_\theta)\ge1\}=N/2+o(N)\), uniformly even on the actual neighboring-tooth cut families of TRACE-1994. For \(r_N/N\to\rho\in(0,1)\), the best rank-\(r_N\) operator-norm residual tends to the \((1-\rho)\)-quantile of \(|C_1/C_2|\). This is \(1\) at \(\rho=1/2\), strictly larger than \(1\) below that rank fraction, and diverges for \(r_N=o(N)\). Hence the small-coupling rank-plus-small-norm device does not extend to literal fixed coupling by deleting a vanishing fraction of directions. This is a sharp statement for *this weighted pencil*, not a no-go theorem for signed methods.

## 2. Oriented Schur expansion and its exact free-word contraction

The sole analytic input concerning these matrices is TRACE-993: the actual \(K,M\) have, on all fixed words, the regular normalized trace of the two generators of the free group. This holds for literal \(\tau\), not by extrapolating a perturbative estimate. More generally the same conclusions hold for every deterministic pair of unitaries with this moment law and finite charts; in particular the subpower shrinking regime of the jet theorem gives the same conclusions when the kick chart is admissible. We use no strong freeness.

First replace \(D_\theta\) by a bounded real function \(D\) of \(\arg M\), and write \(a_N=(D-z-i)^{-1}, T_N=I+2i a_N\). Here \(\|T_N\|\le r<1\) for \(z\) fixed in the upper half-plane and a fixed bound on \(D\), since for each real \(v\)
\[
 \left|\frac{v-z+i}{v-z-i}\right|^2=1-\frac{4\Im z}{|v-z-i|^2}.
\]
Using \(X=i(I-K)(I+K)^{-1}\), exact multiplication on the right, with no commuting of \(K\) past a bare function, gives
\[
 R=(I+K)(I+T_N K)^{-1}a_N
   =a_N-2i\sum_{n\ge1}(-1)^{n-1}
         a_N K(T_N K)^{n-1}a_N .
\]
The series converges geometrically in operator norm for the bounded chart, uniformly in \(N\); likewise for the possibly different bounded second chart. With a fixed polynomial cutoff every term is a mixed-word trace with bounded bare functions. One may replace bounded piecewise continuous functions of the bare angle by finite Laurent polynomials of uniformly bounded sup norm and arbitrarily small limiting \(L^2\) error: use continuous approximation outside small neighborhoods of the discontinuities and trigonometric approximation. The bare marginal is Haar by TRACE-993, so normalized HS Cauchy controls each error in a fixed product. Consequently the limiting trace is precisely the free-group trace with bare functions on the circle. Equivalently one can work in the canonical tracial representation of \(F(q,m)\), where \(q\) and \(m\) denote the kick and cat unitaries, respectively.

Any term with unequal numbers of \(q,q^{-1}\) has zero free trace since the total exponent of \(q\) cannot cancel. In particular only the constant terms survive for the first two (upper/upper) formulas. In the upper/lower formula, nonconstant terms must have equally many positive letters on the first leg and negative letters on the second. For \(n\ge1\) the trace for such equal legs, *without* the scalar coefficient \(4\), is
\[
       \langle f a\bar b\rangle\,\langle g a\bar b\rangle
                       \langle T\bar S\rangle^{n-1}.
\]
Here is a direct proof. Expand the bare functions into Laurent monomials in \(m\). Reading the positive and negative \(q\)-legs together conjugates the central bare factor \(a g\bar b\) to height \(n\) (the subalgebra generated by \(q^n m q^{-n}\)); the layers of ascent and descent at height \(j<n\) carry bare functions \(T\) and \(\bar S\), and the outside bare factor is \(f a\bar b\) by cyclicity. Distinct integral heights give freely independent infinite cyclic subgroups: a product of alternating nonzero powers with consecutive distinct heights reduces to a word with the intervening nonzero \(q\)-powers and cannot be the identity. More concretely, the exponent of \(m\) at the unique innermost maximum height must be zero for a fully reduced identity; after this cancellation the merged left and right \(m\)-powers at the next height must sum to zero. Repeat outward, including height zero. Averaging monomial coefficients per layer gives exactly the factors displayed. This contraction does not match arbitrary permutations of the legs or presume classical independence. Restoring coefficients and summing the geometric series gives the claimed extra term. In particular for identical legs \(1-\langle |T|^2\rangle=4\Im z\langle |a|^2\rangle\); setting both marks to one recovers the resolvent Ward identity rather than a factorized two-point estimate.

## 3. Poles, moving cuts and one-marked spectral measures

For the unbounded bare tangent clip \(d_\theta\) to \([-L,L]\). The difference from \(D_\theta\) has rank at most the bare occupancy of \(\{|d_\theta|>L\}\). Divided by \(N\) this is \(O(1/L)+o_N(1)\) uniformly in \(\theta\): the bare angles converge to the continuous uniform law, which gives uniform convergence for arcs by a finite arc partition. A resolvent difference for such a rank perturbation has rank no larger and norm at most \(2/\Im z\), independently of the size of \(X\) or any closeness to a pole. In marked normalized products, telescope one bounded factor at a time; the error tends to zero as \(L\to\infty\) after \(N\). For each clipped chart, compactness permits convergent subsequences of cuts. The angle functions and any cut-dependent arc indicators converge in limiting \(L^2\) under \(M\), by uniform convergence away from arbitrarily small neighborhoods of the finitely many limiting discontinuities and the same arc bound. This proves uniformity by subsequences. For fixed charts the right sides pass to the unbounded limit by dominated convergence. The denominator cannot vanish: \(\langle |T|^2\rangle,\langle|S|^2\rangle<1\) by the displayed identity, uniformly in angles for fixed \(z,w\) by rotation invariance. Cauchy bounds \(|\langle T\bar S\rangle|<1\).

The first formula identifies the limiting joint one-marked spectral measure: conditional on bare angle \(\phi\), the real spectral variable has density
\[
        \frac{1}{\pi[1+(E-d_\theta(\phi))^2]}\,dE .
\]
Indeed its resolvent under the convention \((E-z)^{-1}\) is \((d_\theta-z-i)^{-1}\) for \(\Im z>0\), by direct contour integration or the elementary Poisson transform. For nonnegative \(f\), the trace of \(F\) times each spectral projection defines a positive measure; its full mass and the candidate mass both tend to \(\langle f\rangle\). Ordinary Stieltjes uniqueness (or test by Poisson kernels, then approximate compactly supported continuous functions) implies weak convergence with no mass lost at infinity. Linear combinations give other marks. The unmarked marginal is Cauchy of scale two since \(d_\theta\) itself has a standard Cauchy law. On the half-arc \(P=1\), write \(x=(\theta-\phi)\bmod 2\pi\) in \((-\pi,0)\), so the conditional nonnegative spectral probability is \(1/2+x/(2\pi)\). Its circle integral is \(1/8\); the complementary half gives the other \(1/8\) by symmetry. Boundaries carry no limiting mass.

More generally the same one-mark result holds with the real bare symbol \(s|d_\theta|\), \(s\in\mathbb R\), by identical clipping. By Sylvester inertia under the positive congruence with \(|D_\theta|^{1/2}\), the number of eigenvalues \(B_\theta>s\) equals the strictly negative inertia of \(s|D_\theta|-X\). Dividing by \(N\), its limit is therefore
\[
   \left\langle \tfrac12-\pi^{-1}\arctan(s|d_\theta|)\right\rangle
     =\Pr(C_1>s|C_2|)=\Pr(C_1/|C_2|>s).
\]
The limiting distribution is continuous with positive mass on every nonempty open interval. Pointwise tail convergence gives weak convergence; the same conclusions for moving cuts follow by the proved subsequence argument. At \(s=1\), exchangeability of \(|C_1|,|C_2|\) and symmetry give positive tail \(1/4\) and, by symmetry, negative tail \(1/4\). Finally the operator-norm error after the best rank-\(r\) correction is the \((r+1)\)-st decreasing singular value, by spectral truncation and the min--max principle. Continuous strictly increasing quantiles give the stated residual, and for \(r=o(N)\) compare with each arbitrarily large fixed threshold, whose limiting tail is still positive.

## 4. Eigenvector variance from the opposite-half-plane term

It suffices to prove the assertion for real bounded \(f\), by splitting real and imaginary parts. For \(E\) in the fixed interval \(J'\) obtained by enlarging \(J\) by one on each end, let \(B_E=F-p_f(\theta,E)I\) with real symbol \(b_E=f-p_f(\theta,E)\); write \(R_E=(H_\theta-E-i\eta)^{-1}\) and \(h_\eta=[(d_\theta-E)^2+(1+\eta)^2]^{-1}\). The functions \(p_f\) are uniformly bounded and Lipschitz in \(E\) on this compact set, uniformly in \(\theta\), by differentiation under the integral and the positive lower bound on \(\langle h_{\theta,E}\rangle\) there. Positivity and the upper/upper, upper/lower formulas yield
\[
 \limsup_N \eta\,\operatorname{tr}_N
  (B_E\,\Im R_E\,B_E\,\Im R_E)
 \ \le C_f\eta
   +\limsup_N\frac{\langle b_E h_\eta\rangle^2}
                      {2\langle h_\eta\rangle}.
\]
More precisely the upper/lower term enters with coefficient \(1/2\), and one subtracts half the real part of the upper/upper term: expand \(\Im R=(R-R^*)/(2i)\) and use cyclicity and \(B_E^*=B_E\). The ladder denominator for identical legs is \(4\eta\langle h_\eta\rangle\). The remaining two one-integral terms are bounded before multiplication by \(\eta\) since \(|a|\le1\). For a sequence of cuts one may first extract \(\theta_N\to\theta\); all scalar right sides converge at fixed \(E,\eta\). As \(\eta\downarrow0\), \(\langle b_E h_{\theta,E}\rangle=0\) by definition, so the right side tends uniformly to zero on \(J'\). At fixed \(\eta\), the quantum integrands in \(E\) are bounded independently of \(N\) by \(C_f/\eta\) after multiplication by \(\eta\). Hence first taking \(N\to\infty\), then \(\eta\downarrow0\), the integral of the left side over \(J'\) tends to zero.

In the eigenbasis of \(H_\theta\) the trace before integration is a nonnegative sum of squared matrix elements of \(B_E\) weighted by the two positive Poisson factors. Keep the diagonal and, for \(E_j\in J\), integrate only on \([E_j-\eta,E_j+\eta]\). There its diagonal weight after the factor \(\eta\) is \(\eta^3[(E_j-E)^2+\eta^2]^{-2}\ge1/(4\eta)\). Writing \(v_j=\langle\psi_j,F\psi_j\rangle\), the uniform Lipschitz bound gives \(|v_j-p_f(\theta,E)|^2\ge |v_j-p_f(\theta,E_j)|^2/2-C_{J,f}\eta^2\). The integrated trace is at least one quarter of the desired normalized diagonal variance minus \(O_{J,f}(\eta^2)\). The preceding vanishing, positivity and compactness prove the assertion uniformly in cuts and in choices of basis, including degeneracies. At \(E=0\), \(h_{\theta,0}=\cos^2((\theta-\phi)/2)\) has mean \(1/2\), proving the advertised profile.

**Boundary and dependencies.** TRACE-993 supplies actual literal fixed-word freeness; TRACE-1994 supplies only the exact pencil identity and the rank-transfer context. Single-point Cauchy stability and analytic same-sign substitutions are standard ideas (compare the auxiliary independent-phase Lloyd calculation in the maintained trace-bridge note); the present proof directly derives the two-sided formula from native word traces. Finite tests cover the Schur identity, opposite-leg contraction, inertia and elementary probability constants. Lean scope is finite algebraic kernels only. The limits here are global, then regularization goes to zero; no rate uniform in microscopic imaginary part is established, and neither a Cauchy marginal nor pencil eigenvector ergodicity implies Sine-two spacing.
