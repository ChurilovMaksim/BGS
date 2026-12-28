# Exact-unitary logarithmic native quasimodes with positive nonpair mass and low entropy

**Companion to BGS-TRACE-1895.** Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Separate prospective fourth-wave companion.** This result bridges part of the exact-marginal/rate distinction in the refined-factor entropy obstruction. It uses actual physical \(U_N\), \(\tau=10^{-80}\), the balanced two-copy representation, the literal fixed holonomies, and the verified TRACE1817 true logarithmic packet calculus. No physical propagator rephasing or arbitrary model matrix is involved. The conclusion deliberately permits a nonzero paired component; the stronger simultaneous exact-unitary/log-rate/full nonpair concentration case remains open.

Write \(d=N^2\), \(T_N=U_N\otimes U_N\), \(\operatorname{tr}_d=d^{-1}\operatorname{Tr}\). For a matrix \(A\) write \(\|A\|_{p,d}=(\operatorname{tr}_d|A|^p)^{1/p}\), and \(X_A=d^{-1/2}\operatorname{vec}A\), so \(\|X_A\|=\|A\|_{2,d}\). Let \(\Pi\) be the Haar pair projection. Let \(D\) denote the ordered pairing graph in physical coordinates, and \(D_{\rm union}\) the union of both permuted pairing graphs. On the limiting classical source let \(\chi=h_m(F)\), \(b_0=2\chi-s_2>0\), \(s_2=h_{\mu*\mu}(L)\), as in TRACE1889.

**Theorem.** There are fixed constants \(\gamma,a,c_1,\theta_0>0\) such that for each fixed \(0<\theta\le\theta_0\) one can choose actual exact unitaries \(V_N\) on the two-copy Hilbert space with

1. both full quantum Choi shore marginals **exactly** \(I/d\);
2. true common-clock defect \(O(\theta/\log N)\) and true holonomy defects \(O(\theta N^{-\gamma})\) uniformly over the growing subcritical winding family \(|l|\le N^a\) of TRACE1817;
3. for every shrinking individual pairing width \(\delta_N\to0\), the actual squared coefficient mass of \(X_{V_N}\) on four-distinct labels outside both near-pair permutation sectors is at least \(c_1\theta^2\) in the limit inferior (one may also require the true common charge to have chord distance at most any chosen \(w_N\downarrow0\) with \(w_N\log N\to\infty\));
4. every physical Husimi limit \(\nu\) is admissible in the sense of TRACE1889 (full product-area shores, synchronous invariance, equal nonlinear sums); its nonpair mass \(\nu(D_{\rm union}^c)\ge c_1\theta^2\), while its remaining nonordered-pair mass satisfies \(\nu(D^c)\le\theta^2\).

Consequently every such limit has
\[
  2\chi\le h_\nu(F^{\times4})\le 2\chi+\theta^2 b_0
                    <4\chi-s_2
\]
for \(\theta_0<1\). Thus exact full Choi marginals and the verified logarithmic defect rate do not force canonical maximum entropy even for vectors with genuine positive nonpair spectral *and* classical mass. This is not a sequence having vanishing paired mass; indeed the theorem also quantifies its large ordered-pair mass. It should not be misread as arbitrary fast rate or complementary-unitary realization.

## 1. A normalized Schatten-four bound inside the actual filtered packet selection

Use the preceding low-entropy ergodic nonpair joining (or simply the native canonical diffuse joining) as the invariant product-area equal-sum packet reference \(\nu_0\). The log-packet construction of TRACE1817 and its uniform-phase companion applies to any such joining. In its notation let \(H_N=\lfloor c\log N\rfloor\), sufficiently small fixed \(c>0\), and \(\Lambda_N\) the proper complex Gaussian covariance of the unprojected sine-filtered vector \(Y_N\) in \(\mathbb C^d\otimes\bar{\mathbb C}^d\), at common phase one. We will use the actual unprojected random vector, for which the selection theorem has common-clock defect \(O(1/\log N)\), inverse-power defects on the polynomially growing subcritical winding family, all fixed smooth Husimi convergence tests to \(\nu_0\), and noncommon log angle tests. In particular with probability tending to one its norm tends to one and its fixed noncommon Fourier overlaps tend to zero; along the selected sequence these imply the true full Haar signed-angle law. Only the common defect and a bounded collection of Markov selection errors are kept at fixed failure probability, as in TRACE1817 §6.

Let \(\bar\rho_{\rm out},\bar\rho_{\rm in}\) be the two full same-sign marginal covariances of \(\Lambda_N\), which are *means* before selection. The unfiltered packet reference has both equal \(I/d\) by the exact rounded full product-area marginal and coherent resolution (TRACE1817 §3). For every common date, this remains exactly true after propagation by the product unitary. By its Eq.(8), tracing all but either same-sign pair bounds each off-diagonal cross-date contribution in trace norm by \(C N^{-\kappa}\); this holds for a full same-sign pair because at least one traced spectator endpoint is available. The normalized sine coefficients have square sum one and absolute sum \(\le\sqrt{H_N}\). Therefore
\[
  \|\bar\rho_{\rm out}-I/d\|_1+
  \|\bar\rho_{\rm in}-I/d\|_1 \le C H_N N^{-\kappa}.
\]
Also the pointwise positive rank-one Cauchy bound for the filter, followed by either partial trace, gives \(\bar\rho_{\rm out},\bar\rho_{\rm in}\le H_N I/d\). This only controls the mean covariance and does not assert trace-norm concentration of full marginals of the random pure vector. Nevertheless it gives the useful stronger mean purity:
\[
 d\,\operatorname{Tr}\bar\rho_{\rm out}^2\le
 1+d\|\bar\rho_{\rm out}-I/d\|_1\|\bar\rho_{\rm out}+I/d\|_{\rm op}
 \le1+C H_N(H_N+1)N^{-\kappa},
\]
and similarly for the input covariance. Here we used the selfadjoint trace difference of squares and the trace norm/operator norm inequality.

Let \(A_N=\sqrt d\,\operatorname{unvec}Y_N\), with a proper complex Gaussian law. The exact crossed Wick pairing gives
\[
 \mathbb E\,\operatorname{tr}_d(A_N^*A_N)^2
    = d\left[\operatorname{Tr}\bar\rho_{\rm out}^2+
             \operatorname{Tr}\bar\rho_{\rm in}^2\right]\le 2+o(1).        \tag{1}
\]
For explicit verification, write \(Y_{ij}\) as the entries of the unscaled Gaussian matrix. Expand \(\operatorname{Tr}(Y^*Y)^2=\sum_{i,j,k,l}\bar Y_{ij}Y_{ik}\bar Y_{lk}Y_{lj}\). The two proper complex Wick pairings contract either the \(i,l\) or the \(j,k\) partial row/column index; the sums are respectively the two marginal purity traces. Multiplying by \(d\) yields (1). There is no independent-entry assumption for the matrix.

By Markov at a sufficiently large fixed bound, the event of bounded \(\|A_N\|_{4,d}^4\) has failure probability less than \(1/8\) for large \(N\). Append this event to the original simultaneous Gaussian selection in TRACE1817 §6, which has fixed combined failure strictly below one (one may enlarge constants on all its fixed-probability bounds). Thus there is a deterministic sequence of \(A_N\) with \(\|A_N\|_{2,d}=1+o(1)\), uniformly bounded Schatten-four norm, true common and all stated holonomy rates, and the original full Husimi and full angle weak law. We do not use the subsequent exact Haar/broad projection: an arbitrary rank projection in vectorized space need not preserve a matrix Schatten-four norm.

## 2. Hermitian part and an exact-unitary functional calculus

Put \(A_{\rm re}=(A_N+A_N^*)/2\), \(A_{\rm im}=(A_N-A_N^*)/(2i)\). These are Hermitian, and \(\|A_{\rm re}\|_{2,d}^2+\|A_{\rm im}\|_{2,d}^2=\|A_N\|_{2,d}^2\), by the normalized matrix trace. Choose the larger, normalize it to \(\|B_N\|_{2,d}=1\), and call it \(B_N=B_N^*\). Its normalization denominator is bounded below (eventually \(>1/2\)); thus \(\|B_N\|_{4,d}^2\le K_0\) uniformly by the Schatten norm triangle inequality. Every adjoint conjugation by a unitary commutes with the matrix star operation, and norm defects tested here are at phase one. Hence all the same common and holonomy estimates hold for \(B_N\), with only a fixed factor.

Let \(E_{\delta_N}\) be the actual spectral projection onto the four-distinct label tuples outside both near-pair sectors of width \(\delta_N\). Adjunction of a vectorized matrix reverses shores and complex conjugates its coefficients, thus preserves the projection \(E_{\delta_N}\) and its complement. Since the angle law of \(A_N\) is full Haar on the signed-sum torus, the normalized Hilbert–Schmidt complement norm of \(A_N\) and its adjoint tends to zero for every width tending to zero. This also holds for \(B_N\) by its nonvanishing normalization. The identity \(I\) has zero projection on \(E_{\delta_N}\) for every nonnegative width.

For a fixed small \(\theta>0\), take the genuine exact unitary
\[
       V_N=e^{i\theta B_N}.
\]
For any actual unitary \(W\) on the two-copy Hilbert space, Duhamel for bounded selfadjoints gives
\[
 \|\operatorname{Ad}(W)V_N-V_N\|_{2,d}
       \le\theta\|\operatorname{Ad}(W)B_N-B_N\|_{2,d},
\]
by integrating the difference of the two unitary exponentials with selfadjoint generators \(WB_NW^*,B_N\). This holds for the actual Floquet product and every tested actual holonomy product uniformly, without an op-norm small-generator hypothesis. Thus exact unitarity, product Choi marginals, and the stated defect rates all hold simultaneously.

The scalar inequality \(|e^{i\theta x}-1-i\theta x|\le \theta^2 x^2/2\) for real \(x\) (integral Taylor remainder) and spectral functional calculus give
\[
  \|V_N-I-i\theta B_N\|_{2,d}
           \le \tfrac12\theta^2\|B_N\|_{4,d}^2\le K_0\theta^2/2 .
\]
Consequently \(\|E_{\delta_N} X_{V_N}\|\ge\theta(1-o(1))-K_0\theta^2/2\ge\theta/2\) for all sufficiently small fixed \(\theta\) (choose \(\theta_0\le 1/(2K_0)\)). If one intersects with a common-charge aperture \(w_N\) as in the theorem, the further lost squared mass is \(O(\theta^2/[(\log N)^2w_N^2])=o(1)\) by the true defect and spectral theorem. In particular the mass is genuinely near common charge and outside both near-pair sectors, but it does not exhaust the vector.

## 3. Classical nonpair mass and rigorous entropy upper bound under exact and logarithmic constraints

The unprojected \(A_N\) has Husimi limit \(\nu_0\) and the matrix adjoint has the shore-swapped law (this is exact for product coherent frames by conjugate incoming convention). Choose a fixed bounded continuous cutoff \(f\), \(0\le f\le1\), zero on a neighborhood of \(D_{\rm union}\), invariant under shore swap, and of mass \(>1-\eta\) under \(\nu_0\) for a fixed sufficiently small \(\eta>0\). Such \(f\) exists because the nonpair reference gives \(D_{\rm union}\) zero mass; if needed symmetrize a cutoff by the minimum under swap. Put \(C_N=\mathcal A_N^{\otimes4}(f)\), a positive contraction. Then \(\|(I-C_N)^{1/2}X_{A_N}\|\), and the corresponding adjoint quantity, have limsup \(\le\sqrt\eta\). The same quantity for the normalized \(X_{B_N}\) is at most \(4\sqrt\eta+o(1)\) by construction; choose fixed \(\eta\) small so \(\|C_N^{1/2}X_{B_N}\|\ge3/4\) eventually. The identity Choi state has its true coherent limit on the ordered diagonal \(D\): this follows directly from coherent kernel localization (or TRACE1812 basic product frame), hence \(\|C_N^{1/2}X_I\|\to0\). The same Taylor estimate now gives
\[
 \liminf_N\|C_N^{1/2}X_{V_N}\|\ge 3\theta/4-K_0\theta^2/2\ge\theta/2
\]
after decreasing \(\theta_0\) if necessary. Thus every Husimi subsequential limit gives the complement of both paired graphs mass at least \(\theta^2/4\), proving the genuinely nonpair classical part independently of the spectral angle statement.

On the other hand \( |e^{i\theta x}-1|\le\theta |x|\) yields the exact bound \(\|X_{V_N}-X_I\|\le\theta\). For any continuous \(0\le g\le1\) vanishing on the ordered pairing graph \(D\), positive effect localization on the identity state gives
\[
 \limsup_N\langle X_{V_N},\mathcal A_N^{\otimes4}(g)X_{V_N}\rangle
       \le\theta^2 .
\]
Indeed split the square root effect norm by the above vector difference. Exhaust \(D^c\) with such continuous cutoffs to obtain \(\nu(D^c)\le\theta^2\) for every limit. This gives a stronger squared error mass estimate than a generic trace-distance comparison.

The exact Choi marginal, true common-clock and fixed-holonomy defects ensure each such limit is admissible, by actual Egorov and the fixed holonomy symbol support (TRACE1812/1878). The set \(D\) is invariant; its normalized restriction, if positive, has both original full product marginals by their ergodicity and dominance, and is exactly the ordered product-area graph joining. This invariant component has entropy \(2\chi\). The complementary invariant normalized restriction, if positive, is also admissible and has entropy at most \(4\chi-s_2=2\chi+b_0\) by TRACE1889. Affinity of entropy over a mixture of invariant probabilities now yields
\[
 h_\nu\le \nu(D)\,2\chi+\nu(D^c)(2\chi+b_0)\le2\chi+\theta^2 b_0.
\]
We have thus proved a simultaneous exact quantum marginal and logarithmic defect witness with arbitrarily small entropy above the marginal minimum, and positive classical and spectral nonpair mass of order at least \(\theta^2/4\).

**Falsification boundary.** The functional calculus construction deliberately leaves a paired classical component of mass at least \(1-\theta^2\). It does not show that the full pure vector is asymptotically complementary to the Haar lines or that its whole angle law is Haar on the nonpair three-torus. Conversely the earlier refined-factor exact Choi construction has that complete diffuse law but only qualitative defects. Combining those two assertions for a *single* state sequence with full nonpair concentration and prescribed logarithmic defect rates is not justified by either argument. In particular this exact-unitary log counterexample forbids forced canonical entropy from the rate and exact marginals plus **positive** nonpair mass, not from an as yet unproved stronger set of simultaneous full-nonpair constraints. Full higher-tensor gap, actual trace variance and BGS remain unresolved.
