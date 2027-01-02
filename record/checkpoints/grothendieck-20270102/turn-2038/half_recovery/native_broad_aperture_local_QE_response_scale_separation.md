# Actual broad-aperture microscopic compression QE and its distinct response scale

This gives a quantitative local compression consequence of the maintained native relative time-averaged QE (62959c7c and its actual aperture application) for the broad positive aperture, and distinguishes it from the coherent two-port current of 165b1327. It does not estimate the coherent exceptional scalar. All local spectral cutoffs below are taken before the common-origin average.

Let U have eigenphases θ_i, including multiplicities. Let P=P_N be the actual positive AW aperture with a=tr_N P, and suppose the verified relative QE time-average input is

    P_T=T^-1 Σ_(t=0)^(T-1) U^-t P U^t,
    ||P_T−aI||_(2,N) ≤ a η_N,    η_N→0,    T=o(N),

with actual T≈c logN and admitted slow shrinking aperture. The normalized norm is N^-1/2 times ordinary HS. Fix L>0 and let Π_Θ be the spectral projector onto circular micro window |θ_i−Θ|≤L/N. It includes the full multiplicity of each eigenphase. On pairs retained by Π, |θ_i−θ_j|≤2L/N and the time-average multiplier D_T(Δ)=T^-1Σ_t e^{itΔ} obeys |D_T(Δ)−1|≤2LT/N=o(1). Diagonal multiplier is one. Hence, in the U eigenbasis, for large N,

    ||Π_Θ(P−aI)Π_Θ||HS² ≤ 4 ||Π_Θ(P_T−aI)Π_Θ||HS².

The mean over uniform common Θ of each pair's window inclusion is at most C L/N. Therefore the exact actual relative compression estimate is

    E_Θ ||Π_Θ(P−aI)Π_Θ||HS² ≤ C L a² η_N².          (1)

No local pair-count UI or spectral simplicity is used. It is an actual norm bound at the microscopic band, derived from broad relative time-average, not a claim of Haar covariance.

For fixed s>0 let z=e^{-s/N}e^{-iΘ}, B=zU(I−zU)^−1, and B_L=Π_Θ B Π_Θ, so ||B_L||op≤C_s N. On any compact good event Ω with rank Π_Θ≤K and a target |p_w|≤C N (fixed K,C), write E=Π(P−aI)Π. Cyclic expansion gives

    Tr(P B_L P B_L)−a²Tr(B_L²)=2a Tr(E B_L²)+Tr(E B_L E B_L).

Its absolute value is at most C_s N²[2a sqrt(K)||E||HS+||E||HS²]. Average on Ω and use (1) with Cauchy. Thus the genuinely broad two-site compression response differs from the scalar common-shift response by

    E_Θ 1_Ω |Tr(P B_L P B_L)−a²Tr(B_L²)|
         ≤ C_(s,L,K) a² N² (η_N+η_N²)=o(a²N²).

After multiplying |p_w|≤CN, the corresponding fixed-origin mixed loss–phase current error is o(a²N³). If one additionally averages P_c over all physical Weyl center translations, the linear E contribution cancels exactly pointwise by E_c P_c=aI, leaving an O(a²N² E_c η_c²) average quadratic error when the relative QE bound is uniform or mean-square in c. This still has the same scale issue below. The same-site term Tr(P² B_L) is a separate one-body insertion; applying the analogous actual relative QE to P² with mean a2=tr_N P² gives error o(a2 N) in that term on Ω, hence o(a2 N²) in its current. This latter conclusion requires the verified P² relative QE input (or justified actual smooth composition), not merely (1) for P.

The scalar common-shift component for full B at target w=z has exact angular coboundary: z∂_z p_z=p_z+Tr(B_z²), so for z=e^{-s/N}e^{-iΘ},

    ∂_Θ |p_z|² = 2 Im[Tr(B_z²) overline(p_z)].

Thus any bounded cutoff depending only on |p_z|² has exact zero integral against that self current by periodic primitives (or smooth approximation); for a more general BH indicator the boundary derivative must be kept, not erased. The compressed B_L version has window-boundary contributions and is not asserted to obey the same exact derivative identity.

## Why this proven broad-aperture response does not imply the coherent detector estimate

For the high-rank contrast 165b1327, the phase-sensitive cross-aperture X=W_c P W_d* has exact averaged tensor contribution r2 Swap/N², r2=Tr(P²)≈aN for a genuine aperture, and the detector normalization is N r2≈aN². The broad error above is at scale a²N³ times the available relative QE rate, so after detector normalization it can lose factor aN (effective aperture rank). No estimate η_N=o((aN)^-1), or even the squared-rate counterpart after linear cancellation, follows from the actual logarithmic-time QE. Cross X cannot be replaced by aI: its off-diagonal matrix-element second moment on microscopic neighboring eigenvectors is exactly the detector scale r2/N² after the center/phase tensor average. A broad common shift at pulse size t=s/(aN) is compatible with (1); extracting rank-one fluctuation scale t≈(aN)^-1/2 would multiply the relative compression error by sqrt(aN), again uncontrolled. Choosing effective rank O(polylog N) would demand Planck-scale relative QE not supplied by the admitted slow-shrinking holes.

For a Hermitian coherent chord H, the exact identity Tr(H B H B)=Tr(H² B²)+1/2 Tr([H,B]^2), [H,B]=z(I−zU)^−1[H,U](I−zU)^−1, separates self-cycle and true commutator terms. A mesoscopic gap filter makes [H,U] small but the two microscopic resolvents amplify it; at Δ≈1/N the difference B_i−B_j is order N, not small. No cancellation of this signed commutator square follows from (1), short-delay robustness or positive frame covariance. Thus this result proves broad aperture's local compression and natural response scale but leaves the coherent signed scalar at its sharper scale genuinely open.
