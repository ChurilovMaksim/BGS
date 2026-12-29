# Critical all-clock network cancellation from conditional energy of clock components

**Companion to BGS-TRACE-1901.** Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


This strengthens the actual raw two-basis network deletion and the selected four-slot zero-sum theorem. The critical size \(s=4r\) (and \(s=4r+1\)) can now be included in a monomial coefficient class, **without** using the signed zero-sum equation on the clocks. The key is to condition on the complete character restrictions of all other clock components, not just on a single common subgroup. This gives a gain even in the previous critical case where the raw two-basis estimate alone only bounded the normalized total.

## 1. Inputs and statement

Use the literal native odd-dimensional map, fixed \(\tau=10^{-80}\), a fixed positive macroscopic band \(a_0N\le m_j\le b_0N\) with \(b_0\le5\), and its actual primitive or full rooted W6 amplitudes \(f_m\) or their conjugates. The previously independently reviewed exact native inputs are the full-character supremum cap \(O(N)\), quadratic root energy \(O(1)\), and pointwise bound \(O(e^{-(H-\kappa)m/2})\). Use also the genuine native support-sensitive Hellinger decay and bounded-rational-order positive displacement sum of `physical_arithmetic_radical_suppression_20261204.md`, §§1–3, and the exact conditional character identity exploited in TRACE1901. For each fixed \(D>0\), some \(\alpha_D>0\) satisfies
\[
 \sum_{\substack{v\in G_m\setminus\{0\}\\
 \operatorname{ord}(v)\le \exp(\alpha_D N/\log(2N))}} W_m(v)=O_D(N^{-D}),\qquad
 W_m(v)=\sum_x |\beta_m(x+v)\beta_m(x)|.                    \tag{1a}
\]
This is the actual full-root positive overlap, not a phase-averaged surrogate. Briefly, the prior estimate is \(W_m(v)\le C\exp(Cm/N^2-c_\tau\sigma_m(v))\), with \(\sigma_m\) the nonzero centered-carry support. A \(t=2J\) digit block uniquely identifies a root of order at most \(R\) when \(5^J>3R^2\), because equal blocks evolve homogeneously and their middle rational difference has denominator at most \(R^2\) but norm smaller than \(R^{-2}\). No nonzero root has the zero block. Split into \(q_0=\lfloor m/t\rfloor\) disjoint blocks and use generalized Hölder and the bounded alphabet of 80 nonzero digits to bound the nonzero overlap sum by \(C\exp(Cm/N^2)[(1+80e^{-c_\tau q_0})^t-1]\). Taking \(\log R\le\alpha_D N/\log(2N)\) with sufficiently small \(\alpha_D\) proves (1a), uniformly on the fixed band.

For **any** subgroup \(K\subset G_m\) whose elements have orders at most this threshold, every uniform extension fiber over \(\theta\in\widehat K\) satisfies
\[
 \mathbb E_{\chi|_K=\theta}|\widehat f_m(\chi)|^2
  =\sum_{v\in K}\overline{\theta(v)}\sum_x f_m(x+v)\overline{f_m(x)}
  =\|f_m\|_2^2+O_D(N^{-D}).                            \tag{1b}
\]
Here the unnormalized Fourier transform is used and the fiber measure is a probability: orthogonality leaves precisely the shifts in \(K\), with no subgroup size multiplier. The nonzero absolute overlap is dominated by (1a). Conjugation, true primitive restriction, and multiplication by any fixed character preserve these bounds. This includes, but is not limited to, the periodic subgroup fibers in TRACE1901.

Let \(C\) be an \(r\times s\) matrix of two-dimensional block coefficients
\[
 C_{ij}=c_{ij}L^{t_{ij}},
\]
where the integers \(c_{ij}\) lie in a fixed bounded set, \(t_{ij}\in\mathbb Z\) are arbitrary, possibly depend on the clock tuple, and a zero coefficient means the zero block. Every column has a nonzero block. Assume two disjoint \(r\)-column block bases are unimodular as integer \(2r\times2r\) matrices. Thus the exact two-basis raw estimate of TRACE1899 is available. The basis sets may depend on the tuple. Choose clocks independently and any affine offset \(\eta\) in the actual common carrier \(G_M^r\), \(M=\operatorname{lcm}m_j\); consider the signed rooted score
\[
  S_{\mathbf m,\eta}=\sum_{\substack{x_j\in G_{m_j}\\Cx=\eta}}\prod_j f_{m_j}(x_j).
\]
Then whenever \(\lfloor s/2\rfloor\le2r\), with \(r\ge1,s\ge2r\), the actual raw normalized score satisfies
\[
 \boxed{\quad N^{-s}\sum_{\mathbf m}|S_{\mathbf m,\eta}|
             = O_{r,s,a_0,b_0,C}(\log(2N)/N).\quad}       \tag{2}
\]
For \(s=2\) the logarithm may be dropped. This is a fixed-order bound; no uniform growing-order assertion. In particular for \(r=1,s=4\), the raw normalized marked score is \(O(\log N/N)\) over **all** independent positive macroscopic clocks and arbitrary offsets, without the physical sum-zero constraint. It therefore also holds when that constraint is imposed. The same bound holds for every exact partition stratum of the genuine primitive geometric-orbit equality relation, including the all-distinct stratum, under the same hypotheses. This sharpens the former four-slot zero-sum theorem in its clock scope, but still does not evaluate the unmarked fourth factorial trace sum.

## 2. Component-conditional dual energy

As in the previous native clock-isolation theorem, link slots when their period gcd is at least \(\delta N\) for a sufficiently small fixed \(\delta>0\). Isolated slots give exponentially small scores by the row-gcd affine fibre argument; the coefficient \(cL^t\) commutes with the annihilators and has constant nonzero determinant \(c^2\). Thus it is enough to sum the nonisolated tuples.

For such a tuple, let \(J_1,\dots,J_q\) denote the connected components of its large-gcd clock graph, so \(1\le q\le\lfloor s/2\rfloor\) and each has at least two slots. Put \(M_a=\operatorname{lcm}_{j\in J_a}m_j\). As the linked periods have bounded rational ratios along a spanning tree, \(M_a\) is a fixed-list rational multiple of a designated root clock \(n_a\asymp N\). The list depends only on the fixed band/order and \(\delta\), not on \(N\). In particular all \(M_a=O(N)\).

Write the exact score using Fourier inversion with a uniform character \(\gamma\) on \(\Gamma=G_M^r\). For a slot put \(A_j=C_jG_{m_j}\subset\Gamma\), the actual image of the entire column homomorphism. The transform factor is \(\widehat f_{m_j}(\gamma\circ C_j)\). Discard the affine offset multiplier by absolute values. For component \(J_a\), condition on the complete restriction of \(\gamma\) to the sum of all other actual column images
\[
 B_a=\sum_{\ell\notin J_a} A_\ell.
\]
(In the one-component case this is the trivial subgroup.) Every other component product is measurable for this conditioning. For \(j\in J_a\), the conditional character on \(A_j\) is uniform among extensions of its fixed restriction on \(A_j\cap B_a\): agreeing characters on \(A_j,B_a\) define a character on their sum; each extends to \(\Gamma\), with the same number of extensions. Pull back by \(C_j\). The conditional character on \(G_{m_j}\) is uniform on the fiber over the prescribed pullback on
\[
             K_j=C_j^{-1}(B_a)\subset G_{m_j}.            \tag{3}
\]
This includes \(\ker C_j\). Conversely any character on \(G_{m_j}\) agreeing on \(K_j\) annihilates this kernel and descends uniquely to an agreeing character on \(A_j\). Thus the fiber probability is exactly normalized even for a noninjective column, without any determinant or index penalty in conditional energy.

We bound the rational orders of all elements of \(K_j\). Multiply an equality \(C_j x\in B_a\) by the commuting row-wise endomorphism \(P(L)=\prod_{\ell\notin J_a}(L^{m_\ell}-I)\). Each outside column's image is killed by its own period annihilator, because all block coefficients commute with \(L\); hence \(P(L)C_jx=0\). Choose one nonzero entry \(cL^t\) of column \(j\), and remove the invertible \(L^t\). The integer polynomial gcd identity on \(x\in G_{m_j}\) then replaces every factor to give
\[
 cQ_j(L)x=0,\qquad Q_j(L)=\prod_{\ell\notin J_a}(L^{\gcd(m_j,m_\ell)}-I).
\]
For the empty product this is just \(cx=0\). All factors are invertible over the reals; by the adjugate relation the order of every element of \(K_j\) divides the positive integer
\[
 |\det(cQ_j(L))|
    =c^2\prod_{\ell\notin J_a}D_{\gcd(m_j,m_\ell)}
    \le c^2\exp\left(H\sum_{\ell\notin J_a}\gcd(m_j,m_\ell)\right).
\]
In particular if all cross-component slot gcds are at most \(\delta_1N/\log(2N)\), with fixed \(\delta_1\) sufficiently small that \(Hs\delta_1<\alpha_1/2\), then this denominator is at most \(\exp(\alpha_1 N/\log(2N))\) for all large \(N\); the bounded factor \(c^2\) is absorbed. The arbitrary integer dates are harmless. By (1b) we have uniformly on every conditioning fiber \(\mathbb E(|\widehat f_{m_j}(\gamma\circ C_j)|^2\mid\gamma|_{B_a})=O(1)\).

Choose any two distinct slots of \(J_a\); their conditional product in absolute value has expectation \(O(1)\) by Cauchy--Schwarz, without requiring the two characters to be independent. Each other slot contributes its genuine \(O(N)\) supremum. Hence the conditional expectation of the absolute product on \(J_a\) is \(O(N^{|J_a|-2})\). Multiply by the other component products, which are measurable under \(\gamma|_{B_a}\), and average. Repeat for each remaining component with its original conditioning on all of its other component restrictions; any product of the remaining factors is measurable there, even when some previous components' factors have been removed. There is no illicit assumption that the components are mutually independent. On every tuple with the stated small cross-component gcd bound, we have the **raw per-tuple bound**
\[
                       |S_{\mathbf m,\eta}|\le C N^{s-2q}.                 \tag{4}
\]
No projection onto the physical zero-sum signed frequencies is used. Deterministic character multipliers on the individual root slots preserve the argument. Additional fixed affine homomorphism constraints can be Fourier-inverted first, with their dual variables fixed and then averaged, as this only translates those character arguments.

## 3. Counting the exceptional component clocks

Fix the finitely many labeled clock graph types and rational spanning-tree ratios used above. Such tuples are specified by \(q\) root periods \(n_a\in[a_0N,b_0N]\). For slots \(j\in J_a,\ell\in J_b\), \(a\ne b\), write \(m_j=A_j'n_a/B_j'\), \(m_\ell=A_\ell'n_b/B_\ell'\), with numerator and denominator from a fixed finite set of positive integers. Since \(m_j\mid A_j'n_a\), \(m_\ell\mid A_\ell'n_b\), prime valuations give
\[
 \gcd(m_j,m_\ell)\le \gcd(A_j'n_a,A_\ell'n_b)\le A_j'A_\ell'\gcd(n_a,n_b).
\]
Thus when \(q\ge2\), all cross-component slot gcds meet the condition of §2 provided every cross-component root gcd is at most \(T_N=c_*N/\log(2N)\) with a sufficiently small fixed positive \(c_*\) depending only on the finite ratio list and \(\delta_1\). The number of pairs of positive root clocks \(n_a,n_b=O(N)\) having gcd exceeding \(T_N\) is at most
\[
 \sum_{d>T_N}\lfloor b_0N/d\rfloor^2\le C N^2/T_N.
\]
Allowing the other \(q-2\) root periods and finitely many pairs shows that at most \(O(N^{q-1}\log(2N))\) tuples violate the sufficient condition. For \(q=1\) the conditioning in §2 is trivial, with column kernel of bounded order; every tuple satisfies (4).

On the generic tuples use (4), divide by \(N^s\), and multiply by the count \(O(N^q)\); their normalized contribution is \(O(N^{-q})\). On exceptional tuples use the original two-disjoint-unimodular-basis raw cap \(C N^{s-2r}\). Their normalized contribution is \(O(N^{q-2r}/T_N)\). Since \(q\le\lfloor s/2\rfloor\le2r\), this is \(O(\log(2N)/N)\). The isolated tuples were exponentially small. This proves (2) for the unrestricted raw primitive/full-root score.

## 4. Every primitive orbit-equality stratum

For the primitive restriction use the exact finite partition-lattice equality expansion proved in TRACE1898–1899. The original columns here are monomial block columns with bounded integer coefficients, so triple-or-larger fused classes and every nonzero fused pair column give exponentially small raw terms, including polynomially many clocks and reroot lags, by the already proved half-period determinant and pushforward Parseval bounds. A zero fused doublet has one possible reroot lag and same period, and its amplitude sum is bounded by \(O(1)\). It contributes no term to the remaining toral constraints.

With \(p\) zero doublets and \(u=s-2p\) singleton slots, the \(p\) freely chosen paired clocks cost \(O(N^p)\). Use gcd isolation only among singleton slots, and take their nonisolated component count \(q\le\lfloor u/2\rfloor\). For the generic singleton clock components the conditional energy proof applies with the carriers for their original singleton columns, regardless of the paired clocks (uniform full dual restriction to the singleton carrier follows by exact character extension). Thus they contribute \(O(N^{-p-q})\) after normalization (when there are no singletons, use the immediate \(O(N^{-p})\) estimate). For exceptions the original two disjoint block bases, restricted to retained singleton coordinates, still give independent character marginals, and use at least \(b\ge\max(0,2r-2p)\) singleton \(L^2\) factors. The raw cap is \(O(N^{u-b})\). Their count is \(O(N^{p+q}/T_N)\), giving normalized \(O(N^{q-p-b}/T_N)\). For singleton component count one there are no exceptions; otherwise use the same threshold \(T_N=c_*N/\log(2N)\). The exponent is at most
\[
 \lfloor u/2\rfloor-p-b\le\lfloor s/2\rfloor-2r\le0.
\]
Isolated singleton cases are exponentially small using their original row equation; if there is just one singleton the empty other-slot product gives the same fixed fibre. The finite Möbius combination preserves these rates. Thus the bound holds on every exact orbit-equality stratum, including all-distinct primitive orbits.

## Scope

Equation (2) uses the actual bounded-rational-order Hellinger overlap estimate, the conditional subgroup energy identity of TRACE1901 generalized to the preimage groups (3), the exact finite character transfer, and previously reviewed raw network/collision estimates. It extends sparse-network deletion to the critical two-basis size, removes the earlier four-slot need for the physical zero-sum clock relation, and permits arbitrary independent endpoint dates and affine offsets within the specified monomial class. It does not assert this for arbitrary sparse polynomial columns with large determinant/image-index loss, growing graph sizes, arbitrary unions of all offsets, or a full unmarked factorial trace comparison. No inference of the canonical pair limit or of the complete BGS conjecture is made.
