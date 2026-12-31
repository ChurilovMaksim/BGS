# Mesoscopic spectral rounding preserves a large approximate holonomy library

**Scope warning.** The following comparison family alters the fixed unitary eigenvalues and redefines the marked label family. It is not the literal Hamiltonian, not an actual continuous relative cocycle over all base points, not a counterexample to BGS, and not a substitute for its exact arithmetic or all-orders path identities. It tests how much the already proved approximate operator estimates can imply by themselves.

Start with the true native U_N and zero-base routed marks G_b, satisfying exact clock transport G_{Rb}=Ad(U_N^-1)G_b in the convention of the routed source. Let ν satisfy max(1/2,b_*,1−η)<ν<1 for any fixed digit-library power b_*<1 and small fixed loss η>0; let L_N be an odd integer of order N^ν. Round eigenangles of U_N to the nearest L_Nth roots of unity and call the resulting commuting unitary V_N. Optional distinct exponentially small generic phase offsets retain this distance. Then

    ||V_N−U_N||op≤C/L_N,

but the common-uniform-origin local point process of V_N converges weakly to the EMPTY process: only L_N microscopic centers (including exponentially small splitting around them), so any fixed bounded window has hit probability ≤C L_N/N→0. Multiple points may carry escaped intensity. This conclusion needs no knowledge of the original spectrum.

For each nonzero integer R-label orbit choose a balanced representative b_0 with stable/unstable component ratio bounded between fixed constants. The product of the two eigenline components of a nonzero integer vector is bounded below by a positive constant (fixed quadratic irrational slopes, nonzero algebraic norm), and each component is bounded by C|b|. Thus when b=R^t b_0 and |b|≤N^A for any fixed A, |t|≤C_A log N. Define

    tilde G_b=Ad(V_N^-t)G_{b_0},   tilde G_0=I.

This gives exact all-clock routing for V_N and uniform actual mark comparison ||tilde G_b−G_b||op≤C_A log N/L_N on every fixed polynomial box, by telescoping powers (positive and negative t). Opposite orbits may be chosen compatibly. Scalar phase conditions tied only to this zero-base routing transfer if they hold with these errors. The critical entropy PVM and Bott collapse estimates persist in their qualitative polynomial scope (possibly worse exponent), and the fixed-anchor small commutator Bott index persists by op homotopy. The fixed approximate ordered descending-digit identities at accuracy N^-b_* survive, since the telescoping over O(log N) factors costs O(log² N/L_N)=o(N^-b_*). Small-product index law remains on ranges whose original principal cut has uniform margin. This is not a claim that the exact continuous leaf transport or every finer rate is preserved.

For broad isotropy, naive per-label trace comparison would cost N², but a relative frame-covariance argument avoids it. Let C=E_b |G_b><G_b| in normalized operator HS. Split C=Σ_t C_t by balanced orbit date t after truncating the Schwartz sampling tails to a sufficiently large polynomial box. Each C_t≥0, and the original broad design gives ||C−I/N²||op superpolynomial or otherwise as in its proven scope. For T_t=Ad(V_N^-t U_N^t) acting on normalized HS, ||T_t−I||op≤C|t|/L_N. The modified covariance is Σ_t T_t C_t T_t*. For any unit HS vector v, put u_t=(T_t*−I)v. Then

    Σ_t <u_t,C_t u_t> ≤ ||C||op Σ_t ||T_t−I||op² ≤ C N^-2 log³ N/L_N².

The cross term in the quadratic form comparison is bounded by Cauchy with Σ_t<v,C_t v>≤||C||op. Consequently

    ||tilde C−C||op≤ C N^-2 log^{3/2} N/L_N

plus the chosen negligible sampling tail. Thus uniformly in unitary test V, the relative scalar second-moment design error changes only o(1), with polynomial rate, even though V_N's microscopic law is empty. The stronger original full all-label-window quantitative B^-3 or superpolynomial rate is NOT claimed preserved. A physical diffusion construction using a covariance square-root coupling on fixed microscopic time can also be stable at this relative rate if that construction's precise Hermitian covariance hypotheses are satisfied, but this ancillary inference requires separate audit.

The comparison demonstrates an information barrier: even actual-derived entropy PVM, exact zero-base all-clock routing, approximate fixed digit library, small-product Bott, and broad relative covariance cannot be promoted in isolation to the original common-origin Sine₂. The missing exact physical relative cocycle, long-time spectral phase information or other constraints at finer accuracy must enter. It does not show that the full actual BGS hypotheses are insufficient.

General reviewer supplied the construction and relative covariance proof; parent review of elementary estimates passed. All literal native main assertions remain OPEN. Prior exact-source comparisons should be searched before registering as new.

## Separate exact-deck variant (not a simultaneous relative-design preservation theorem)

For the same rounded V=e^{iK_N}U with ||K_N||=O(N^-ν), let B(x)=G_{Lz} exp(i κ(x−z)K_N) G_{Lz}* in disjoint small balls about z∈Z², κ smooth supported in radius <1/4 and κ(0)=1, and B=I elsewhere. The exact projective deck conjugation implies B(x+z)=G_{Lz}B(x)G_{Lz}*. Thus Ũ(x)=B(x)U(x) retains exact scalar-free deck covariance and Ũ(0)=V, with derivative perturbation O(N^-ν) in fixed orders. It does not retain the literal finite Fourier scalar kick. With the true stable/unstable leaf definitions, uniform contracted-tail estimates (new generator derivative remains bounded) and truncation at O(log N) yield holonomies up to O_A(logN/N^ν) from actual over fixed polynomial labels, exact real-base leaf composition and routing. All earlier qualitative entropy/PVM and principal-cut index estimates transfer at their available rates or degraded polynomial rates. However these true perturbed marks are NOT in general the artificial balanced-orbit marks from the first construction; their frame covariance has no proved common datewise conjugation decomposition. Broad RELATIVE-design preservation is therefore not claimed for this exact-deck variant. Each comparison tests different data and neither is the literal BGS.
