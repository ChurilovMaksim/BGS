# The sharp sparse-label threshold at the physical pin, with all-clock comparison and preservation of the complete hard registers

**A conditional obstruction, not a perturbation theorem for the canonical value of the literal quantization.** Keep $N=41^n$, zero twist, $U=e^{iN10^{-80}A_N}M_N$, its exact eigenvectors, its original bare matrix $M_N$, and the allowed common uniform origin, with its macroscopic tag. Let $R=R_N\to\infty$ and $R=o(N)$. A comparison $W_N$ can be chosen in the *physical* eigenbasis, changing **at most $R$ actual eigenvalues**, with all of the following properties:
\[
 \begin{split}
 \det W_N&=\det U,\qquad
 \|W_N-U\|_{\rm op}\le C R/N,\\
 \operatorname{rank}(W_N^m-U^m)&\le R,\qquad
 \sup_{m\in\mathbb Z}\|W_N^m-U^m\|_{2,N}\le2\sqrt{R/N},\\
 \sup_{m\in\mathbb Z}|\operatorname{tr}_N(W_N^m-U^m)|&\le2R/N,\\
 V_N(W_N)&\ge (8/3-o(1))R^2/N .                                     \tag{1}
 \end{split}
\]
Here $\|\cdot\|_{2,N}$ and $\operatorname{tr}_N$ use normalized trace and $V_N(X)=\sum_m w(m/N)|\operatorname{tr}_NX^m|^2$ for the original canonical $w$. The chosen spectrum can be simple and have no nontrivial zero-sum integer charge equal to a root of unity. No exact scalar revival is needed. The same energy conclusion holds with $8/3$ replaced by $\int w$ for any single fixed nonnegative, compactly supported continuous weight in a positive frequency band separated from zero. It is an aggregate lower bound, not a claim that every individual clock is large.

Under the **same origin**, total variation between the tagged local observations restricted to any fixed observation interval of unfolded length $A$ is at most $2AR/N$, regardless of the arrangement of the other levels. In particular every native subsequential local weak law, even conditional on the macroscopic tag in the joint sense, is retained. The preservation goes well beyond the spacings:
* The exact one- and two-copy singular Hardy bare-register bounds of native_full_bare_register_maximal_resolvent.md hold with the same rates. Each individual bare mark in the physical eigenbasis used to prove them is unchanged.
* The complete unmeasured hard endpoint register $K_k(m)=N^{-1}\sum_{s,t}\|P_tU^mP_s\|_{\rm HS}^{2k}$ for each fixed $k\ge2$ differs by $o(1)$ **uniformly over all integers $m$**, hence its polynomial-calendar and selected-endpoint conclusions persist. Likewise the whole vector of bare-charge masses $p_m(\zeta)=\|\Pi_\zeta U^m\|_{2,N}^2$ differs in $\ell^1$ by at most $4\sqrt{R/N}$ at each and every date. These uniform statements include all exceptional dates; they are not deductions from a density-one result.
* If $R\le N^{1-\gamma}$ for some fixed $\gamma>0$, the full short logarithmic **per-charge polynomial cap** $\sup_{\zeta,\ 1\le |h|\le L}\|\Pi_\zeta W_N^h\|_{2,N}^2=O(N^{-\eta'})$ persists, with $L=\lfloor c\log N\rfloor$ of TRACE1513 and some $\eta'>0$. Hence the genuine positive charge-collision and neutral-commutant translated mean estimates stay $O(1/\log N)$, along with their multiple-stride versions. More generally the same *mean-output* conclusion holds for $R=O(N/\log N)$, without asserting a polynomial individual short cap at that larger rank.

Thus if the native pinned local law were Sine2, the entire list of preserved weak/common-origin, endpoint and charge diagnostics would still not control the unbounded energy: choose $\sqrt N\ll R\le N^{1-\gamma}$ with $0<\gamma<1/2$. Even rank $\lfloor c\sqrt N\rfloor$ gives a lower limit $(8/3)c^2$ for this comparison, exceeding the canonical goal for $c>1$. This threshold cannot be improved to $o(\sqrt N)$ as an obstruction to transferring a *bounded* canonical value under sparse label changes: for any genuine two $N$-spectra differing in at most $R$ labels, weighted Euclidean triangle gives
\[
 |\sqrt{V_N(W)}-\sqrt{V_N(U)}|
 \le(2R/N)\sqrt{\sum_m w(m/N)}
 =(2\sqrt{8/3}+o(1))R/\sqrt N .                                     \tag{2}
\]
This square-root estimate itself does not require boundedness. The threshold is asserted in order, not as an optimal numerical constant in (2).

**Determinant-protected sparse spike without cancellation by the untouched physical levels.** Order all actual angles on the circle. The sum of lengths of the $N$ cyclic arcs joining each point to its $(R-1)$st successor is $2\pi(R-1)$, with labels counted even at ties. Hence select $R$ actual points in one arc of length at most $2\pi R/N$; take real lifts there and their mean $\theta$. Let $s=\lceil\sqrt R\rceil$, $r=R-s$. Replace the first $r$ selected points by $\theta+\phi$, and the remaining $s$ by $\theta-r\phi/s$. Allow $\phi$ to range over $[-s/N,s/N]$. All angles remain within $O(R/N)$ of their original lifts. The total selected angle sum is identically $R\theta$, so the physical determinant stays exact for every placement. The remaining $N-R$ levels, including their eigenvectors, never move.

Write $b_m$ for their *unnormalized* trace at date $m$. In this band $cN\le m\le CN$, so for the uniform auxiliary placement $\phi$, $|\mathbb E e^{im\phi}|=|\sin(ms/N)/(ms/N)|\le C/s$. Completing the square gives, for every complex $b_m$ and phase $e^{im\theta}$,
\[
 \mathbb E|b_m+r e^{im(\theta+\phi)}|^2
       \ge r^2(1-|\mathbb E e^{im\phi}|^2).
\]
Importantly the untouched physical traces may be large with adversarial phases. The second moving packet's trace has absolute value $s$. In the Hilbert space of functions of $(m,\phi)$ weighted by $w(m/N)$ and the placement probability, reverse triangle therefore bounds the norm of the **full trace** from below by
\[
       [r\sqrt{1-C^2/s^2}-s]\sqrt{\sum_m w(m/N)} .
\]
This is $(1-o(1))R\sqrt{\sum w}$. One common deterministic placement attains at least that mean squared energy. Thus (1) follows using $\sum_m w(m/N)\sim(8/3)N$, without tuning a different center per date or assuming the reserve is uncorrelated. The placement is a proof device, not a second physical averaging variable.

Split the $R$ selected labels by arbitrarily small extra shifts, of sum zero, for example of individual magnitude $<N^{-4}$. For a nonzero integer zero-sum charge on all $N$ labels, if the selected charge coefficients are not all the same, hitting any root of unity is a countable union of proper affine hyperplanes in this zero-sum perturbation ball. If they are all the same, its phase is exactly the original native one, regardless of the earlier placement, because the selected sum was preserved. The latter is not a root of unity by native projective independence TRACE1005/1163. Countable avoidance gives the simultaneous projective nonresonance, hence simplicity. The change in the weighted trace norm over the band is at most $O(N^{-3}R\sqrt{\sum w})$ before trace normalization, negligible even compared with the lower bound. No claim is made that the comparison is produced by the original Hamiltonian symbol.

**Uniform controls.** For every integer $m$ the two powers are diagonal in the same basis and equal on the complement of the $R$ selected lines. This proves all rank, trace and HS bounds in (1). For $1\le |h|\le L$, on each moved line the difference in phases of the $h$th powers is bounded by $C|h|R/N$ using the initial short arc and the determinant compensator's displacement. Therefore
\[
                \|W^h-U^h\|_{2,N}^2\le C h^2 (R/N)^3 .               \tag{3}
\]
This is what allows polynomial estimates, not just small-rank qualitative convergence. For any orthogonal partition of HS by charges,
\[
 \sum_\zeta\big|\|\Pi_\zeta X\|_2^2-\|\Pi_\zeta Y\|_2^2\big|
 \le(\|X\|_2+\|Y\|_2)\|X-Y\|_2
\]
by blockwise triangle and Cauchy. At short dates each projected squared norm is at most twice its true value plus twice (3). TRACE1513 bounds true short charge masses by $CN^{-\eta}$, proving the polynomial claim. For $R=O(N/L)$, (3) summed over $1\le h\le L$ is $O(1)$; its square summed there is also bounded. For the collision use $\sum_\zeta\|\Pi_\zeta Z\|_2^4\le\|Z\|_2^4$ and fourth-power triangle. Hence the sums of short neutral masses and charge collisions stay $O(1)$. Their time coefficients remain nonnegative and positive definite, so the translated Fejer and multiple-stride lemmas apply. This is not a claim that the unnormalized high trace is close on the scale needed for $V$.

For the hard endpoint cells write $a_{ts},a'_{ts}$ for the two squared HS norms. Orthogonality of matrix blocks gives $\sum_{ts}|a_{ts}-a'_{ts}|\le 2N\|U^m-W^m\|_{2,N}$ uniformly over $m$. For ranks at most $D$ at both ends, the change in normalized $k$th sum is bounded by $2k D^{k-1}\|U^m-W^m\|_{2,N}$. The cells with some higher endpoint contribute in either matrix at most $2N^{-1}\sum_{d_s>D}d_s^k$, uniformly small as $D\to\infty$ by the physical bare rank profile. Choosing first $D$, then $N$, proves uniform $o(1)$, even for an endpoint subset chosen at each date. For the Hardy output, the same basis and the same bare measurements give exactly the same individual one-copy defect vectors, and likewise on the two-copy basis $u_i\otimes\bar u_j$ for $\operatorname{Ad}W$. The maximal estimate based on their averaged norms is uniform in the changed pole locations; the outputs themselves are not claimed numerically equal near their different poles. Finally a coupled tagged window can differ only if some old or new moved label enters it, each with probability $A/N$ under the same uniform origin. This directly proves the total variation assertion, not merely finite expectation comparison.

**Scope and precedence.** TRACE1419 already gives the square-root sparse upper stability in (2); the new point is a sharp converse at the *unchanged incoming physical spectrum* with this whole list of simultaneous preserved diagnostics. TRACE2261 has exact-prefix crystalline comparisons. TRACE2267 compares two constructed full spectra with equal native prefix and common weak local class under stronger controlled short-data matching; it does not here supply rank-$R$ positive surgery on specified actual incoming levels satisfying (1),(3). TRACE2285 treats an off-integer observable under a void condition. The companion full-register obstruction constructs an extensive alteration that attains the $N/\log N$ scale, and the tagged-universality theorem prescribes *new* arbitrary local laws and preserves the exact native short power traces. Here the local law is instead **the actual incoming law** under a uniform all-clock microscopic coupling, almost every original label is untouched, and only the stated short bounds, not exact low moments, are promised. None of these comparisons determines the unmodified signed remainder.
