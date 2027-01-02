# Exact secular isospectral commutator, filtered force and a broad-aperture QE bound

This companion to the physical two-port detectors and Wick62d6 records the exact secular conjugation identity at T proportional to N and a genuinely native broad-aperture bound. It distinguishes that coarse diagonal estimate from the signed coherent scalar response, which remains open.

Let U be the fixed literal unitary, P≥0 an actual aperture (rank-one P=vv* or high-rank), and

    H_T=Σ_(t=0)^(T−1) U^t P U^-t,
    Δ_T=U^T P U^-T−P,
    K_T=[H_T,Δ_T]/(2i).

Then U H_T U^-1=H_T+Δ_T exactly. The isospectral conjugation e^{iφH_T} U e^{-iφH_T}=e^{iφH_T}e^{-iφ(H_T+Δ_T)}U has local BCH generator

    −iφ Δ_T + (φ²/2)[H_T,Δ_T] + O(φ³)
      = −iφ Δ_T+iφ² K_T+O(φ³).

This is a derivative identity at fixed finite N,T; no claim of uniform convergence of the full BCH series at T~N and fixed nonzero φ. Taking trace powers, the second-order coefficient must vanish by exact isospectrality:

    2i Tr(K_T U^M)
      = Σ_(m=1)^(M−1) Tr(Δ_T U^m Δ_T U^(M-m)) + Tr(Δ_T² U^M),

after the common factor M/2 is removed. This follows by the same pulse expansion as high-rank two-port detector, with linear generator −iΔ and second coefficient iK. The first-order Tr(Δ_T U^M)=0 exactly by conjugacy. Thus the secular commutator encodes a genuine boundary response, not an independent arbitrary perturbation.

## Exact diagonal filtered force and return identities

In U eigenbasis write δ_ij=θ_i−θ_j and H_ij=P_ij Σ_(t<T)e^{itδ_ij}, Δ_ij=P_ij(e^{iTδ_ij}−1). For Δ≠0, elementary finite geometric sum gives

    (K_T)_ii = −Σ_j |P_ij|² (1−cos(T δ_ij)) cot(δ_ij/2).

At repeated phases the continuous value is zero (finite trigonometric expression before division). Indeed the summand imaginary part is Im[(1−e^{iTδ})(e^{-iTδ}−1)/(1−e^{iδ})]=−(1−cos Tδ)cot(δ/2). No simplicity or singular force regularization is required. The kernel is odd, so Tr K_T=0 exactly. For rank-one P=vv*, write h_m=v*U^mv. The exact return form is

    Tr(K_T U^M)= (1/(2i)) [2 Σ_(t=1)^(T−1)(h_t h_(M−t)−h_(-t) h_(M+t))
                                             +h_T h_(M−T)−h_(-T) h_(M+T)].

Proof: Tr([U^t P U^-t,P]U^M)=h_(-t)h_(M+t)−h_t h_(M−t), and shift t by −T in the P_T term using U-cyclicity. This is a true physical secular coherent-return identity. For isotropic Gaussian v covariance I/N (or the actual first-entry Gaussian with superpoly trace error), E h_a h_b=(p_a p_b+p_(a+b))/N² up to the stated actual covariance error; the same-cycle p_M terms cancel exactly in the difference. Thus the averaged K_T trace is the exact filtered scalar force involving shifted split clocks, including their negative clock terms. For all proportional T the filter (1−cos Tδ) removes genuine singular collisions but not the microscopic gaps δ~1/N. It is not a short-delay approximation to unfiltered force.

## Native broad aperture bound at T~N and its scale

For the actual positive broad aperture 0≤P≤I, a=tr_N P, relative QE input ||P_{T0}−aI||_(2,N)≤a η_N for T0≈logN, η_N→0. Write E=P−aI. The diagonal commutator kernel has elementary absolute bound

    |(1−cos Tδ)cot(δ/2)| ≤ C min(T² dist(δ), dist(δ)^−1) ≤ C T.

On |δ|≤1/T0, the actual short time-average multiplier is bounded below, and the sum of |E_ij|² (including diagonal harmless zeros) is ≤C N a² η_N². On the far band the kernel is bounded by CT0 and ||E||HS²≤aN. Since P off-diagonal entries equal E off-diagonal, the total absolute diagonal size is therefore bounded on every T by

    Σ_i |(K_T)_ii| ≤ C T N a² η_N² + C T0 N a.              (1)

For T∼N this is o(aN²) (indeed relative to aN² ≤C a η_N²+CT0/N). Thus the actual broad secular diagonal current is small at that natural extensive aperture scale, without assuming independent long propagated apertures. Similarly, the sharp weighted overlap of68f691a implies the actual averaged boundary mobility

    Σ_m w(m/N)||U^m P U^-m−P||HS²
       = 2(Σ_m w)[Tr P²−a² N] + o(a² N²),

by exact positive expansion and the genuine overlap estimate. This remains a broad-aperture statement.

The coherent two-port contrast has covariance scale r2/N² (r2=Tr P²≈aN), and its scalar force contribution is multiplied by N²/r2 when recovering the exceptional normalized pair/cubic relation. In the actual logdet local detector, resolvent insertions and field target also amplify microscopic bands. Thus (1) is nowhere near the sharper signed scalar bound after the coherent contrast and its correct normalization; it controls a single real broad aperture, not the nonlocal cross pulse W_c P W_d*. For T~N the retained kernel is order N on gaps of order 1/N, where current broad QE supplies only relative near-band mass and not the actual signed correlation with eigenphase Fourier phase. The exact unitary conjugation identity rewrites the response into that filtered force; it does not make it vanish. No short-time dephasing or arbitrary spectral independence is inferred. Native canonical J2 and BGS universality remain open.
