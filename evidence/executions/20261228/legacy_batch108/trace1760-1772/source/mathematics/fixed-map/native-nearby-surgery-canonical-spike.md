# Strengthening: force the canonical squared-tent plateau to fail (or diverge) under the analytic nearby surgery

**Companion to BGS-TRACE-1761.** Canonical resonance strengthening; nonnative comparison, not another claim.

This is a supplement to the exact reviewed candidate `native-nearby-analytic-pinned-surgery.md` SHA256 6175f89aa018d580e5ddf7e7e0eb6726964cc50a28b85e4d7b582140d4d2df85. It uses precisely its interpolation, analyticity, affine character bounds and conditional occupation (1)–(8). No change to the original literal physical map is asserted: both comparisons are NONNATIVE, with an additional \(N\)-dependent pulse, and retain the same scope of absolute moment-channel data, not relative or unnormalized trace tests.

## A. Same uniform hypothesis, canonical energy ≥16

Instead of nearest \(N\)th roots in §2, take
\[
                        M_N=\lfloor3N/2\rfloor,
\]
and round every original pinned eigenphase to a nearest \(M_N\)th root. The required Hermitian commuting matrix has norm at most \(\pi N/M_N\le\pi\) for all \(N\ge2\), so every bound of the main candidate remains unchanged, with the same constants and the same uniform subexponential conditioning regime. This is another fixed-strip \(N^{-1+o(1)}\) perturbation of precisely the original cocycle.

Denote the modified physical pin \(U_N^\sharp\) and its canonical statistic, as in [TRACE-796](https://github.com/ChurilovMaksim/BGS/blob/55fa9da5d3592569ece1ffceb689dc223926c411/mathematics/fixed-map/physical_native_variance_band_criterion.md), by
\[
 \mathcal V_N^\sharp=\sum_{m>0}16(1-4|m/N-3/2|)_+^2
               \left|{1\over N}\operatorname{Tr}(U_N^\sharp)^m\right|^2.
\]
At actual integer clock \(m=M_N\), \((U_N^\sharp)^{M_N}=I\) exactly and \(M_N/N\to3/2\). All summands are nonnegative, so
\[
              \boxed{\quad\liminf_N \mathcal V_N^\sharp\ge16>8/3.\quad}
\]
The pin is thus definitively not canonical-plateau CUE, not just obstructed at the weak Sine₂ level. The unfolded modified points are supported on one translate of the lattice \((N/M_N)\mathbb Z\), with spacing tending to \(2/3\). Choosing disjoint open intervals whose differences lie strictly in \((1/4,1/3)\) proves the same weak Sine₂ nonconvergence as in the main draft. None of the near-pin subexponential conditional **absolute** tensor data distinguish this comparator from the original in the proved sense.

## B. Growing resonant budget, under a slightly narrowed range of conditioned widths

One can even force divergence of the canonical plateau while retaining the same comparison on full compatible data and, for example, on all polynomial-width rectangles. Choose integers \(s_N\to\infty\), \(s_N=o(L_N)\), for instance \(\lfloor\sqrt{L_N}\rfloor\), and set \(M_N=\lfloor N/s_N\rfloor\). Round the original pinned phases to nearest \(M_N\)th roots. The commuting pin generator now has norm at most \(\pi N/M_N\le2\pi s_N\) for all sufficiently large \(N\). The exact cardinal interpolation remains valid with \(\|H_N(\theta)\|\le2\pi s_N\) on the real slice and \(2\pi s_N e^{8\pi b}\) on fixed strip \(b\). Since \(s_N=o(L_N)=o(\log N)\), the perturbation bound (3) still reads \(N^{-1+o(1)}\) on every fixed physical-twist strip. In (8) the corresponding new estimate is
\[
 \left\|\mathbb E[\rho_r(V^\sharp_{m,h})-\rho_r(V_{m,h})\mid\theta\in I]\right\|_{\rm op}
 \le C_{b_*}r s_N\left(L_N^{-1}+{\log(N/w_N)\over N}\right).
\]
Thus for fixed degree \(r\) it vanishes on the full compatible law and on all polynomial-width rectangles; more generally it vanishes whenever the right hand side tends to zero, including any prescribed subexponential \(w_N\) if \(s_N\to\infty\) is chosen sufficiently slowly relative to \(N/\log(N/w_N)\). Do not claim the same fixed growing \(s_N\) works for every possible subexponential-width sequence without this product condition.

For every multiple of \(M_N\) in the interval \([11N/8,13N/8]\), the modified trace divided by \(N\) equals one and the canonical weight is at least 4. The number of such multiples is at least \(N/(4M_N)-1\ge s_N/4-1\). Hence
\[
                  \mathcal V_N^\sharp\ge s_N-4\ \longrightarrow\ \infty.
\]
Moreover the unfolded lattice spacing \(N/M_N\ge s_N\to\infty\) makes the modified random-origin process converge weakly to the empty process, regardless of multiplicities: the chance of any lattice point in a fixed bounded interval of length \(A\) is at most \(A/(N/M_N)\to0\). Its exact finite intensity remains one through increasingly concentrated multiplicity. This supplies a robust positive-mass/tightness obstruction as well as a canonical plateau obstruction.

**Scope:** the perturbation may change the precise fixed finite Fourier symbol, action and all strong relative matrix-element/trace constraints. Neither A nor B disproves a theorem for the actual literal map which exploits those data. They show, quantitatively, that even nearby exact-deck, uniformly analytic, time-consistent complete absolute tensor channels on these conditioning scales cannot, by themselves, determine the native pinned weak or canonical statistics.
