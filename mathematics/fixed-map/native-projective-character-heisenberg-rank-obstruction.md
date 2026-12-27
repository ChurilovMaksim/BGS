# Actual native projective phase-character finite-clock rank and packing obstruction

**Registry:** BGS-TRACE-1765. Scoped proof with independent mathematical review; finite controls and Lean kernels are separate; mandatory exact-head checks remain pending.

This is a deterministic application of actual literal native projective independence TRACE-1005/1745, contrasting the effective late-clock floor TRACE-1764. Here discrepancy (9) denotes the bounded-character Cesàro discrepancy in that companion floor paper; the lower bound concerns the supremum of all such tests, not one specified trace functional.

The new full \(S_N\) and exact charge independence aid structural algebraic nonvanishing, not metric eigenangle locations. In fact there is an elementary *actual literal fixed-coupling* lower bound on the uniform discrepancy in (9), showing that improving Roy to a useful uniform Heisenberg result of that form is impossible, irrespective of technique.

Let \(\lambda_i\) be the actual \(N=41^n\) eigenvalues at the original fixed \(\tau\). For any fixed \(k\) with \(1\le k<N\), take all \(D=\binom Nk\) square-free k-products \(z_S=\prod_{j\in S}\lambda_j\). They are distinct by TRACE-1005: equal products have two different equal-total signed charge vectors. On the unit circle two consecutive such products have angle difference \(|\vartheta|\le2\pi/D\). Their ratio \(z=z_S/z_T\ne1\) has a nonzero zero-sum charge \(\mathbf1_S-\mathbf1_T\) of L1 norm at most \(2k\). For any start \(L\) and length \(B\),
\[
 \left|\frac1B\sum_{M=L}^{L+B-1}z^M\right|
 \ge \frac1B\sum_{j=0}^{B-1}
       \cos\!\big((j-(B-1)/2)\vartheta\big)
 \ge 1-\frac{\vartheta^2(B^2-1)}{24}
 \ge 1-\frac{\pi^2(B^2-1)}{6D^2}.
\tag{11}
\]
The first inequality removes the unit common midpoint phase; the next uses \(\cos x\ge1-x^2/2\) and the exact centered sum of squares. This is a fixed single-character test for each dimension and spectral configuration and is uniform in starts and B. Its Haar mean is zero, so (11) bounds the supremum of all discrepancy tests of L1 charge order \(\le2k\) from below. At fixed \(k\ge2\) and Heisenberg length \(B=O(N)\), this lower bound tends to **one**. A uniform estimate over all such bounded Fourier characters cannot have discrepancy \(o(1)\); for \(B=o(D)\) it is as far from zero as possible. This is already true for degree-four characters, not just for very high-dimensional orbit quadrature. It is not a statement about one specified scalar trace filter.

The same fact has a useful positive Gram formulation. For all subsets \(S,T\) of size k, define
\[
 G_{S,T}=\frac1B\sum_{M=L}^{L+B-1}
                          (\overline{z_S}z_T)^M .
\]
This is a Hermitian PSD Gram of \(B\) time snapshots, with diagonal one and rank at most B. The exact infinite-clock Gram is the identity by distinctness of the products. Cauchy–Schwarz on the nonnegative eigenvalues gives \(\operatorname{Tr}G^2\ge D^2/B\), hence
\[
 \sum_{S\ne T}|G_{S,T}|^2\ge D^2/B-D,\qquad
 \|G-I\|_{\mathrm{op}}\ge D/B-1 .
\tag{12}
\]
If \(B<D\), there is also a zero eigenvalue. This is an unavoidable finite-time obstruction to recovering the full projective degree-k character Gram in operator norm. At \(k\ge2,B=O(N)\), the lower norm bound diverges. The characters can all be made projective by dividing each \(z_S\) by \(\lambda_N^k\); their Gram is unchanged. For example, there is a projective k-product polynomial with Haar norm one and empirical averaged norm squared at least \(D/B\). This polynomial can depend on the actual spectrum/start, as is allowed in a uniform Gram assertion. Thus one cannot seek uniform dephasing of every phase channel at Heisenberg times even with an arbitrarily sharp transcendence theorem. A realistic BGS approach must control the specific weighted/sign-correlated physical trace aggregate or a much smaller family of tests, where cancellations or normalization can evade (11)–(12).

The rank/packing claim is a general elementary observation applied to the **actual** fixed-coupling phase products via native projective independence; it is not the earlier TRACE-661 exact arithmetic-field rank nor TRACE-1475's shrinking-coupling late-clock nonuniformity. No lower bound on the unmarked canonical statistic follows from it.
