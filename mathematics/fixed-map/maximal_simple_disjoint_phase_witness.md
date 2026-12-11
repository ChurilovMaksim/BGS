# The maximally supported signed sector is sensitive to phases even when its complete Fourier power is known

**BGS-TRACE-466 (scoped).**

This is a diagnostic/comparison for the **continued open endpoint** of the native BGS problem, not an asymptotic evaluation at the pinned identity. Let t_S=T_(1_S) for each m-coordinate set S; every rooted cycle using S exactly once is included. Given site phases ξ, put ξ_S=∏_(z∈S) ξ_z. The maximal-support (2m) part of the actual form factor of D_ξ U is
~~~
 R_*(ξ)=Σ_(|S|=|T|=m,S∩T=∅) t_S conjugate(t_T) ξ_S conjugate(ξ_T).
~~~
It vanishes if 2m>N, a finite case that does not apply to the growing polynomial clocks here. Its squared Fourier power W_*=Σ_(S∩T=∅)|t_S|²|t_T|² is invariant not only under a common time rotation, but under **every deterministic site-phase twist**. Such twists also leave P_xy=|U_xy|² unchanged and conjugate B_xy=U_xy conjugate(U_yx) by the unitary D_ξ. Nevertheless they generally change the signed sum R_*.

For any independent uniform per-site q-th roots, q≥3, E R_*=0 and E|R_*|²=W_* exactly. Distinct disjoint ordered pairs (S,T) give distinct exponent vectors e=1_S−1_T; none is zero and their differences have coordinates in [−2,2], so no two alias modulo q≥3. The same identities hold for uniform-circle phases. Thus some discrete 3-phase twist necessarily has |R_*|≥√W_*, including after any fixed preprocessing by unit site phases.

For Haar phases the stronger [joint trace law](physical_native_balanced_trace_moments.md) and [maximal charge-power localization](physical_native_high_charge_fourier_power.md) identify how large this interference is **typically**. In the native m→∞, m=o(N^(1/12)) regime, the centered normalized full return converges in law to Exp(1)−1. By exact torus orthogonality the squared L² norm of its difference from R_*/m is precisely the normalized nonzero Fourier power outside maximal support, plus the squared deterministic centering discrepancy (F_m(0)/m−1)²; both vanish. Consequently R_*/m also has the law Exp(1)−1 asymptotically under the added Haar phases, while W_*/m²→1. Twists with R_*/m positively separated from zero and twists with it negatively separated from zero exist for every large N. This is an obstruction to arguments based only on the extreme coefficient moduli, on P, and on the spectrum of B: they cannot predict the signed answer uniformly on this class of twists. The twists do not preserve full native dynamics, so they do not prove anything like atypicality at its original identity.

Two exact, independent contraction formulas allow finite checks. Set a_S=t_S ξ_S, u_J=Σ_(S⊃J, |S|=m)a_S where containment includes equality, and v_J=Σ_(S⊃J, |S|=m)|t_S|². The identities
~~~
       R_*(ξ)=Σ_(|J|≤m) (−1)^|J| |u_J|²,     W_*=Σ_(|J|≤m) (−1)^|J| v_J²
~~~
follow from Σ_(J⊂S∩T)(−1)^|J|=1_(S∩T=∅). The accompanying replay compares these to direct disjoint-pair summation, exhibits explicit phase choices on literal τ=10⁻⁸⁰ matrices at high precision, and separately checks the cubic-root RMS by an independent complete finite phase grid. Small finite numbers are not extrapolated to the unresolved fixed-map asymptotic.

**A sign reversal with exactly the same power and transfer spectra.** As a separate small comparator, take m=2 and the following real orthogonal matrix (not the kicked cat):
~~~
       2U = [ 1 -1 -1 -1 ; 1 1 -1 1 ; 1 1 1 -1 ; 1 -1 1 1 ] .
~~~
Here t_S=−1/2 for all six two-subsets. P=J/4 and B=(2I−J)/4 with J the all-ones 4-by-4 matrix, so the positive chain is perfectly mixing and the reverse matrix has norm 1/2. Every disjoint ordered pair is a complementary pair. Consequently R_*(1)=3/2, R_*(−1,1,1,1)=−3/2, but W_*=3/8 for both. The 81 cubic-root twists have exactly zero mean and variance 3/8. This comparator isolates phase sensitivity even without positive/reverse transfer degeneracy. Independently, for the actual unaltered N=11,m=4 matrix, the numerical values are R_*(1)≈−0.0961682945154, R_*(−1,1,…,1)≈1.949593606994, whereas W_*≈1.271226490495 is unchanged. The flipped matrix in this comparison is **not** the unaltered one.
