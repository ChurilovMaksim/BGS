# All fixed-order native marked affine network cancellation without a rank condition

**Registry:** BGS-TRACE-1904. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Prospective strengthening of the critical clock-component conditional energy theorem.** Every fixed-size actual toral network of nonzero monomial block columns admits normalized raw signed deletion, without two disjoint bases, any other rank hypothesis, or a signed clock resonance. The key is to take the clock graph threshold already at the small-denominator conditional-energy scale. The now growing rational-ratio list has only polylogarithmic cost at fixed order. The result remains a theorem about exact marked affine network scores, not about the unmarked full native BGS statistics.

## 1. Statement

Let \(L=S^{-1}\), \(\lambda=3+2\sqrt2\), \(H=\log\lambda\), \(G_m=\ker(L^m-I:\mathbb T^2\to\mathbb T^2)\), with the actual native W6 amplitudes \(b_m\) at the literal coupling \(\tau=10^{-80}\). Use the same fixed positive band \(a_0N\le m\le b_0N\), \(b_0\le5\), and the previous exact W6 bounds \(\|b_m\|_2=O(1)\), \(\|\widehat b_m\|_\infty=O(N)\), \(\|b_m\|_\infty\le C\exp(-(H-\kappa)m/2)\), \(\kappa=3\cdot10^{10}\tau\). The same bounds hold for conjugates, actual primitive least-period restrictions, and their fixed character multipliers as in TRACE1897–1901. Fourier transforms are unnormalized. Choose any fixed integers \(s,r\ge1\), and an \(r\times s\) matrix of two-dimensional block maps
\[
        C_{ij}=c_{ij}L^{t_{ij}},\qquad |c_{ij}|\le C_0,
\]
with integer coefficients, arbitrary integer dates, and **at least one nonzero entry in each column**. The matrix and offsets may depend arbitrarily and deterministically on the entire clock tuple. No rank or basis assumption is made. For the actual Fubini-normalized Fourier row score
\[
     S(\mathbf m,\eta)=\sum_{\substack{x_j\in G_{m_j}\\
                      \sum_j C_jx_j=\eta}}\prod_j f_{m_j}(x_j),
\]
where each \(f_{m_j}\) is one of the respective signed actual root amplitudes, we have uniformly in the chosen matrices, offsets and bounded clock weights:
\[
 \boxed{\quad N^{-s}\sum_{\mathbf m}|S(\mathbf m,\eta_{\mathbf m})|
   =O_{r,s,a_0,b_0,C_0}\!\left(\frac{(\log(2N))^{2s-2}}{N}\right).\quad}       \tag{1}
\]
For \(s=1\) the stronger exponential bound holds. The proof covers all fixed \(s\), including sizes exceeding \(4r+1\). It allows arbitrary deterministic additional fixed affine homomorphism equalities, by Fourier-inverting their indicators, fixing the added dual variables and using the estimates uniformly in the resulting character multipliers. With true primitive roots, (1) also holds for every exact partition stratum of the genuine geometric-orbit equality relation, including all-distinct. This is a fixed-order bound; the logarithmic exponent and constants are not uniform for growing s. The condition of no zero column is essential to the argument. A score whose offset is outside the actual common carrier is simply zero.

## 2. Use the small-gcd graph at its natural scale

Use the preceding component-conditional energy theorem §§1–2, specifically actual mixed rational-order Hellinger overlap (1a), exact uniform subgroup extension energy (1b), and the actual-image preimage formula (3). For clarity about the bound, let \(\alpha_1>0\) be the constant for inverse-power order threshold \(\exp(\alpha_1 N/\log(2N))\). Choose \(\gamma>0\) sufficiently small that \(Hs\gamma<\alpha_1/2\). Put
\[
                    T_N=\gamma N/\log(2N).
\]
Link any pair of slots whose period gcd exceeds \(T_N\) (using \(\ge T_N\) instead is harmless). If slot j is isolated, choose a row with nonzero coefficient \(cL^t\) on it. Multiply its affine row by the product of all other period annihilators; on \(G_{m_j}\), replace the factors by the gcd annihilators through the integer polynomial identity, and remove the invertible \(L^t\). Every feasible root \(x_j\) is in a fixed affine fiber of the nondegenerate integer matrix
\[
              c\prod_{\ell\ne j}(L^{\gcd(m_j,m_\ell)}-I),
\]
with empty product allowed. The affine fiber has at most \(C_0^2\exp(H(s-1)T_N)=\exp(o(N))\) points. Restrict its actual amplitude to that fiber. The pointwise W6 bound gives \(\ell^1\) mass \(O(e^{-cN})\), uniformly for all sufficiently large N. This restriction leaves the score identical, before any Fourier inversion. Then ordinary uniform-character Fourier inversion and a single improved sup factor, with all other transforms bounded by \(O(N)\), give \(|S|\le O(N^{s-1}e^{-cN})\). This step does not use a basis. Character multipliers preserve the fiber restriction and the improved sup. Summing all isolated tuples leaves an exponentially small normalized contribution.

For every other tuple its \(q\) clock components \(J_a\) each have at least two slots. Different components automatically have *all* pairwise gcds at most \(T_N\). Let \(A_j=C_jG_{m_j}\subset\Gamma=G_M^r\) in the common carrier, and \(B_a=\sum_{\ell\notin J_a}A_\ell\). A uniform global dual character conditioned on its complete restriction to \(B_a\) pulls back under \(C_j\) to a uniform extension fiber on \(G_{m_j}\) over \(K_j=C_j^{-1}(B_a)\). This is the exact agreeing-character extension argument: the pullback on \(K_j\) includes annihilation of \(\ker C_j\), so no index multiplier appears. Since every outside-group image is killed by its period annihilator, multiplying as in the isolated slot case gives the subgroup containment
\[
 K_j\subset\ker\left(c\prod_{\ell\notin J_a}(L^{\gcd(m_j,m_\ell)}-I):\mathbb T^2\to\mathbb T^2\right).
\]
Thus every element has order dividing the determinant, at most \(C_0^2\exp(H(s-1)T_N)\le\exp(\alpha_1N/\log(2N))\) for sufficiently large N. By the inherited mixed-order affinity and annihilator expansion, *every* such conditional energy \(\mathbb E(|\widehat f_{m_j}(\gamma\circ C_j)|^2\mid\gamma|_{B_a})\) is bounded by an absolute fixed constant. Choose two distinct slots in each component and use conditional Cauchy--Schwarz, bounding the other \(|J_a|-2\) factors by \(O(N)\). The other component factors are measurable with respect to the conditioning. Remove components one by one using their original conditioning subgroups; this bounds the integral of the full product of absolute transforms by
\[
                     |S(\mathbf m,\eta)|\le C N^{s-2q}.                  \tag{2}
\]
This exact inequality follows from the uniform conditional energy, not joint independence of transforms; none is asserted. It is valid without any rank condition and with no carrier frequency restriction.

## 3. Count all nonisolated tuples at the fine threshold

Fix a labeled graph with q nontrivial components and a spanning tree for each component. An edge gcd >T_N forces the ratio of the two periods to be a reduced positive rational with numerator and denominator at most \(b_0N/T_N=O(\log(2N))\). There are \(O((\log(2N))^2)\) such ratios per edge, and exactly \(s-q\) forest edges. A choice of the q representative root periods, each with O(N) possibilities, and these ratios determines every clock in the tuple (invalid/nonintegral choices only overcount). With finitely many graphs and forests at fixed s, the total number with q components is
\[
             O\big(N^q(\log(2N))^{2(s-q)}\big).
\]
By (2), after normalization its contribution is \(O(N^{-q}(\log(2N))^{2(s-q)})\). Sum over the finite possible values \(1\le q\le\lfloor s/2\rfloor\), obtaining \(O(N^{-1}(\log(2N))^{2s-2})\), plus the isolated exponential part. This is (1). For s=1 every slot is isolated, yielding the stronger bound. Fine threshold costs only logarithms at fixed order and eliminates any exceptional clock sector. In particular no unfavorable factor from basis determinant or conditional index occurs anywhere in this proof.

## 4. Every primitive geometric equality stratum, no partial bases

Use the exact finite partition-lattice equality expansion from the primitive distinct-orbit theorem TRACE1898 (including its sparse polynomial companion), allowing the arbitrary monomial dates. For an equality partition all labels in a nonsingleton group have the same least period, and all their reroot shifts are unique modulo that period by primitivity. At fixed shifts fuse its amplitudes into \(g_B=\prod_{j\in B}f_m\circ L^{\ell_j}\) and its vector column into \(F_B=\sum_{j\in B}C_jL^{\ell_j}\). The summation is exact without double counting. If \(k=|B|\ge2\), counting Cauchy and pointwise bounds give \(\|g_B\|_1\le C e^{-(k-2)(H-\kappa)m/2}\), \(\|g_B\|_2\le C e^{-(k-1)(H-\kappa)m/2}\). A triple-or-larger group therefore gives exponentially small transform sup. All other fused transforms have O(1) sup and singleton transforms O(N), so ordinary Fourier inversion deletes every such term even after all fixed-order polynomial clock and lag costs.

For a doublet, if its fused column is not identically zero as a map on \(G_m\), select a row whose coefficient is a nonzero map. With one or two original bounded monomials, reduce the relative exponent modulo m to \(|d|\le m/2\). Removing a common unimodular power leaves \(aI+bL^d\) with bounded integers. If it is nonzero then it is invertible over \(\mathbb R\) (irrational eigenvalues of L for nonzero d; d=0 is a nonzero scalar). Its absolute determinant is bounded by \(C e^{Hm/2}\) from the exact eigenvalues; hence so is the kernel on \(G_m\). If both coefficients are nonzero and the matrix vanishes as a map on \(G_m\), the determinant bound and \(|G_m|\asymp e^{Hm}\) force the matrix to be zero after shortest-lag reduction for sufficiently large m. These are precisely the already established two-term cases of TRACE1898's sparse polynomial theorem. Condition on all other row characters and take the uniform selected row character. The doublet factor sees a translate of the dual image of the nonzero row map, of index equal to its kernel size. Plancherel/Cauchy then give
\[
 \mathbb E|\widehat g_B|\le\sqrt{|\ker D|}\,\|g_B\|_2
               \le C e^{-(H/4-\kappa/2)m}.
\]
No basis or other marginal requirement is involved. Take sup bounds on every other factor (even if it shares this character) and sum over all polynomially many clocks and lags. Every nonzero fused pair gives exponential deletion. This calculation also holds with extra equations inverted and fixed in advance.

The only remaining nonsingleton groups are zero fused doublets. Each has one possible reroot lag modulo m, since at a row with one original nonzero monomial the other must match its negative with the same exponent after fusion, and all other rows just test it. This uses the determinant argument above: for all sufficiently large m, no accidental zero map from a nonzero shortest-lag coefficient exists. These doublets disappear from the original affine constraint, even if they remain in extra equations; their transforms are bounded by O(1). With p such doublets there are at most O(N^p) choices of their common periods, with lags of the zero-column doublets uniquely determined by the clock tuple. There are u=s−2p remaining singleton columns, each still nonzero. Apply §§2–3 to the singleton network, with arbitrary original offsets and the fixed extra dual characters. No partial basis is needed. If u≥1, the normalized singleton sum is at most \(O((\log(2N))^{2u-2}/N)\), or exponentially small for u=1. The doublet clock cost after its own N^{-2p} normalization is O(N^{-p}), so the full normalized contribution is at most the right hand side of (1). If u=0, use directly the bounded doublet factors and N^{-p}; p≥1 for a nonempty network. Summing over the finitely many equality partitions preserves the bound. Inclusion--exclusion on equality pairs gives each exact partition, including all-distinct. We have not assigned actual all-root labels unique primitive shifts; the distinct part is for the genuine primitive least-period restriction only.

## Scope

The new power bound is unconditional at every fixed order for native *marked* affine monomial networks with nonzero columns. It combines exact W6 moduli and full-character transport, the actual bounded denominator Hellinger sum, uniform conditional energies for subgroup preimages, fine gcd counting and true primitive partition fusion. It does not remove a factor for an unmarked slot (zero column), arbitrary growing collections or unweighted unions of row selectors, arbitrary sparse polynomial columns of large row determinant, or unspecified approximate nonlinear geometric balances. Nor does it prove the full native unweighted factorial trace sum, the pinned canonical pair scalar or the weak Sine₂ limit. Since the affine selector is exact and not a general all-root partition, solving all fixed-size nonzero-column marked networks is not by itself the complete BGS theorem.
