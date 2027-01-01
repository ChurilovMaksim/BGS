# Two-scale Fourier connector: a negative proper five-cycle tag with tunable finite mass

Scope: a local negative odd-cycle mechanism for the exact alternating proper-cell Ihara--Bass coefficient, independent of global trace counting. The five-cycle is an even permutation, so unlike a single transposition it can tag a two-single-cycle signed relative profile. It is designed to apply to the actual small chart Fourier connector and the linked induced-return construction, but the latter's physical cut recovery and full/cross signed completion are separate. No original BGS claim.

## 1. Two-scale mask and coarse proper cells

Use the flat Fourier connector F_D:L²[0,1]→L²[0,1], kernel √D exp(2π i D xy). Let D→∞. Partition both axes into M coarse cells, M≈D^{3/5}; choose M_f multiple of M, M_f≥D^{20}. Within each of the M_f microscopic intervals retain a separated interval of fraction α_u or α_s, same relative placement in all cells (centered or an offset alternate interval), with α_u=α_s=√p, p either a fixed small positive constant or p=β D^{-1/5}, β>0 fixed. Let P_u,P_s encode these masks and G=P_u F_D P_s, acting between the retained spaces. Proper labels mean unequal adjacent COARSE cell names, not unequal tiny-mask labels. This differs crucially from using the microscopic intervals themselves as proper colors. For an actual chart connector which is o(D^{-A}) in HS from F_D for each fixed A (the actual polynomial-N chart error with D~(loglog N)^2 suffices), all conclusions below remain unchanged.

Set C=G*G, X=GG*. On the whole interval F_D is a contraction by Plancherel, with HS²=D and Tr(F_D*F_D−(F_D*F_D)^2)=O(log(2+D)): the projection defect is the integral of the squared sine kernel across the boundary of the interval. For every fixed ℓ, Tr(F_D*F_D)^ℓ=D+O_ℓ(log D), by 0≤A≤1 and x−x^ℓ≤(ℓ−1)(x−x²). The micro-mask mean-zero cancellation on each tiny cell, tested against exp(i b x), |b|≤CD, has pointwise error ≤C D/M_f. Consequently

    C=α_u P_s F_D*F_D P_s + O_HS(D²/M_f),
    F_D P_s F_D*=α_s F_D F_D* + O_HS(D²/M_f),

and symmetrically for X. Both op errors satisfy the same bound. The nonzero spectra of P_s F_D*F_D P_s and F_D P_s F_D* coincide. Hence ||G||²≤p+o(p), Tr C=pD exactly, and for fixed ℓ≥2,

    Tr C^ℓ=p^ℓ D(1+o(1)).                                      (1)

Indeed rescale the first comparison by α_u, then the second by α_s, and telescope each fixed trace power with two HS factors and bounded intermediate operators; the D²/M_f error is far smaller than any p powers here. The exact trace of each Gram follows from the constant kernel modulus (both masks have exact specified total length). The actual local HS perturbation can be treated by the same telescoping estimates after all compressions.

## 2. Coarse pinching approximates the Gram (microscopic proper pinching would not)

Let E_s be orthogonal block pinching of C to the M coarse retained intervals, and similarly E_u for X. The full flat Gram kernel K(y,y') satisfies |K|≤min(D,C/|y−y'|). Across a single coarse boundary, integrate pairs y<b<y' (also reverse order); for gap δ the available y length is ≤δ, hence total squared integral ≤C ∫_0^1 δ min(D²,δ^-2)dδ≤C log(2+D). Every pair in distinct coarse cells crosses some boundary; an upper bound may overcount. Thus the off-coarse-block HS² of the full Gram is ≤C M log D. Compression by a micro-mask only decreases that integral. Using the α_u and α_s Gram comparisons gives

    ||E_s C−C||HS+||E_u X−X||HS ≤ C√p √(M log D)+O(D²/M_f).

Dividing by p√D gives O(p^-1/2 √(M logD/D))+o(1)=o(1) even for p=β D^-1/5 and M≈D^{3/5}. Thus the pinched Gram error is **o(p√D)**, and the respective trace is unchanged exactly. Every connector edge block between coarse cells has HS norm ≤C√(pD)/M, so maximal block op ρ satisfies ρ/√p=O(√D/M)→0. These estimates also survive the actual chart HS error above. Coarse proper labels can be recorded by distinct groups of separated microscopic mask intervals; no small boundary ambiguity is needed in this algebra.

## 3. Fixed proper-cycle coefficient, including p shrinking

Use the exact finite block Ihara--Bass identity from maintained TRACE1490/1495 (the underlying weighted identity is classical). For finite cell compression, vertex A=[[0,G],[G*,0]], pinched Gram D_v=diag(E_u X,E_s C), and edge backtrack J. Let B=ST−J be directed nonbacktracking edge transfer. Then Tr B^(2ℓ)=2 Z_ℓ, odd trace zero, det(I−sB)=det(I+sJ)det(I−s T(I+sJ)^−1 S). The leading vertex matrix is I−s A+s² D_v. Replace D_v by A² at any FIXED coefficient of degree 2ℓ≥4. Set Abar=A/√p, Dbar=D_v/p. They have uniformly bounded op norms, HS O(√D); their difference Dbar−Abar² is HS o(√D), trace zero. In expanding the degree-2ℓ trace logarithm, every changed degree-two factor has at least one other factor; use HS Cauchy and bounded ops to get o(D) in the rescaled coefficient, hence o(p^ℓD) before rescaling. No contour bound through the unit-radius roots is asserted.

For higher vertex terms E_j=TJ^j S of weight j+1≥3, TRACE1490 block estimates in trace norm give ||E_j||_1≤2(pD)ρ^{j−1}. In rescaled weighted coefficient divide by p^{(j+1)/2}, giving ≤2D(ρ/√p)^{j−1}=o(D), and op norms bounded (same block row argument with rescaled G). Every trace-log term containing such a factor is therefore o(D), hence o(p^ℓD). Edge log at degree 2ℓ≥4 is bounded by (pD)ρ^{2ℓ−2}/ℓ=o(p^ℓD). Its first trace at degree2 is precisely −pD; the vertex degree2 cancels it. The resulting coefficient template at any fixed ℓ≥2 is the determinant of I−s A+s² A², whose exact nonzero spectral factor is det(I+s² C+s⁴ C²). Since log(1+x+x²)=log(1−x³)−log(1−x), coefficient extraction yields

    Z_ℓ=(3·1_(3|ℓ)−1)Tr C^ℓ+o(p^ℓD).                        (2)

Pass finite cell compressions to the actual Hilbert-space trace products by HS convergence; only fixed finite coefficients are used. In particular Z_5=−p^5D(1+o(1)), negative. For p=β D^-1/5, Z_5→−β^5, a tunable constant. This is genuinely different from microscopic proper-cell pinching, whose small block Gram gives positive approximately p^ℓD for its complete fine-cell relative cycles.

## 4. Algebraic use as an explicit negative marked relative cycle

Suppose a global linked open-flight library uses all fine proper relative loop weights on a chart group with convergent H(z)>0 for real z in [−b,b], and positive free-duration two-single-cycle Beta subtotal (as in the actual constructions). Add one *distinguishable* tagged relative cycle of length five using the coarse proper connector above in a separate chart or an excluded micro-mask interval. Keep the tag only once. The exact full-cycle Beta algebra introduces H_ε(z)=H(z) exp(ε Z_5 z^5/5); extracting the tag parameter coefficient in H_ε(t(1−u))/H_ε(−tu) gives exactly

    (Z_5 t^5/5)[(1−u)^5+u^5] H(t(1−u))/H(−tu).                 (3)

Thus the tagged additive subtotal is negative whenever this is a genuine disjoint recoverable orbit-pair selection. The tag is even as a relative permutation, so it is admitted between two single cycles. No artificial sign on individual orbit phases is imposed. If the H group has D_*→∞ and its log rate is the known positive thin h_p(t), dominated by u≈0 and largest t=b in a fixed positive weight support, (3) and Z_5→−β^5 give ratio of negative-tag subtotal to untagged positive subtotal tending to −β^5 b^5/5, provided the common finite-duration/phase errors are controlled in both. Choosing β^5=5/b^5 matches the leading relative magnitude for that particular weight; this is an engineered tag, NOT a proof of absolute cancellation or of a canonical cancellation for every probe. Even without tuning, fixed p_tag gives negative exp(cD_*) with the same leading exponential rate (one chart D=o(D_*)). For the actual induced construction, candidate: put the coarse tag in micro-mask intervals excluded from its positive selection, separated by the usual polynomial-R gaps, and verify exact intrinsic cut recovery, all-mark attenuation on the tag and signed absolute bounds. The tag is not assumed to be the entire complement and does not determine the unmarked exterior energy.
