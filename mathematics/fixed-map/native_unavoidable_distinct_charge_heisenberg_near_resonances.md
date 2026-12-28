# Unavoidable all-distinct spectral charge crowds at the Heisenberg scale

**Registry:** BGS-TRACE-2051. Scoped mathematical and finite verification; integrated exact-head checks remain required.

**Scope.** The counting theorem applies to every circular \(N\)-label spectrum, with or without multiplicities. On the literal unmodified \(41\)-power tower it gives a strictly nonstationary near-one rank lower bound for the actual tensor spectral operator and divergence of the absolute error of replacing a Heisenberg-size clock window by the native exact infinite-clock character law, even after deleting **all label-collision strata**. This is a direct quantitative obstruction to using TRACE-1005/2045 exact charge nonresonance as an absolute clock-dephasing estimate. It is not a bound on the signed clock sum or an evaluation of the canonical pair test.

## 1. Deterministic near-charge theorem

Take any phases \(x_1,\ldots,x_N\in\mathbb T=\mathbb R/\mathbb Z\) in turns, any fixed integer \(k\ge2\) and fixed \(a>0\). For any ordered \(2k\)-label tuple \(\nu=(i_1,\ldots,i_k,j_1,\ldots,j_k)\), define
\[
 c_\nu=\sum_{l=1}^k x_{i_l}-\sum_{l=1}^k x_{j_l}\pmod1,\qquad
 \chi_\nu=e^{2\pi i c_\nu}.
\]
Write \(\mathcal D_{N,k}\) for the set of all such ordered tuples with all \(2k\) labels pairwise different (not merely distinct within each side). For some \(C_{k,a}>0\), uniformly in the input spectrum and all sufficiently large \(N\),
\[
 \boxed{\quad
   \#\{\nu\in\mathcal D_{N,k}:\|c_\nu\|_{\mathbb T}\le a/N\}
          \ \ge C_{k,a} N^{2k-1}. \quad}                            \tag{1}
\]
The exponent \(2k-1\) is optimal for a universal lower count. The hypothesis \(k\ge2\) is important: for \(k=1\) a regular \(N\)-gon has no distinct near pair at \(a<1\).

**Proof.** Partition the unit circle into \(B=\lceil 2kN/a\rceil\) intervals of length \(\eta=1/B\le a/(2kN)\). Bin the sums of all \(N^k\) ordered \(k\)-tuples, allowing repetitions. With the counts \(s_b\), the number of ordered positive/negative tuple pairs in the same bin is by Cauchy--Schwarz
\[
 \sum_b s_b^2\ge N^{2k}/B\ge c_0 N^{2k-1},
 \qquad c_0=(2k/a+1)^{-1}.                                         \tag{2}
\]
Every such pair has circular signed difference at most \(\eta\).

Let \(M\) be the largest number of *labels* in any circular arc of length \(2\eta\), counting multiplicity. Fix a proposed equality of labels between two of the \(2k\) positions. Once these two positions are identified, there are \(2k-1\) free slots. Because \(k\ge2\), there is at least one of the original positions different from those two, whose variable has coefficient \(+1\) or \(-1\) in the signed sum as a function of the free slots. This is true even when the chosen identification has opposite signs, so its merged variable cancels entirely. Fix all other \(2k-2\) free slots arbitrarily, allowing any further coincidences. To meet \(\|c_\nu\|\le\eta\), the remaining singleton slot must lie in an arc of length \(2\eta\) and has at most \(M\) choices. Hence this proposed equality accounts for at most \(M N^{2k-2}\) close pairs. Summing over the \(C=\binom{2k}{2}\) equality positions, the number of close pairs with **any** repeated label is at most \(CMN^{2k-2}\). The argument is a union bound, so no independence of coincidences is assumed and double-counting only helps the upper bound.

If \(M\le c_0 N/(2C)\), remove this bound from (2) to get at least \((c_0/2)N^{2k-1}\) all-distinct pairs with width \(\eta\le a/N\).

Otherwise one arc of length \(2\eta\) contains more than \(\mu N\) labels, with \(\mu=c_0/(2C)>0\). Choose consistent real representatives in that arc. Any \(2k\) distinct labels from it have a signed sum of absolute value at most \(2k\eta\le a/N\), since the common offset of the arc cancels between the \(k\) positive and \(k\) negative entries. For \(N\ge4k/\mu\) the number of such ordered tuples is at least \((\mu N/2)^{2k}\), and thus at least \((\mu/2)^{2k} N^{2k-1}\). This also covers arbitrarily exceptional crowded spectra. Combining the alternatives proves (1), for example with \(C_{k,a}=\min(c_0/2,(\mu/2)^{2k})\).

For sharpness, take \(N\) independent Haar points solely as a finite existence example, not as the native model. For any specified tuple in \(\mathcal D_{N,k}\), the signed sum modulo one is uniform (condition on all but one of its distinct labeled coordinates). Thus for \(a/N\le1/2\) the expectation of the left side in (1) is exactly \((N)_{2k}\,2a/N\le 2a N^{2k-1}\). Some deterministic configurations have at most \(4a N^{2k-1}\) such tuples by Markov's inequality. They may additionally be chosen with no nonconstant integer charge relation modulo one, since each specified nonzero integer character equation has Haar measure zero and there are only countably many. Hence the optimal universal order in \(N\) remains the same even for phase vectors with full projective multiplicative independence.

## 2. Actual native strictly nonstationary rank and exact charge multiplicities

Now use the unchanged \(U_N\) at \(N=41^n\) and its actual eigenvalues \(\lambda_i=e^{2\pi i x_i}\). By [TRACE-1005](native_projective_phase_independence.md), every balanced nonzero integer charge defines a transcendental eigenvalue monomial. In particular every \(\nu\in\mathcal D_{N,k}\) has \(\chi_\nu\ne1\). Two such tuples generate the same \(\chi\) only if they have the identical positive and negative label sets: otherwise the difference of the balanced integer charges would be nonzero, but (TRACE-1005) says any such difference with algebraic character equal to 1 must be constant, hence zero. Each such character appears exactly \((k!)^2\) times among the ordered **all-distinct** tuples.

On the spectral tensor \(W_{N,k}=U_N^{\otimes k}\otimes\overline{U_N}^{\otimes k}\) these tuples index orthonormal eigenvectors, from any labeled orthonormal eigenbasis and its conjugate. Their span is an exact reducing subspace. Equation (1) implies that its strictly nonstationary spectral projection onto
\[
       0<\|\arg(\chi)/(2\pi)\|_{\mathbb T}\le a/N
\]
has rank at least \(C_{k,a}N^{2k-1}\), with at least \(C_{k,a}N^{2k-1}/(k!)^2\) different eigenvalues in that arc. This does not assert such a lower bound for an unrelated *compressed* tensor transfer. It is a true lower spectral count for the original unitary tensor; the phase relation theorem makes the entire counted rank nonstationary, not a degeneracy at 1.

## 3. Absolute finite-window obstruction and the remaining signed question

Fix any \(A>0\), set \(a=\min(1/8,1/(8A))\), and take any nonnegative normalized clock weights \(v_m\) with \(\sum_m v_m=1\), supported on integers in an interval of diameter at most \(A N\). This includes uniform translated blocks of length \(N\), and the canonical positive tent weights normalized by their total. Write \(Z(\chi)=\sum_m v_m\chi^m\). For each close charge in (1) one can factor out \(\chi^{m_0}\) at the first occupied clock; the remaining complex phases have arguments at most \(2\pi A a\le\pi/4\) in absolute value. Therefore
\[
       |Z(\chi_\nu)|\ge1/\sqrt2.
\]
At each fixed native dimension the exact infinite-clock Haar character expectation is zero for every all-distinct charge. The absolute finite-window comparison error for those terms alone, in the moment scaling of \(\big|N^{-1/2}\operatorname{Tr}U_N^m\big|^{2k}\), therefore obeys
\[
 \boxed{\quad \frac1{N^k}\sum_{\nu\in\mathcal D_{N,k}}|Z(\chi_\nu)-0|
       \ \ge \frac{C_{k,a}}{\sqrt2}\,N^{k-1}.\quad}                  \tag{3}
\]
This holds for **every** clock start, every such nonnegative normalization, and every sufficiently large tower level. If one groups ordered terms by distinct charge vector, its positive multiplicity \((k!)^2\) gives exactly the same bound. In particular exact algebraic phase independence cannot justify replacing a Heisenberg-size clock band by its late character mean by summing absolute geometric-series errors, even in the quartic fully off-diagonal sector. Removing repeated-label strata does not fix that method.

For a fixed positive unshifted band of clocks \(0\le m\le A N\), the same near charges with the same \(a\) have \(\operatorname{Re}Z(\chi_\nu)\ge1/\sqrt2\) without factoring out any common phase. Hence the positive real contribution from this genuinely nonstationary near sector in the same normalized all-distinct sum is at least the right side of (3). If the corresponding complete *signed* normalized all-distinct sum is bounded along these windows, its far sector must compensate by a divergent negative real contribution of at least that order (up to the bounded error). The hypothesis of such a signed bound is not proved here and is not inferred from exact projective independence; the counting theorem does not evaluate that signed cancellation. Clock moments at a single repeated frequency \(m\) and the multi-frequency factorial CUE problem are different observables, and no implication of a CUE criterion from this conditional comparison is used.

The scalar canonical pair test \(V_N\) has order \(k=1\) and is not bounded above or below by (3). Nor does the true tensor rank count alone bound the signed geometric-orbit sum. The conclusion is an unconditional native Heisenberg **absolute** comparison obstruction at all fixed even tensor orders \(2k\ge4\), independent of any statistical model or orbit approximation. It is separate from TRACE-010, which compares unaveraged clock trace/factorial discrepancies; here the obstruction is at the level of distinct-label spectral characters in any short translated clock *average*.
