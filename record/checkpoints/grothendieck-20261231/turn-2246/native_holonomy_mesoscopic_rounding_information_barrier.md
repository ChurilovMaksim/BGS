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

## Stronger ultra-microbump exact-deck variant (independent analytic PASS)

The above separation can be narrowed at zero base by using a much smaller support r_N=exp(−log²N) and radial smooth bump φ_N=1 within r_N/2, zero beyond r_N. This is smooth at each finite N but has huge N-dependent derivative bounds; the missing literal scalar Hamiltonian remains essential. Let V=e^{iK_N}U with K_N Hermitian commuting U, ||K_N||≤π/L_N. Extend B(x)=e^{i φ_N(x)K_N} from the origin to disjoint lattice bumps by B(x+z)=Ad(G_{Lz})B(x), and set Ũ(x)=B(x)U(x). Exact all-base deck and true infinite leaf composition/routing hold. Optional subtraction tr_N K_N preserves determinant up to a common phase of rounded roots, which leaves common-origin law unchanged.

For nonzero integer l in a fixed polynomial box, the true stable/unstable lift components of l are along quadratic irrational eigenlines. In adapted R coordinates u=(l_1+l_2/√2)/2, v=(l_1−l_2/√2)/2, uv=(2l_1²−l_2²)/8 has absolute value ≥1/8; thus both components have size ≥c/|l|. Through the first J=C_{A,D}log N contracted dates, nonzero-lattice distance to these eigenlines is ≥N^-C' by the same quadratic norm bound (lattice vectors have polynomial size), and distance along the lift to zero is ≥N^-C'. Hence the tiny bumps are never visited there. Let S_J=U^-J P_J and T_J=U^J U(L^-J u)^*...U(L^-1 u)^* in the established leaf convention. The exact modified central products are

    S̃_J=e^-iJK_N S_J,   T̃_J=e^iJK_N T_J.

Choose J so that the original relative tails Σ_{j≥J}|x_j|≤N^-D. They encounter only the origin bump. Each exact modified relative factor on the stable tail differs by O(|x_j|) from e^{-i(1−φ_N(x_j))K_N}, using V commuting U; the unstable factors analogously use the plus sign. All these phase factors commute with one another, and newest factors occur on the left. At O(log²N) date φ_N=1 forever, so phase accumulation is finite and original tail approximation is controlled by summed O(|x_j|). Therefore

    H̃_l=e^{-ia_l K_N} H_l e^{-ic_l K_N}+Oop(N^-D),
    |a_l|+|c_l|≤C_A log²N,

where stable and unstable a,c each consist of J plus the corresponding tail sum of (1−φ_N); the second minus sign comes from T*. This is uniform in the fixed polynomial zero-base label box. For arbitrary real base x the simple op comparison O(log²N/L_N) still follows by truncating O(log²N) using the finite huge global modified Lipschitz bound and comparing finite products; no arbitrary-base relative covariance follows merely from that uniform value error.

The variable left/right phase representation recovers ZERO-BASE broad relative covariance. For normalized HS unit v and K=K_N, let L_a and R_c denote the corresponding unitary left/right actions. Expand T_b*−I=(L_a*−I)+(R_c*−I)+(L_a*−I)(R_c*−I). Each one-variable difference is the integral of a fixed-parameter derivative operator of norm≤||K|| on the interval with endpoint a_l or c_l; represent using signed indicators in a common bounding interval ±A, A=O(log²N). At each fixed integration variable the restriction to any subset of labels decreases the positive frame covariance C. Minkowski in weighted L² over l bounds each one-variable coefficient norm by 2A ||K|| sqrt(||C||op), and the double term by 4A²||K||² sqrt(||C||op). Thus by comparison of frame analysis operators and Cauchy,

    ||C̃−C||op≤C N^-2 log²N/L_N

plus the arbitrary negligible tails, when the original broad covariance is near I/N². Unlike the earlier fixed-radius bump argument, this controls the relative error, not merely absolute marked op distance. It still does NOT preserve the exact uniform finite Fourier generator, the derivative seminorm/growing-time semiclassical calculus, or the original explicit all-label-window quantitative broad rate. It does preserve exact real-base leaf algebra with N-dependent smooth deck bump and qualitative polynomial-box marked comparisons. The additional idea of thermodynamic label tiling to recover arbitrary prescribed broad accuracy by choosing a sufficiently enormous fixed polynomial width requires separate uniform shifted-design audit and is not included in this proved statement.

Independent reconciliation analytic PASS on orbital norm, central sign and tail composition, all-base op value comparison, and variable-phase frame analysis. General-worker finite replay 200 random variable-phase covariance and 250 Naimark rounding cases PASS. Priority: TRACE1946/1952 already compare rounded/jittered spectra and static gates; TRACE1970 companion already gives weak-empty clustered law with weighted overlap divergence; TRACE1347 Egorov/eigenvector robustness; TRACE373 exact frozen relative-kick readout but no physical plane deck (which would require commutation with all G_z). The new point is transported holonomy library, actual exact real-base deck/leaf identities with N-dependent smooth perturbation, and relative covariance preservation, not the general spectral rounding idea itself.

## C-infinity-small exact-deck variant preserving weak heat comparison

A different parameter choice even preserves every fixed derivative seminorm of the perturbation asymptotically. This is now independently analytically audited. Let t=sqrt(log N), L_N≈N e^-t, ||K_N||≤C e^t/N, and r_N=e^-C0 t with fixed C0>1. Round as above, still L_N/N→0. All fixed-order derivative perturbations of B are O_k(N^-1 exp((1+C0 k)t))→0, with exact deck covariance and disjoint smooth bumps. The modified kicks remain N-dependent and not the literal fixed scalar trigonometric Hamiltonian, nor uniformly controlled in an analytic strip. Moderate support now allows some visits near nonzero lattice points; exclude their small sampling mass.

For |b|≤M and a stable contracted date j, if lift x_j lies within r of nonzero z∈Z², then z is in the stable irrational strip with length O(Mλ^-j), width O(r), while w=L^j b−z is an integer point in the unstable strip of length O(Mλ^j), width O(r). In each strip the quadratic irrational transverse norm bound gives longitudinal spacing ≥c/r between distinct integer points. Nonzero z requires Mλ^-j≥c/r. For M≥B=N^A≫1/r, the number of such pairs (z,w) is thus at most C M² r² per clock, and only O(log M) dates can contribute; same for opposite sign. Schwartz dyadic summation gives broad-label bad mass p_bad≤C_A r² log N. This is a geometric lattice count, not a random assumption about the integer windings.

For good b with no nonzero lattice bump encounter, use φ_j=φ_N(x_j) on actual origin approach. The exact stable factors X_j=U^{-j−1} U(L^j s) U^j obey

    X̃_j=e^{i(φ_j−1)K} Ad(e^{-ijK}) X_j,
    S̃_m=e^{iΣ(φ_j−1)K} ∏_{j descending} Ad(e^{-iΣ_{k<j}φ_k K}) X_j.

For the unstable factors Y_k=U^k U(L^-k u)^* U^{-(k−1)}, the exact modified factor is Ỹ_k=e^{ikK} Y_k e^{-i(k−1+φ_k)K}; pulling the phases left gives

    T̃_m=e^{iΣ(1−φ_k)K} ∏_{k descending} Ad(e^{iΣ_{h≤k}φ_h K})Y_k.

The ≤k versus <j distinction reflects the adjoint ordering. Before entry into r-neighborhood the interior conjugation exponent vanishes. After entry, it is at most date minus entry plus one, and ||X_j−I||,||Y_k−I||≤Cτ r λ^{-distance from entry}. Unitary telescoping gives residual O(||K|| r) while outer phases have coefficients O_A(logN) in fixed polynomial boxes, by the quadratic lower bound on both components. On bad labels use zero outer phases and the uniform op value comparison O_A(logN ||K||), which follows by direct finite truncation and the now uniformly bounded first derivatives. Weighted L² residual ≤C||K|| r log^{3/2}N. Relative frame analysis amplification is at most N times this residual because ||C||op≈1/N². The variable-phase frame argument from the preceding section contributes only O(logN||K||). Altogether the relative covariance discrepancy satisfies

    δ_N ≤ C_A[log N ||K|| + N ||K|| r log^{3/2}N]
         = O(exp(−(C0−1)sqrt(log N)) polylog(N)) = o(1/log N).

Exact deck/true all-base leaf composition and zero-base all-clock routing are preserved, with qualitative polynomial-box marked comparisons (indeed perturbation near N^-1 up to subpolynomial loss). By the separate proved general `microscopic_anisotropic_heat_root_ratio_stability.md` theorem and phase Hermitianization, this relative covariance rate suffices for fixed positive microscopic heat weak-law agreement with isotropic heat for each initial configuration. Yet this modified system's UNHEATED common-origin weak law is empty. This construction formally rules out deducing original universality solely from such robust exact deck and smooth perturbative library plus broad weak heat-comparison information. It does not assert preservation of the literal scalar Fourier generator, exact action coefficients, microscopic stationarity, or all-time native trace identities. Original precise broad all-box power rate is not claimed.

Independent reconciliation supplied full C-infinity-small strip counting, exact stable/unstable phase factoring (including right adjoint factors), residual and covariance scaling; analytic PASS. The stronger Brownian comparison avoids the earlier global pathwise O(Nδ²) requirement.
