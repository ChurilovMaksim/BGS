# Actual critical opposite-resonance Gaussian fluctuations: unregularized real cot anchor modulo its true conditional mean

**Candidate companion** to `native_critical_opposite_gaussian_marked_field.md` (cc3466d5...). Same actual hard aperture, g, a, B_Θ, z=√(N/L_N) B_Θ^{1/2}Γ, R_Θ=B_Θ/(a² c_g), v=ξ/||ξ||. The local law in that note avoids the unbounded real cot anchor by subtraction. Here we retain the entire real anchor as a **centered Gaussian quadratic fluctuation**. At the original resonance width a, for every fixed compact off-real K, this fluctuation can be coupled to iid centered Exp(1) marks on the actual spectrum, jointly with the local process, with uniform difference tending to zero in probability:

    Σ_j [(N|v_j|² - ~R_{Θ,jj})-(|G_j|²-1)] k_N(w,x_j) → 0,
    k_N(w,x)=(π/N)cot(π(w-x)/N),  w∈K.                  (1)

Here ~R=N B_Θ/Tr B_Θ when Tr B_Θ>0 (arbitrary trace-N fallback otherwise), a deterministic Θ-dependent covariance with exact trace N. It is not assumed to be the exact conditional mean of normalized v. The real physical drift Σ ~R_{jj} k_N need not converge. This companion does not identify that drift relative to the original unmarked cot field or evaluate stationarity.

## 1. Growing-window local covariance energy, at every width up to N^(3/4)

Let M be a sharp unfolded interval of length O(L), centered at offset u from Θ, with |2πu/N|≤δ where δ less than half the angular separation of ω. Then uniformly 1≤L≤N^(3/4),

    E Tr (M R_Θ M)^2 ≤ C L.                             (2)

We prove this, rather than extrapolate the fixed microscopic estimate. Recenter Θ by 2πu/N (opposite angular separation remains uniform). Use smooth positive f with a≥1 on the required standard interval after scaling and M_+=E_{Θ,f}^{(L/N)}≥M (constant 2π conversion absorbed by f). Write D=P(E_{Θ+ω,g}^{(a)}−a c_g I)P. By the positive auxiliary window argument of Grothendieck 3c474cef turn-1854 Wick `native_opposite_equal_width_double_micro_signed_separated_cluster_flattening.md`, choose b=a^K with K>A+2 and S=E_{Θ,h}^{(b)}≥M_+ for all L≤N^(3/4), since L/N≤N^-1/4≪b. Then E Tr(M D M D) ≤ E Tr(M_+ D S D). In formula (2) of that source only microscopic coefficients change to α_q=(L/N) fhat(Lq/N)/(2π); they satisfy sup |α|≤C L/N. All tail and hard-to-soft replacement errors in its proof increase by at most L: explicitly after angle orthogonality the ordinary trace factor N multiplies α; bounded l¹ norms for β,γ and fixed inverse-sublog cutoffs allow arbitrarily large powers of a in tails, and trace-margin error remains L o(a^K') for any fixed K'. On |d|,|e|≤D0=ceil(a^-A), |j|≤ceil(b^-2), replace α_{-d-j-e} by α_0; after trace N its error is O(L² (D0+b^-2)/N)=L N^-1/4+o(1), hence L o(a^K') uniformly. The remaining zero-net actual short Egorov/relative two-cluster signed calculation is precisely the source calculation with overall factor L, including exceptional close pair sum O(b(D0+L_sep)a²)=o(a⁴) and complete separated baseline factor [Σ β_d e^-iωd R_g(d)]²=o(a⁴). Consequently

    E ||M D M||_HS² = o(L a⁴) uniformly.              (3)

Here L_sep=C log(1/a) is the source's short cluster separation, distinct from the varying interval width L. Sharp M is dominated by M_+ independently of spectral simplicity. This quantitative consequence relies on the same audited or pending-independent-review inputs as the exact Wick proof; no additional long-clock estimate.

For P-a I write K as previous time average. E||M(K-a I)M||_HS²≤C L tr_N(K-a I)^2=o(L a²). On ran M, ||M(P-K)M||op≤C TL/N; therefore E||M(P-K)M||_HS²≤C L (T L/N)^2=o(L a²) uniformly L≤N^(3/4). Thus E||M(P-a I)M||_HS²=o(L a²). With R=B/(a²c_g)=P/a+D/(a²c_g), (3) and E rank M≤C L give the stronger

    E||M(R-I)M||_HS²=o(L),                            (4)

and (2). The bound is uniform across all such shifted intervals, even ones whose centers vary with N. No local count second moment or microscopic gap estimate.

## 2. Absolute tail bound for centered Gaussian fluctuations, not for uncentered marks

For unnormalized z, conditional on Θ, d_j=|z_j|²−R_{jj} are real centered. Wick's exact covariance is E_Γ d_i d_j=|R_{ij}|². For deterministic complex label coefficients h_j conditional Θ supported on M with |h|≤H, the conditional second moment is ≤H² Tr(M R M)^2. Taking Θ expectation, (2) bounds the L² norm of the fluctuation on an annulus L<|x|≤2L by C√L·H. For k_N(w,x), |k_N(w,x)|≤C_K/|x| when |x| exceeds a constant, uniformly K and x∈[-N/2,N/2], directly using |cos| bounded and the same sin lower bound as prior note. On separated dyadic annuli up to N^(3/4), take H=C_K/L, use (2), and sum Minkowski bounds C_K L^-1/2. For all remaining labels |x|>c N^(3/4), use full E Tr R²≤||g||∞/(a²c_g)·E Tr R=O(N/a²), since ETrR=N. The exterior norm ≤C_K N^(-3/4)√(N/a²)=O(N^-1/4/a)=o(1). Thus for all fixed large R0,

    limsup_N (E |Σ_{|x_j|>R0} d_j k_N(w,x_j)|²)^(1/2) ≤ C_K /sqrt(R0).   (5)

Reference independent centered Exp marks satisfy identical tail bound using conditional variances exactly 1 and exact common-origin intensity. For uniformity on K, cover by finitely many disks lying wholly off the real axis, each with a slightly larger concentric disk; holomorphic Cauchy formula bounds sup on smaller disk by constant times integral over outer circle. Equation (5), uniform on outer circles, gives L¹ sup tail bound also O_K(R0^-1/2). This avoids a false estimate by absolute sums of 1/x.

The local coupling of cc3466d5 gives Σ_{|x_j|≤R0}|(|z_j|²−R_jj)−(|G_j|²−1)|→0 in probability, since EΣ_{local}|R_jj−1|≤E||M(R-I)M||_1=o(1). Use diagonal growing R0 and (5) to extend this convergence to entire centered fields, uniformly compacts.

## 3. Exact trace normalization removes the residual slow norm error

The naive deterministic normalization L_N has a relative trace error only o(1), too slow to multiply an O(log N) real field. Instead use the true conditional mean norm. Let λ=Tr B/L_N, ~R=R/λ and ~z=z/√λ on λ>0, with arbitrary trace-N fallback on λ=0. By (4) of cc3466d5, P(λ<1/2)=o(1), λ→1 in probability. Let F_z(w)=Σ (|z_j|²−R_jj) k_N(w,x_j). The centered fluctuation comparison above gives tightness uniformly on K, so F_~z=λ^-1 F_z has the same limit and coupling. Thus ~z's centered drift is exactly ~R_jj.

For this trace-normalized vector define Y=||ξ||²/Tr B=||~z||²/N. On λ≥1/2, conditional Gaussian variance satisfies Var(Y|Θ)=Tr B²/(Tr B)² ≤ C/L_N. Consequently Y−1=O_p(L_N^-1/2) on this event, whose probability tends to one (no rate for its complement is needed). Meanwhile

    sup_{w∈K}|Σ_j R_jj k_N(w,x_j)| = O_p(log N).

Indeed the absolute cot bound C_K/(1+|x|) holds on all real x in the fundamental interval, by separation from the compact off-real K. By the uniform fixed-width expected mark mass bound in cc3466d5 §4, the expected absolute weighted sum over |x|≤δN/(2π) is O(log N) (sum unit bins); the exterior is at most C/N·E Tr R=O(1). Same holds in probability with ~R on λ≥1/2. The full ~z field is its tight centered fluctuation plus this O_p(log N) drift. Since L_N^-1/2 log N→0, the actual unit vector normalization satisfies

    Σ_j (N|v_j|²−~R_jj) k_N(w,x_j)
    = Y^-1 F_~z(w)+(Y^-1−1)Σ_j ~R_jj k_N(w,x_j)
    = F_~z(w)+o_p(1)

uniformly on K. This proves (1) with deterministic exact conditional trace-normalization drift. The two-stage normalization matters: merely using L_N, with its slow o(1) trace error, would not justify dropping the real-anchor drift. No lower bound on eigenvalues of B, conditional small-count UI or relative global HS flattening was used. The result gives the complete stochastic cot fluctuation at critical width, but identification of the deterministic conditional mean field with the unweighted cot field, especially its real gauge, remains open. This is not a stationarity statement or a native J₂ limit.
