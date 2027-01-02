# Native same-clock oscillatory source encounter modes: near-square-root positive Gram and full-history leaf cancellation

Maintain 6049ff4c/c9b1672b/2353c237: actual literal coefficients, positive cyclic measure ν_M=Σ_{Fix F^M}|β_M|²δ_Z, and the exact binary joined source mark A_m(Z) with m,n=M−m proportional. The moving ball and ℓ are the same, r^-2G=(logN)^{o(1)}, ℓ=(logN)^{1+o(1)}. For each fixed proportional M and bounded complex clock weights |w_m|≤C, we prove

    ∫ |Σ_{m} w_m A_m|² dν_M ≤ C N ℓ (G/r²)²
                             = N (logN)^{1+o(1)}.          (1)

This improves the naive O(N² (G/r²)²) positive squared norm. It concerns a genuine oscillatory physical mark, not the signed rank-one root trace projection. In particular it does not yield ℒ_M(Σ A_m)≤√N: ℒ_M has exponentially large dual positive norm.

## 1. Full backward histories are uniformly regular along the unstable direction

In the uniformly bounded genuine C^{1,.995} local product chart x=(u,s), keeping s fixed changes x along one unstable leaf. The backward iterates F^{-j} on this leaf contract physical arclength by C λ_*^-j. Local chart leaf parametrization has bounded derivative. The actual analytic bump g and q=1−g have every fixed-order derivative polylog bounds, 0≤g,q≤1. For

    h_a(x)=g(x)∏_{t=−a}^{−1}q(F^t x),

the derivative along u is bounded by

    |∂_u h_a| ≤ C ||g||_{C¹} + C ||q||_{C¹} Σ_{j=1}^a λ_*^-j
               ≤ (log N)^C,

uniformly all a≤ℓ. This follows by Leibniz and the exact leaf contraction; no long transverse derivative estimate is asserted. Consequently ∂_u L, L=Σ_{a<ℓ}h_a, is polylogarithmically bounded even for the full ℓ-history. On both chart axes jointly, the ordinary fixed Hölder norm of L is at most exp(O(ℓ+logN)) by the fixed map derivative growth, still exp(o(N)). This distinction is crucial.

## 2. Local inverse-join mark and uniform conditional oscillatory integral

Let z=(u_0,s_0) and w=(u_1,s_1) be the joined true seam points at actual dates 0,m. On their close chart patch, the corresponding separately closed source roots are within exp(−cN) of the inverse brackets X=(u_0,s_1), Y=(u_1,s_0), by the same uniform long-collar inverse shadowing as a4f728eb §3. The actual literal ratio gives, in the same convention as c9b1672b/a4f728eb,

    A_m(Z) ≈ A(z,F^m Z),
    A(z,w)= a(z,w) exp(±2π i N j(z,w)) L(X)L(Y).             (2)

Here j is the true oriented rectangle area, a a fixed Hölder inverse half-density amplitude (bounded above/below) times smooth buffered physical chart cutoffs. The half-density ratio is expressed exactly by the physical area densities of the four corners, hence has fixed C^α regularity for any α<.995. The bounded unitary feedback phase divided by N may be dropped with relative O(N^-1). The sign is immaterial. We detail the error of (2) below; it is not asserted as uniform relative at a zero of a history.

Take smooth seam cutoffs equal one on the chart containing all admitted joined seams and supported in a slightly larger common chart; smooth source cutoffs equal one on the radius9r original supports and supported in the same larger chart. The inverse segment closure exists throughout this seam patch. Enlarging from the hard source support to these smooth cutoffs costs only deep exterior E_N because L has at least one exterior g factor. Replacing the exact source points by the inverse brackets costs exp(−cN) times the full-history Hölder norm exp(o(N)), hence exponentially small. Removing original primitive/equal-source restrictions costs arbitrary inverse powers in positive ν_M measure by the exact join inverse: |β_M|²=|K|²|β_mβ_n|² and all such bad pairs have arbitrarily small independent positive product mass as cecf2e24 §2. The mark is bounded by Cℓ²; other bounded/polylog marks therefore do not spoil these errors. The ratio K differs from its fixed geometric comparison by relative O(N^-1), uniformly; multiplying histories indeed gives an L²(ν_M) error at most C N^-1||A_m||₂ plus arbitrary inverse powers, not the naive sup times N^-1, by the exact positive norm cancellation of 6049ff4c (if desired insert the complete positive product norm estimate after enlarging the domain). Consequently

    ||A_m−A(·,F^m·)||_{L²(ν_M)}
       ≤ C N^-1 G/r² + O_D(N^-D),
    ||A_m||₂ + ||A(·,F^m·)||₂ ≤ C G/r².                      (3)

All bounds uniform proportional m,n. These are positive reference-measure estimates, not signed half-density substitutions.

Now for fixed z integrate A(z,w) against physical area dμ(w)=ρ(u_1,s_1)du_1ds_1. Choose α=.99<.995. The true product chart C^{1,.995} regularity is the native bb7a §1 used in f0e39516/5c8b968d; thus ρ and the fixed inverse density ratio are uniformly C^α. At fixed s_1, varying u_1 changes only the unstable coordinate of inverse source Y (the other inverse source X independent of u_1). By §1 and fixed cutoff derivatives, the full amplitude including μ density has directional C^α norm at most polylogarithmic in N, uniformly in z,s_1. No short-history truncation is necessary. For d_s=s_1−s_0≠0, put J̃(u_1)=j(z,w)/d_s. Its derivative is the signed-convention average of ρ over the stable interval, uniformly C^α and bounded in modulus above/below by positive constants *independent of d_s*. The inverse of J̃ has a uniform Lipschitz bound and its derivative reciprocal uniform C^α bound. The monotone one-dimensional change v=J̃(u_1) therefore gives an integral with polylog C^α amplitude on a bounded interval and oscillatory frequency N|d_s|. By elementary Fourier translation (as in 2353c237),

    |∫ A(z,(u_1,s_1))ρ(u_1,s_1)du_1|
       ≤ C (logN)^C min(1,(N|d_s|)^−α).

The bound at d_s=0 is the trivial one. Integrating s_1 over a bounded interval gives, since α<1,

    |I(z)|:=|∫ A(z,w)dμ(w)| ≤ C (logN)^C N^-α.              (4)

All chart constants are uniform moving center and the same cutoff definition of A is used for every proportional m.

## 3. Three-date positive periodic factorization of far Gram entries

If |m−m'|≥C_0 ℓ and both clocks and their complements proportional, all three cyclic gaps of 0,m,m' are at least C_0ℓ for large N. The full joint test A(z,w) overline{A(z,w')} is polynomially bounded in sup and C^α norm exp(O(ℓ+logN)) (the rectangle phase contributes only polynomial norm). The positive fixed-date Gibbs mixing proof of native_Planck_geometric_orbit_centered_diagonal_baseline §1, extended as in a4f728eb §4, applies with code radius L=C_1(ℓ+logN), finite-memory v=C_2(ℓ+logN), and gap C_0ℓ after choosing C_0 large. Indeed representative approximation, potential approximation and invariant functional errors are arbitrary inverse powers; the product of fixed three transition matrix errors is controlled by C k_alphabet^{3v} θ_1^-v q_0^{min gap}, arbitrarily small for large C_0. The ordinary positive literal stability difference is relative O(N^-1), so its effect on the complex cross-test integral is at most O(N^-1) times the integral of the absolute product against ordinary stability. By Cauchy and (3) this is O(N^-1 (G/r²)²), rather than pointwise sup cost. These estimates and (3) give

    ∫ A_m overline{A_{m'}} dν_M
       = ∫ A(z,w)overline{A(z,w')} dμ(z)dμ(w)dμ(w')
          + O(N^-1 (G/r²)²) + O_D(N^-D)
       = ∫ |I(z)|²dμ(z) + O(N^-1 (G/r²)²)+O_D(N^-D).

Thus by (4), α>.5,

    |⟨A_{m'},A_m⟩_{ν_M}| ≤ C N^-1 (G/r²)²                 (5)

uniform far m,m' (increasing C to absorb N^{1−2α} polylog and the negligible polynomial errors). This is an actual phase-specific positive Gram estimate: the two independent terminal seam variables supply two conditional nonstationary gains, not a single absolute covariance cap. No phase independence of distinct signed orbit amplitudes is assumed.

For close |m−m'|<C_0ℓ, use Cauchy and (6049ff4c) ∥A_m∥₂≤C G/r². There are O(Nℓ) close ordered pairs and O(N²) far ones among the proportional m clocks. Expanding the norm of the bounded-weight sum and using (5) proves (1).

## 4. Consequences and precise limit

The same conditional derivative bound gives a power-rate version of 2353c237's geometric joined-pair cancellation without truncating histories: after its target-rooting telescope, the full complex sector is M∫A_m dν_M; the two-date positive periodic transfer with proportional gaps and the single conditional integral (4) yield O(M N^-α polylog + M/N·G/r²), uniform. In the all-balanced extension a4f728eb the same full-history directional bound works on a unique seam coordinate and cross-cut gaps ≥Cℓ; the discarded O(ℓ) relative shifts per array still cost polylog/N. These improvements affect only positive-geometric paired terms already proved to permit the inverse join conversion; they do not justify truncating or approximating arbitrary unpaired signed amplitudes.

The accumulated source encounter mark has positive norm at most sqrt(Nℓ) G/r², while the fully averaged target mark B_M from proportional/common-reference delays (or full cyclic start average L times its orbit mean) has positive norm polylog/smaller. This calibrates the actual rank-one skew mark compression in the same-clock pair problem. Yet the signed trace functional ℒ_M still pairs against a vector of squared norm equal to the exponentially large number of fixed roots. Neither this near-square-root positive Gram nor the conditional phase cancellation controls that exceptional signed projection. The distinct joined M-orbit pair and native J2/Sine₂ remain open.
