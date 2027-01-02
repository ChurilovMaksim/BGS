# Exact microscopic Planck Weyl time-return variance duality and sharp joint-gap obstruction

Use the actual normalized coherent Gaussian tight frame on the odd N dimensional physical torus, N² grid centers G_c, ordinary Weyl system W_k, and weights g_k=|<G_0,W_k G_0>|². For ANY unitary U on this same finite Hilbert space, with eigenbasis ψ_j and phases θ_j, put p_j(c)=|<G_c,ψ_j>|². Write E_c for uniform average over the N² centers and tr_N=Tr/N. Define the actual centered Planck operator-return energy

    B_m = N E_c |<G_c,U^mG_c>−tr_N U^m|²
        = N^-1 Σ_{k≠0} g_k |Tr(W_k U^m)|².                 (1)

This is the quantum counterpart of the centered exceptional coefficient norm B in the native full Gaussian rank-two law (31839797). The exact ordinary root transfer of half gives the analogous native root statistic with its already verified O(1/N) amplitude error; this note focuses on quantum B_m. For any fixed nonnegative smooth window w (including the squared canonical tent with a BV first derivative), supported in a compact interval of positive proportional clocks, let

    𝔅_N(w)=N^-1 Σ_m w(m/N) B_m.

The native current cap O(N/logN) for this quantity admits the following precise information frontier: even the **natural sharp diagonal Planck eigenvector variance**, macroscopic equidistribution, and the actual native-size O(N/logN) microscopic arc cap do not imply 𝔅_N(w)=O(1). There are deterministic nonnative simple spectra in the exact torus Hilbert spaces, even on N=41^n, satisfying all three diagnostics and with 𝔅_N(w)≥c_w N/logN. Conversely, 𝔅_N of the canonical tent can vanish with diagonal Planck variance much larger than its natural scale. The positive needed improvement is explicitly a *joint phase-gap and eigenvector-variance* control, or the exact centered local Husimi spectral fluctuation described below. No comparison changes the actual fixed BGS operator in any native assertion.

## 1. Exact dual Gram and spectral-clock kernel

The matrix

    C_ij = E_c[(Np_i(c)−1)(Np_j(c)−1)]
         = N² E_c p_i(c)p_j(c)−1                             (2)

is real symmetric PSD, with C 1=0, by the exact frame identities Σ_j p_j(c)=1 and E_c p_j(c)=1/N. It is also the weighted Weyl covariance of eigenstate diagonals: by exact character orthogonality,

    C_ij=Σ_{k≠0} g_k <ψ_i,W_k ψ_i> overline{<ψ_j,W_k ψ_j>}

up to harmless k inversion; the sum is real. For clarity, this is a PSD matrix on eigenvalue labels, not a positive scalar gap measure (its entries can be negative). Its diagonal is the genuine mean-squared relative Husimi density fluctuation of each eigenstate. The natural average diagonal variance condition is N^-1 Tr C=O(1). In equivalent Weyl notation Tr C is N times the centered weighted stationary-projector diagonal sum (for simple U): if Γ projects onto the normalized HS commutant then Tr C=N Σ_{k≠0} g_k Γ_kk.

Direct eigenphase expansion gives

    B_m = N^-1 Σ_{i,j} C_ij e^{im(θ_i−θ_j)}.

For K_N(u)=N^-1Σ_m w(m/N)e^{imu}, let M_ij=K_N(θ_i−θ_j). This matrix is PSD since w≥0; M_ii=N^-1Σw=O_w(1). Exact finite identity:

    𝔅_N(w)=N^-1 Tr(C M).                                    (3)

C is real symmetric so the possible transpose in trace pairing is harmless. This retains the full signed phase alignment even though both matrices individually PSD; simply replacing C by its diagonal is not valid. Twice discrete summation by parts using compact support, Lipschitz w and distributional first derivative of bounded variation gives

    |K_N(u)|≤C_w (1+N dist_T(u,0))^-2.                        (4)

Here circular angular distance is in radians; at distance ≤1/N use trivial sum bound. Define R_i=Σ_j(1+N dist_T(θ_i−θ_j,0))^-2. Positivity implies |C_ij|≤sqrt(C_ii C_jj)≤(C_ii+C_jj)/2. Combining (3),(4) and symmetry yields the deterministic, basis-valid criterion

    0≤𝔅_N(w)≤(C_w/N) Σ_i C_ii R_i.                          (5)

Consequently the weighted joint gap-variance condition N^-1Σ_i C_ii R_i=O(1) suffices for the natural operator-return scale. For example, a uniform local angular-count cap of constant order plus average diagonal variance suffice. A weaker mixed Hölder bound using integrable powers of C_ii and R_i also suffices. Neither factor is implicitly supplied by ordinary quantum ergodicity. The actual established native arc cap only bounds R_i=O(N/logN); it does not supply the weighted O(1) condition.

A complementary exact operator form is the centered local frame-field variance. For fixed s>0 use the normalized positive spectral Poisson multiplier

    Q_s(θ)=N^-1 Σ_{m∈Z}e^{-s|m|/N} e^{imθ}U^m.

It has E_θ Q_s=I/N and bounded op norm, without a local count premise. Exact common-origin Parseval gives

    E_{θ,c}|N<G_c,Q_s(θ)G_c>−Tr Q_s(θ)|²
       = (2/N) Σ_{m≥1} e^{-2sm/N} B_m.                      (6)

Indeed the m=0 centered coefficient vanishes, and negative coefficients are conjugates. Thus bounded centered local Husimi spectral variance is exactly the full Abel-weighted natural return-scale condition and implies all fixed compact proportional-clock bounds (by domination of nonnegative weights). For the precise selected positive window, set H_w(θ)=N^-1Σ_{m≥1}√w(m/N)e^{imθ}U^m, a complex bandpass operator. Then the left of (6) with H_w in place of Q_s is exactly 𝔅_N(w), not just an upper comparison. These formulations distinguish the scalar trace count variance from the centered physical frame variance; no hidden assumption on moments of the original microscopic eigenvalue process enters. The known positive-gap Abel detector of TRACE1445 controls related *uncentered* Husimi spectral mass, and this identity isolates the actual centered covariance that enters the new rank-two law.

## 2. Sharp obstruction with natural diagonal variance, macro equidist and logarithmic local cap

Choose even M=M_N asymptotic to logN, with M=o(sqrt N), and q=floor(N/M). Split the physical **position** basis into the first d_+=qM/2 coordinates and the rest d_−=N−d_+, with projections P_+,P_−. Both dimensions are asymptotic to N/2. For each of the M angles 2πj/M choose q distinct simple angles in an interval of length N^-3 around it, j=0,...,M−1. Assign even j's q labels to an arbitrary chosen orthonormal basis of P_+H and odd j's labels to part of an orthonormal basis of P_−H. The remaining fewer than M labels fill P_−H with distinct arbitrary angles, avoiding previous angles. This gives a simple deterministic unitary after choosing the two bases. Its macroscopic eigenangle law tends to uniform by the M-clock Riemann sum and o(N) leftovers. Every microscopic angular arc of length O(1/N) meets at most one principal cluster of q labels plus leftovers; its count ≤q+M=O(N/logN). No average over spectra is used.

Choose bases deterministically by a finite existence argument: temporarily Haar random orthonormal bases independently in the two subspaces. For each fixed G_c and rank d, if q_c^P=<G_c,P G_c>, the exact complex Haar unit-vector fourth moment gives E |<G_c,ψ>|^4=2(q_c^P)^2/[d(d+1)] for one vector in the basis (derive by normalizing independent complex standard Gaussians or by unitary invariance). Sum over the d vectors; then use q_c^P≤1 to bound

    E_bases Tr C = N² E_c Σ_j E_bases p_j(c)^2−N
       ≤ N²[2/(d_++1)+2/(d_−+1)]−N = O(N).

Hence at least one pair of deterministic bases has Tr C≤C N. This is the desired mean diagonal Planck variance at the sharp natural scale. The subsequent lower energy bound holds for every choice of these bases, so no additional selection bias is needed. The Haar argument is solely a nonnative deterministic comparison construction, not a randomized evaluation of BGS.

At every clock m=(2b+1)M/2 in a fixed proportional window, all the principal even-j eigenvalues raised to power m are 1+O(N^-2), and odd-j are −1+O(N^-2), because m=O(N) and cluster diameters N^-3. Leftover labels have rank <M. Therefore, uniformly in those clocks,

    ||U^m−(P_+−P_−)||_{2,N} ≤ C(N^-2+sqrt(M/N))=o(1).

The exact coherent frame and pointwise Cauchy imply E_c|<G_c,E G_c>|²≤||E||_{2,N}² for all E. Subtracting the center mean is an orthogonal contraction in L²(c). Consequently the centered coherent field of U^m is o(1) in L²(c) from that of P_+−P_−. The latter is the real function 2<G_c,P_+G_c>−1. Its mean tends to zero by rank proportions; its absolute value tends to one away from the position partition's boundary. Indeed the actual periodic Gaussian position density is localized on scale N^-1/2 in physical coordinates, with exponentially small tail outside any fixed distance, and the partition covers asymptotically half the position circle. Taking first any fixed small boundary neighborhood, then its width to zero, gives variance tending to one. In particular for all the indicated m, E_m^cent≥c>0 and B_m≥cN.

For a fixed nonzero continuous nonnegative w compactly supported on positive proportional clocks, choose a fixed interior interval on which w≥c_w>0. The number of odd multiples of M/2 in this interval times N is ≥c'_w N/M for all large N. Thus

    𝔅_N(w) ≥ c''_w N/M ≍ N/logN.

This attains the logarithmic scale of the present native upper cap while matching the natural average diagonal variance, macroscopic equidist and logarithmic microscopic arc cap. It disproves an attempted implication from these three diagnostics alone, specifically due to coherent *phase-gap* alignment between distinct eigenstates with common physical position bands. It does NOT match actual short physical Egorov, classical hyperbolicity, native exact periodic phases, or the frozen Hamiltonian factorization.

## 3. Converse obstruction for the fixed positive proportional window

Take instead the simple position clock U e_j=e^{2πij/N}e_j in the exact physical position basis; this is the nonnative example also used for a different detector scope in TRACE1445. Then U^m is one ordinary pure-modulation Weyl. For canonical w on [1.25,1.75], m modulo N is at distance ≥N/4 from zero in centered convention. Exact coherent Weyl Parseval (1) gives B_m=N g_{k(m)}≤C N e^{-cN} by the actual finite Gaussian ambiguity estimate. Thus 𝔅_N(w)→0. On the other hand C_jj=N Σ_q |G_0(q)|⁴−1 ~const sqrt N, since each physical position state has center Husimi probability independent of momentum center and the sampled Gaussian has width sqrt N in position labels (usual Gaussian sum or nearest-image estimate). Therefore Tr C≍N^{3/2}. The natural diagonal variance condition is not necessary for the selected proportional B window. The full Abel variance is a different test, which in this clock sees the frequency peaks outside the canonical window.

**Actual remaining task.** Formula (5) suggests a real native weighted variance-near-gap estimate, not the existing unweighted eigenvector QE or a scalar angular count moment alone. Formula (6) gives an equivalent positive local centered frame field for the full-clock strong version; at polynomial or Planck apertures the currently audited root-field compression theorem c24b10d8 and centered clock cap only give the logarithmic bound. Neither comparison is promised to satisfy that theorem's deeper native dynamical hypotheses. The geometric D_geo extensive negative modes and the rank-two identity do not fix C's alignment with M. No actual natural O(1) bound for 𝔅_N(w), scalar exceptional A, J2 or universality is claimed.

## 4. Exact commutant formulation of the stronger uniform variance premise

For simple U identify the Euclidean label space with the normalized-HS commutant via the isometry e_j↦sqrt N |ψ_j><ψ_j| (indeed normed HS of this matrix is one). Let G^⊥=Σ_{k≠0}g_k |W_k><W_k| on normalized-HS matrix space (Weyl vectors orthonormal), and Γ its commutant projection. The preceding Weyl formula for C gives, exactly up to conjugation by the fixed coordinate convention,

    ||C||_op = N ||Γ G^⊥ Γ||_op,
    Tr C = N Tr(Γ G^⊥ Γ).

The PSD duality (3) therefore admits a second genuinely stronger but gap-free sufficient condition:

    𝔅_N(w) ≤ N^-1 min( ||M||_op Tr C, ||C||_op Tr M ).

Thus an actual uniform compressed commutant variance bound ||Γ G^⊥ Γ||_op=O(1/N) would imply the natural return bound for every nonnegative fixed clock window, without any angular count bound (Tr M=O(N)), and in fact B_m=O(1) at every m by directly testing C on the phase vector of norm sqrt N. This is stronger than diagonal eigenvector variance on average; the first comparison above has Tr C=O(N) but ||C||_op≳N because its principal halfspace sign vector nearly saturates the centered frame variance. For multiplicities replace the full commutant by projection onto the chosen eigenbasis diagonal subspace; the same identities hold and the full-commutant op norm is an upper bound. The maintained native TRACE1105 annular escape bounds the corresponding single Planck-annulus compression only by O(1/logN), not O(1/N). This exactly identifies the operator-level improvement needed, rather than incorrectly treating diagonal quantum variance as an isotropic covariance matrix.
