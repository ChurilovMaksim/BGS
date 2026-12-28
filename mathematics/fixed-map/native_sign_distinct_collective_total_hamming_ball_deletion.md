# Actual sign-distinct collective-total Hamming-ball deletion and surviving rotation coefficient

**Registry:** BGS-TRACE-1955. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


This is the sign-distinct extension of the actual pure logarithmic-gap fuzzy affine theorem, retaining the exact finite signed equality inclusion-exclusion and evaluating the surviving invariant coefficient. It removes the original one-copy coherent sum over entire exponentially large Hamming balls of aligned total calendars, rather than only a prescribed list of individual calendars. It does not evaluate the unrestricted unmarked pin.

Use the unchanged literal odd-dimensional native \(U_N\), \(\tau=10^{-80}\), physical traceless \(\mathcal K=\{X:\operatorname{Tr}X=0\}\), \(D=N^2-1\), \(Q=\operatorname{Ad} U_N|_{\mathcal K}\), and actual offset projections P_h on K (h∈Z/N). Fix r≥1 independent of N, r disjoint chronological blocks of equal length d≥aN in an original clock m≤bN with deterministic free seam lengths b_1,…,b_r≥0, m=rd+sum b_i. At column t, block i has its exact raw coordinate-path offset h_{i,t}. Write full block records \(w_i=(h_{i,t})_{t<d}\) and total word \(c=\sum_i w_i\) componentwise modulo N. Let \(\mathcal F\) select the actual path records for which every w_i is nonzero and no two agree up to whole-record sign. As in the preceding deterministic reductions, the full End scalar component is excluded on this selection; its signed subtotal is exactly the chronological trace on K with the selected paths. For an arbitrary deterministic target total word a=(a_t) define the failure count
\[
 q(c,a)=\#\{t:c_t\ne a_t\},\qquad h(a)=q(0,a).
\]
For every such fixed layout and target form the actual signed polynomial
\[
 H_a(z)=\sum_{\mathbf w\in\mathcal F} z^{q(\sum_iw_i,a)}Z_{\rm raw}(\mathbf w)
           =\sum_{j=0}^d H_{a,j}z^j,                                      \tag{1}
\]
where all seam histories are summed coherently to their actual Q powers (no absolute-value replacement). Calendar choices and offset values at failures are unrestricted. H_{a,j} is the signed aggregate of the entire exactly j-defect layer, not a sum of magnitudes of individual histories.

**Theorem.** Uniformly in a, layout and seam lengths, there exist constants γ_r,C_r>0 depending only on the fixed native map, r and band, and a bounded exact coefficient \(\Lambda_{N,r,b}\) independent of a, such that
\[
 \sup_{|z|\le1/2}|H_a(z)-z^{h(a)}\Lambda_{N,r,b}|
                  \le C_r D^r e^{-\gamma_r d/(\log N)^2}.               \tag{2}
\]
If L=\(\lfloor\gamma_r d/(4\log 2\, (\log N)^2)\rfloor\), the actual low-defect layers obey, with some smaller γ'_r>0,
\[
 \boxed{\sum_{j\le L}|H_{a,j}-\mathbf1_{j=h(a)}\Lambda_{N,r,b}|
                    \le C_r e^{-\gamma'_r d/(\log N)^2}.}                \tag{3}
\]
With the chronological r-cycle σ of the exact one-copy boundary convention, the coefficient is
\[
 \boxed{\Lambda_{N,r,b}=
  \sum_{\substack{1\le k<r\\ 2k\not\equiv0\ (\bmod r)}}
       \prod_{i=1}^r\frac{\operatorname{Tr}U_N^{b_{\sigma^k(i)}-b_i}}{N}
                  +O_r(N^{-1}).}                                        \tag{4}
\]
An empty sum is zero. In particular with no seams (or all equal seams), \(\Lambda_{N,r,b}=r-1-\mathbf1_{2\mid r}+O_r(N^{-1})\), where r≥1 and the indicator has its usual even-r meaning. The exceptional even half-turn is removed by exact sign-distinct inclusion-exclusion. For r=1,2 the coefficient is in fact identically zero by the exact matching-projector description below. Thus every selected Hamming ball of radius L costs O_r(1) original raw score; if it does not contain the identically zero total word it is exponentially negligible. The main coefficients at j=h(a) cannot be interpreted as positive for arbitrary unequal seams. Formula (3) allows arbitrary bounded weights depending only on j in the indicated low-defect range.

## 1. Soft projectors and hard triple loss, including bad signed classes

On K^⊗r let V=Q^⊗r and \(R_c=\sum_{\sum_i h_i=c}\otimes_iP_{h_i}\) be the actual affine total-hop projector. All offset-tuple projectors commute. The independently reviewed uniform affine theorem supplies full complementary-permutation logarithmic norm gap \(1-c_r/(\log N)^2\) for every hard triple \(R_{a_2} V R_{a_1} V R_{a_0}\), and full norm gap if one residue is nonzero; on the all-zero invariant span every R_0,V fixes. The preceding thirteenth sign-distinct exact-calendar proof gives the same full hard triple gap after imposing either of these fixed whole-record restrictions at all dates:

* Some specified entire w_i=0. Its local projector lies within P_0 on that traceless tape; (TRACE483) the one-tape P_0 Q P_0 has strict uniform norm gap. Two hard transitions with any other orthogonal coordinate filters retain a comparable gap by the nested loss inequality (or apply the same comparison to the one-tape zero superspace).
* Some two specified complete records satisfy w_i=w_j in the same orientation. The local equality offset projector E_eq(i,j) has \(\|E_{eq}\Pi_{\mathcal K}\|^2\le C_r/N\), using the exact uniform 1/N equality mass on each normalized physical derangement permutation and the projected derangement Gram estimate. This includes every consistent signed class of cardinality≥3. In an all-zero affine triple any starting vector in the equality subspace has invariant projection squared norm at most C_r/N, so the complementary logarithmic gap produces full squared loss≥c'_r/(log N)^2 eventually. For a triple with nonzero affine residue the full pure gap suffices. The nested orthogonal projection comparison transfers the base squared loss with at most factor 3 to the refined triple in all cases. These estimates are uniform in the three target residues and all sign partitions of fixed r. An inconsistent signed cycle forces its records zero since N is odd, and is included in the first case.

For explicit completion we recall the elementary complex soft loss argument. Let E_t be a commuting coordinate filter and P_t=R_{a_t}; put B_t=E_tP_t, and the soft factor
\[
 T_t(z)=E_t(P_t+z(I-P_t))V=(B_t+z(E_t-B_t))V.                \tag{5}
\]
B_t≤E_t are orthogonal projections. If the three-factor hard product \(B_2V B_1V B_0V\) has norm≤1−g, then for all |z|≤1/2 (indeed all |z|≤1),
\[
          \|T_2(z)T_1(z)T_0(z)\|\le 1-(1-|z|^2)g/12 .       \tag{6}
\]
To prove this fix unit x, let x_0=y_0=x and recursively \(x_{i+1}=T_i(z)x_i,\ y_{i+1}=B_i V y_i\), i=0,1,2. Define \(\ell_i=\|(I-B_i)Vx_i\|\). Orthogonal decomposition shows that the soft step squared loss is at least (1−|z|²)ℓ_i². The deviation \(\|x_{i+1}-y_{i+1}\|\le\|x_i-y_i\|+|z|\ell_i\le\sum_{j\le i}\ell_j\). Consequently the hard discarded norm \(\|(I-B_i)Vy_i\|\le\sum_{j\le i}\ell_j\). Hard Pythagoras and the hard norm gap give \(g\le1-(1-g)^2\le1-\|y_3\|^2\le6\sum_{i=0}^2\ell_i^2\) by Cauchy. Summing the soft squared losses and taking the square root proves (6). The estimate is independent of z's phase and does not assume that E_t preserves the invariant span. Grouping disjoint triples of consecutive columns yields exp(−c'_r d/(log N)^2) on |z|≤1/2 for all bad equality filters E_t above, since the rightmost V in each hard triple is unitary. Leftover factors are contractions. This does not impose arbitrary extra E_t in the later good case.

## 2. Exact finite sign-relation inclusion-exclusion and good opposite pairs

To impose \(\mathcal F\), use finite inclusion-exclusion over zero events \(w_i=0\) and signed equalities \(w_i=\pm w_j\) for unordered i<j. A fixed intersection of such events is a fixed per-date commuting offset-coordinate projector E (identical sign equations at all dates), with zero constraints propagated through sign classes. As before, a negative sign cycle forces the entire class zero for odd N; otherwise a consistent connected sign class has representative and relative signs. Thus each intersection is either a bad case of §1, or its only constraints consist of a disjoint matching M of opposite-sign pairs \(w_i=-w_j\), with all other positions singleton and no zero conditions. In the latter good case the intersection event set contains precisely these signed-pair events: no redundant additional event fits a size-two opposite class without a same-sign edge or zero event. Its inclusion-exclusion sign is therefore \((-1)^{|M|}\), including the empty matching. In all cases the local polynomial multiplier is exactly (5) with E, since it is 1 on an allowed successful total offset and z on an allowed failed one. No conditioning on independent records or separate averaging is involved.

Let l=r−2|M| be the number of unpaired slots, and reorder tensor factors by a fixed unitary permutation. On the allowed E for a good matching, each opposite pair contributes zero to the sum of offsets at every date. Consequently the entire soft factor **on the full tensor**, including its kernel, factorizes exactly:
\[
 E(R_{a_t}+z(I-R_{a_t}))V
   =\bigotimes_{\{i,j\}\in M}(R_0^{(2)}Q^{\otimes2})\otimes
          [(R_{a_t}^{(l)}+z(I-R_{a_t}^{(l)}))Q^{\otimes l}].       \tag{7}
\]
R_0^{(2)} is the exact opposite-offset projector on those two traceless tapes. For l=0 the final scalar factor is 1 if a_t=0 and z otherwise; this definition gives exactly (7) in that case. No extra offset restriction coupling pairs and singletons is admitted here. The terminal cyclic trace and free seams are kept outside this factorization as their fixed unitary boundary.

On one pair the actual collective-zero transfer tends to its rank-one traceless permutation invariant projector Π_{K,2} with operator error exp(−c d/(log N)^2), by the all-order gap at order 2, since that transfer has exactly one traceless derangement. For l≥1, the singleton soft factor reduces its actual permutation invariant space Π_{K,l}; there it is scalar 1 at a_t=0 and z otherwise. On the complement hard triple norms have the uniform logarithmic gap for **every** residue triple, and the soft lemma on that reducing complement gives uniform full norm exp(−c_l d/(log N)^2) on the disk. Thus its entire chronological product is \(z^{h(a)}\Pi_{K,l}+\mathcal E\), \(\|\mathcal E\|\le e^{-c_l d/(\log N)^2}\), including l=1 where Π_{K,1}=0, and l=0 where the scalar formula is exact. Each pure pair factor and each soft factor is a contraction. Tensor multiplication and telescoping over finitely many groups give for a good matching's full d-column marked operator, reordering factors back,
\[
 X_M(a,z)=z^{h(a)}\Pi_M+O_{\rm op}(e^{-c'_r d/(\log N)^2}),\qquad
 \Pi_M=\bigotimes_{\{i,j\}\in M}\Pi_{K,2}\otimes\Pi_{K,l}.        \tag{8}
\]
Take Π_{K,0}=identity on the trivial tensor. Thus Π_M is a genuine orthogonal projection (possibly zero). Bounds are uniform in h(a), including arbitrarily sparse nonzero target residues, because the exact monomial stays inside the disk. Constants may take the minimum over the finitely many orders ≤r. This is the special invariant-preserving factorization needed for good matchings; treating arbitrary extra equality filters as invariant preserving would be incorrect.

Let \(B=\mathcal R_\sigma(\otimes_i Q^{b_i})\), the exact trace boundary of the original one-copy chronological path expansion (TRACE1911/1923, preceding raw collective column theorem), of norm one. The bad intersection terms are exponentially small in operator norm by §1, with trace error at most D^r times that bound. The good terms are evaluated by (8). Since the number of IE terms depends only on r, the polynomial (1) obeys (2) with the exact coefficient
\[
                 \Lambda_{N,r,b}=\sum_{M\ \text{matching}}(-1)^{|M|}
                              \operatorname{Tr}(B\Pi_M).     \tag{9}
\]
Every Π_M has bounded rank depending on r only. Hence this coefficient is O_r(1) uniformly in N and seams, without cancellation assumptions. For r=1 the sole Π_{K,1}=0; for r=2 the empty and unique pair matching projections are identical, so Λ=0 exactly. For general r the formula is not a projection inclusion-exclusion identity between commuting subspaces; the projections may be nonorthogonal to one another. We next evaluate its leading term via the actual projected permutation Gram comparison.

## 3. Projected derangements containing specified pair cycles, and seam evaluation

Embed K^⊗r into the full End^⊗r. Denote by \(e_\pi=N^{-r/2}R_\pi\) the normalized physical permutation vector for π∈S_r, and E_K its product traceless projection. For all derangements π the vector \(v_\pi=E_K e_\pi\) has \(\|v_\pi-e_\pi\|\le r/N\), and the projected derangement Gram matrix is I+O_r(1/N), as proved in the preceding raw collective column theorem from exact partial traces of physical permutations. They are independent for N≥r. For a prescribed matching M, identify its product invariant range **exactly** with the span of v_π over derangements whose cycle list contains each of M's disjoint transpositions. Indeed such a physical permutation operator factorizes into the individual two-slot swaps and a permutation of the singleton slots. Both the normalization N^{-r/2} and the product traceless projection factorize in exactly the same way. On each pair the sole projected swap spans the collective invariant line; on all unpaired slots projected derangements span their invariant space. Taking the product spans gives equality, not merely inclusion. If l=1 there is no such derangement and both spaces vanish; l=0 gives the unique listed matching permutation. This addresses all degeneracies.

Restricting the same finite Gram argument to each of these subsets yields
\[
 \left\|\Pi_M-\sum_{\pi\text{ derangement},\,M\subset\operatorname{Trans}(\pi)}
                    |e_\pi\rangle\langle e_\pi|\right\|_1=O_r(N^{-1}),    \tag{10}
\]
where Trans(π) is the set of unordered isolated 2-cycles of π. Uniformity follows from fixed r and the finite principal Gram subsets with eigenvalues near one. The full terminal boundary B extends to the same unitary on full End^⊗r, so applying its trace and summing the fixed finite matching IE gives
\[
 \Lambda_{N,r,b}=\sum_{\pi\text{ derangement}}\langle e_\pi,B e_\pi\rangle
               \sum_{M\subset\operatorname{Trans}(\pi)}(-1)^{|M|}
                      +O_r(N^{-1})
  =\sum_{\substack{\pi\text{ derangement}\\\operatorname{Trans}(\pi)=\varnothing}}
                 \langle e_\pi,B e_\pi\rangle+O_r(N^{-1}).       \tag{11}
\]
Every subset of Trans(π) is a matching, and the inner sum is (1−1)^{|Trans(π)|}. This is the exact cycle-count cancellation controlling the invariant term; incorrect orthogonality of projected derangements was not assumed.

As in the reviewed raw collective zero-column seam calculation, the physical terminal operator is \(\operatorname{Ad}(W'R_\sigma)\), where \(W'=\bigotimes_i U_N^{b_{\sigma^{-1}(i)}}\). The overlap in (11) is
\[
 N^{-r}\operatorname{Tr}[R_\pi^*W'R_{\sigma\pi\sigma^{-1}}W'^*]
   =N^{-r}\operatorname{Tr}[(W'^*R_\pi^*W'R_\pi)R_{\pi^{-1}\sigma\pi\sigma^{-1}}].   \tag{12}
\]
The first parenthesized operator on the right is a tensor of one-body unitary seam-difference powers; its trace against a nonidentity permutation factors into normalized one-body traces along fewer than r cycles, hence has magnitude at most 1/N. The only possible O(1) overlaps are π commuting with the chronological full cycle σ, i.e. its rotations σ^k. Such a rotation is a derangement iff k≠0 mod r; all its cycles have length r/gcd(k,r). It contains a 2-cycle iff it is the half-turn (r even and k=r/2). For the surviving rotations commutation in (12) leaves the normalized product of individual seam-difference traces in (4), by relabeling indices by σ^-1. This proves (4), including arbitrary macroscopic seams, negative exponents (true inverse unitary powers), and no assumed positivity of arbitrary terminal factors. No seam assumptions or Gram orthogonality at finite N are hidden. The inverse consistent chronological convention merely reverses the indexing of rotations.

## 4. Low-defect entire Hamming-ball removal at the actual canonical pin

The error polynomial in (2) is bounded on |z|=1/2. Cauchy's coefficient estimate bounds its j-th coefficient by \(C_r D^r 2^j e^{-\gamma_r d/(\log N)^2}\). Summing 0≤j≤L as specified in the theorem leaves the stated stretched-exponential (3), absorbing fixed-r polynomial D^r and number of coefficients by reducing γ'_r. These are signed aggregated coefficients, and no counting bound on the number of calendars within a coefficient is needed. A Hamming ball has \(\sum_{j\le L}\binom dj(N-1)^j\) detailed calendar labels, independently of its center, with logarithm \(\Theta_r(d/\log N)\) when d∼N (lower bound (N−1)^L, upper bound (L+1)d^L(N−1)^L). This is substantially larger than the exp(c d/(log N)^2) pure-library size of the prior exact-calendar deletion. The ball's signed score on the nonzero sign-distinct family is nonetheless \(\mathbf1_{h(a)\le L}\Lambda_{N,r,b}+O_r(e^{-\gamma'_r d/(\log N)^2})\) by (3). In particular all sign-distinct total calendars with at most L nonzero dates may be deleted as a single **unmarked actual score** of O_r(1), with explicit surviving rotation coefficient, rather than termwise triangle over that enormous family. If the center word's distance from zero exceeds L, the whole ball is exponentially negligible even for such sparse deviations.

For each original clock m in the fixed compact positive canonical band, choose one such deterministic equal-block layout and one center; the previous exact sign-distinct macroblock reduction already deletes all zero and repeated-up-to-sign whole records at O_r(1) raw cost. Subtracting the Hamming-ball subtotal just proved preserves the actual canonical reduction
\[
 N^{-2}\sum_m w(m/N)|\operatorname{Tr}U_N^m|^2
    =N^{-2}\sum_m w(m/N)Z_{\rm rem}(m)+O_r(N^{-1}),            \tag{13}
\]
where w is the literal compact canonical clock weight (or uniformly bounded fixed compact weight) and the raw remainder consists of complete nonzero sign-distinct records with aligned total word outside the prescribed Hamming ball. A single ball including zero subsumes the previous deletion of the exactly zero calendar. A disjoint library of at most exp(c' d/(log N)^2) such low-defect balls, all avoiding zero, remains exponentially negligible by triangle over the **aggregate** ball scores for c' sufficiently small; at most one disjoint ball contains zero. Arbitrarily overlapping libraries, extra sign-free fine coordinate masks in the good invariant case, growing r, and a defect radius that is a fixed positive fraction of d are not asserted. The dense residual at the actual pin is not evaluated, nor the full BGS/Sine₂ result. This is a fixed-r deterministic signed-sector theorem for the literal model, not an auxiliary mark average.

Dependencies: reviewed TRACE483/1911/1923, fixed-order actual balanced logarithmic gap and affine triple gap, thirteenth-wave raw collective column-zero/sign-distinct refinement theorem SHA04d1c84eaabb14bdf4b341dccb61793599e8752d95aa5a1739caf64992a56c31, and the elementary soft-gap lemma and actual pure logarithmic fuzzy affine result (Carry fourteenth-wave native_fuzzy_affine_monitor_signed_defect_polynomial.md). Finite and Lean kernels below verify only the constituent matching/cycle cancellation, factorization, exact soft weights and loss arithmetic, not the native semiclassical gap or unrestricted BGS.
