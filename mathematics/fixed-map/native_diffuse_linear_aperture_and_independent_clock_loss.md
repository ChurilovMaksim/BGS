# Uniform projected-charge small-ball bounds on native diffuse fibres, and actual independent-clock aperture loss

**Companion to BGS-TRACE-1882.** Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Prospective second-wave companion to TRACE1882.** Retain the literal native map and \(\mu=h_*m\), \(H_0=\log(3+2\sqrt2)\), \(\Delta=\operatorname{osc}\psi\) for the actual Gibbs potential from TRACE1819. Put \(\eta=4\Delta/H_0<10^{-68}\) at \(\tau=10^{-80}\). Let \(\Xi_{k,r}\) be the canonical relatively independent equal-sum joining defined in the preceding relative-weak-mixing proof, where \(k,r\ge2\) are fixed finite integers. All constants may depend on the fixed native map, but the fibre exponent loss \(\eta\) does not grow with \(k\) or \(r\).

## 1. Uniform small-ball readouts of every nontrivial scalar observation

Let \(a=1\) or \(a=2\) be the target dimension and let \(A_{ji}\) be integral \(a\times2\) matrices, \(1\le j\le r,1\le i\le k\), of norm \(\le R\) with \(R\ge1\). On the equal-sum graph define the observation \(D(\mathbf y)=\sum_{j,i}A_{ji} y_{ji}\in\mathbb T^a\). Suppose either

* some within-shore difference \(A_{ju}-A_{jv}\) has rational rank \(a\), or
* each shore has a common \(A_{ji}=B_j\), and \(\sum_j B_j\) has rank \(a\).

Then uniformly for every \(t\in\mathbb T^a\), \(0<\epsilon<1/2\),
\[
 \Xi_{k,r}\{d(D(\mathbf y),t)\le\epsilon\}
       \le C\,\epsilon^{a-\eta}(1+R)^\eta.                               \tag{1}
\]
If needed truncate this upper bound by one. For \(a=1\), one of the alternatives holds for *every* scalar integer observation nonconstant on the equal-sum torus: if every within-shore coefficient difference is zero, the only observable remaining is \((\sum_jB_j)s\). Thus every proper fixed rational affine subtorus of the equal-sum graph has zero \(\Xi_{k,r}\)-mass, for every fixed \(k,r\), not merely at two copies. This applies to every invariant regular diffuse joining from the preceding proof because it must equal \(\Xi_{k,r}\). It does not exclude singular joining parts or assert Haar measure of their supports. Nor does it assert that arbitrary real-coordinate observations with growing coefficients enjoy the same estimate.

**Proof.** From TRACE1819, for the two-copy additive conditional law \(\kappa^{(2)}_s\), its projection to either single free coordinate satisfies
\[
  \kappa^{(2)}_s\{x:\ d(y_1,x_0)\le r'\}\le C(r')^{2-\eta}
\]
for \((\mu*\mu)\)-almost every \(s\), simultaneously all centers \(x_0\) and positive \(r'\). The constant is uniform in \(s\), crucial here. Also \(\mu(B(x_0,r'))\le C (r')^{2-\eta}\) uniformly: its two-sided Gibbs box bound gives exponent \(2(H_0-\Delta)/H_0\) since \(P(\psi)-\sup\psi\ge H_0-\Delta\) by using Haar in the pressure variational principle. Adapted Gibbs boxes of size comparable to \(r'\) cover a ball with bounded multiplicity, so the weaker exponent stated follows.

For any probability \(\omega\) on \(\mathbb T^2\) with the uniform exponent \(2-\eta\), and any integer \(a\times2\) matrix \(B\) of rank \(a\), a direct mesh count gives
\[
  \omega\{d(Bx,t)\le\epsilon\}\le C'\epsilon^{a-\eta}(1+\|B\|)^\eta.       \tag{2}
\]
Indeed partition \(\mathbb T^2\) into cells of a common side comparable to \(\rho=\epsilon/[C_0(1+\|B\|)]\). Every cell that intersects the pulled-back ball is contained in the inverse image of a ball of radius \(2\epsilon\) by the Lipschitz bound, and has Haar mass comparable to \(\rho^2\). The rank-\(a\) toral homomorphism sends Haar exactly to Haar (surjective, by rank), so the inverse image has Haar mass \(O(\epsilon^a)\), irrespective of degree, orientation and center. At most \(C\epsilon^a/\rho^2\) cells occur. Each has \(\omega\)-mass \(O(\rho^{2-\eta})\); this proves (2). The bound remains valid for \(\epsilon\) near the torus diameter by increasing constants.

In the first case of the theorem, condition on the common sum \(s\), all other shores, and all sites in this shore except \(u,v\). Under \(\Xi_{k,r}\) the selected shore is exactly \(\mu^k\) marginally, and the other shores are conditionally independent given \(s\). By Fubini, the remaining pair's conditional law is exactly \(\kappa^{(2)}_{s-\sum_{i\ne u,v}y_{ji}}\); the displayed conditional-sum value has marginal \(\mu*\mu\). This verifies that its exceptional set in the known Frostman theorem is null even under the full joint conditioning. Substituting \(y_{jv}=s-\sum_{i\ne v}y_{ji}\) into \(D\) gives \((A_{ju}-A_{jv})y_{ju}\) plus a known translation. Apply (2), and integrate. In the second case \(D=(\sum_j B_j)s\). Since \(s\) has law \(\mu^{*k}\), condition on all but one of the \(k\) independent native inputs and apply (2) to that \(\mu\) coordinate. The coefficient norm is \(\le rR\), absorbed at fixed \(r\). No estimate of arbitrary conditional correlation has been inferred from its mere entropy.

## 2. All noncommon clocks, all charge centers

For \(r=2\) use the signed difference after independent incoming and outgoing clock dates \(\mathbf n=(n_1,\ldots,n_k;m_1,\ldots,m_k)\):
\[
 D_{\mathbf n}=\sum_i L^{n_i} y_{1i}-\sum_i L^{m_i}y_{2i}.
\]
If any two dates in the same shore differ, the corresponding difference of powers is nonsingular, since \(L\) is hyperbolic, no eigenvalue of any nonzero power is one and \(L^n-L^m=L^m(L^{n-m}-I)\). If all dates in each shore are constant but the two constants differ, the total coefficient on \(s\) is again such a nonsingular difference. Therefore every tuple not consisting of one common date satisfies, uniformly in the chosen center \(t\in\mathbb T^2\),
\[
 \Xi_{k,2}\{d(D_{\mathbf n},t)\le\epsilon\}
   \le C\,\epsilon^{2-\eta}\lambda^{\eta T},
       \quad T=\max_i(|n_i|,|m_i|).                                     \tag{3}
\]
Here \(\|L^n\|\le C\lambda^{|n|}\), giving the explicit height dependence. In particular with any fixed \(s_0>0\), \(\epsilon=N^{-s_0}\) and \(T=c\log N\), the bound is \(O(N^{-s_0(2-\eta)+c\eta\log\lambda})\), a genuine inverse power for all sufficiently small \(c\); at the actual tiny pin it allows much larger classical logarithmic windows than are needed for physical Egorov. The support at a common date, by contrast, is exactly the zero total charge. For scalar integer characters (1) similarly gives a uniform arbitrarily-centered phase-arc exclusion, not just absence of one exact zero charge.

The qualitative conditionally atomless separation for fixed dates in TRACE1812 §5 used finite-cover pullback of a point. Formula (3) strengthens it to full uniformly translated shrinking balls, arbitrary fixed copy degree and logarithmic date growth, with a height loss only in the extremely small Gibbs deficit exponent.

## 3. Actual physical nonpair logarithmic packets lose every nonlinear charge aperture after independent dating

This paragraph is a quantum transfer for the actual two-copy filtered construction of TRACE1817, not a claim for arbitrary near-vectors. Let \(\Pi\) be the Haar pair projection, \(P\) the literal broad two-copy mask, \(Q=\operatorname{Ad}(U_N\otimes U_N)\), and let \(H_N=\lfloor c\log N\rfloor\) be the actual log packet corridor of TRACE1817, decreasing \(c>0\) if needed. Use its four-factor product packet ensemble \(\Psi_0(z)\), \(z\sim\nu=(h^{-1})_*^{\times4}\Xi_{2,2}\), its filter \(\Lambda_N=\int |F_{H_N}\Psi_0(z)\rangle\langle F_{H_N}\Psi_0(z)|\,d\nu(z)\), where \(F_{H_N}=\sum_{j=0}^{H_N-1}a_j Q^j\) and \(\sum a_j^2=1\) with the usual real coefficients (or squared moduli for the phase-modulated variant). Its positive covariance has trace \(1+o(1)\), norm \(\le H_N/N^2\), and supports the actual Gaussian vector selection in that theorem. The physical cutoff radius \(r_N=N^{-1/100}\), physical \(h\) Hölder exponent \(\alpha>0\), and all true packet localization statements are those proved in TRACE1817 §2. Use \(\epsilon_N=C_0 r_N^\alpha\), with a fixed sufficiently large \(C_0\). For any \(t\), denote by \(\mathcal A_{N,t}\) the positive unital-frame product anti-Wick quantization of the bounded indicator of
\[
  \left\{z:\ d\Big(\sum_{i=1}^{2} h(z_{{\rm out},i})
                     -\sum_{i=1}^{2} h(z_{{\rm in},i}),t\Big)
                       \le\epsilon_N \right\}.
\]
This is a norm-\(\le1\) genuine coherent aperture effect; no smooth Egorov for the indicator is required. All Egorov used below is the already-established *single packet* localization at physical radius \(r_N\).

Let \(S_{\mathbf n}=U_N^{n_1}\otimes U_N^{n_2}\otimes
 \overline{U_N^{m_1}}\otimes\overline{U_N^{m_2}}\) be the actual independent clocks for signed dates \(|n_i|,|m_i|\le H_N\). Then for every noncommon date tuple and every center, simultaneously,
\[
  \operatorname{Tr}\big(\mathcal A_{N,t} S_{\mathbf n}\Lambda_N S_{\mathbf n}^*\big)
       \le C H_N\left(N^{-\kappa_0}
                   +\epsilon_N^{2-\eta}\lambda^{\eta H_N}\right)
       =O(N^{-\gamma})                                                  \tag{4}
\]
for fixed \(\gamma>0\), by choice of a small enough packet corridor, and the same estimate with any fixed constant multiple of \(\epsilon_N\).

Indeed the positive rank-one inequality
\[
 |F_{H_N}\Psi\rangle\langle F_{H_N}\Psi|
 \le H_N\sum_j |a_j|^2 |Q^j\Psi\rangle\langle Q^j\Psi|
\]
is Cauchy on each test vector. The independently shifted \(S_{\mathbf n}Q^j\Psi_0(z)\) is a product of four individually evolved true packets at dates \(j+n_i,j+m_i\) within the TRACE1817 proven corridor. Its Husimi measurement has all endpoints within radius \(O(r_N)\) of the actual classically evolved centers except probability \(O(N^{-\kappa_0})\), by union bound. Hence its nonlinear sum is within \(C r_N^\alpha\) of \(L^j D_{\mathbf n}(h^{\times4}z)\). The law of the latter equals that of \(D_{\mathbf n}\) by synchronous invariance of \(\Xi_{2,2}\). Integrate the uniform (3) with enlarged aperture radius. Summing the positive Cauchy bound proves (4).

Moreover the deterministic pure filtered states selected in TRACE1817 may be chosen so that, in addition to all its pinned near-phase, flat-marginal, broad-survival, and angle-law properties, they satisfy
\[
 \sup_{\substack{\mathbf n\text{ noncommon}\\ |n_i|,|m_i|\le H_N}}
 \ \sup_{t\in\mathbb T^2}
   \langle S_{\mathbf n} X_N,\mathcal A_{N,t} S_{\mathbf n}X_N\rangle
       =O(N^{-\gamma'}) .                                                \tag{5}
\]
To see this, enlarge the finite test family in the Gaussian selection of TRACE1817 §6. Use a center net of mesh \(\epsilon_N\) and effects of radius \(2\epsilon_N\): positivity makes each original effect at an arbitrary center bounded by the effect at a nearest net point. There are \(O(\epsilon_N^{-2})=O(N^{2\alpha/100})\) net centers (decrease \(\alpha\le1\)) and \(O((1+H_N)^4)\) date tuples. For a proper complex Gaussian vector of covariance \(\Lambda_N\), any positive contraction effect has quadratic-form variance \(\le\|\Lambda_N\|\operatorname{Tr}\Lambda_N=O(H_N/N^2)\) by the exact crossed Wick pairing. Thus Chebyshev at tolerance \(N^{-\gamma_1}\), with \(\gamma_1>0\) chosen small relative to (4), and the union bound have total failure probability at most \(C(1+H_N)^5N^{-2+2\alpha/100+2\gamma_1}=o(1)\). This can be added to the earlier finite bad-event estimates. Normalization and the true projection \(P(I-\Pi)\) change the selected vector by an inverse-power norm error as in TRACE1817, so the expectations of these contractions change uniformly by an inverse power. Reduce \(\gamma'\) accordingly. The projected states still obey the original common-clock charge and subcritical growing winding capture. Independent dates destroy every sharply localized nonlinear charge aperture, not simply the overlap against their original vector.

This last consequence is new positive information about actual quantum histories of canonical diffuse near-modes, but it does not presume they approximate a regular invariant unitary Choi density at a prescribed rate. The reference construction has full same-sign classical area marginals and the individual quantum flatness from TRACE1817; no exact two-shore quantum product-density claim is added. Neither (4) nor (5) controls arbitrary diffuse or singular near-modes, provides a global spectral gap, or proves the requested single-origin BGS statistics.
