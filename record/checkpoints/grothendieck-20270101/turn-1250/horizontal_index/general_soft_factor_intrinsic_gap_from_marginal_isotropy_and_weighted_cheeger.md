# Intrinsic commutator gap of the exact endogenous matrix-factor candidate from soft marginal isotropy and a two-scale weighted Cheeger argument

**General conditional advance (exact factor support still substantive).** This removes the missing intrinsic mixed gap and the strictly sub-balanced side-size restriction in `native_covariance/general_square_root_log_taper_and_soft_factor_gap_bootstrap.md` (prior proof needed a≤N^{1/2−ζ} and a coarse product normalizer approximation). For the SAME soft covariance Q of the actual logarithmic-bin packet, its near-Heisenberg genuine winding Hellinger error forces its physical moment S_1(Q) to be nearly isotropic even in operator norm on a candidate exact matrix factor. Combine this with the hard-bin maximum covariance eigenvalue and the square-root taper's subpower core to obtain a dimension-uniform-in-power intrinsic commutator gap by elementary weighted graph Cheeger. This includes the balanced a≈√N case and needs no coarse physical product approximation. Thus the `general_weighted_matrix_factor_normalizer_from_internal_commutator_gap.md` can be applied directly if the actual soft support has been rounded to an exact matrix factor. The actual endogenous factor-identification step remains OPEN; no BGS rank contradiction or universal limit claimed.

## 1. Hypotheses, all on the same covariance

On physical H=C^a⊗C^b, ab=N, assume the selected exact real support V is the full traceless Hermitian matrix space of A=M_a⊗I_b (after some fixed unitary identification), dimension d=a²−1, 2≤a≤N^{1−η} for a fixed η>0. In particular any exact factor candidate from the global or origin tangent bound d≤N^{1+o} has a≤N^{1/2+o}. All physical trace metrics normalized. Let Q be its trace-one real covariance and let Q_h be the hard covariance on the SAME support as in the actual shifted log-bin selection. Hellinger winding error for the same actual word law is

    E_g ||u_g √Q u_g*−√Q||_F² ≤ ε²=N^-1+o,                 (1)

where u_g=Ad U_g on the actual one-body real operator space. The genuine one-copy first-design marginal gap on physical traceless HS is ≤ρ<1 uniformly; it suffices to include its law with fixed/subpower-positive weight in the law of (1). We use only this genuine gap for the new isotropy step, not a higher design.

Use the square-root log taper branch exact same Q (`general_square_root_log_taper_and_soft_factor_gap_bootstrap.md` §1). With w=(logN)^.9, binned spectral upper condition ≤e^w for Q_h, and selected soft mass p≥c log^-0.1 N, its Q satisfies

    λ_max(Q) ≤ e^{w+o(w)}/d.                               (2)

Indeed Q=X f²/p≤(p_h/p) Q_h, p_h≤1, and q_h eigenvalues ratio≤e^w. Also the SAME soft covariance has a subpower core projection P_c≤P_V with

    m_c=rank(P_V−P_c) ≤ d e^{-(B−1-o(1))w},
    Q ≥ (e^{-C_B w}/d) P_c,                               (3)

for any fixed sufficiently large B chosen in the taper construction. This is obtained there by excluding relative distance to edge q'=e^-Bw; the edge count bound and f²≥c q' off that edge give both statements. Fix B>4. No uniform minimum eigenvalue on all of V is assumed. The near invariance (1) is for this same selected Q with its chosen shift and taper, not an independently chosen covariance.

We prove that on the exact factor, for every traceless complex Y∈M_a, normalized HS norm,

    E_{A~Q} ||[A,Y]||_{2,a}² ≥ N^-o(1) ||Y||_{2,a}².       (4)

Here draws A are real Hermitian coefficients of covariance Q and viewed in M_a (tensor identity on b suppressed), and no individual op norm assumption on A is used. It is the intrinsic factor gap required by the weighted matrix-factor normalizer theorem.

## 2. Soft Hellinger controls physical-moment ROOT, and hence factor op isotropy

Regard the real covariance on normalized tr_N matrix Hilbert space as complexified trace-one positive matrix. Under physical vectorization A↦vec(A)/√N, its positive density is a Choi-space density on H⊗conj H. Its first partial trace is S_1(Q)/N with S_1(Q)=E_Q A² (Hermitian draws); the other is its transpose. Actual u_g is represented by U_g⊗\bar U_g. Use the canonical pure vectorization (purification) of √Q on two copies of that operator space, and the canonical purification of u_g√Q u_g*. Their squared vector difference is exactly ||u_g√Q u_g*−√Q||_F², and their reduced physical one-leg densities on the first operator copy are S_1(Q)/N and U_g S_1(Q) U_g*/N. The rectangular Hilbert–Schmidt absolute-value inequality on the pure-state reshape therefore gives

    ||U_g √(S_1/N) U_g*−√(S_1/N)||_F²
        ≤ 2 ||u_g√Q u_g*−√Q||_F².                        (5)

This is a root, not merely trace-norm, marginal comparison, with no factor N. It is the same purification-modulus argument as in the native spectactor erasure proof, now applied to the physical Choi marginal of the selected operator covariance. The fact Q was real does not change complex Hilbert vectorization or its positive covariance eigenvalues.

Let X=√(S_1/N)≥0 have ordinary Frobenius norm 1. Restrict (5) to the genuine one-copy gap branch (pay its reciprocal weight). For its average physical conjugation Φ with traceless HS norm≤ρ<1, the usual identity E||AdU X−X||²=2(1−Re<X,Φ X>) bounds the squared distance of X to its scalar component by O(ε² N^{o(1)}). Indeed scalar and traceless subspaces are orthogonal invariant and Φ is contraction on the latter. Positive X has scalar coefficient c=Tr X/√N≥0 with c²≤1. Then ||X−I/√N||F²=2(1−c)≤2(1−c²). Thus

    ||√S_1(Q)−I||_{2,N}² ≤ N^-1+o.                        (6)

This conclusion is unconditional for the actual Q, even WITHOUT any factor support assumption; it substantially sharpens the second-moment upper bound O(log^.1N) previously supplied by bin mass. It is a normalized sqrt-Hellinger bound and alone does not give op closeness in the whole dimension N.

Now use exact factor support: S_1(Q)=S_1^{(a)}⊗I_b. Normalized trace metric agrees with tr_a on the factor. Hence

    ||√S_1^{(a)}−I_a||op² ≤ a ||√S_1−I||_{2,N}²
                             ≤ a N^-1+o=o(1).

In particular S_1^{(a)}=(1+o(1))I_a in operator norm (two-sided). This is why even the exactly balanced side a≈√N works. No averaging actual gates to their unknown factor normalizer was needed, and no circular intrinsic gap assumption used.

## 3. Weighted graph on the eigenbasis of an arbitrary test matrix

Take any traceless Hermitian Y in M_a and diagonalize it with real eigenvalues z_i. In this arbitrary eigenbasis set symmetric nonnegative matrix weights w_ij=E_Q|A_ij|², i,j=1,...,a (diagonal allowed). Their row sums are exactly (S_1^{(a)})_ii=1+o uniformly by (6). From covariance maximum eigenvalue (2), each entry satisfies

    w_ij ≤ a λ_max(Q) ≤ H/a,       H≤C e^{w+o(w)}.          (7)

For offdiagonal i≠j, use the two real normalized-trace orthonormal Hermitian basis elements sqrt(a/2)(E_ij+E_ji) and i sqrt(a/2)(E_ij−E_ji); their coefficient squares sum to 2|A_ij|²/a. Each covariance variance≤λ_max. For diagonal use the normalized sqrt(a) E_ii projected to traceless (norm≤1). This works uniformly every eigenbasis of Y, no conditioning of Y position or op norm.

For any cut S⊂{1,...,a}, 0<s=|S|≤a/2, define outgoing boundary

    b(S)=Σ_{i∈S,j∉S} w_ij.

If s≤a/(4H), internal weight ≤H s²/a≤s/4, while total row weight≥s/2 for large N. Thus b(S)≥s/4 uniformly. If s>a/(4H), invoke the SAME subpower core (3). The real Hermitian cross-cut linear space has dimension 2s(a−s), an orthonormal basis given by the above two matrix units per cross pair. Let P_cross its projection. Then

    b(S)=(a/2) Tr(P_cross Q)
         ≥ (a/2) (e^-C_Bw/d) Tr(P_cross P_c)
         ≥ (a/2) (e^-C_Bw/d) [2s(a−s)−m_c].

The first identity is the exact coefficient sum with normalized trace; the last uses P_c⊂V, P_cross⊂V and trace of its overlap with the core complement at most m_c. Since s>a/(4H), sa>a²/(4H), and 2s(a−s)≥sa. By (3),(7), m_c/(sa) ≤ C e^{-(B−2-o)w}=o(1) for fixed B>4. Thus uniformly in these larger cuts b(S)≥c s e^-C_Bw. Combine both ranges: graph conductance (unnormalized counting measure reference) is

    h=inf_{0<|S|≤a/2} b(S)/|S| ≥ e^-O_B(w)=N^-o.           (8)

This is the key two-scale separation: rare possible large-op test directions correspond to small cuts, whose mixing is guaranteed by physical moment isotropy plus covariance entry cap; all substantial cuts use the many-dimensional soft core. Neither step needed bounded test Y, coarse product normalizer approximation, or fixed strict exponent ζ separating a from √N.

## 4. Elementary scalar Cheeger/Poincaré conclusion

For real z_i of mean zero let m denote any median, f_i^+=(z_i−m)_+, f_i^-=(m−z_i)_+, each supported on at most a/2 indices (ties cost zero). Let R_max=max_i Σ_j w_ij≤2. For f=f^+ or f^- use layer cake and symmetry:

    Σ_ij w_ij |f_i²−f_j²| =2∫_0^∞ b({i:f_i²>t}) dt ≥2h Σ_i f_i².

By Cauchy the left side is ≤ [Σ w_ij(f_i−f_j)²]^(1/2) [Σ w_ij(f_i+f_j)²]^(1/2), and the second square sum ≤4R_max Σ_i f_i². Hence the respective energy ≥h²/R_max Σ_i f_i². Since (z_i−z_j)²≥(f_i^+−f_j^+)²+(f_i^-−f_j^-)², summing gives

    Σ w_ij(z_i−z_j)² ≥ (h²/R_max) Σ_i (z_i−m)² ≥ (h²/R_max) Σ_i z_i²,

using mean zero in last inequality. But the normalized commutator squared energy in Y's eigenbasis is precisely a^-1 Σ w_ij(z_i−z_j)². This proves (4) for all traceless Hermitian Y. For general complex Y, apply to real and imaginary Hermitian parts: their squared norms sum, as do squared commutators with Hermitian A (cross terms cancel after trace). The lower gap is h²/R_max=N^-o. No sign-sensitive classical conductance theorem or unverified group stability imported.

## 5. Native consequence and exact remaining premise

The weighted factor normalizer theorem of SHA91953562… applies to this SAME Q without a minimum eigenvalue assumption on whole support, now with proved κ_Q≥N^-o. Its weighted leakage into complement ≤the genuine soft Hellinger error (1); hence

    E_g dist_{2,N}(U_g,U(a)⊗U(b))² ≤ N^-1+o.

This is genuine Heisenberg-scale normalized HS product approximation **conditional on the exact factor support**. If the true weighted law gives each necessary Bott mark at subpower-positive weight, obtain each such approximation by Markov/finite weighting; do not silently replace arbitrary law average by all polynomial labels. The actual compact-model / tensor-Bott exclusion applies to such a fixed factor with polynomial nontrivial smaller side, in the appropriate labeled hypothesis. This result removes the intrinsic gap hypothesis and its strict small-side restriction, including balanced a≈b≈√N. It does NOT prove that the endogenous V is an exact matrix factor or close enough preserving all these covariance estimates; a generic approximate Lie subspace cannot be rounded by assumption. In particular (6) alone is a valuable actual normalized physical moment refinement but not an op lower bound on all physical dimension N at Heisenberg error. The native high-rank contradiction still requires identifying/rounding the algebraic structure of V (or bypassing it), not merely repeating this exact-factor conditional theorem. No Half/J₂/Sine₂ claim.
