# Actual soft-core propagation through the sharp aperture, geometric sign-flux control, and the anti-swap index boundary

**Scope.** Literal N=41^n, τ=10^-80, static center-zero k=2 aperture P of TRACE1972/1974, U₂=Q⊗Q, K=P U₂P, swap S. Work on the all-traceless pair space (individual tape dimension d=N²−1). The actual fixed mixed holonomy axes M_i are the inverse-sign observations of `native_exact_noncommutative_log_hyperbolic_survival.md`; in particular S M_i S=M_i^{-1} exactly. Set η_N=C(1+log N)^2 N^{-b_*} with the fast fixed multiplicative/commutator exponent b_*>.99, including the fixed primitive ordinary commutator error O(N^-b). All constants can depend on fixed τ. We prove an actual soft-core leakage estimate through the *original* sharp aperture, an opposite-sign one-step flux estimate, a geometric all-time localization for the separate soft transfer, and a precise index obstruction to closing the complete signed trace by a single anti-swap sign. No replacement of K by the soft transfer in the full signed trace is justified.

## 1. A fixed deep holonomy core genuinely lies inside the ordinary broad aperture

We first sharpen the very conservative fixed-label closeness in the earlier broad separation proof, using only the actual finite Hamiltonian coefficients. In the deck coordinates of the fast flatness source let L=(3,-4;-2,3), λ=3+2√2; its stable/unstable eigenprojections have Euclidean op norm 3/(2√2)<1.1. The coordinate rotation to the physical dual axes preserves Euclidean lengths. For the actual ordinary symbol Fourier coefficients c_k (including the mandated p-term half-shift),

    Σ_k (|k₁|+|k₂|)(|Re c_k|+|Im c_k|)=7491/1000<8.       (1)

This is exact from the finite rational symbol, not a phase-ensemble estimate; the algebraic replay computes the sum with rational coefficients. For the scalar-free actual translated kick U(x)=exp(iNτ A(Lx))M, unitary Duhamel gives

    ||U(x+a)−U(x)|| ≤ 2πτ·8 |La|.

Summing the exact stable relative product on displacement s and the unstable reversed product on u, the respective sums of displacement lengths at the kick centers are |s|/(λ−1) and λ|u|/(λ−1), uniformly in base. For a fixed elementary deck winding z, |s_z|,|u_z|≤1.1, so

    ||H_z−G_z|| ≤ 2πτ·8·1.1(1+λ)/(λ−1)<80τ.             (2)

The stable/unstable tails are included in these convergent geometric sums; no growing symbol approximation is used. Each adjoint difference costs at most twice (2), and the tensor of two adjoints at most four times (2). Thus for the actual mixed fixed axes M_i and their ordinary counterparts V_i,

    ||M_i−V_i||<400τ,       ||[M_i,V_i]||≤C N^-b.        (3)

The latter commutator is the actual homogeneous fixed-axis estimate from TRACE1290/1551 as in (3) of the native broad separation source. The V_i are commuting diagonal ordinary Weyl characters of the two relative residue coordinates, up to fixed rotation/sign. If both |V_i−I|<2000τ on a Weyl basis vector then its centered relative residue satisfies |d_i|/N<500τ (by the sine chord elementary inequality at this fixed tiny angle); hence |d₁±d₂/√2|<1000τN. In particular P contains the common good ordinary spectral box. Define Q_i=1_{|V_i−I|≥2000τ}; as commuting ordinary spectral projections, I−P≤Q_1+Q_2.

Choose a fixed even smooth real circle function 0≤g≤1, equal to one for chord radius ≤5τ and zero for chord radius ≥10τ. Put g_i=g(M_i), R=g_1 g_2² g_1. This is a positive contraction, commutes with S exactly, and [M_i,R]=O(η_N) by fixed smooth Fourier calculus and the fixed mixed commutator estimate. The constants for these small but FIXED support scales are allowed to depend on τ. For any circle cutoff g' supported on radius ≤300τ, the inverse spectral-separation lemma from `native_sharp_broad_nonlinear_difference_near_planck_survival.md` §1 (swap U and V in its abstract inequality) with (3) shows

    ||Q_i g'(M_i)||≤Cτ N^-b,                              (4)

because the separation margin is at least 2000τ−300τ−400τ>0. Here and below Cτ denotes a finite constant depending on τ, not multiplication by τ. In particular for g itself this holds. Moving g_1 through g_2 costs O(η_N) by smooth commutator calculus, so Q_i R=O(η_N) for both i. The projection union bound gives

    ||(I−P)R||≤Cη_N.                                     (5)

We also need this at the next and previous true physical date. For either sign of clock set M'_i=U₂^{∓1}M_iU₂^{±1}, V'_i analogously. The fixed multiplication and exact hyperbolic covariance give M'_i within O(η_N) of M_1^a M_2^c, |a|+|c|≤7. Let C_j be a fixed smooth real principal argument cutoff on M_j, equal to Arg on radius ≤10τ and with global norm at most 20τ. Because R has these two spectral supports up to O(η_N) (move its fixed factors using [M_1,M_2]=Oη_N), (M_j−exp(iC_j))R=Oη_N. Product telescopes with [M_j,R], [C_j,R]=Oη_N then give

    ||(M'_i−E_i)R||≤Cη_N,    E_i=exp(i(aC_1+cC_2)),
    ||[E_i,R]||≤Cη_N.                                    (6)

The exponential product comparison here uses [C_1,C_2]=Oη_N and the finite signed exponents, exactly the Duhamel argument in the fast log recurrence. E_i has full spectrum on radius ≤140τ. For any fixed smooth g' equal to one on radius ≤150τ and supported on radius ≤300τ, (6) gives (g'(M'_i)−I)R=Oη_N. Indeed compare nth powers on R by moving E_i^j through R, costing O((|n|+n²)η_N), and sum the absolutely finite weighted Fourier coefficients of g'; negative powers identical. Now (3),(4) apply identically to M'_i,V'_i by exact conjugation. Thus Q'_i R=Oη_N. Conjugate the ordinary projection union bound back to obtain the genuine forward/backward sharp aperture estimate

\[
 \boxed{\|(I-P)R\|+\|(I-P)U_2R\|+\|(I-P)U_2^*R\|\le C\eta_N.}\tag{7}
\]

This strengthens the earlier one-direction separation on ran P. It says this *particular fixed smaller holonomy core* and its one-date transports lie in the actual broad mask up to a true op error; it does not say all vectors in ran P lie in the smaller core.

## 2. One-step opposite-sign flux through the actual K

Use the real smooth logarithms ℓ(M_i) of the exact native log recurrence, equal to Arg/(2π) on the good arc there. Let A_u,A_s be the fixed real eigen-coordinate combinations of these two selfadjoint logarithms for the inverse-clock covariance, with eigenvalues λ, λ^-1 respectively. The sign convention is chosen accordingly; exchanging stable and unstable changes no conclusion. Both are exactly anti-swap odd because the cutoff logarithm is chosen odd under inversion. Their commutator and their commutators with R are O(η_N) by fixed smooth Fourier calculus. On ran R the original axes and the two transformed axes M'_i are supported in the original .005 good arcs up to Oη_N by §1. Apply exact logarithm recurrence (3) of `native_exact_noncommutative_log_hyperbolic_survival.md` to vectors R x; the local tail and algebra errors are Oη_N uniformly. With B_u=U₂* A_u U₂ and B_s analogously,

    ||B_u R−λ R A_u||+||B_s R−λ^-1 R A_s||≤Cη_N.        (8)

Use the already verified commutators [A_i,R]=Oη_N to put R on the displayed side.

For s>0 write E_+=1_{A_u≥s}, E_-=1_{B_u≤−s}. On their spectral ranges consider X=E_- R E_+. The Sylvester equation

    B_u X−λ X A_u=E_-(B_u R−λ R A_u)E_+

has inverse norm at most ((1+λ)s)^-1 between these ranges: for right-hand side Y, the solution is −∫₀∞ exp(t B_u)Y exp(−tλ A_u)dt, converging in op norm. Therefore ||E_- R E_+||≤Cη_N/s. The same with signs reversed holds. In ordinary sign coordinates this is

    ||1_{A_u≤−s} U₂ R 1_{A_u≥s}||≤Cη_N/s.

Replace U₂ R by K R: from (7), ||P U₂ P R−U₂ R||≤Cη_N. We thus get the actual one-step wrong-sign flux bound

\[
 \boxed{\|1_{A_u\le-s} K R 1_{A_u\ge s}\|\le C\eta_N(1+s^{-1}).}\tag{9}
\]

Unlike a smooth-sign Duhamel comparison, this only loses one power of s. It is not a bound for one-step flux on ALL ran P without the core insertion.

## 3. No linear h-error for the separate soft transfer

Define L_c=R U₂ R, a contraction commuting with S. From (8) and [A_i,R]=Oη_N,

    ||A_u L_c−λ L_c A_u||+||A_s L_c−λ^-1 L_c A_s||≤Cη_N.

Geometric telescoping gives for all integer h≥1,

    ||L_c^h A_u||+||A_s L_c^h||≤C(η_N+λ^-h).            (10)

For example A_u L_c^h−λ^h L_c^h A_u=Σ_{j=0}^{h−1}λ^j L_c^j E L_c^{h−1−j}, where E=A_u L_c−λ L_c A_u. Divide by λ^h and use the convergent geometric sum. For A_s use the unscaled recurrence with λ^-1. In particular both unstable AND stable inserted at central t satisfy ||L_c^{h−t} A_i L_c^t||≤C(η_N+λ^-min(t,h−t)). This is a two-sided weighted statement; it does not claim both axes on each single endpoint of the transfer. It is genuinely free of h-linear errors, but involves the soft L_c rather than the original sharp K.

One may insert the core R at a chosen interior time in the actual signed trace with the same quadratic argument as in `native_half_clock_true_hs_survival_and_signed_holonomy_insertion.md`: since

    <(I−R)x,x>=||x||²−||g₂g₁x||²≤C Σ_i ||(M_i−I)x||²,

(use two consecutive positive-contraction losses and commute neither factor; the second loss on g₁x is bounded by the loss on x plus ||(g₁−I)x||²), the actual trajectory squared-log theorem controls this quadratic insertion error. The true two-sided Hilbert–Schmidt survival and averaged central t give O(N^{1−c_*}polylog) per-clock signed error for this one insertion. Replacing EVERY date by R however would involve O(N) insertions; the available total-loss/trace estimate is only O(N^{2−c_*}polylog), not o(N). No identification of the original signed K^h with L_c^h follows from (7)–(10). The failure is not an unquantified leakage estimate; the one-step leakage is now explicit, and the all-clock replacement remains unjustified.

## 4. Exact chiral index boundary of the sign strategy

For the all-traceless two-tape space, dim plus=d(d+1)/2 and dim minus=d(d−1)/2, d=N²−1, so the parity imbalance is d. Every odd selfadjoint A (S A S=−A), including A_u above, interchanges the parity sectors; its nonzero spectrum is paired. Its kernel has exact parity dimension difference d, equivalently there are at least d plus unpaired vectors. Thus even a perfect one-sign pairing respecting K would leave an index kernel that can contain ALL O(N^{2−c_*}) presently known surviving modes; that upper bound alone cannot imply o(N).

There is a stronger two-axis statement using actual fixed mixed-log commutation. The odd complex operator D=A_u+i A_s maps plus to minus. Rank-nullity gives a subspace V of its plus kernel of dimension ≥d. For v∈V,

    ||A_u v||²+||A_s v||²=−<v,i[A_u,A_s]v>≤Cη_N||v||².  (11)

In particular at least d orthonormal simultaneous near-null vectors exist at the scale sqrt(η_N), which is slightly coarser than N^-1/2 for the proved b_*<1. They need NOT be true long clock survivors. This exact index argument pinpoints why sign localization at a threshold above sqrt(η_N) cannot, by itself, yield the canonical signed trace deletion even with perfect transport. To close the actual problem a genuinely smaller-scale clock/curvature exclusion on these near-null directions, or a further signed pairing mechanism on the remaining index sector, is necessary. It remains open.
