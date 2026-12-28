# Quotient entropy of many active arcs: whole geometric pair removal up to a third of all dates

**Companion to BGS-TRACE-1872.** Recovered source; exact prior local integration was not available. Mandatory integrated-head checks remain required.


This companion strictly improves the many-arc case of `native_whole_geometric_primitive_pair_cluster_excision.md` (SHA-256 `fbf1fd15869f2c6ec4b2addc381ffbf6a7b14eec6573dd34358b73735e401246`), retaining its independently proved one-arc near-half result, all conventions, rooted normalization and restrictions on weights. It was prompted by the observation that the worst even-clock quotient forces an anti-periodic difference; the proof below handles **all** divisors in one argument. This is a refinement in the same whole-geometric claim, not a second registry result.

For \(S=S_m^{(q)}\), \(q=\lfloor m/(\log(2N)\log\log(3N))\rfloor\), and clocks whose least prime divisor is at least \(P\ge2\), inequality (1) of that source holds throughout the larger range
\[
        0<e<\frac{P-1}{2P-1}-\frac{10^{-68}}{H},\qquad H=\log(3+2\sqrt2).       \tag{1}
\]
Thus arbitrary many active arcs up to the stated schedule permit every fixed active fraction below \(1/3-10^{-68}/H\) on *all* clocks, below \(2/5-10^{-68}/H\) on odd clocks, and approaching the one-arc near-half threshold on prime clocks. The whole clock band is still \(1\le m\le5N\); empty early classes remain empty. All these estimates retain full geometric coefficients one, including an arbitrary choice of a single eligible displacement-orbit label per geometric pair, and the same exponentially large true positive contrast. Arbitrary marks individual to the geometric pairs are not allowed. The one contiguous active cluster and all its rotations retain the still stronger near-half assertion on every clock from the main proof.

**Uniform quotient bound.** Let \(g=\gcd(j,m)\), \(k=m/g\ge2\). In the integer quotient \(v_m\pmod {(L^g-I)\mathbb Z^2}\) of the main source, **every** fixed coset has at most
\[
       \exp(o(m))\,\lambda^{(1-1/k)K}                               \tag{2}
\]
eligible many-arc offsets. The \(o(m)\) is uniform in the coset and in \(k\), over nonempty clocks. To prove this, fix one exact certificate, a cyclic union of at most \(q\) zero intervals of length in total at least \(m-K\). The total number of certificates is \(\exp(o(m))\) by the exact transition-binomial count in the topological entropy source. If the class/certificate/coset group is nonempty, choose a fixed reference offset \(b_0\) within it. For each other \(b\) put \(d=b-b_0\in G_m\). Its *centered* digits are identically zero on a known cyclic union of at most \(q\) safe intervals. Indeed the common zero-interval interpolation bound gives \(\|b_i\|_\infty,\|(b_0)_i\|_\infty\le\lambda^{-2}\) at vertices at least two edges inside each end. At these vertices the ordinary difference of both lifts has components bounded by \(2\lambda^{-2}<1/2\), so equals the centered lift of \(d_i\) without any seam adjustment; on each retained edge the two endpoints satisfy the exact free linear relation. Trimming two edges on each side, or discarding a shorter interval, loses at most \(4q\) edges. The predetermined complement \(E\) of all safe edges thus has \(|E|\le K+4q\) and at most \(q\) cyclic intervals (the all-edge case costs one). There is no claim controlling a difference at a seam on an unprotected edge.

Since \(b,b_0\) have the same quotient label, \((L^m-I)\tilde d\in(L^g-I)\mathbb Z^2\) for any lift. The matrix \(L^g-I\) is invertible over \(\mathbb R\); cancellation gives
\[
           \sum_{t=0}^{k-1} L^{tg}d=0 \quad\text{on the torus}.                        \tag{3}
\]
Conversely this relation would suffice, but is not needed. Divide the cyclic dates into their \(k\) consecutive disjoint \(g\)-edge blocks. Omit a block containing at least \(|E|/k\) active-budget edges (ties immaterial), and start at the following block. The discarded block is chosen using only the fixed certificate, not the unknown orbit or phases. The remaining \(k-1\) blocks are **one consecutive interval**, and contain at most \((1-1/k)|E|\) uncontrolled edges in at most \(q+1\) contiguous pieces. The centered digit language on each of these pieces has at most \(C\lambda^h\) possibilities if its length is \(h\) by the full seam-stratum theorem. On all intervening edges the digit is exactly zero. Hence the number of admissible observed full words of length \((k-1)g\) is at most
\[
            C^{q+2}\lambda^{(1-1/k)(K+4q)} .                                         \tag{4}
\]
Rotating the description of a finite **count** does not rotate or rechoose a cutoff in the physical Fourier estimate.

The observed word fixes \(d\) up to at most \((k+1)^2\) possibilities. In the chosen orientation denote its centered starting lift by \(p_0\) and the successive centered lifts by \(p_i\). The observed real recurrence gives \(p_{tg}=L^{tg}p_0+w_t\) for *every* \(0\le t\le k-1\), where each integer vector \(w_t\) is determined exactly by the observed digits, including all boundary signs; \(w_0=0\). Relation (3) says that \(n=\sum_{t=0}^{k-1}p_{tg}\) is an integer vector with \(|n|_\infty\le k/2\) (the lifts are half-open). Thus
\[
         \left(\sum_{t=0}^{k-1}L^{tg}\right)p_0 = n-\sum_{t=0}^{k-1}w_t .            \tag{5}
\]
The matrix has strictly positive real eigenvalues \(\sum_{t=0}^{k-1}\lambda^{\pm tg}\), so the observed digits and \(n\) determine \(p_0\) uniquely. There are at most \((k+1)^2\le(m+1)^2\) such integer vectors. Equations (4)–(5) and the subexponential certificate count prove (2), uniformly, including arbitrary \(41\)-adic or other divisor structure. Reflected offsets can be added by negating whole families after the count, at most a factor two; one does not reflect the half-open digits without checking their seams.

Finally (6) of the main source implies \(T_{m,j}\le |S|\exp(o(m))\lambda^{(1-1/k)K}\). Multiplying by the exact finite kernel ceiling \(C\lambda^{m/k}\) in its double-hit equation (5) gives per-clock excess exponent at most
\[
  \Big[H\{(2-1/k)e + 1/k-1\}+3\cdot10^{10}\tau+o(1)\Big]m .                         \tag{6}
\]
For \(0<e<1\) the expression inside braces is largest at the *smallest* \(k\), and \(k=m/g\ge P\). Threshold (1) leaves a uniform strict negative margin, absorbing \(o(m)\) since \(q/m\to0\) and \(\log m/m\to0\) on nonempty clocks. The main source's exact geometric decomposition and summation now prove the stated conclusion. No bound on a dense distributed complement, or full BGS result, follows.
