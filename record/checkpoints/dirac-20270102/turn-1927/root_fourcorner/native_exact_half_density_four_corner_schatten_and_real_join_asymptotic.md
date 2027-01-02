# Sharp physical four-corner half-density trace law and the real asymptotic of an actual single joined orbit

**Candidate, independent audit required.** In Grothendieck cecf2e24's true local four-corner detailed balance, the integral of the imaginary phase is exactly zero. The *entire real integral*, not just its reality, has a sharp universal leading coefficient. The hidden structure is a positive Fourier-integral transfer trace, not an independent-encounter approximation. We establish its first five fixed Schatten moments with only C^{81/100} leaf density. Then the actual primitive direct single-switch joined cubic at proportional clocks has a positive leading asymptotic, also for the literal W6 coefficients in shrinking mesoscopic charts. This does not evaluate arbitrary four-root divided histories from c9b1672b, their clock offsets, or the full native cubic.

## 1. Leaf density regularity in the actual fixed map

Use the single fixed true stable/unstable product chart in cecf2e24 §1, chart coordinates (u,s), physical area dm_0=ρ(u,s) du ds with strictly positive density on a compact rectangle. TRACE599, `physical_native_four_switches_intrinsic_cell.md` §2, proves C^{1,γ} frames and product charts by actual near-bare graph transform: fibre slope derivative ≤1/25 (denominator >5 and det=1), forward/backward Lipschitz B<5.829, uniform first derivative bound and Hölder derivative recurrence M_{n+1}≤C+(B^{1+γ}/25)M_n. It specialized to γ=1/2 since that sufficed, but the same written recurrence applies at γ=81/100: 5829^181<25^100·1000^181, checked by exact integer arithmetic. Smooth coefficients, first derivative bounds and composition estimates are unchanged; the flow chart variational equation and transverse inverse preserve this exponent on each fixed chart. Thus ρ is C^γ with γ=81/100, bounded above/below. We use a fixed chart, not the simultaneous Hölder exponent across all varying normalized base charts. This small exponent upgrade uses the actual fixed τ near-bare bound, not a generic C^1 assertion about all Anosov foliations.

Fix nonnegative smooth physical bump w≤1 with compact support in that chart, and set A(u,s)=w(Ψ(u,s))√ρ(u,s). Extend A by zero outside a fixed rectangle strictly inside a chart patch. Define real generating function Φ(u,s)=∫_{u0}^{u}∫_{s0}^{s}ρ(t,r)drdt, extended over the surrounding rectangle. Then the oriented true rectangle area for x=(u,s), y=(v,t), R=(v,s), S=(u,t), is, up to the fixed global orientation,

    j(x,y)=Φ(v,t)−Φ(v,s)−Φ(u,t)+Φ(u,s).

From cecf2e24 (2),(3), the exact positive measure times switch half-density is

    |r_N(x,y)| dm_0(x)dm_0(y)
       =√(ρ(u,s)ρ(v,t)ρ(v,s)ρ(u,t)) du ds dv dt.

The symmetric four-corner w weight is w(x)w(y)w(R)w(S). Ignoring only the explicit unit factor e^{D_{b_*}/N} for a moment, the resulting four-corner integral is exactly Tr(T_N T_N*)² (or its identical real conjugate) where the scalar compact integral operator T_N:L²(ds)→L²(du) has kernel

    T_N(u,s)=A(u,s) e^{2π i N Φ(u,s)}.

No approximation to the leaf area by affine coordinates or to an oscillatory phase by its leading Taylor term is used in this exact identity. In particular it is nonnegative, not merely real.

## 2. General low-regularity Schatten moment theorem

For any positive C^γ density on a compact rectangular patch with bounds above/below, γ>1/2, and compactly supported C^γ amplitude A as above, put K_N=T_NT_N*. For every fixed integer 2≤k with γ>1−1/k,

    N^{k−1} Tr K_N^k → ∫ w(Ψ(u,s))^{2k} ρ(u,s)du ds.             (1)

Prove this directly rather than invoking a smooth FIO calculus. Its kernel is

    K_N(u,v)=∫ A(u,s)A(v,s) e^{2π i N(Φ(u,s)−Φ(v,s))}ds.

For u≠v, divide the phase difference by u−v. Its derivative in s is the average positive density ρ̄_{u,v}(s)=(u−v)^−1∫_v^uρ(t,s)dt, with uniform C^γ modulus and bounds. Change variable r=(Φ(u,s)−Φ(v,s))/(u−v), using this strictly increasing C^1 function. The transformed amplitude A(u,s(r))A(v,s(r))/ρ̄(s(r)) is uniformly C^γ, compact support (zero near boundary) with bounded real range, uniformly u,v. Fourier finite differences with shift 1/(2N|u−v|) give

    |K_N(u,v)|≤C (1+N|u−v|)^−γ.                                (2)

Indeed the shifted exponential changes sign, so twice the Fourier integral is the transform of a translation difference of the amplitude, whose L1≤C|shift|^γ; small frequencies use the bounded integral. No second derivatives of ρ are needed.

For K_N^k cyclic trace, integrate its k kernel factors and substitute u_1=u, u_j=u+y_j/N for 2≤j≤k (y_1=y_{k+1}=0); extend by zero outside chart. Compactness of u and (2) give an integrable majorant C^k∏_{j=1}^k h(y_j−y_{j+1}), h(t)=(1+|t|)^−γ. Its integral in the k−1 free y_j is h^{*k}(0)≤||h||_{k/(k−1)}^k by generalized Young, finite exactly under the stated sufficient exponent (iterated convolution gives L^{k/(k-j)} until final L∞). At fixed u in the interior, fixed y_j, C^1 differentiability of Φ in u and continuity of A give limit for each kernel

    ∫ w(Ψ(u,s))² ρ(u,s) e^{2πi (y_j−y_{j+1})∂_u Φ(u,s)} ds
      = hat ψ_u(−(y_j−y_{j+1})),

where r=∂_u Φ(u,s), dr=ρ(u,s)ds, ψ_u(r)=w(Ψ(u,s(r)))². The same compactly supported C^γ modulus makes hat ψ_u∈L^{k/(k−1)}. Convolution at zero of its k Fourier factors equals ∫ ψ_u^k dr: first for smooth compact approximation, then pass by Young and L^k convergence of ψ (convolving in r approximates in L^k, and hat ψ times an approximate identity multiplier converges in L^{k/(k−1)}). For k=2 this is simply Plancherel. Dominated convergence proves (1). For γ=81/100 all 2≤k≤5 hold; k≥6 not asserted from this regularity alone. This is the standard nondegenerate Fourier-transfer principle in this limited smoothness, proved here explicitly; the genuinely native novelty is its exact stable/unstable half-density and dynamical coefficient application.

## 3. Complete four-corner coefficient including the exact vertical feedback

For the true r_N of cecf2e24, restore phase e^{D_{b_*}(x,y)/N} with D_{b_*} bounded, purely imaginary and Hölder on the chart (actually small on close corners), no other replacement. For fixed w, N(e^{D_b/N}−1) converges uniformly to D_b. The oscillatory integral of this bounded continuous amplitude tends to zero: for each distinct u,v,s, the phase as a function of t has derivative (v−u)ρ̄_{u,v}(t) nonzero; the monotone C^1 change of variable gives an L1 function, hence Riemann–Lebesgue. Integrate the other variables by dominated convergence (the set u=v has measure zero). The error multiplied by N therefore tends to zero. Consequently the real leading coefficient of the complete actual r_N integral is

    N ∫ W_N(x,y) r_N(x,y) dm_0(x)dm_0(y) → ∫ w^4 dm_0.           (3)

For fixed w, W_N not N-dependent; the imaginary part is identically zero by the four-corner involution, including the phase feedback. Equation (3) also holds with leading relative form for slowly shrinking w_N(x)=w_0((x−x_0)/δ_N) in a true lifted physical chart (w_0 fixed compact smooth, nonzero), δ_N→0, N δ_N²→∞, with centers in a fixed smaller chart. Rescale chart u,s about x_0 by δ_N. The scale of j is δ_N², scaled densities have uniform C^γ modulus and positive bounds, and the scaled amplitudes converge along each convergent center subsequence to their fixed-shape affine first-jet profiles; volume factors give I_N=δ_N⁴ I_{Nδ_N²}(scaled). The proof of (1) is uniform by the same majorant and compactness (with moving profile convergence as just described). In this regime the feedback difference is even absolutely negligible relative to δ_N²/N: source chart area for the pair is O(δ_N⁴), |e^{D_b/N}−1|≤C/N, giving O(δ_N⁴/N). Thus

    ∫ W_N r_N dm_0²=(1+o(1)) N^-1 ∫ w_N^4 dm_0,              (4)

uniformly fixed-shape shrinking apertures at nonzero chart interior. Moment law analog for the pure half-density transfer in shrinking coordinates: Tr K_N^k=(1+o(1))N^{1−k}∫w_N^{2k} dm_0 (scale δ^{2k}(Nδ²)^{1−k}=δ²N^{1−k}). No extension for arbitrary oscillatory w_N is claimed. For the actual orbit sampling step below additionally assume fixed-order Hölder norms of the bump grow at most polynomially, as indeed δ≫N^-1/2.

## 4. Actual primitive joined orbit asymptotic

Keep primitive source clocks AN≤m,n≤BN and M=m+n, each true directed single-switch join in the same cecf2e24 chart, with its M physical rooted target choices. Use exactly its admission/exclusion proof: nonprimitive or coincident sources and nonprimitive join have arbitrarily small polynomial positive squared-source mass; corrected ordinary source ratio to joined shadow equals r_N(1+O(e^-cN)) uniformly, using genuine holonomy and vertical feedback. Denote by T^c_{m,n}(W) the same sum as cecf2e24 with its exact corrected ordinary cyclic root coefficients c, whose absolute squares are the true positive stability weights. Then its exact joined orbit calculation and positive norm-uniform periodic equidistribution give

    T^c_{m,n}(W)= M ∫ W overline(r_N) dm_0² + O_D(N^-D)

for every fixed D, since m,n∼N, W and the genuine fixed-order Hölder switch test have polynomial seminorms, and excluded mass is chosen with arbitrary polynomial accuracy. Combining (3)/(4):

    T^c_{m,n}(W_N)= (M/N) ∫ w_N^4 dm_0 · (1+o(1)).                  (5)

For a fixed w this identifies the actual real leading term for the corrected ordinary root convention used in the full radial reconstruction d32eb959/5e55c374; previous imaginary cancellation did not evaluate it. For **literal W6 rooted β coefficients** the proportional-clock relative β/c=1+O(N^-1) of cecf2e24 yields an extra absolute error bounded by C(M/N) times true positive mass of the admitted source pair in a chart of area O(δ_N²), hence O((M/N)δ_N⁴) by positive periodic sampling. When δ_N→0, this is o((M/N)δ_N²), so the genuine literal β asymptotic (5) holds for shrinking mesoscopic apertures δ_N≫N^-1/2. For fixed aperture the literal relative O(1/N) correction is only O(1) at this normalization and is not dropped. This distinction is essential. The sign of the physical real leading term is positive in both conventions under their common orientation, and it is not an imaginary cubic closure. Summing these direct joined families is not the unrestricted four-root sum of c9b1672b; in particular this result does not replace independent signed source amplitudes by positive squared weights in that four-root sum.
