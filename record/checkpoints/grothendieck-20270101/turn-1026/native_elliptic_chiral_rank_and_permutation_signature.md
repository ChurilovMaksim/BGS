# An elliptic chiral rank obstruction and sharp permutation signature in every balanced tensor order

**Scope.** The actual finite-cutoff smooth Wilson connection on the literal winding torus has a nontrivial physical rank-\(N\) bundle of degree \(\pm1\). Its balanced \(q\)-copy chiral kernels have dimension at least \(N^{2q-2}\), for every fixed \(q\ge1\). This forces a native lower bound on the number of near-real-horizontal modes at a coarse derivative-energy threshold. The exact odd-rank two-copy permutation signature in the indecomposable holomorphic case is \(1\), not \(N^2\). Neither holomorphic indecomposability nor comparison of the chiral kernel with the actual exp-thin signed anti-root pulse product is assumed or proved. In particular this is not a native Half/J₂/Sine₂ theorem.

## 1. Pure geometric statement

Let \(X=\mathbb C/\Gamma\) be a compact elliptic curve in characteristic zero and \(E\) a holomorphic bundle of rank \(n\), degree \(d\), with \(\gcd(n,d)=1\). Put \(F=\operatorname{End} E\). There is an elementary dimension lower bound, valid without any semistability hypothesis,
\[
  \dim H^0(X,F^{\otimes q})\ge n^{2q-2}\qquad(q\ge1).
\tag{1}
\]
If \(E\) is indecomposable, equality holds. On that exact chiral space let \(\sigma\in S_q\) physically permute the copies of \(F\). If its cycle lengths are \(\ell_1,\ldots,\ell_c\), then the indecomposable case satisfies
\[
  \operatorname{Tr}\big(\sigma\mid H^0(X,F^{\otimes q})\big)
  = n^{2(c-1)}\gcd(n,\ell_1,\ldots,\ell_c)^2 .
\tag{2}
\]
In particular \(q=2\), \(n\) odd: the chiral dimensions in the even/odd tape-swap sectors are respectively \((n^2+1)/2\) and \((n^2-1)/2\). This is an exact signed cancellation of a chiral kernel with quadratic unsigned dimension.

**Indecomposable case.** Atiyah's classification theorem (M. F. Atiyah, *Vector Bundles Over an Elliptic Curve*, Proc. London Math. Soc. (3) 7 (1957), pp. 414–452, DOI 10.1112/plms/s3-7.1.414), Lemma 22 on printed p.439, provides the exact holomorphic direct sum \(F\simeq\bigoplus_{L\in\operatorname{Pic}^0(X)[n]} L\); all \(n^2\) torsion line bundles occur once. The publisher-independent scan [PDF](https://math.berkeley.edu/~nadler/atiyah.classification.pdf#page=26) is 39 pages, SHA256 5ff77d41986ad395e13fb8bd559f02821a7c10d490cac3c248831445f61ee3e8; Lemma 22 is PDF p.26, printed p.439. Its antecedent is Theorem 7 and Corollary (printed p.434), indecomposable coprime determinant classification. This source is stated over algebraic elliptic curves; a compact complex torus of dimension one is algebraic and its holomorphic vector bundles correspond to algebraic vector bundles. A degree-zero line bundle has a nonzero holomorphic section iff it is trivial (its effective zero divisor has degree zero), then the section space is one dimensional.

Write \(A=\operatorname{Pic}^0(X)[n]\cong(\mathbb Z/n)^2\) additively. Tensoring the same direct-sum isomorphism \(q\) times is permutation-equivariant. Thus \(H^0(F^{\otimes q})\) has summand lines indexed by \((a_1,\ldots,a_q)\in A^q\) satisfying \(\sum_j a_j=0\). There are \(|A|^{q-1}=n^{2q-2}\) tuples. A permutation exchanges summands on nonfixed tuples; these cycles contribute zero trace. A fixed tuple is constant on each cycle, with values \(b_j\) satisfying \(\sum_j\ell_j b_j=0\). On its tensor product line the canonical permutation acts as the identity (ordinary tensor factors, not graded factors). The image of the sum map \(A^c\to A\) is \(gA\), \(g=\gcd(n,\ell_1,\ldots,\ell_c)\); its size is \((n/g)^2\). This yields (2). The map \(H^0(F^{\otimes q})\) itself is independent of the chosen direct-sum splitting and traces are conjugacy invariant.

**Decomposable case, no HN theorem needed.** If \(E=E_1\oplus E_2\) is a holomorphic direct decomposition into nonzero bundles, write ranks \(r_i>0\), degrees \(d_i\), slopes \(\mu_i=d_i/r_i\), so \(r_1+r_2=n\), \(d_1+d_2=d\). Since \(\gcd(n,d)=1\), equal slopes would force \(n\mid r_1\), impossible. Let the random real variable \(X\) take values \(\mu_i\) with probabilities \(r_i/n\). The direct summands of \(E^{\otimes q}\) are indexed by \(q\)-tuples of \(i\)'s; the ordinary tensor degree law says their slope is the sum of the slopes and their rank is the product of ranks. Therefore Riemann–Roch on a genus-one curve, \(\chi(G)=\deg G\), gives, by summing over all direct summands of \(\operatorname{End}(E^{\otimes q})\),
\[
\begin{aligned}
 \dim H^0(X,F^{\otimes q})
 &\ge n^{2q}\mathbb E\big(\textstyle\sum_{j=1}^q (X_j-X'_j)\big)_+\\
 &=\tfrac12 n^{2q}\mathbb E\big|\textstyle\sum_{j=1}^q (X_j-X'_j)\big|\\
 &\ge \tfrac12 n^{2q}\mathbb E|X_1-X'_1|\\
 &= n^{2q-2}|r_1d_2-r_2d_1|\ge n^{2q-2}.
\end{aligned}
\tag{3}
\]
Here the \(2q\) scalar draws are independent, merely a compact way to count direct-summand ranks, not physical random dynamics. The first inequality uses \(h^0(G)\ge\max(\deg G,0)\), and \(F^{\otimes q}\simeq\operatorname{End}(E^{\otimes q})\) by ordinary tensor products. The absolute-value equality uses symmetry of the differences; Jensen over the remaining independent mean-zero differences gives the next inequality. The final determinant is a nonzero integer. This argument needs neither semistability of the summands nor of their tensor products and applies to any direct decomposition. Equality of (1) is not asserted conversely. For \(q=1\) identity alone is also enough.

The signed equality (2) is not universally true for decomposable \(E\). For example \(E=L\oplus\mathcal O^{\oplus(n-1)}\), where \(L\) is a degree-one line and \(n>1\), gives \(F=\mathcal O^{\oplus (1+(n-1)^2)}\oplus L^{\oplus(n-1)}\oplus (L^{-1})^{\oplus(n-1)}\). On \(H^0(F^{\otimes2})\), the swap trace counts only equal direct-summand line positions, each with \(h^0\) of its square (different positions pair and cancel). Hence the signed dimension is \(1+(n-1)^2+2(n-1)=n^2\). This is an abstract holomorphic comparison, not a native connection.

## 2. Native degree-one bundle and finite smooth connection

Recall the exact scalar-free translated cocycle \(U(x)\), \(x\in\mathbb R^2\), and physical deck matrices \(G_z=W_N(-z_2,z_1)\) of the native winding base. Use the ordinary convention in native_exact_all_clock_deformed_weyl_holonomy_and_frame_growth.md, §1: \(G_{e_1}G_{e_2}=\exp(-2\pi i/N) G_{e_2}G_{e_1}\), \(U(x+z)=G_{Lz}U(x)G_z^*\). These projective matrices alone do not define a genuine vector bundle. Use instead the degree-one lift of the deck transitions
\[
  \Gamma_1(x)=G_{e_1},\qquad \Gamma_2(x)=e^{-2\pi i x_1/N}G_{e_2}.
\tag{4}
\]
Indeed \(\Gamma_2(x+e_1)\Gamma_1(x)=\Gamma_1(x+e_2)\Gamma_2(x)\) exactly. They generate a smooth Hermitian bundle \(E_N\) over the ordinary winding torus, with sections satisfying \(f(x+e_i)=\Gamma_i(x)f(x)\). The scalar connection one-form \(A^0=2\pi i x_2\,dx_1 I/N\) obeys \(A^0(x+e_i)=\Gamma_i A^0(x)\Gamma_i^{-1}-d\Gamma_i\Gamma_i^{-1}\). Its curvature is \(-2\pi i\,dx_1\wedge dx_2 I/N\), giving \((i/2\pi)\int\operatorname{Tr}F^0=1\) in the standard orientation. In the complex coordinate orientation given by the ordered stable and unstable eigenlines its sign may flip; either way \(\gcd(N,\deg E_N)=1\).

Write real line directions \(v_s,v_u\) with fixed nonzero lengths, as in the actual native holonomy convention. Let \(P_p(x)\) and \(Q_p(x)\) be the actual forward and inverse finite products over \(p\) dates, and define the anti-Hermitian directional coefficients
\[
 \Omega_{s,p}(x)=P_p(x)^*\partial_{v_s}P_p(x),\qquad
 \Omega_{u,p}(x)=Q_p(x)^*\partial_{v_u}Q_p(x).
\tag{5}
\]
Their deck conjugacy is exact: the forward product transforms by \(G_{L^pz}P_p(x)G_z^*\) and the inverse by \(G_{L^{-p}z}Q_p(x)G_z^*\); all \(G\)'s are independent of \(x\). Thus each coefficient transforms by \(G_z(\cdot)G_z^*\), also by \(\Gamma_i\) because its extra phase is scalar. Adding the corresponding one-form to \(A^0\) yields a genuine smooth unitary connection \(\nabla_p\) on \(E_N\). On \(F_N^{\otimes q}=(\operatorname{End} E_N)^{\otimes q}\) the scalar connection cancels; the induced derivative uses exactly the true finite forward/inverse logarithmic-generator coefficients on the physical and conjugate slots, not a changed holonomy. In particular, if \(S_p(x+t v_s,x)=P_p(x)^*P_p(x+t v_s)\), the derivative at \(t=0\) is \(\Omega_{s,p}(x)\), and the corresponding real unitary action is covariant shift with this coefficient. The unstable action and generator use \(Q_p\) identically.

For any \(p\) choose a constant complex structure in which \(v_s,v_u\) are the real and imaginary unit-coordinate directions. Equivalently the \((0,1)\)-operator is a constant multiple of \(\nabla_{s,p}+i\nabla_{u,p}\), and it defines a holomorphic structure on \(E_N\) because complex dimension is one (\((0,2)\)-curvature vanishes automatically). The balanced elliptic first-order operator
\[
  C_{q,p}=P_{s,p}+iP_{u,p},\qquad
  P_{j,p}=-i\nabla_{j,p}\;\text{on }L^2(F_N^{\otimes q}),
\tag{6}
\]
has smooth kernel precisely \(H^0(F_N^{\otimes q})\), with its induced holomorphic structure. It is not the topological index of the degree-zero balanced bundle: the Dolbeault *index* is zero; (1) bounds the dimension of one chiral kernel, not index. Thus the bound applies to each of the actual finite approximants, whether its associated physical holomorphic \(E_N\) is indecomposable or not. Smoothness of the full infinite connection is not required.

## 3. Actual mixed curvature and genuine near-horizontal heat modes

Use the proved finite-symbol homogeneous Weyl commutator propagation in native_fast_fixed_winding_holonomy_flatness_and_multiplicativity.md, §§1–3, particularly (5),(8),(12), and the finite mixed-generator curvature in raw turn-0120 native_exact_raw_cone_cut_and_near_planck_rectangular_curvature_annulus.md, §4. For the literal fixed tiny coupling, \(\Lambda=\lambda e^{C\tau}\), \(\lambda=3+2\sqrt2\), \(C\) is the explicit finite-symbol propagation constant there. They give
\[
 \|\partial_{v_u}\Omega_{s,p}\|_\infty+
 \|\partial_{v_s}\Omega_{u,p}\|_\infty+
 \|[\Omega_{s,p},\Omega_{u,p}]\|_\infty
 \le C (1+p)^2N^{-1}(\Lambda/\lambda)^{2p}.
\tag{7}
\]
For clarity, the derivative part is Eq.(8), for both forward and inverse cocycles. For the bracket expand the stable coefficient as the sum of \(P_j^*D_{L^jv_s}(L^jx)P_j\) and the analogous inverse unstable terms. Undo \(P_j\) on both matrices; the other coefficient is propagated by at most \(j+k\) actual clock dates (the forward and inverse pieces form one concatenated cocycle along the same base orbit). Its Weyl commutator seminorm costs \(C\lambda^{-k}\Lambda^{j+k}/N\); the stable local log-derivative commutator estimate Eq.(5) contributes \(C\lambda^{-j}\). Sum the resulting \(C N^{-1}(\Lambda/\lambda)^{j+k}\) over \(j,k<p\). This is the infinitesimal form of Eq.(12). Scalar connection curvature cancels on \(F_N^{\otimes q}\), so
\[
 \|[P_{s,p},P_{u,p}]\|_{\rm op}
 \le C_q (1+p)^2N^{-1}(\Lambda/\lambda)^{2p}.
\tag{8}
\]
The commutator on the left is bounded multiplication (mixed derivatives commute). The factor \(C_q\) covers at most \(2q\) physical/conjugate components. These estimates are uniform over the true winding base; no independence or ordinary-deck conjugation average is inserted.

For \(f\in\ker C_{q,p}\) the exact energy identity is
\[
 \|P_{s,p} f\|_2^2+\|P_{u,p}f\|_2^2
  =-\langle f,i[P_{s,p},P_{u,p}]f\rangle
  \le C_q (1+p)^2N^{-1}(\Lambda/\lambda)^{2p}\|f\|_2^2 .
\tag{9}
\]
Here either choice of inner-product convention gives the same real identity in \(C_{q,p}^* C_{q,p}\). The finite coefficients converge in sup norm to the actual infinite stable/unstable logarithmic generators with tails \(C_q\lambda^{-p}\) (discounted derivative series of the exact relative kick). Hence, writing \(P_s,P_u\) for the actual infinite real generators (bounded perturbations of the corresponding commuting flat directional derivatives on this balanced bundle),
\[
 \|P_s f\|_2^2+\|P_u f\|_2^2
 \le C_q\big((1+p)^2N^{-1}(\Lambda/\lambda)^{2p}+\lambda^{-2p}\big)\,\|f\|_2^2 .
\tag{10}
\]
The common form domain is \(H^1\) on the compact flat deck bundle; its two directional derivatives span the full base tangent space. Bounded perturbation preserves the form norm's equivalence to \(H^1\) at each finite \(N\). Compact resolvent follows from the compact embedding \(H^1\hookrightarrow L^2\) for finite-rank bundles. Minmax on the genuine \(N^{2q-2}\)-dimensional chiral kernel proves that the true, undamped Wilson form \(P_s^2+P_u^2\) has at least \(N^{2q-2}\) eigenvalues below the threshold on the right of (10). No pointwise frame rounding or algebra assumption is involved.

Take \(p=\lceil 1.3\log_\lambda N\rceil\). The explicit homogeneous propagation constant and literal \(\tau=10^{-80}\) make \(2(1.3)\log_\lambda(\Lambda/\lambda)\) much smaller than the fixed previously used \(\eta=10^{-8}\), whence the threshold is \(C_q N^{-1+\eta}\operatorname{polylog}N\). For every fixed \(a<(1-\eta)/2\), these modes in particular have \(o(1)\) RMS defect under each real shift or closed winding of lengths \(\le N^a\), by the spectral inequality \(\|(e^{itP}-I)f\|\le |t|\|Pf\|\) and triangle for actual closed paths. This is a lower-rank obstruction at a coarse derivative scale (strictly coarser than \(\operatorname{polylog}N/N\) because \(\eta\) is fixed), not a rank upper bound for long-winding filters; the true one-design in all_base_design.md uses \(R=N^{1+10^{-62}+z}\) and this elementary transport estimate does not give small defects at that scale. It cannot be used to assert the earlier suggested stronger \(o(1/N)\) energy without a separate short-winding or curvature estimate. The exp-thin anti-root transfer similarly requires much more than (10).

## 4. Scientific conclusion and remaining signed problem

The near-horizontal rank alone is not the right unconditional derivative-energy target above the threshold in (10). A general topological mechanism produces **quadratically many** coarse modes in the actual two balanced tapes, and its indecomposable case has exact signed imbalance 1. This suggests studying signed transfer and not merely deleting an unsigned chiral sector. To conclude a native signed theorem still requires at least one of: (i) prove indecomposability of the native holomorphic connection at an appropriate anisotropy and then prove a signed trace comparison with the actual soft/strict anti-root transfer; (ii) control the contributions of decomposable HN pieces and compare the true signed spectral traces; (iii) exploit the fact that the anti-root exp-thin constraints are much stronger than the chiral energy bound. Formula (2) says nothing directly about the eigenvalues of the infinite Wilson heat or the original PUP trace with swap. The decomposable comparison in §1 shows why claiming the signature 1 universally is false.
