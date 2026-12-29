# The original two observers at every polynomial alphabet, and a sparsely filtered near-square-root-log echo

**Main result.** Keep the clean chronological pair \(D=Z^{N/K}\), \(E=(U_NZ^{b_0})^*D(U_NZ^{b_0})\), literal zero-twist \(\tau=10^{-80}\), odd \(K\mid N\). For any fixed nonzero tensor orders \(p,q\) in the sense \(p+q>0\), use the same two positive affine projections and balanced actual permutation complement as in the clean square-root-alphabet theorem. Write \(g=1-\|(P_D+P_E)/2\|\) on this space. There is still **no additional low bit or third date**.

1. For every fixed \(\varepsilon>0\), there is \(c_{\varepsilon,p,q}>0\) such that \(g\ge c_{\varepsilon,p,q}\) for all sufficiently large \(N\) when \(K\ge N^\varepsilon\) (the meaningful range is \(0<\varepsilon\le1\)).
2. Along any subpolynomial alphabet regime \(\log K=o(\log N)\), put \(J=\lceil2\log N/\log K\rceil+10\). There exist fixed sufficiently large \(C_0,C_1\) such that if \(K\to\infty\), \(A=C_0(J+1)\), and \(A^{40J}\le K\) eventually, then
\[
                        g\ \ge\ A^{-48J}                                  \tag{1}
\]
eventually. The constants may be enlarged for the fixed degree and literal system. In particular it suffices to have \(\log K\ge C_1\sqrt{\log N\,\log\log N}\) in this regime. For the concrete \(41\)-power alphabet \(K=41^{\lceil(\log N)^\gamma/\log 41\rceil}\), \(1/2<\gamma<1,\ N=41^n\), (1) is \(\exp[-O((\log N)^{1-\gamma}\log\log N)]=K^{-o(1)}\), stronger than a fixed negative power of \(K\). The source of this improvement is a shorter **genuine** test word of length \(\exp(O(J\log J))\), not an assumption of a uniform gap for subpolynomial alphabets.

Both conclusions persist on the tensor product of the relevant actual space with any auxiliary spectator representation for which the two cyclic generators have **scalar commutator**, independent of the spectator dimension. On the exact balanced permutation span tensored with a spectator one has its true spectator-only action, not an asserted gap. Without a spectator and with nonzero affine residues the balanced invariant line/span has scalar norm at most one half, so the bounds also apply on the whole space up to decreasing the constant. These theorems do not cover the clean pair at a fixed alphabet, fixed physical pin statistics, or an arbitrarily high degree simultaneously with a uniform constant.

## 1. Why the actual earlier echo inputs use only these two groups

Here \(\eta=1/K\), \(h=N/K\). The fixed-parameter polynomial proof uses **only the already proved smooth-symbol estimates and exact words**, not the previous three-projector theorem as a black box. The two-continuous-observer companion classifies all distinct pair marginals for the correct two limiting circles; the mixed two-grid sublinear chord lemma and exact opposite identity insertion of the clean square-root theorem close the balanced quantum step. In detail let \(N\to\infty\) along a hypothetical vanishing-defect sequence with \(h\le N^{1-\varepsilon}\). Pass to subsequences according to the behavior of \(N\eta^2=h^2/N\):

* If \(N\eta^2\to0\), use the clean calibrated word \(D^{-1}E^mDE^{-m}\) of the square-root-alphabet theorem. On a scalar-commutator spectator its value may be a scalar rather than identity. After extraction on the unit circle, the real signed phase sum therefore converges in law to a constant modulo one; its total range has length strictly less than one by that theorem's choice of calibration. Thus it is constant almost surely and its *variance* still vanishes. No conclusion that this constant must be zero is needed.
* If \(N\eta^2\to\kappa\in(0,\infty)\), use TRACE1986 §2 (10) and §3 (11)–(13). Its first commutator is of \(E^{\pm1}\) and \(D^{\pm1}\) alone; the second is with another full power of \(D\). It cancels the exact bare scalar and any spectator commutator scalar before taking the limit. The bounded one-shore symbol is \(\exp(i\kappa F_v)\) for \(F_v=T_vg_*-g_*\), a genuine fixed real nonconstant: the verified \(k_*=(7,-5)\) stripe has \(k_*\cdot e=-7\) in that source's physical coordinates. With \(v\) sufficiently small but avoiding the discrete periods the total signed phase has range strictly within one turn. These applications of the critical theorem do not use its third-date hypothesis in the construction of the word or its principal symbol.
* If \(N\eta^2\to\infty\), use TRACE1988 §§3–4 equations (13)–(16) and the final translate of \(g_j=\partial_e^j b_*\). The first echo is an exact word in the original \(E,D\) up to its named bare scalar; subsequent \(Q_i\) are iterated commutators with full \(D\)-powers. All bare/spectator scalars cancel at the second commutator (or at the additional last one). Since \(\eta\le N^{-\varepsilon}\), the smallest \(r\) with \(N\eta^r\le1\) is bounded in terms of \(\varepsilon\). The last full grid multiplier is chosen exactly as in TRACE1988 §4: according as \(N\eta^{r-1}\) has a bounded positive limit or tends to infinity, one uses \(j=r-2\) ordinary steps or \(j=r-1\) steps with last multiplier \(\lceil1/(N\eta^r)\rceil\). This gives bounded word length in full group powers and a bounded positive phase coefficient. Its final translate \(T_vg_j-g_j\) is nonconstant at the same actual stripe and can be made small enough in sup norm for the fixed tensor degree.

Thus all branches supply a **fixed nonconstant limiting real observable** whose signed class sum is almost surely constant. A spectator can be traced out before taking any classical limit: projective approximate invariance on the full vector gives trace-norm approximate invariance of all physical reduced densities. On every positive exact equality stratum, one-point Haar and distinct-pair product Haar apply because the physical marginal is invariant under both continuous groups (\(K\to\infty\), genuine powers, fixed-test Egorov). Its variance is \(\operatorname{Var}_{\rm Haar}(f)\sum_C m_C^2\); hence each class balances, impossible if \(p\ne q\). In the balanced case a pair has positive coincidence probability, the two-grid mixed chord lemma gives positive exact identity weight, and the normalized pulled-back vector after removing that pair is a countersequence in one lower actual degree. The spectator is unchanged and the lower actual permutation complement is retained. Base degree one contradicts the actual identity complement. This proves part 1 by the same compactness argument for every fixed \(\varepsilon\). Note the different *logical* inputs from the two previous three-date presentations: the analytic quantum words use the first two, but the prior macro-classification used more groups. The new two-group measure theorem is what allows deleting the third.

## 2. Shortening both costly stages of the growing-depth true word

We give details for part 2 since a fixed-depth constant cannot be silently extrapolated. Use exactly the physical integer-label rotation-algebra and notation of TRACE2000 §§1–2: \(e=Jv_0,\ q_*=|k_*\cdot e|=7,\ a_*=2\pi q_*,\ g_i=\partial_e^i b_*\), with \(b_*\) real analytic on a fixed positive strip and its \(k_*\) coefficient nonzero. Its integer-label Weyl evaluation and (3)–(4) hold at all odd dimensions for the same literal symbol; the \(41\) tower in that source specifies its example of the alphabet. No divisibility is used below beyond \(K\mid N\). We keep its exact fixed initial low coset (or remove \(b_0\) by conjugation). For the first \(j-1\) stages use exactly one high-group increment \(\eta\). The proof of TRACE2000 (6)–(10) with \(A=C_0(J+1)\) gives on radii \(\rho_i\ge\rho_1/2>0\)
\[
 \|g_i\|_{\rho_i}\le A^i,\quad
 \|\eta^{-i}B_i(u)-g_i\|_{\rho_i}\le A^{4i}(\eta+N^{-2}),
 \quad \|B_i(u)\|_{\rho_i}\le2\eta^iA^{4i}\quad(0\le u\le\eta).
 \tag{2}
\]
The only asymptotic smallness from that iteration is \(A^{4J}(\eta+N^{-2})=o(1)\), \(\eta A^4\ll1\), and the available radii cost \(O(1/J)\) per step; these follow from \(A^{40J}\le K\), \(J\to\infty\). In fact \(N\ge K\) and this leaves a large margin. The star-algebra right-generator estimates here use (2), not ordinary smooth-symbol comparisons on uncontrolled growing frequencies.

**Calibrate the last true increment.** Define the *single-copy, single-shift* strength \(\lambda_i=N\eta^{i+1}a_*^i\), not its \(K\)-fold sum. Take the least \(j\ge2\) such that \(\lambda_j\le A^{-8J}\). Eventually \(j>2\) because \(K=N^{o(1)}\). Such \(j\le J\) exists since \(\log\lambda_J=\log N-(J+1)\log K+J\log a_*\le-\log N+O(J)\), which is smaller than \(-8J\log A\). By minimality
\[
       a_* A^{-8J}/K<\lambda_j\le A^{-8J}.
\]
Take \(m=\max(1,\lceil A^{-16J}/\lambda_j\rceil)\), an actual integer, put \(\delta=m/K\), and replace **only the last** translation difference by \(T_\delta-I\). Then
\[
 A^{-16J}\le\lambda=m\lambda_j\le2A^{-8J},\qquad
       \delta\le K^{-1}+a_*^{-1}A^{-8J}<1.
 \tag{3}
\]
There are no fractional powers, and \(m\) counts as one full \(D^m\) letter.

The last right generator is exactly \(\operatorname{Ad}_{Q_{j-1}(u)}(T_\delta-I)B_{j-1}(u)\), \(0\le u\le\eta\). Normalize by \(\eta^{j-1}\delta\) instead of \(\eta^j\). Reserving the same \(d_0=\rho_1/(16J)\) derivative margins as in (2), its difference-quotient error before conjugation is at most
\[
  C d_0^{-1}A^{4(j-1)}(\eta+N^{-2})
          +C\delta d_0^{-2}A^{j-1}.
\]
Indeed the error in \(B_{j-1}/\eta^{j-1}\) loses one spatial derivative independent of \(\delta\); Taylor on \(g_{j-1}\) costs \(\delta\) times two derivatives. The normalized quotient itself is bounded by \(2C d_0^{-1}A^{j-1}\) using the first-order difference integral, no factor \(1/\delta\). Conjugation uses the *unchanged* \(Q_{j-1}\), generated by \(B_{j-1}\) of size \(\le2\eta^{j-1}A^{4(j-1)}\), over the unchanged integration interval \(u\le\eta\). TRACE2000 (3),(10) therefore bound its normalized extra error by \(C\eta A^{4(j-1)}d_0^{-3}\). Increasing \(C_0\) covers these estimates by \(A^{4j}(\eta+\delta+N^{-2})\) on a fixed positive strip. Evaluating the exact right-generator evolution by unitary Duhamel gives, for the resulting true one-body word \(Q\),
\[
 \|Q-\exp(i\lambda a_*^{-j}\operatorname{Op}_N g_j)\|
       \le \lambda a_*^{-j} A^{4j}(\eta+\delta+N^{-2}).              \tag{4}
\]
This follows by integrating \(N\eta^{j-1}\delta\) over \(u\in[0,\eta]\), which equals \(N\eta^j\delta=mN\eta^{j+1}=\lambda/a_*^j\). Since \(j>2\), the bare scalar from the first commutator has already cancelled, even with the scalar-commutator spectator. A conjugate by any true \(D\)-power has the same error with the corresponding translated \(g_j\).

**Sparse true mesh, not a sum over all \(K\) translations.** Choose \(R=\lceil C_2 J\log A\rceil\) with \(C_2\) fixed large enough for the native strip width. Eventually \(2q_*<R\ll K\). For \(0\le l<R\), let \(t_l\) be the nearest genuine mesh point to \(l/R\), so \(|t_l-l/R|\le1/(2K)\). Choose fixed \(t>0\) small enough that \(t(p+q)\|b_*\|_0<\pi/2\), and signed integer weights
\[
               w_l=\left\lfloor \frac{t\cos(2\pi q_*l/R)}
                                         {R\lambda}+\frac12\right\rfloor .
\]
Use the ordered product of the actual conjugates \([T_{t_l}Q]^{w_l}\), allowing inverse words. The total number of repetitions is at most \(t/\lambda+R\le C A^{16J}\). A depth-\(j\) commutator word has \(O(2^j)\) full-power letters; including the two conjugations per nonzero weight this gives length at most \(A^{18J}\) eventually. This is the location of both savings: a calibrated last **integer** increment avoids a \(K\) factor in repeats, and analytic off-stripe decay permits \(R\) rather than \(K\) conjugating centers.

Telescoping (4) over the repeats uses \(\lambda\sum |w_l|\le t+R\lambda=O(1)\); the total error is at most \(C a_*^{-j} A^{4J}(\eta+\delta+N^{-2})=o(1)\) by (3). The product of selfadjoint exponentials can be merged with error bounded by half the sum of pairwise commutator norms, by bounded-unitary Duhamel (TRACE2000 (17)). The sine Weyl commutator bound and a fixed strip margin give total \(O(N^{-1}a_*^{-2j}A^{2J})=o(1)\). Rounding the integer repeats costs at most \(C R\lambda a_*^{-j}A^J=o(1)\) in the absolute Fourier norm of the aggregate exponent. Replacing the *symbol* translation \(t_l\) by \(l/R\) in that aggregate costs at most \(C a_*^{-j}A^J/K=o(1)\), using one derivative on a fixed smaller strip. The actual words have not been replaced by non-grid controls.

For the remaining exact \(R\)-point Fourier sum, the positive and negative \(q_*\) classes are distinct. All aliases outside the precise \(\pm q_*\) stripes have \(|k|\ge cR\), since the translating direction \(e\) is a fixed integer vector. Their absolute Fourier mass after normalization is bounded by \(C a_*^{-j}A^J e^{-c'R}=o(1)\) on a smaller fixed strip. This is why a sparse set of rounded translates suffices even as \(j\to\infty\). On a subsequence \(j\equiv v\bmod4\) the resulting generator converges to the same fixed real nonconstant \(tF_v\) as TRACE2000 (19):
\[
 F_v=\tfrac12\left[i^v\sum_{k\cdot e=q_*}\widehat b_*(k)e_k+
                 (-i)^v\sum_{k\cdot e=-q_*}\widehat b_*(k)e_k\right].
\]
The actual \(k_*\) stripe never vanishes, and \(\|F_v\|_\infty\le\|b_*\|_0\). The bounded-parameter fixed-symbol product approximation therefore gives one-actual-shore operator-norm approximation to \(\operatorname{Op}_N(e^{itF_v})\) with \(o(1)\) error. This real fixed-frequency phase, not the growing \(g_j\), is what may be tested in a Husimi limit.

## 3. From the shorter actual word to the quantitative gap and attainable pulses

If projection loss were \(O(A^{-48J})\) along a bad sequence in any fixed degree, each full \(D,E\) power would move its vector up to phase by \(O(A^{-24J})\). The genuine word has zero affine exponent sum and length \(\le A^{18J}\); its projective error tends to zero, uniformly in spectator dimension. It actually acts as identity on the scalar-commutator spectator. All the previous class-variance steps apply with \(tF_v\), since \(K\to\infty\) and \(t\) keeps the total range strictly within one turn. In the balanced case the positive opposite-pair coincidence atom strips an exact identity pair with norm bounded below on a subsequence; a finite normalization keeps the lower-degree loss \(O(A^{-48J})\), not merely \(o(1)\). Induction excludes every such sequence, so (1) follows. The argument for \(\log K\ge C_1\sqrt{\log N\log\log N}\) is elementary: for \(K=N^{o(1)}\), \(J\le3\log N/\log K\) eventually and \(\log A\le2\log\log N\); taking \(C_1^2>240\) and increasing it for fixed constants ensures \(40J\log A\le\log K\). The proof needs the stated asymptotic margin; it does not prove (1) when \(\log K\asymp\sqrt{\log N}\) without the \(\sqrt{\log\log N}\) factor.

Without a spectator, the two-date open and attainable closed pulse conclusions of the square-root companion apply with \(c_{\varepsilon,p,q}\) in part 1 and with block contraction at most \(1-c A^{-48J}\) in part 2. Exact full-modulus closing is supported on the known high-mark gauge coset, uniform there with mass \(K^{-2}\) and impossible off it; no fair low bits were introduced. For example the conditional error on attainable targets in part 2 is bounded by \(C K^2 \exp(-c t A^{-48J})\) after \(t\) genuinely marked dates. This concerns actual mark ensembles, not the unmarked matrix's eigenphase correlations.
