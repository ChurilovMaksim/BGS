## Exact continuum of passive canonical plateaux, including \(8/3\) with large microscopic void discrepancy

This nonnative sharpness companion strengthens the signed-clock obstruction in BGS-TRACE-2018 (4). It uses the literal project test \(w(t)=16(1-4|t-3/2|)_+^2\) and normalization \(V_N=N^{-2}\sum_{m\ge1}w(m/N)|\operatorname{Tr}U^m|^2\), but does **not** substitute its passive arrays for the prescribed kicked map. The pulse is the same exactly closed native pulse as in TRACE-2018. It is the passive unitary that varies.

Let \(N=41^n,\ M=N/41\). For \(0<a\le1\) take the fixed diagonal passive unitary \(U_N(a)\) whose unfolded angles are
\[
             x_{k,j}=41k+aj,\quad 0\le k<M,\quad 0\le j<41.
\]
There are \(N\) distinct locations modulo \(N\): the motif spans at most \(40\), strictly less than the period 41, and its internal gaps are positive. Randomizing only the common origin gives the same simple, translation-ergodic, intensity-one 41-periodic point-process law at every tower level. Indeed the unfolded periodic extension is exactly this infinite motif and a uniform origin modulo \(N\) is uniform modulo 41. Translation-invariance and ergodicity of Haar measure under the full circle translation action pass to its image. Each such family has the identical zero prefix \(\operatorname{Tr}U^h=0\) for \(0<|h|<M\). Consequently all the low-clock Haar one-state polynomial identities, and their superpolynomial native-pulse comparison, in TRACE-2018 (4) hold between **any** two of these arrays within its stated degree/clock window.

For \(m\) not divisible by \(M\), the \(k\)-sum in the trace vanishes by roots of unity. At \(m=\ell M\),
\[
 N^{-1}\operatorname{Tr}U^{\ell M}=\frac1{41}\sum_{j=0}^{40}
                                         e^{2\pi i\ell aj/41}.
\]
Thus the literal finite \(V_N\) is, exactly for every \(n\), the same continuous function
\[
 V(a)=\sum_{\ell=52}^{71} w(\ell/41)
       \left|\frac{1}{41}\sum_{j=0}^{40} e^{2\pi i\ell aj/41}\right|^2.     \tag{5}
\]
The support endpoints in clock units are \(205/4=51.25,\ 287/4=71.75\), not integers. \(V(1)=0\), since none of \(52,\ldots,71\) is a multiple of 41. At the endpoint approached as \(a\downarrow0\), the inner means tend to one and
\[
 B:=V(0)=\sum_{\ell=52}^{71}w(\ell/41)
        =\frac{32}{41^2}\sum_{s=0}^{9}(39-4s)^2
        =\frac{183360}{1681}.                                        \tag{6}
\]
The dimension-\(N\) arrays at \(a=0\) are not admissible simple inputs; this endpoint is used only for continuity. For every \(a>0\), equality \(V(a)=B\) would force equality in both positive-weight triangle inequalities with \(\ell=52,53\), hence \(52a/41,53a/41\in\mathbb Z\), impossible. The range on \(0<a\le1\) is therefore **exactly** \([0,183360/1681)\), by the intermediate value theorem. No monotonicity of \(V\) is asserted.

In particular **one fixed** \(0<a_*<1/16\) has \(V_N(U_N(a_*))=8/3\) for every \(n\). To see the sharper small parameter bound, at \(a=1/16\), \(\ell/(16\cdot41)<1/2\) throughout the support. The finite geometric sum and \(\sin(\pi u)\ge2u\) on \(0\le u\le1/2\) bound its normalized modulus by
\[
    \frac{1}{41|\sin(\pi\ell/(16\cdot41))|}
    \le \frac{8}{\ell}\le\frac{2}{13}.
\]
Hence \(V(1/16)\le 4B/169<8/3<B\). The choice \(a_*\) is independent of \(N\) and independent of the sampled pulse.

This agreement with the canonical target does not even force the **unit-interval** void probability to be close to that of Sine\(_2\). The sorted consecutive gaps in one period are \(40\) copies of \(a\) followed by \(41-40a\). Integrating the admissible origin lengths \((\mathrm{gap}-1)_+\) gives
\[
  \Pr_X\{\xi_N^X([0,1])=0\}
              =\frac{40(1-a)}{41}>\frac{75}{82}\quad (a=a_*).          \tag{7}
\]
Boundary coincidences are null under the common continuous translation. For unit-intensity Sine\(_2\), let \(Z\) be the number of its points in \([0,1]\). Its defining two-point density \(1-|\sin(\pi t)/(\pi t)|^2\le1\) yields \(\mathbb E Z=1,\ \mathbb E Z^2\le2\). Cauchy--Schwarz gives \(\Pr(Z>0)\ge1/2\), hence its void probability is at most \(1/2\). This is a positive, macroscopic-in-probability local discrepancy. More generally, at *every* \(a\) the periodic process has a pair separated by exactly 41 in a window of length 82 almost surely, while Sine\(_2\)'s absolutely continuous second factorial measure assigns the corresponding line measure zero. Thus every attained plateau admits a genuinely non-Sine example; the calibrated one is separated already by (7).

There is an optional algebraic check on the construction. Write \(z=e^{2\pi i a/41}\). Because all sampled weights are rational, (5) is a symmetric, nonconstant rational-coefficient Laurent polynomial in \(z\) on the unit circle. It is nonconstant by (6) and \(V(1)=0\) in the parameter \(a\). For the selected value \(8/3\) (or any algebraic target in the range), multiplying the Laurent equation by a suitable power of \(z\) gives a nonzero polynomial with algebraic coefficients. Thus the chosen \(z\) is algebraic; the array eigenvalues \(e^{2\pi i k/M}(e^{2\pi i a/(41M)})^j\) are algebraic as well. This is a feature of the deliberately nonnative arrays, not an arithmetic conclusion for the true map.

This obstruction gives both signs and exact equality for the target scalar, without changing any prefix/Haar polynomial moments in the TRACE-2018 clock band, and with an explicit mismatch for a bounded local test. Knowing the exact scalar \(8/3\) and such low-degree one-state information alone does not establish full microscopic universality. It neither gives the actual fixed-pin scalar nor asserts that these passive examples satisfy the map-specific long-time hypotheses of other project routes.
