# Four-fibre factorial projection and a sharp pair-information obstruction

**BGS-TRACE-611.** The [four-fibre identity](physical_native_four_fibre_cross_color.md) and [factorial trace bridge](../trace-bridge/trace_to_local_statistics_bridge.md) are the exact inputs.

Fix odd N. Write `G=(Z/2)^2` and let U_x be the four compatible odd-comb fibres, with U_0 the original operator. For every integer n let t_x(n)=Tr(U_x^n), and define its inverse Walsh coefficients C_c(n)=4^-1 sum_x (-1)^(x·c)t_x(n). At n=0 one has C_c(0)=N 1_(c=0); negative powers give C_c(-n)=conj(C_c(n)). No long-time approximation is needed.

For a zero-sum k-tuple (n_1,...,n_k) of clock indices, let pi range over set partitions and n_B=sum_(i in B)n_i for B in pi. Let mu(pi)=prod_(B in pi)(-1)^(|B|-1)(|B|-1)!. Subtracting the four-fibre mean from the pin's **distinct-index** exponential sum gives exactly

    sum_pi mu(pi) sum_(c_B; XOR_B c_B != 0) prod_(B in pi) C_(c_B)(n_B).

Indeed apply the factorial trace identity separately in each fibre, invert the Walsh transform in every factor, and use that averaging the character indexed by XOR_B c_B leaves just the zero total color. At a nonzero positive clock (1) of the four-fibre winding identity interprets C_c(n) as the exact sum over full periodic roots of color c, while negative clocks use conjugation. One must not replace the Möbius combination by the partition into singletons. Nor does this argument estimate terms with an arbitrary mix of short clocks, even though it holds exactly for them. The clock support for the tested factorial quantity comes from the Fourier test, not from an extra restriction that all blocks be in a strict Heisenberg band.

Multiply by the same test weights and normalization as TRACE-005, then sum: the weighted pin-to-Haar discrepancy is the sum of (a) the weighted four-fibre-mean-to-Haar discrepancy and (b) this full weighted nonzero-total-color projection. Vanishing of both is sufficient, not necessary separately. Separate smallness for every individual block-color arrangement is not required. The exact four-fibre identity is not a proof of either asymptotic estimate. At k=2 the projection equals the existing cross-color squared-trace defect; no lower or higher moment follows.

## Exact synthetic separation of all pair clocks from the cubic comparison

Let A={0,1,2,4,5}, B={0,1,2,3,6} in Z/10. For every odd positive r use N=5r simple eigenvalues, with eigenangles (10j+a)/(10r) in turns, 0<=j<r and a in A or B. These are comparison spectra, not BGS quantizations. The cyclic ordered difference-count vectors of A and B are both

    (5,3,2,2,2,2,2,2,2,3).

The trace vanishes unless r divides n; for n=r s it is r times the finite Fourier transform of A or B at s. Thus squared traces agree exactly at **every** integer clock. In particular putting A at the pin and B at each of the other three fibres gives a zero four-fibre defect at every pair clock, with no asymptotic qualification. The profile of cyclic three-term ordered patterns (a,a+1,a+2) has counts 1 for A and 2 for B.

## One explicit admissible cubic test, exactly at every dimension

Let eta be any nonzero real even smooth function compactly supported in (-1/40,1/40), using the 2π convention of the trace bridge. Put K=|inverse_Fourier(eta)|²/||eta||₂² and b(x)=K(x)(1+cos(2πx/5))². The function is real nonnegative Schwartz, and ||b||∞≤1/5 by Cauchy--Schwarz on the frequency support of eta. Its Fourier transform is smooth and supported in [−9/20,9/20]. Indeed the support of Khat lies in (−1/20,1/20), Khat(0)=1, and the cosine polynomial shifts this base band by 0, ±1/5 and ±2/5 with respective coefficients 3/2, 1, 1/4. Accordingly bhat(k/5) has exactly those values at k=0, ±1, ±2 and is zero for every other integer k.

At order three the admissible weight is bhat(n₁/N)bhat(n₂/N)bhat(n₃/N) with n₁+n₂+n₃=0, with multiplier N^−3 in the ordered normalization. TRACE-005 divides by 3!; both conventions are stated here. Every nonsingleton Möbius contribution agrees between A and B, since it is a linear combination of squared traces or constants. The singleton tuple products also agree if any clock is zero. Otherwise the only surviving frequencies are permutations of (r,r,−2r) and (−r,−r,2r). Each of the six terms has weight 1/4. If zeta=exp(2πi/10), put S_j(X)=sum_(x in X) zeta^(jx). The real part of S_1(X)^2 conj(S_2(X)) is obtained by taking cos(πh/5) against the coefficient table indexed by h=x+y−2z mod10. The two exact rows are

    A: (11,12,15,12,14,14,14,12,11,10)
    B: (15,14,15,12,12,10,12,12,11,12).

Combining the conjugate positions gives −3−6 cos(π/5)+2 cos(2π/5) for A and 5+2 cos(π/5)+2 cos(2π/5) for B. These are −(5+sqrt(5)) and +(5+sqrt(5)), respectively. Thus the finite circular ordered cubic statistic of A minus B is exactly

    6 · (1/4) · (−2(5+sqrt(5))) / 5³ = −3(5+sqrt(5))/125,

with no limiting approximation or tail. For the pin plus three B copies the ordered pin-minus-mean is −9(5+sqrt(5))/500 at every odd N=5r. In the exact TRACE-005 normalization the discrepancy is −3(5+sqrt(5))/1000. Hence even exact control of the signed pair defect at every clock and equality of all pair tests do not alone imply the required all-order comparison. The two synthetic spectra are not asserted to occur among the BGS fibres.
