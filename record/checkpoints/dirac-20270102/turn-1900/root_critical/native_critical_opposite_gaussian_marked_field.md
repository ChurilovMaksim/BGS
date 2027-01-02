# Actual critical opposite-resonance Gaussian probe: full local marked law and gauge-free meromorphic field

**Candidate, independent audit required.** Keep the literal native odd map, the actual generic shrinking physical hard aperture P (rank Na, a exact), the inverse-iterated-log area and arbitrary inverse-polylog thin margin of Grothendieck 3c474cef, turn-1854. Put c_g=(2π)^−1∫g>0 for a fixed nonnegative smooth compactly supported profile g. Let s=a, Θ the single uniform common origin, ω in a fixed compact set separated from 0 modulo 2π. Conditional on Θ, take a standard proper complex Gaussian Γ on the original Hilbert space, and define

    B_Θ=P E_{Θ+ω,g}^{(a)} P,   L_N=N a² c_g,
    ξ=B_Θ^{1/2} Γ,    v=ξ/||ξ|| .

Use any unit vector on the negligible event ξ=0. The Gaussian is an auxiliary probe, not randomness of the original spectrum. For any actual microscopic interval at Θ of fixed unfolded radius, jointly with the full unmarked local spectrum, the marks N |<e_j,v>|² can be coupled to independent Exp(1) marks on the same labels with total absolute mark discrepancy on that interval tending to zero in probability. This holds uniformly for separated ω, including ω=π+a u on fixed bounded u. Moreover the joint **gauge-free full marked meromorphic response** at any compact off-real set agrees in probability with that from independent Exp(1) marks, in a suitable coupling. No actual unmarked weak Sine₂, stationarity of the majority reflected map, or unsmoothed real cot anchor is asserted. This is a local conditional mark theorem at the ORIGINAL critical width a, beyond the broader s=a^γ global direction comparison, and does not assert global Haar vector approximation.

## 1. Audited inputs and microscopic P compression

Use (i) actual short relative QE from turn-1627 `native_physical_aperture_relative_QE_and_crossing_velocity_law.md`, §1: for T∼c log N, K=T^-1 Σ_{t=0}^{T-1} U^-t P U^t satisfies tr_N |K-a I|²=o(a²). (ii) exact macro interval discrepancy D_N=O(1/log N), from TRACE113 as in turn-1830/1854 majority probe. (iii) turn-1854 doubly microscopic compression (two independent routes, Cross f65dfa06 and Wick175fbe96; their peer status pending, so this candidate inherits that requirement): for any fixed microscopic sharp projection M_Θ (fixed unfolded interval) and every fixed separated ω, uniformly,

    E_Θ ||M_Θ (B_Θ-a c_g P) M_Θ||_1=o(a²).           (1)

Indeed this is the hard-aperture case, P²=P, s=a, sharp microscopic window as explicitly included. No unweighted local count UI is an input.

For fixed radius R and M the sharp window |x_j|≤R, x_j=N(θ_j−Θ)/(2π) modulo N in [-N/2,N/2), E rank M≤2R exactly for N>2R (multiplicities counted). On ran M, U^t differs from its central phase by op O_R(t/N) so ||M(P-K)M||≤C_R T/N. Thus E||M(P-K)M||_1≤C_R (T/N) E rank M=o(a). For D=K-a I, the positive identity ||MDM||_HS²≤Tr(M D² M), and E_Θ M=(2R/N)I exactly, give E||MDM||_HS²≤2R tr_N D²=o(a²). By matrix and expectation Cauchy–Schwarz,

    E||M(P-a I)M||_1=o(a).                         (2)

This explicit local trace-norm strengthening of relative QE requires no spectrum-gap estimate. The same proof is uniform for any translated fixed-radius window, by uniform origin. Combine (1),(2):

    E||M (B_Θ/(a² c_g)-I) M||_1=o(1).             (3)

All matrices here refer to actual original eigenstates, not an ensemble. Multiplicity basis may be arbitrary; no simple-spectrum premise is needed.

## 2. Global norm concentration without global covariance flattening

Write p_j=<e_j,P e_j> and q_j(Θ)=g((θ_j−Θ−ω)/a) periodically. Then Tr B_Θ=Σ p_j q_j. By K diagonal preservation and Jensen, N^-1Σ|p_j-a|≤sqrt(tr_N|K-aI|²)=o(a). Since E q_j=a c_g, exactly,

    E |Tr B_Θ-a Σ q_j| ≤ a c_g Σ |p_j-a| = o(L_N).

The empirical angular discrepancy and integration by parts of the periodized smooth profile (total variation fixed) give uniformly Θ,ω

    |N^-1 Σ q_j-a c_g|≤C_g D_N=o(a).

Hence E|Tr B_Θ/L_N−1|→0, despite possible nonvanishing relative global HS covariance defect at s=a. Also ||B_Θ||≤||g||∞ and E Tr B_Θ=L_N exactly. Conditional proper complex Gaussian quadratic norm variance is Tr B_Θ²≤||g||∞ Tr B_Θ. Consequently

    E| ||ξ||²/L_N−1 | ≤ E|Tr B_Θ/L_N−1|+sqrt(||g||∞/L_N)→0.       (4)

L_N→∞ because a^{-K}=log^{o(1)}N. No lower bound on local gaps or global minimal covariance eigenvalue. Equation (4) also bounds probability of ξ=0 by o(1).

## 3. Local conditional Gaussian transport

Let z=√(N/L_N)ξ, so conditional covariance on M is S=M B_Θ/(a² c_g) M, acting on ran M. Couple its local vector law S^{1/2}G to reference G standard proper complex Gaussian on ran M, using the same G conditional Θ. This local coupling extends to the original full ξ by Gaussian conditional disintegration (including singular covariance) and to an independent standard Gaussian on the other spectral labels. The entire reference vector conditional Θ has the product standard Gaussian law, even with repeated eigenangles. The scalar square-root inequality (sqrt λ−1)²≤|λ−1| gives

    E ||Mz-G||² = E Tr (S^{1/2}−I_M)² ≤ E||S-I_M||_1=o(1).       (5)

This is convergence of total local Euclidean error, not entrywise convergence only. Both E||Mz||² and E||G||² are bounded by (3) and E rank M. Cauchy implies E Σ_{j∈M} ||z_j|²−|G_j|²|→0. By (4), global normalization multiplies these marks by L_N/||ξ||²→1 in probability; local total reference mark mass is tight by its exact bounded expectation. Therefore Σ_{j∈M}|N|v_j|²−|G_j|²|→0 in probability. In particular for bounded continuous compactly supported marked point process tests, joint weak subsequential convergence of the unmarked process identifies its marking as iid Exp(1) independent conditional on the limiting unmarked configuration. Multiple points can be labeled in any order: iid marking is permutation invariant. This asserts neither stationarity nor repulsion of that configuration.

## 4. Integrable tails and the full gauge-free field

The expected unnormalized mark mass in every fixed unit unfolded interval at offset u from Θ is uniformly bounded so long as its center is within a fixed angular distance δ of Θ (δ chosen smaller than half the separation of ω from zero). Indeed shift common origin by 2πu/N, so the opposite window remains uniformly separated; (3) for that translated origin, with fixed unit-radius, controls E Tr S by E rank+o(1); uniformity in separated ω is explicitly part of (1). Thus for every fixed R≥2 and every weight h(x) bounded by C/(1+x²), summing unit bins yields

    E Σ_{R<|x_j|≤δ N/(2π)} |z_j|² |h(x_j)| ≤ C'/R,
    E Σ_{|x_j|>δ N/(2π)} |z_j|² |h(x_j)| ≤ C''/N,

since E Σ_j|z_j|²=N by exact mean norm. Same bounds for reference Exp marks with EΣ=N, by exact common-origin intensity. By (4), replace z marks by normalized N|v_j|² in probability (Markov on tails on event ||ξ||²/L_N≥1/2, bad event o(1)), without claiming full mean convergence of normalized tails.

For z complex off the real axis define k_N(z,x)=(π/N)cot(π(z−x)/N). The gauge-free kernel

    h_N(z,x)=k_N(z,x)−Re k_N(i,x)

approaches (z−x)^−1−Re(i−x)^−1 locally, uniformly z on compact K⊂C\R. Moreover |h_N(z,x)|≤C_K/(1+x²) for x∈[-N/2,N/2] and all sufficiently large N: split h into k_N(z,x)−k_N(i,x)+i Im k_N(i,x); for bounded x, distance of K and i to the real axis gives uniform bound. For large |x| use the exact cot difference via sin difference over the product of sin denominators, with |sin(π(z−x)/N)|≥c |x|/N uniformly on the fundamental interval when |x| exceeds a fixed constant; numerator O_K(1/N), prefactor π/N. The imaginary anchor obeys the same bound from the cot difference at i and −i. (The product formula avoids integrating along a segment crossing a pole.) Thus the tails above control the sup over K of the gauge-free difference. Couple inside R with (5), extend to all labels as there, and use the tail estimate. A diagonal R=R_N→∞ chosen sufficiently slowly from the fixed-R estimates yields a single coupling with

    sup_{z∈K} |Σ_j (N|v_j|²−|G_j|²) h_N(z,x_j)|→0 in probability

jointly over countably exhausting compact K, and with the local marked processes. The same applies to derivatives on compacts by Cauchy's formula, or absolute bounded kernel derivatives. Along any unmarked weak subsequence the independent marked limit has finite expected intensity ≤1 and its gauge-free absolutely convergent field is well-defined by the same tail bound. This transfers all bounded continuous gauge-free meromorphic probes to genuine independent local Gaussian/exponential marks at critical width, without assuming the limit is sine or that point counts are uniformly integrable. The omitted real anchor has 1/x tails, not covered by this argument. In particular full real-line rank-one secular shift stationarity, conditional rare-resonance derivative, J₂ and Sine₂ remain open. The root-dependent auxiliary covariance is not the fixed-root-independent majority probe of 77f805ca. It cannot be substituted without proof for that generator.

## 5. Strongest scope / adverse test

An arbitrary covariance with all fixed local blocks asymptotically identity can still differ by order one in normalized global HS/trace norm: take independent 2×2 covariance blocks pairing each label with one across half the spectral circle, entries 1/2 off-diagonal and unit diagonal. Every bounded unfolded window on a clock spectrum sees exact I, whereas the global covariance eigenvalues 1±1/2 have mean abs deviation 1/2. Hence local marking, gauge-free response and global direction transport are genuinely distinct; this is a nonnative adverse comparator, not a native spectral counterexample.
