# Actual compact-away-identity Planck geometric covariance: uniform operator cap and all negative moments

**Native strengthening.** Use the genuine compact Planck weighted same-geometric comparator D_geo^w of e448a07e, 20873fd1 and 2f799d37, w=χ², χ real smooth compact away from 0. Match Weyl/Fourier indices exactly as clarified below. Keep all tested clocks m∼N, R=√N, h=1/R, true stable chirp and finite halo corrections. We prove

    ||D_geo^w||_op ≤ C_χ                                      (1)

uniformly proportional clocks, improving O(logN) in e448. Therefore the compact weighted cotangent empirical spectral limit of 2f799d37 holds also for **every fixed polynomial vanishing at zero**, not merely bounded tests, and all actual negative spectral moments of R_geo=ll*−D_geo converge to its classical cotangent moments. Its possible positive outlier remains uncontrolled. In addition for the matched actual quantum Ad U=Q, C=χ(k/√N) and

    J_t(Q)=Σ_{|d|≤t}(1−|d|/(t+1))Q^d
          =(t+1)^−1(Σ_{j=0}^t Q^j)^*(Σ_{j=0}^t Q^j),

the uniform quantum short-return Fejér compression satisfies

    ||C J_t(Q) C||_op ≤ C_{χ,B}   (0≤t≤B logN)               (2)

for every fixed B>0. This latter result is not a long-time Fejér bound. Both conclusions concern an actual geometric covariance or true quantum short-clock operator, not a value of the unweighted J2 or the signed scalar coherent mode l.

## 1. Exact positive row factorization and short-block occupancy

On the classical area L² space let T be the genuine Koopman unitary f↦f∘F, and let S_R=p(D/R) with p a nonnegative smooth annular cutoff, zero near the origin and supported on a fixed bounded annulus. TRACE1105 (`native_subcoherent_symbol_koopman_annular_bridge.md` §§2–3) proves for H=floor(c logN) with c>0 sufficiently small, R=√N,

    ||Σ_{j=0}^{H−1} T^j S_R T^{-j}||_op≤ C,

by classical cotangent nonrecurrence in a fixed shell and the explicitly checked semiclassical torus Gårding estimate (its (9)); the normalized error R^-1 e^{CH} times H is o(1). The actual quantum analogue

    ||Σ_{j=0}^{H−1} Q^j S_{N,R} Q^{-j}||_op≤ C

follows by TRACE1105 §3's one-sided band-limited normalized-HS Egorov O(N^-κ) and factorization on both sides. No Egorov application to arbitrary high-frequency input is required. Both bounds concern entire positive averaged multiplier operators, not just expectations in invariant vectors. For either T or Q, unnormalized sums up to B logN have the same O_B(1) cap: split into a bounded number of consecutive length-H blocks, each a unitary conjugate of the same block sum; incomplete last block is bounded by the full positive block. This does not extend the Egorov time range at all.

Now for ANY bounded synthesis operator B_0 on the corresponding Hilbert space, and any unitary V, put S_t=Σ_{j=0}^t V^j. The exact column/row factorization

    S_t B_0 = Σ_{j=0}^t (V^j B_0 V^{-j}) V^j

has row norm squared ||Σ_{j=0}^t V^j B_0 B_0^* V^{-j}|| and stack-column norm squared t+1. Consequently

    ||B_0^* J_t(V) B_0||_op
         ≤ ||Σ_{j=0}^t V^j B_0 B_0^* V^{-j}||_op .          (3)

For quantum B_0=C, B_0 B_0^*=χ²(hk) bounded by a fixed multiple of S_{N,R}. The preceding short-block estimate proves (2). For classical B_0=χ(hD) the same works. This strengthens the appropriate operator version of e3fa1560, whose HS comparison alone does not give (2).

## 2. True complex-chirped and halo-corrected synthesis

On the classical side let B_h denote the actual true leading chirped synthesis A_h χ(hD), or its halo-corrected version of e448. The full smooth unit-modulus periodic extension of the chirp in a sufficiently large fixed ξ box has A_h^*A_h=I+O_op(h), A_h A_h^*=I+O_op(h) from e6254c3e / 2f799d37, and [A_h,χ(hD)]=O_op(h) by the exact Fourier translation expansion and the first absolute moment of the cutoff kernel. Thus

    B_h B_h^* = χ(hD)^2+O_op(h).                             (4)

The corrected synthesis differs in op by O(h) from the leading synthesis by the audited finite halo coefficients and bounded polynomial cutoff powers. So (4) holds in either convention, with constants dependent on the fixed χ. If χ changes sign the diagonal sign conjugation is immaterial to each cap. In all conventions the true Gram is B_h^* T_d B_h (with consistently conjugated columns if the exact trace labels require). Since h logN→0, insert (4) in (3) and apply the bounded-block occupancy; the classical chirped and halo Fejér Gram has op ≤C_{χ,B} for all t≤B logN. This uses the genuine chirp and actual halo, not a bare linear approximation to the phases.

## 3. Tapered finite offsets and the exact native same-geometric library

Choose D=floor(C_mix logN) sufficiently large for the native separated two-window periodic Gibbs estimate of e448. Its corrected area mean vector satisfies ||μ||₂=o(h) by the checked away-identity result, so the complete middle shifts D≤d≤m−D have total Gram op=o(1) (indeed HS=o(1)), including their arbitrarily small polynomial entry errors. The exact positive root weights and proper-period correction cost o(1) op: the per-shift weight error ≤O(m/N²) times bounded ordinary synthesis op factors, so at worst O(1) over all shifts, harmless for (1); more precisely one can use the positive relative Loewner comparison to the full Gram after bounding the stability version. Restoring common-halo marks costs o(1) by the stated O(N^-2) per-mark uniform remainder measured in synthesis HS O(N^-3/2), summed over O(N) cyclic shifts; exponential halo errors can be made smaller. The imprimitive extra vector sums cost exponentially small by the same positive stability mass as e448/20873.

Use the exact finite de la Vallée Poussin combination

    V_D(T)=2J_{2D−1}(T)−J_{D−1}(T).

Its coefficient at signed lag d is 1 for |d|≤D, 2−|d|/D for D<|d|<2D, and 0 beyond. Thus the original full positive stability-weighted cyclic Gram can be replaced by exactly this tapered signed cutoff of the actual halo shift Grams, because every difference is confined to the already separated middle-lag range (and its negative cyclic counterpart), with multiplier bounded by one; total op discrepancy o(1) by the same absolute matrix norm bounds of e448. For |d|≤2D, the exact one-point periodic-area comparison applies entrywise to the polynomial physical Hölder seminorm of the common-halo observation composed with F^d, with errors exp(−c m) N^C. There are O(N²) entries and O(logN) lags, so total op error o(1). This is only the existing classical positive periodic equidistribution, not quantum Egorov up to length 2D. Consequently the stability-weighted geometric comparator differs in op o(1) from B_h^* V_D(T) B_h. By §2 and the triangle applied to the two Fejér terms its norm is O_χ(1), with C_mix absorbed into the fixed block count. Positive actual relative weight comparison and exponentially small imprimitive adjustment complete (1). The original D_geo positivity remains exact; V_D itself need not be positive.

## 4. All compact weighted actual negative moments

By 2f799d37, for bounded Lipschitz g(0)=0 the geometric law is

    N^-1 Tr g(D_geo^w) → ∫ (w/S_w) g(S_w) dx dξ,
    S_w(x,ξ)=Σ_{j∈Z} w(pr_ξ Fhat^j(x,ξ)).

Classical cotangent no-wrap gives a uniform bounded number of visits to a fixed annulus for each nonzero covector: stable-dominated block then unstable-dominated block, each dominant magnitude changes geometrically; therefore S_w uniformly bounded. This is also consistent with (1). For any fixed p≥1, choose a bounded Lipschitz function agreeing with x^p on a fixed interval containing the actual spectra (1) and the limiting support. Then the actual normalized p-th trace converges to ∫w S_w^{p−1}. In particular this removes the need to posit higher-moment UI for compact-away weights. For signed R_geo=ll*−D_geo, its negative eigenvalues are between −||D_geo|| and 0 regardless of ||l||, since the rank-one update is positive. Rank-one interlacing changes the negative empirical moments by at most O_{χ,p}(1/N); hence all actual normalized negative moments converge to the same integrals. No claim is made for the possibly enormous positive eigenvalue of R_geo.

## 5. Exact orientation and exceptional limitation

For the direct bridge e3fa1560, the actual mark l_k=Tr(W_k U^m) is the HS coefficient (times N) of U^m in the orthonormal basis W_k^*=W_{−k}. The corresponding Fourier column is e_{−k}, with conjugate stable chirp to the displayed φ_k. Indeed the matrix entries of the positive root Gram are ∫φ_k(x) overline{φ_l(F^d x)}, i.e. columns overline{φ_k} in the ordinary complex Hilbert convention. The exact stable tensor K=sym(P_s J) satisfies K(Fx)=DF_x K(x)DF_x^T, so the conserved cotangent chirp identity holds equally for the conjugated sign. Alternatively conjugate both Weyl and classical Fourier identifications by their adjoint/complex-conjugation antiunitaries, which commute with the corresponding Ad/Koopman unitaries. Symmetric lag summation by itself does not identify a Hermitian matrix with its transpose; the matched convention just described is the harmless required clarification. All fixed-d e3fa estimates then apply literally, as independently checked.

For unit invariant vector v_m=U^m in normalized HS, J_t(Q)≥(t+1)|v_m><v_m|. Hence (2) gives ||C v_m||²≤C/(t+1), the already logarithmic pointwise Planck shell order at t∼logN. It cannot be used with t∼N. Neither bounded operator norm of the **geometric** covariance nor its entire negative empirical spectrum evaluates the positive rank-one signed coefficient or the actual phase-specific unweighted scalar exceptional mode. This is a true stronger native short-return law, not a claim that the outstanding positive signed direction or BGS universality is solved.
