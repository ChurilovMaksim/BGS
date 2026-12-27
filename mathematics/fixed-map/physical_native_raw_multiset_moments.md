# Native unweighted multiset-matched higher moment sectors from a one-copy gap

**BGS-TRACE-665.** See the [collision-sensitive proof](physical_native_raw_multiset_collision_gap.md) for the strongest growing-order estimate.
## M1. Statement

Let Q be a complex n-by-n unitary and P=|Q|² (entrywise). Assume the singular norm of P on constants-perp is at most \(\delta<1\). On \(\mathcal E_r=\operatorname{End}((\mathbf C^n)^{\otimes r})\), put \(T=\operatorname{Ad}(Q^{\otimes r})\), J the diagonal-unitary twirl, and \(\mathcal I\) the subspace invariant under \(\operatorname{U}(n)\) in this representation. Then for \(n\ge2,\ 1\le r\le n\),
\[
 \left\|JTJ|_{\operatorname{ran}J\ominus\mathcal I}\right\|
 \le 1-\frac{c_\delta}{r^4(1+\log n)^2}.
\]
\(\dim\mathcal I=r!\). Define \(p_r=r!n^r\) and \(g=c_\delta/[r^4(1+\log n)^2]\). In the exact rooted history expansion of \(|\operatorname{Tr}Q^m|^{2r}\) the signed subtotal on which the multiset of the r left labels equals the multiset of the r right labels at **each** date is \(r!+O(p_r e^{-gm})\). Matchings can vary with the date; no multiplicities are inserted, including on collisions. It works for varying r provided \(r^5(1+\log n)^3=o(m)\). This is an exact selected raw sector, not averaged physical trace statistics.

## M2. Dirichlet form reduction by root-weight orthogonality

Denote by D the differential of this unitary representation extended complex-linearly to all n-by-n matrices; explicitly \(D(X)v=[\sum_{j=1}^r X^{(j)},v]\). Endow \(\mathcal E_r\) with its Hilbert–Schmidt structure. The subspace J is diagonal torus weight zero: a basis element is the matrix unit between r-tuples with identical occupation counts. For \(v=Jv\), \(D(E_{xx})v=0\) while \(D(E_{xy})v\) has weight \(e_x-e_y\) for \(x\ne y\); these are mutually orthogonal also across opposite orientations. Put \(H_s=Q^*E_{ss}Q\). By expanding H_s and squaring,
\[
 \sum_s\|D(H_s)v\|^2=\sum_{x\ne y} W_{xy}\|D(E_{xy})v\|^2=:E_W(v),
 \qquad W=P^tP.
\]
The commuting self-adjoint generators \(D(H_s)\) have joint integer weights given by differences of two r-element occupation counts. Each has combined squared norm at most \(2r^2\), with simultaneous kernel \(T^*\operatorname{ran}J\). Hence for \(v\in J\),
\[
 E_W(v)\le 2r^2\|(1-J)Tv\|^2.
\]

## M3. Comparison with the complete Casimir via unitary transport on paths

Lazy W-walk \(W_0=(I+W)/2\) has uniform stationary measure and orthogonal norm at most \((1+\delta^2)/2\). Choose \(L\le C_\delta(1+\log n)\) so \(W_0^L(x,y)\ge1/(2n)\) entrywise: subtract the rank-one constant matrix, take operator norm and test basis vectors. Sample x,y independently uniform, then an L-step bridge conditioned on those endpoints. Relative to stationary unconditioned paths the density is \(1/(nW_0^L(x,y))\le2\). For x=y the derivative is zero on J and needs no path. Otherwise remove chronological loops to leave a simple consecutive path from x to y; each remaining edge was traversed, with the original cost counted at least once.

For oriented distinct a,b write \(F_{ab}=E_{ab}-E_{ba}\) and \(U_{ab}(\theta)=\exp(\theta F_{ab})\). The signed transpositions \(U_{ab}(\pi/2)\) swap coordinate axes up to signs. Along a simple path from x to y, the ordered product along all but its final edge maps the predecessor of y to x up to sign and fixes y. Thus \(U_{xy}(\theta)\) is a product of the transport, a final-edge rotation by \(\theta\) or \(-\theta\), and the reverse transport; at most \(2L\) factors, with every used edge present at most twice. For unitaries \(V_i\), telescoping with unitary left prefixes gives \(\|(V_1\cdots V_b-I)v\|\le\sum_i\|(V_i-I)v\|\), with the original v in all terms. For any angle |a|≤π/2 one has \(\|(e^{aD(F_{xy})}-I)v\|\le |a|\,\|D(F_{xy})v\|\). Conversely \(\|D(F_{xy})\|\le2r\) and for \(\theta=1/(4r)\) the spectral theorem and \(|e^{iu}-1|\ge |u|/2\) for |u|≤1 give \(\|D(F_{xy})v\|\le 8r\|(e^{\theta D(F_{xy})}-I)v\|\). Root orthogonality gives \(\|D(F_{ab})v\|^2=\|D(E_{ab})v\|^2+\|D(E_{ba})v\|^2\). Applying Cauchy to at most 2L factors, averaging the bridge, multiplying by n, and using stationarity at each of L dates therefore gives
\[
 \frac1n\sum_{x\ne y}\|D(E_{xy})v\|^2\le C r^2 L^2 E_W(v).
\]
In this calculation the expected cost for one unconditioned step is \(n^{-1}\sum_{a,b} (W_0)_{ab}\,\|D(F_{ab})v\|^2=n^{-1}E_W(v)\), by symmetry and absence of self cost. Both norms at the complete-graph end sum over oriented pairs; an immaterial factor two may be dropped.

## M4. Complete Casimir and return to the physical sector

Since \(D(E_{xy})^*=D(E_{yx})\) and the diagonal terms annihilate v, the complete graph energy before division by n is the Casimir quadratic form. For completeness, \(\sum_{xy}D(E_{xy})D(E_{yx})\) commutes with the Lie action by the elementary commutator rule. On any highest-weight vector with dominant integral weight \(\lambda_1\ge\cdots\ge\lambda_n\), the raise-after-lower terms for x<y produce \(\lambda_x-\lambda_y\) and the others give zero; the diagonals sum \(\sum_i\lambda_i^2\). Hence its scalar is \(\sum_i\lambda_i^2+2\sum_{i<n} S_i\), \(S_i=\sum_{j\le i}\lambda_j\), because the center acts trivially and \(\sum\lambda_i=0\). For a nonzero such weight every \(S_i\ge1\): a zero partial sum in a sorted list of total zero forces both blocks to consist of zeros, by comparing their averages. The Casimir on the complement of the invariants is at least \(2(n-1)\). The invariant endomorphisms have dimension r! by Schur–Weyl duality at n≥r. The group-theoretic inputs here can alternatively be taken in their standard finite-dimensional unitary forms. Combining M2–M4 proves M1: \(\|JTJv\|^2=\|v\|^2-\|(1-J)Tv\|^2\). The rank of J is at most \(r!n^r\) because for an r-tuple on the left at most r! right tuples share its multiset.

For the literal original physical map U with \(Q_{\rm full}=\operatorname{Ad} U=1\oplus Q'\) in the centered Weyl basis, G supplies an n-independent \(\delta\) to \(P=|Q'|^2\) on n=N²−1. Apply M1 to \(Q'\). The full physical raw \(|\operatorname{Tr}U^m|^{4r}\) selected all-date multiset-match subtotal is
\[
 \sum_{j=0}^r \binom rj^2\,j! + O\!\left((r!n^r)4^r\,\exp\{-c_\delta m/[r^4(1+\log n)^2]\}\right).
\]
Each loop is identically zero or always nonzero because block diagonal; the multiset condition forces both sides to have the same number j of nonzero loops. Sum independently over choices of loop positions, not over datewise permutations. For r=1 the leading term 2 agrees with the all-date exact matching in Y.

## M5. Signed sector with defects

On the invariant complement and at a specified set B of mismatched dates, insert the projections \(I-J\) on B and J on its complement. At least \(m-2|B|\) edges use the gap. If \(|B|<m\), trace can be taken on the range of J (rotate to a matched date), so the bound is \(p_r(1-g)^{m-2|B|}\), not a full \(n^{2r}\) factor. On invariants only empty defect set contributes. Consequently for every collection of defect counts contained in \(0,\ldots,k\) with \(k\le m/4\) and \(H(k/m)\le g/4\), the sum of all included exact-status patterns equals \(r!\) if zero is allowed (zero otherwise), up to \(p_r e^{-gm/4}\). In particular for fixed r one can take \(k\) of order \(m/[(1+\log n)^2(1+\log\log n)]\) with sufficiently small coefficient, without freezing the pairing. In the complete physical trace use the same zero-loop count as M4 when k<m, because unmatched zero counts force a mismatch on every date. No claim concerns the complement or the full form factor.

## M6. Dimension-free gap via the interchange theorem

The factor \((1+\log n)^2\) in M1 can be deleted. Here is a separate proof with a primary imported theorem. Set \(\gamma=1-\delta^2\), and let \(A\) denote the projection onto S_n invariants on \(\operatorname{ran}J\), for the unitary action by simultaneous permutation of labels. On \(\operatorname{ran}J\) the signed transposition \(\exp(\pi F_{ab}/2)\) acts exactly as the permutation matrix of (ab), since the extra diagonal signs act trivially in weight zero. Its difference norm squared is at most \((\pi/2)^2(\|D(E_{ab})v\|^2+\|D(E_{ba})v\|^2)\). By Caputo–Liggett–Richthammer, *Proof of Aldous' spectral gap conjecture*, JAMS 23 (2010), Theorem 1.1, the interchange operator \(\sum_{a<b}W_{ab}(I-\rho((ab)))\) on any unitary S_n representation has gap at least \(\gamma\) on the complement of the invariants. Indeed their operator is on the regular representation, which contains each irreducible, and its single-particle Laplacian is \(I-W\) (diagonal edges cost zero). The graph is connected because the latter has positive gap. Their primary PDF theorem is at https://www.stat.berkeley.edu/users/aldous/260-FMIE/Papers/caputo.pdf p. 4 (printed article p. 834). Hence
\[
 \gamma\,\|v-Av\|^2
 \le \frac12 \sum_{a<b}W_{ab}\,\|\rho((ab))v-v\|^2
 \le \frac{\pi^2}8 E_W(v).
\]
Write \(w=Av\). Permutation invariance makes \(\|D(E_{ab})w\|^2\) constant on distinct oriented pairs. If \(v\perp\mathcal I\), then \(w\perp\mathcal I\) since \(A\) fixes \(\mathcal I\). As \(\operatorname{Tr}W\le1+(n-1)\delta^2\), the off-diagonal weight is at least \((n-1)\gamma\). M4 therefore gives \(E_W(w)\ge\gamma n^{-1}\sum_{a\ne b}\|D(E_{ab})w\|^2\ge\gamma\|w\|^2\) for \(n\ge2\). Meanwhile \(E_W(v-w)\le2r^2\|v-w\|^2\) by M2's generator identity. The triangle inequality in the edge norm and the preceding estimates give
\[
 \|v\| \le \|v-w\|+\frac{\sqrt{E_W(v)}+\sqrt{E_W(v-w)}}{\sqrt\gamma}
 \le C\frac r\gamma\,\sqrt{E_W(v)}.
\]
M2 now yields a singular gap \(\gtrsim\gamma^2/r^4\), independent of n. No Kac or U(n) generalized Aldous conjecture is used; only the discrete weighted interchange theorem. Context for comparison: Nakata–Hirche–Morgan–Winter, arXiv:1502.07514, for two specific mutually unbiased bases and second designs; Alon–Puder arXiv:2603.00353 addresses a different unitary-group Kac/edge-Haar spectral gap and is not an input. An elementary log-free-in-n alternative via product coordinate walk on ordered injections has been shown by assignment_audit for \(n\ge8r^2\), with an extra \((1+\log r)^2\) in r; M3 is the self-contained all-(n,r) route.

All conclusions M1, M4 and M5 improve by setting \(g=c_\delta/r^4\). For fixed r, selected mismatch budget can now be any sufficiently small fixed positive fraction of dates, and errors at m comparable to N are exponential. Varying r is permitted for the exact-match marked sector provided \(r^5\log(n+1)=o(m)\). The proof also allows time-dependent Q_j with common \(\delta\): the invariant subspace is the same on each date, and products of complement compressions obey the same trace bound. For fixed r, arbitrary exact mismatch sets containing a positive fraction of adjacent jointly matched dates have the exponentially small per-pattern subtotal, and a subexponential family preserves it.

## M7. Indistinguishability by one-copy probabilities, even with all fixed-order sector laws

For each abstract dimension n, let \(F_{xy}=n^{-1/2}e^{2\pi i xy/n}\) for \(x,y\in\mathbb Z/n\). Let \(B=DF\), where D is diagonal with \(D_{xx}=e^{\pi i x^2/n}\) for even n and \(D_{xx}=e^{\pi i x(x-1)/n}\) for odd n; each is periodic on the representatives. F and B have **exactly the same** entrywise modulus, the flat bistochastic kernel. Thus all fixed-order multiset sector laws of M1–M6 (including the defects) hold for both with identical error bounds. Yet for every m congruent to 4 modulo 12, \(F^m=I\) by bare Fourier inversion, so \(|\operatorname{Tr}F^m|^2=n^2\). Meanwhile with the clock Z and shift X, conjugation by F sends \(X\mapsto Z,\ Z\mapsto X^{-1}\); conjugation by D sends \(X\mapsto\alpha XZ,\ Z\mapsto Z\) for a scalar \(\alpha\) of modulus one. Thus \(\operatorname{Ad}B\) acts by a monomial map on the \(X^aZ^b\) basis with label matrix \(S=\left(\begin{smallmatrix}0&-1\\1&-1\end{smallmatrix}\right)\), of order three. For these m the fixed labels satisfy \(-b=a,\ a-b=b\), hence \(3b=0\). Since \(\operatorname{Tr}\operatorname{Ad} B^m=|\operatorname{Tr}B^m|^2\), the modulus is at most \(\gcd(n,3)\), and is exactly 1 if \(3\nmid n\), because the only fixed label is the identity with phase one. We can choose such m within 12 of any desired diverging clock, including \(m\asymp\sqrt n\) as in the actual Weyl-label problem. These abstract comparison matrices are **not** asserted to be native Weyl adjoint matrices. They prove that a proof using only the one-copy transition kernel, even combined with the entire fixed-order multiset-sector asymptotics, cannot predict the full trace; quantitative control of the signed mismatched complement specific to the actual phases is necessary.

## M8. Elementary representation details for M4

No classification theorem is needed for either step. The Casimir is a positive self-adjoint operator commuting with the action, so each nonzero eigenspace is stable under every D(E_ab) and the standard diagonal torus. Choose a lexicographically maximal weight in the finite set of weights occurring there. D(E_ab) annihilates that weight vector if a<b because it would increase the lexicographic order. Then, for adjacent a<b=a+1, the relation \([D(E_{ab}),D(E_{ba})]=D(E_{aa})-D(E_{bb})\) shows \((\lambda_a-\lambda_b)\|v\|^2=\|D(E_{ba})v\|^2\ge0\). Thus the weight is dominant automatically, and the M4 Casimir evaluation is valid. If that chosen weight is zero the eigenvalue is zero, a contradiction. The zero eigenspace is the invariant space because its vectors are killed by all D(E_ab) and by exponentiation by all unitary matrices.

For its dimension, an invariant C commutes with \(A^{\otimes r}\) for all invertible complex A by complex-linear differentiation, exponentiation and polar decomposition, hence all A by density. Its action on \(e_1\otimes\cdots\otimes e_r\) is a combination of the r! permutations of that tensor, by the torus weight. Since \(n\ge r\), every standard basis tensor is the image of this vector under some \(A^{\otimes r}\) (A need not be invertible). Thus C agrees everywhere with that same combination of slot permutation operators, and independence follows already at this single tensor.

## M9. Complex damping up to the boundary layer

For the fixed Q or a time-dependent Q_j with common gap, let \(F(z_0,\dots,z_{m-1})\) be the complete signed history polynomial giving a factor z_j whenever the two r-tuples fail the multiset match at date j (otherwise 1). In particular \(F(1,\dots,1)\) is the undamped trace moment, and \(F(0,\dots,0)\) is M1. For all \(|z_j|\le1\), on the complement of the invariants its transfer is a product \(A_{z_j,j}=(J+z_j(1-J))T_j\). If \(\|(1-J)T_j v\|\ge\sqrt g/4\) for unit v, the first stage loses squared norm at least \(g(1-|z_j|^2)/16\). Otherwise \(JT_jv\) has norm at least \(\sqrt{1-g/16}\), so using the gap bound as a lower bound for leakage from its range,
\[
 \left\|(1-J)T_{j+1}A_{z_j,j}v\right\|
 \ge \sqrt g\sqrt{1-g/16}-\sqrt g/4\ge\sqrt g/2
\]
after reducing g≤1; now the second stage loses at least \(g(1-|z_{j+1}|^2)/4\). Thus each disjoint adjacent pair contracts by at least a constant times \(g\min(1-|z_j|^2,1-|z_{j+1}|^2)\). Taking the trace,
\[
 |F(\mathbf z)-r!|
 \le n^{2r}\exp\left(-c g \max_{\mathcal M}\sum_{\{j,j+1\}\in\mathcal M}
                \min(1-|z_j|^2,1-|z_{j+1}|^2)\right),
\]
where \(\mathcal M\) are disjoint adjacent pairs on the cycle; cyclically rotate the trace to begin outside a crossing edge. When z is common the bound is \(n^{2r}e^{-cgm(1-|z|^2)}\). Thus for bounded r at m comparable to N the exact complex-marked law approaches its universal value for every \(1-|z|\gg(\log N)/N\). One should not infer continuity to z=1 uniformly in n: M7 diagnoses precisely such an unweighted boundary obstruction to deductions from the absolute matrix.
For the physical Q_full with isolated zero the count of j nonzero histories may differ on the two sides. If it differs, the histories mismatch on **every** date, so the complete such subtotal is multiplied by \(\prod_j z_j\) and its unweighted magnitude before multiplying is at most \((1+n)^{2r}\) by the unitary trace bound and binomial expansion. Hence the physical analogue of M9 has the universal leading sum from M4 and harmless dimension factor \(O((1+n)^{2r}4^r)\); the unequal zero-count terms are actually exponentially smaller on the same scale.

### Exact fixed-label phases in M7

There is no loss in the comparison bound at dimensions divisible by three. For the selected clocks \(m\equiv4\pmod{12}\), \(|\operatorname{Tr}B^m|^2=0\) at odd **dimensions** \(n\) divisible by three, and \(=3\) at even dimensions \(n\) divisible by three. In contrast, at every clock \(3\mid m\), the scalar return gives \(|\operatorname{Tr}B^m|^2=n^2\). Indeed \(B X B^*=Z\) and \(B Z B^*=\alpha^{-1}Z^{-1}X^{-1}\); three conjugations fix X and Z as operators, so \(B^3\) is scalar. For \(3b=0\) modulo n the phase of the fixed basis element \(X^{-b}Z^b\) under one conjugation is \(\alpha^{-b}\exp(\pi i\,b(3b+1)/n)\), by \(ZX=e^{2\pi i/n}XZ\). For odd n, \(\alpha=1\) and summing the three phases gives zero because \(2\) is invertible and these are all cube roots. For even n, \(\alpha=e^{\pi i/n}\), leaving \(\exp(3\pi i b^2/n)=1\) because \(n/3\) is even. For the selected clocks \(m\equiv4\pmod{12}\), the adjoint agrees with its first power exactly. This sharpens the comparator only; the fixed-map nonclaim is unchanged.

### Stronger growing-order estimate

See the separately checked collision proof in the companion note. For \(n\ge16r^2\) it gives \(g\gtrsim_\delta 1/(r^2\log^2(2r))\) by an elementary argument, or \(g\gtrsim_\delta 1/r^2\) using the same weighted interchange theorem. Thus for exact match the candidate physical sector allows relative \(o(1)\) error at orders \(r\) satisfying \(r^3\log N=o(N)\). For M9 take \(m\ge2\) in the common-parameter estimate.

## M10. Signed cancellation of genuinely switching pairings

In the nonzero-chord model, for each global slot permutation \(\pi\in S_r\), let \(d_\pi\) count the dates on which that single matching of the two rooted r-tuples fails (one defect per date, not per coordinate). Let \(d_*\) count dates at which **no** permutation matches, i.e. mismatched multisets. Then \(d_*\le d_\pi\) always. For every fixed r and sufficiently small fixed \(\epsilon>0\), uniformly \(0\le k\le\epsilon m\) and \(m\asymp N\), the native signed subtotal on
\[
             d_*\le k<\min_{\pi\in S_r}d_\pi
\]
is exponentially small. In particular with k=0, even though pairings may change at each date, the total of histories for which genuine changes are necessary is exponentially small. At k=0, for growing r with \(r^3\log N=o(N)\) and \(n=N^2-1\), this remains \(o(r!)\) uniformly. In the full physical \(|\operatorname{Tr}U^m|^{4r}\) the same relative statement holds with normalization \(\sum_{j=0}^r\binom rj^2j!\). This is a cancellation statement about **matched** paths, not about the mismatched complement of the full trace moment.

Proof for fixed r. For one given \(\pi\), the exact all-match compression is \(P^{\otimes r}\), has unique fixed constant and singular gap \(\delta\) on its complement. For each exact set of defects, insert at its dates the complementary projection. This kills the constant component as soon as the defect set is nonempty. As in M5, summing the norm bound over \(\le k\) defects gives \(1+O(e^{-cm})\) for the signed subtotal of \(d_\pi\le k\). For any subset \(\mathcal S\) of at least two distinct permutations, use exact defect patterns for each \(\pi\in\mathcal S\). All projections at any one date are diagonal in the tuple index, hence commute; projections at dates when all are matched equal the single common intersection \(J_{\mathcal S}\). The row labels there are constant on the equivalence classes of slot permutations generated by the relative permutations. At least one class has size \(l\ge2\). The restriction \(J_{\mathcal S}T J_{\mathcal S}\) in these free labels is the tensor product of the Hadamard powers \(P^{\circ l}\) over the equivalence classes: the left rows and matched right rows cancel their phases exactly and multiply l equal transition probabilities. For \(l\ge2\), \(P^{\circ l}\) has singular norm at most \(\gamma_0^{l-1}\), where \(\gamma_0=\sup_{xy}P_{xy}\le\delta+(1-\delta)/n<1\); dominate its entries by \(\gamma_0^{l-1}P\) and test nonnegative absolute vectors. The other classes cost at most one. At least \(m-2|\mathcal S|k\) edges have intersection at both dates. Thus each exact-pattern term has modulus at most \(n^{2r}\gamma_0^{m-2|\mathcal S| k}\). There are at most \((\sum_{j\le k}\binom mj)^{|\mathcal S|}\) pattern choices. At fixed r the total is exponentially small for k/m small enough because \(|\mathcal S|\le r!\) is fixed. Exact finite inclusion-exclusion over these global matching events gives \(r!+O(e^{-cm})\) for the signed subtotal \(\min_\pi d_\pi\le k\). Subtract from M5–M6 on \(d_*\le k\).

Growing r with k=0: each of the r! global match events has nonnegative weight and total \((\operatorname{Tr}P^m)^r\). An intersection of two distinct events forces at least two of the r rooted loops to coincide identically. Its mass is at most \(\sum_u |A(u)|^4(\sum_u |A(u)|^2)^{r-2}\), where \(|A(u)|^2\le\gamma_0^m\) and \(\sum_u|A(u)|^2=1+O(n\delta^m)\). Pairwise Bonferroni suffices because the integrand in this union is nonnegative. The total relative overlap error is \(O(r!\gamma_0^m(1+n\delta^m)^{r-1})=o(1)\). Compare with the sharper C1/C5 all-multiset result. For the isolated zero chord and k<m, the two nonzero loop counts necessarily agree and the positions of zero loops define the decomposition. A permutation failing to pair the zero positions fails every date, so the global permutation condition reduces to the nonzero slots without any extra multiplicity.
