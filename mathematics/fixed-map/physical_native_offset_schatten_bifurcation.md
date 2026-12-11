# Exactly two mass exponents in every fixed native offset block

**BGS-TRACE-559 (scoped).**

Fix any two integer offsets \(c',c\), the original odd-\(N\) quantum map at \(\tau=10^{-80}\), and its Hilbert--Schmidt transfer block
\[
 B_N(j,k)=U_N(j,k)\overline{U_N(j+c',k+c)} .
\]
This is a contraction. Use unnormalized Schatten norms of this \(N\)-square matrix; its singular values are \(s_{1,N}\ge\cdots\ge s_{N,N}\). The [fixed-offset operator-norm theorem, equation (4)](physical_native_bounded_integer_force_escape.md) supplies the smooth compact limit \(K=K_{c'c}\) on step embeddings. Its equal-sheet kernel is
\(\sum_r w_r e(-c'S_{r,x}-c S_{r,y})\) in the conventions of the [actual four-sheet law](physical_native_four_sheet_coordinate_law.md). Write \(A=\|K\|_2^2\), \(W=\sum w_r\). There is **the same positive escaped mass for every fixed offset pair**:
\[
 D=\int_{\mathbb T^2}(W^2-\sum_r w_r^2)>0,\qquad
 \left|\frac{3/4-D}{\tau^2}-\frac{2481\pi^2}{1280000}\right|<6\cdot10^{-44}.       \tag{1}
\]
The two-scale law on the actual finite singular channels is
\[
 \sum_{j:s_{j,N}>0}s_{j,N}^2\,
      \delta_{-\log (s_{j,N}^2)/\log N}\ \Longrightarrow\
                 A\,\delta_0+D\,\delta_1 .                                         \tag{2}
\]
In particular \(\|B_N\|_2^2\to A+D\), although the blocks converge to \(K\) in operator norm. For every \(0<\alpha<1\), the squared mass in the first \(\lfloor N^\alpha\rfloor\) singular values tends **exactly** to \(A\). Thus the mass \(D\) is not hidden on an intermediate-rank scale. No density claim or singular-value spacing law within the \(N^{-1/2+o(1)}\) cloud is required.

## Exact mass balance

For two locations \(0\) and \(h=(c',c)\) use the local field with its **shared** four phases. The two balanced pairings in its mixed fourth moment give
\[
 \mathbb E_\xi |Z_0|^2|Z_h|^2
  =W^2+|\sum_r w_r e(c'S_{r,x}+cS_{r,y})|^2-\sum_r w_r^2 .
\]
The term \(-\sum_r w_r^2\) removes the identical all-four-indices coincidence counted twice. Summing the original block's entry absolute squares is exactly averaging the left side in the limit, no phase replacement has been made in the original matrix. The middle term integrates to \(A\). Strict positivity of \(D\) follows pointwise from positivity of all four weights. Its Taylor evaluation is identical to that of the bulk fourth moment except that the coefficient of \(W^2\) is one rather than two: \(\int W=1\) and \([t]W=0\) pointwise, so (7) of the four-sheet proof and the same complex Cauchy remainder apply. This proves (1).

## Why an entire subpower rank never absorbs any escaped mass

For a compact operator \(X\) put \(T_h(X)=(\sum_{j\le h}s_j(X)^2)^{1/2}\). This is a norm (equivalently \(\sup_{\operatorname{rank}P\le h}\|PX\|_2\)); in particular \(T_h(X)\le \sqrt h\,\|X\|\). Write the original block as its four equal-sheet terms, its twelve unequal-sheet terms and an entrywise \(O(N^{-2})\) remainder from the uniform one-step parametrix; the latter is also \(O(N^{-1})\) in HS. The equal-sheet sum converges **in HS** to \(K\) on step embeddings by the fixed-shift expansion. On a given unequal pair, the limiting phase \(\Psi=S_r-S_s,\ r\ne s\), has \(\Psi_{xy}\) nonidentically zero: the \(\nu_1\) coefficient in the [native nonaffine proof](physical_native_four_sheet_coordinate_law.md) picks up \(i^r-i^s\ne0\), and both coordinates of \(\nu_1\) are nonzero. Its mixed derivative has measure-zero zero set. The bare mixed derivatives cancel, while \(|\Psi_{xy}|<1/4\) by the complex spatial bounds; the smooth offsets \(c'/N,c/N\) can be included as a bounded smooth amplitude by Taylor expansion of \(N(S_s(x+c'/N,y+c/N)-S_s(x,y))\).

For any \(\epsilon>0\), cut down to finitely many compact rectangular charts where \(\Psi_{xy}\) has fixed sign and is separated from zero. Use a smooth partition there and cover the discarded zeros/boundaries in arbitrarily small area. The discarded \(O(N^{-1})\)-entry kernels have limsup HS norm \(<\epsilon\) in total over all twelve pairs, by grid Riemann sums and bounded amplitudes. On every retained chart the [actual lattice \(TT^*\) estimate, §A3](all_coordinate_translation.md#a3-scaled-alias-safe-tt-with-the-near-diagonal-cutoff-retained) at frequency \(N\) gives operator norm \(O_\epsilon(\sqrt{(1+\log N)/N})\). Its proof uses increments separated from integer aliases and retains near-diagonal terms; it does not require globally nondegenerate phase, and the same finite partition works for fixed shifts. Thus for \(h=\lfloor N^\alpha\rfloor\) the sum of retained terms has \(T_h=o(1)\). The equal-sheet sum has \(T_h\to\|K\|_2\) since it converges to a fixed HS operator and \(h\to\infty\). Apply both triangle bounds for \(T_h\) and then let \(\epsilon\downarrow0\). This proves the prefix assertion, a stronger fact than just taking \(h\) fixed before \(N\to\infty\).

## The exponent law and sharp norm/entropy consequences

The total squared mass is bounded, say by \(C\). The mass on exponent \(\ge1+\eta\) is at most \(N^{-\eta}\) since there are at most \(N\) entries. All terms with exponent \(\le1-\eta\) have indices at most \(C N^{1-\eta}\), hence their combined mass has limsup at most \(A\) by the prefix bound with \(\alpha>1-\eta\). At every fixed positive lower cutoff on exponent, the surviving \(O(1)\) singular channels of \(K\) contribute asymptotically at least \(A\) to the interval next to zero: fix a finite prefix of positive limiting singular values, then increase that prefix. No negative exponents occur (exact contraction). Together with total mass \(A+D\), these facts give (2), including cases where \(A=0\).

* Let \(p_{j,N}=s_{j,N}^2/\|B_N\|_2^2\). The actual singular-value Shannon entropy obeys
  \[
       \frac{-\sum_j p_{j,N}\log p_{j,N}}{\log N}\ \longrightarrow\ \frac{D}{A+D}.
  \]
  The first moments of the exponent measures converge: beyond \(1+\eta\) they cost at most \((1+\eta)N^{-\eta}\) for large \(N\), by monotonicity of \(v\log(1/v)\) on \(0<v<e^{-1}\). Normalization adds only \(O(1)/\log N\).
* For every \(0<p<2\), \(\log(\sum_j s_{j,N}^p)/\log N\to1-p/2\). The upper bound is the finite-rank power-mean bound using the bounded squared sum. For the lower bound (2) puts positive squared mass on \(s^2\le N^{-1+\eta}\) for arbitrary \(0<\eta<1\); there \(s^p\ge N^{(1-\eta)(1-p/2)}s^2\). In particular the matrix ranks are \(N^{1-o(1)}\) even if very few classical singular channels are visible.
* For every \(p>2\) the embedded blocks converge in Schatten \(p\) to \(K\), by interpolation of operator-norm convergence and bounded HS norm. At \(p=2\) they do not: the squared-norm gap (1) is strictly positive. In fact the squared HS distance from the limit tends to \(D\), since uniformly bounded HS blocks converging in operator norm converge weakly in HS (finite-rank tests are dense). The same statements hold under adjunction and swapped offsets. If the identity line is removed in \((0,0)\), subtract that exactly shared singular channel and its unit squared mass from \(A\), not from \(D\).

These statements concern one quantum edge sampled in the physical coordinate basis; no multiplication of the limiting field across Heisenberg-time steps is inferred.
