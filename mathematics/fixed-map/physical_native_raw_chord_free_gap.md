# Free-gap sewing of the native signed square: trace contractions and clock rigidity

12 December 2026. Proof for independent audit. Use B = **raw_boolean_block_permutations** (in particular B2–B3, B6), I = **raw_boolean_interval_exchange**, G = **raw_uniform_chord_gap**. For a short-prefix comparison use L2 of **raw_leclerc_pressure_prefix**, only its elementary absolute bound. We work at the original fixed nonzero kick, odd N and zero character. No statistical premise on the eigenphases is made.

## F1. Arbitrary free gaps

Write \(Q=Q'\) for the native unitary transfer restricted to the \(n=N^2-1\) nonzero Weyl letters \(D_N\); \(-r\) is the sign involution. Keep (I1), in particular \(Q_{-r,-s}=\overline{Q_{r,s}}\). For any integer t put
\[
              f_N(t)=n^{-1}\operatorname{Tr} Q^t
                   =\frac{|\operatorname{Tr} U_N^t|^2-1}{N^2-1}.
                                                                         \tag{F1}
\]
Thus \(f_N(0)=1,\ f_N(-t)=f_N(t),\ -1/n\le f_N(t)\le1\).

Use any \(R=2H\) selected disjoint ordered blocks of lengths \(\ell_i\ge L\) on one or more clocks. Let \(\sigma\) be their cyclic succession on these clocks; every clock considered has at least one block. Between block \(\sigma^{-1}i\) and block i put an **arbitrary nonnegative** integer number \(g_i\) of free sites. They need not be short or long or commensurate with the selected lengths. On the selected words \(w_i\) require that some color-preserving block permutation sends every word to its letterwise negative; colors must refine length. Free letters are unrestricted. Call the Boolean subtotal \(B_\sigma(g)\), with the product of the original weights \(\prod Q_{u_{j+1},u_j}\) on each nonzero-letter clock as in B6. In particular for a single clock this is a subtotal of the actual \(|\operatorname{Tr}U_N^m|^2-1\), with \(m=\sum_i(\ell_i+g_i)\).

Let \(\pi\) range over all color-preserving perfect matchings, \(\rho=\sigma\pi\sigma^{-1}\). In each component C of \(\pi\cup\rho\) choose **one** of the two orbits \(\mathcal O_C\) of \(\rho\pi\) there. This orbit visits one member of each \(\pi\)-pair and one member of each \(\rho\)-pair. Define
\[
                 s_C=\sum_{i\in\mathcal O_C}(g_i-g_{\pi i}).
\]
Changing the choice negates \(s_C\). Let \(\mathcal Z_\sigma=\sum_\pi n^{c(\pi)-H}\) as in B11. For any fixed \(K,A>0\), uniformly for \(R\le N^K,\ L\ge C_{K,A}\log N\),
\[
 \boxed{\displaystyle
 \left|B_\sigma(g)-
         \sum_\pi n^{c(\pi)-H}\prod_{C\text{ of }\pi\cup\rho} f_N(s_C)
                 \right|\le N^{-A}\mathcal Z_\sigma .}                     \tag{F2}
\]
This is an absolute error scaled by the **zero-gap** polynomial, not a relative error on a possibly cancelling right side. It is uniform over the lengths of the gaps, including clocks longer than the Heisenberg band.

There is also a matrix version useful for testing these selected sectors. Replace the free seam from the last letter of block \(\sigma^{-1}i\) to the first of block i by any matrix \(K_i\) on the nonzero alphabet with operator norm \(\le1\) and \( (K_i)_{-r,-s}=\overline{(K_i)_{r,s}}\). For example put arbitrary diagonal factors of modulus at most one on the free sites, with values at negative letters equal to the conjugates. Then (F2) holds with the factor for C replaced by
\[
           n^{-1}\operatorname{Tr}
                    \left(R_{i_{d-1}}\cdots R_{i_1}R_{i_0}\right),
 \quad R_i=K_{\pi i}^*K_i,\quad
      \mathcal O_C=(i_0,\ldots,i_{d-1}),\ i_{a+1}=\rho\pi i_a.            \tag{F3}
\]
The natural seam in (F2) has \(K_i=Q^{g_i+1}\). The operator-norm condition in (F3) is on the fully summed seam, not arbitrary nonfactorizable tests of free words.

## F2. Proof of sewing, including the multiplicity error

Expand the exact sign-pair indicator by B2's commuting squarefree cumulants. Complete every balanced partition to a perfect matching \(\pi\) as there. Use \(a_i\) for the start of block i and \(b_i\) for the end of its preceding block. Again
\[
                a_{\pi i}=-a_i,\qquad b_{\rho i}=-b_i .
\]
Sum the interior letters of the selected blocks as in (B4) and sum **all** free letters exactly, giving \(K_i\) on each seam. For each good pair of starts sum
\[
          \sum_a(K_i)_{a,b_i}(K_{\pi i})_{-a,b_{\pi i}}
                  =(K_{\pi i}^*K_i)_{-b_{\pi i},b_i}
                  =(R_i)_{b_{\rho\pi i},b_i}.                             \tag{F4}
\]
When all pairs are good, each alternating component gives the trace of the product in (F3), by using just the b-variables with indices in \(\mathcal O_C\), all others fixed by the \(\rho\)-relations. The starting factor \(n^{-H}\) is as before. In particular with unobserved gaps the product is exactly \(Q^{s_C}\). The calculation with either orientation in (F4) represents the very same summation, so orientation is immaterial.

Here is explicit error bookkeeping for bad parts to avoid a factor exponential in the number of **good** seams. Suppose D matched pairs are bad, including all pairs in higher parts as defined in B3. First fix both start letters in each such pair at cost \(\le n^D\), and fix the b-variables with either index in bad pairs at cost \(\le n^{2D}\) (their \(\rho\)-partners are then fixed as well). The remaining matrix entry for each bad part in (B4) uses only fixed starts and fixed ends: the end \(b_{\sigma i}\) of a bad block need **not** already be fixed by those choices, so additionally fix the \(D\) variables \(b_{\sigma i}\) for one i in each bad pair at cost \(\le n^D\). Its paired end is automatic. Now all extra equalities internal to higher parts have been decided. The bad matrices cost at most \(\eta^{D(L-1)}\) as in (B5), and each bad seam costs at most one.

View the good seam factors (F4) as entries along the oriented component cycles on \(\mathcal O_C\). Every missing edge has both incident variables fixed: \(-b_{\pi i}=b_{\rho\pi i}\). Each remaining path with fixed endpoints can therefore be summed at cost at most one by multiplying the indicated contractions, without taking absolute values inside the path. A completely free closed cycle costs at most n by its trace norm. Thus the term before its partition coefficients costs at most
\[
                        n^{c(\pi)-H+5D}\eta^{D(L-1)} .                    \tag{F5}
\]
This also covers consecutive missing edges and components with one edge. The multiplicity bound \((CR)^{CD}\) in B3 proves (F2) after increasing the minimum length constant. It does not depend on any free length. In particular the partitions of repeated words are still summed as a **Boolean** event.

## F3. One pair and a sharp uniform error

For two selected words of the same length L and color, on one clock, let \(a,b\ge0\) be the two gap lengths, so \(m=2L+a+b\). The selected weight \(B(a,b;L)\) only requires that the second word be the negative of the first. Then
\[
               \boxed{\quad |B(a,b;L)-f_N(a-b)|
                                      \le n\delta^{L-1}.\quad}             \tag{F6}
\]
For the matrix version the main term is \(n^{-1}\operatorname{Tr}(K_2^*K_1)\) and the same bound holds. Indeed the exact summand on the free start x and end y of the first block consists of \((P^{L-1})_{y,x}\) times \((K_2)_{-x,y}(K_1)_{x,-y}\) for a suitable naming of the gaps. The uniform part gives the main term as in (F4); the entrywise error is \(\le\delta^{L-1}\). The total absolute seam product is \(\le\|K_1\|_{\rm HS}\|K_2\|_{\rm HS}\le n\), as claimed. This holds even at L=1 by the identity-matrix convention for \(P^0\).

For a prescribed oriented lag \(d=L+a\) let \(h_j={\bf1}_{\{u_{j+d}=-u_j\}}\), with cyclic dates. For \(L\le d,m-d\), a prescribed L-run of hits has signed mass
\[
                            f_N(m-2d)+O(n\delta^{L-1}).                    \tag{F7}
\]
When \(L+1\le d,m-d\), adding a failure at **either** adjacent date costs \(O(n\delta^{L-1})\) in the sense that this new event has that small signed mass: extend the run one step and subtract (F7), whose main term has not changed. With \(L+2\le d,m-d\) imposing both failures has the same bound by inclusion-exclusion. These bounds concern the specified start and lag; freely summing positions counts multiplicities. No estimate for overlapping length-L copies at a shorter lag is implicit.

The single-pair observation can be inverted without any regularity hypothesis. At fixed m and L let \(G=m-2L\). The \(G+1\) choices \(a=0,\ldots,G,\ b=G-a\) recover the **entire same-parity band** of normalized trace squares \(f_N(2a-G)\) with additive error \(n\delta^{L-1}\) each. Equivalently, a linear combination with coefficient absolute sum W costs at most \(W n\delta^{L-1}\) in error. The normalized height at \(t=m\) itself has not been recovered by using this particular m. No independent operator is needed.

## F4. Rigidity at many seams

For a single clock and \(R=2H\) as in B1 with \(H=o(\sqrt n)\), (B8)–(B9) and \(|f_N|\le1\) yield
\[
 B_\sigma(g)=
 {\bf1}_{\{\text{half-turn preserves colors}\}}
          \prod_{i=0}^{H-1} f_N(g_i-g_{i+H})
              +O(H^2/n+N^{-A}),                                         \tag{F8}
\]
uniformly in the free lengths, numbering blocks from zero. In fact the other terms are bounded by \(\prod_{j<H}(1+2j/n)-1=O(H^2/n)\). The unrestricted lengths are not replaced by a typical or mean value.

Here are consequences not requiring any unproved trace law. In normalized Hilbert–Schmidt space let \(q=\lfloor c_0\log N\rfloor\) for sufficiently small \(c_0>0\). The Gram matrix of \(U_N^t\) on **any** q consecutive exponents has norm \(1+o(1)\), because the off-diagonal entries are normalized traces at nonzero lags \(<q\) and are \(O(N^{-1/2})\) by the elementary short-clock bound of L2. Applying Bessel against the identity gives
\[
              \sum_{t\in I}|f_N(t)|\le 1+o(1)                             \tag{F9}
\]
on every such interval I, since \(|f_N(t)|\le |\operatorname{Tr}U_N^t|^2/n+1/n\). Thus the mean absolute size in (F7) as one varies d through D consecutive admissible lags is \(O(1/\log N+1/D+n\delta^{L-1})\), by covering the step-two progression by consecutive intervals. Every lag with \(0<|m-2d|<q\) has the stronger \(O(N^{-1}+n\delta^{L-1})\) bound.

More generally if the list \(t_i=g_i-g_{i+H}\) contains r disjoint **pairs of indices** with distinct differences at distance \(<q\) within each pair, the product in (F8) has modulus at most \(((1+o(1))/2)^{2r}\) by (F9). Hence an order-one subtotal requires that, except for boundedly many index deletions, the set of distinct surviving differences be q-separated. Indeed take a maximal matching of the pairs just described. Independently, if the product has magnitude at least \(\epsilon>0\), then
\(\sum_i (1-|f_N(t_i)|)\le\log(1/\epsilon)\)
by \(-\log x\ge1-x\); all but boundedly many factors must therefore be near one at any fixed tolerance. Because \(f_N(t)\ge-1/n\), such high factors must correspond to large positive trace intensity. These are necessary conditions only, not a proof ruling out large individual returns.

**Scope.** Every unobserved gap in (F2)–(F9) is summed coherently before estimation. The trace profile appearing on the right remains the true unknown undamped one. These identities evaluate selected contributions in terms of shorter or signed-difference clocks and constrain large subfamilies. A deterministic pointwise ramp is not required by CUE, and no conclusion on the full band-smeared signed complement or higher correlations is inferred.
