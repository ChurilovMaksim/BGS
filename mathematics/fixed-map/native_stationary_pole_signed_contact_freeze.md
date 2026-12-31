# Stationary-pole sign recovery for the exact contact renewal determinant

**Scope.** A general exact one-sided sign mechanism for the centered projected unitary adjoint renewal, also allowing unresolved ultra-close gaps in the stationary atom. It relaxes a previous two-sided tail-tightness premise but remains conditional on the actual exterior projected microscopic Abel bulk. It does not evaluate native J₂, the damped or zero-contact contribution, or the exact frozen tail.

## 1. Conventions and real signed test

Q=Ad(U) on the real scalar-free Hermitian HS space, complexified as needed; P centered exact generator-diagonal orthogonal projector of rank r=N−1, R=I−P, A=RQR. The formula also holds for a real orthogonal Q and any real P of rank r≤CN. Put

    G(z)=P(I−zQ)^−1P on ran(P), F(z)=I_P−G(z)^−1,
    L_q(z)=−logdet(I−q F(z)),
    a_m(q)=m[z^m] L_q=Tr[((R+qP)Q)^m]−Tr A^m,
    w(u)=(4−16|u−3/2|)_+², support [5/4,7/4],
    V_R(q)=N^-2 Σ_m w(m/N) a_m(q).

The renewal identity and branch conventions are TRACE934, `physical_native_rooted_contact_shells.md`. Let ε=1−q, 0≤q≤1, ρ=e^-s/N for a fixed s>0. Exact L_1−L_q=logdet B(z), B=qI+ε G, with log at z=0 equal zero. The test at radius ρ, using real coefficients, is

    k_N(x)=(1/N)Σ_m (m/N) w(m/N)e^{sm/N} sin(mx/N),
    V_R(1)−V_R(q)=(1/(πN))∫_{−πN}^{πN} k_N(x) Im logdet B(ρ e^{ix/N}) dx.

The kernel bound |k_N(x)|≤C_s/(1+x²) is by two finite differences and the piecewise C² compact function u w(u)e^{su}; its derivative has bounded variation. All constants here fixed in s. Real constant logs contribute zero.

## 2. Freeze only the nonstationary background: exact positivity

Let Π_1 spectral projection of Q at 1, D=PΠ_1P (on ran P), and H(z)=P(I−zQ)^−1(I−Π_1)P so G=D/(1−z)+H. D is positive and ≤I, Re H(z)≥(I−D)/2 for |z|<1. Set

    B_fr(z)=qI+ε[D/(1−z)+H(ρ)], A_fr=qI+ε(D+H(ρ)), J=ε A_fr^-1 D.

H(ρ) real, both B and B_fr uniformly accretive Re≥(1+q)I/2. Their canonical determinant logs have imaginary parts bounded by πr/2; A_fr is real accretive with positive determinant. Exact factorization:

    det B_fr(z)=det A_fr (1−z)^−r det[I−z(I−J)].

For a complex unit eigenvector v of J with eigenvalue λ, let d=v*Dv∈[0,1], a=v*A_fr v. Then ε d=λ a and Re a≥(1+q+ε d)/2. If d=0 then λ=0. Otherwise

    |λ|²/Re λ=ε d/Re a≤2ε d/(1+q+ε d)≤ε,
    |1−λ|²≤1−(2−ε) Re λ≤1.

Therefore using the determinant power series, the real conjugate pairs and algebraic multiplicity, not a diagonalizability assumption,

    m[z^m] logdet B_fr = r−Tr(I−J)^m ∈[0,2r].

Every coefficient is nonnegative: no cancellation estimate on the stationary projector or its singular metric is required. In particular W_fr=N^-2Σ_m w(m/N)[r−Tr(I−J)^m]≥0. The stationary universal term r/N times the Riemann sum integral tends to ∫w=8/3 for r=N−1, but the contraction trace contribution can be comparable and is not evaluated. This theorem does not force W_fr to tend to zero or to 8/3.

If D is invertible and ε>0, the alternative exact stationary deflation is

    logdet B=r log ε+logdet D−r log(1−z)
        +logdet[I+(1−z)D^-1/2(q/ε I+H(z))D^-1/2].

Use the branches determined by real z near 0. For the actual generator overlap matrix, invertibility is already TRACE1112 (credit TRACE544/FM008), not a new Jacobian theorem. The frozen sign theorem does not need it.

## 3. Weak nonstationary Abel bulk suffices for one-sided sign

Let T_ns=P|I−ρQ|^-2(I−Π_1)P be the real positive operator on the contact aperture. Write k(M)=rank 1_{T_ns>MN}. Compress both B and B_fr to the complementary real subspace, rank d=r−k(M). For either matrix the determinant splits into the compressed block determinant times that of the discarded k-dimensional Schur complement, which is still accretive: set y=−B11^-1 B12 x and test (y,x). The imaginary log loss is at most πk/2, by the accretive branch continuously from positive real z. The frozen compressed model has the same sign property, without needing D invertible. Let

    B0=Tr(P' |I−ρQ|^-2 (I−Π_1) P')≤MN d,
    Bx=Tr(P' |I−ρe^{ix/N}Q|^-2 (I−Π_1) P').

A resolvent increment trace norm is bounded by |z−ρ| sqrt(B0 Bx) by expanding in spectral projections of Q and Cauchy with their nonnegative compressed trace weights. The straight-line segment of the two accretive matrices and inverse norms ≤2 give the absolute imaginary log difference ≤2ε times this increment, also trivially ≤πd.

For a dyadic shell R≤|x|≤2R, R≥1, truncated to |x|≤πN, atomwise integration proves ∫shell Bx dx≤C_s R² B0. If unfolded central distance N|arg λ|≥4R, shifted distance (on the circle) is at least half the central distance, so bound the integral by CR times the central denominator. Otherwise the central kernel ≥c_s N²/R² and the full-circle integral is 2πN/(1−ρ²)≤C_sN². This gives the stated dyadic bound including the two end shells. Integration against |k_N|≤C_s R^-2 and Cauchy yields the shell error ≤C_s (d/N) min(R^-1,ε M R^{1/2}). The bounded central interval is handled by the same R=1 estimate. Dyadic summation splitting at R=(εM)^-2/3 gives

    |tested true tail−tested frozen compressed tail|
      ≤ C_s [k(M)/N+min(1,(εM)^{2/3})].

This improves a previous square-root bound for arbitrary spectral cut compression and is independent of the stationary metric. Hence if for each fixed s>0

    lim_{M→∞} limsup_N k(M)/N=0,

then lim_{q↑1} liminf_N [V_R(1)−V_R(q)]≥0. This is only ONE-SIDED sign. For the full generator-coordinate diagonal P_0 the full shifted Abel trace is bounded by its central value B_full because the Fourier coefficients are Σ_i |U^m_ii|²≥0 (Poisson Fourier kernel). It dominates the nonstationary centered trace, including an explicit full scalar contribution (1−ρ)^−2. Thus for that trace estimate one may instead bound increments by |z−ρ|B_full and integrate min(1,δ|x|)/(1+x²), δ=εB_full/(Nr), giving C_s min(1,δ[1+log_+(1/δ)]). Existing native central trace bound O(N³/log N) only supplies thin strip ε=o(log N/N), not fixed-q bulk tightness. Removing stationary atom loses the all-coefficient positivity, so it cannot produce a new actual ns bulk estimate by subtraction.

## 4. Dimension-free microscopic gap rounding and exterior variant

The preceding sign recovery is stable even if the stationary atom is enlarged to ALL spectral gaps with circular phase distance ≤η/N. Let Q spectral atoms λ, D_λ=PΠ_λP≥0, Σ D_λ=I, so B=qI+εΣ f_z(λ)D_λ with f_z(λ)=(1−zλ)^−1. Move each phase along conjugation-symmetric arcs at speed at most η/N. For z on radius ρ,

    |∂_t f_z(λ_t)|≤ρ(η/N)/|1−zλ_t|²
      ≤[2ρη/(N(1−ρ²))] Re f_z(λ_t) ≤ C_s η Re f_z(λ_t).

Let S=Re B positive. By positivity and the trace norm triangle bound,

    ||S^-1/2 ∂B S^-1/2||_1
      ≤ C_s η Tr(S^-1 ε Σ Re f_z D_λ) ≤ C_s η r.

Since S^-1/2 B S^-1/2=I+iK with K Hermitian, ||S^1/2 B^-1 S^1/2||≤1. Thus |∂logdet B|≤C_s η r; the integrable signed kernel gives uniform tested error C_s η r/N, WITHOUT any Abel bound. Collapsing all |arg λ|≤η/N to 1 is real compatible and preserves the determinant form. The other eigenvalues unchanged. Apply §3 to the rounded model with only exterior T_{>η}. If weak rank tightness holds for every fixed η>0 on that exterior, first q↑1 and then η↓0 yields the same one-sided native tail sign. Arbitrarily large unresolved submicroscopic clusters no longer need to be suppressed by this criterion.

## 5. Boundaries, evidence and adverse model

This is not a two-sided tail identity or a proof of BGS. The true exterior microscopic projected Abel bulk estimate, damped q value, zero-contact component and exact frozen coefficient average are not yet established. The prior TRACE1970/1380/1978 controls and TRACE1389 generator-window uncertainty are insufficient.

Reported finite independent action-worker checks: 20 random unitary adjoint examples N=3,5,7,9; 400 frozen determinant comparisons (max error 5.36e−15), 800 coefficient sign comparisons, 400 incremental log checks, all PASS; centered and real conventions carry through the proof. Separate reconciliation analytic audit requested.

Adverse abstract actual-Ad construction (not the native BGS map): use a=41^{2n}, n odd, a finite-field nonsplit MUB clock U_A of projective period L=(41^n+1)/2 (odd divisible by 3), whose coordinate transition matrix is J_a/a at h not divisible by L. Take M=41, W=I+(e^{2πi/3}−1)J_M/M and a coordinate involution S_M swapping 20 disjoint pairs, fixing the last coordinate. H=(I−S_M)/2 commutes with W. On N=aM take U=U_A⊗W exp(iα H/N), α=2π/3. At h=kL the second coordinate Markov transition channels are 21 symmetric eigenvalues 1 and 20 antisymmetric cos(α kL/N); off multiples of L the first-factor-centered coordinate block vanishes. The two renewal functions are G_+=1/(1-z^L), G_-=(1−cos b z^L)/(1−2cos b z^L+z^{2L}), b=α L/N. For fixed q<1 the corresponding damped canonical contribution tends zero; undamped coefficient at m=kL is L in plus and L[2cos(kb)−(cos b)^k] in minus. Since k~N/L and (cos b)^k→1, the normalized canonical undamped limit is (1/41)∫w(t)[1+40 cos(α t)]dt<0. Scalar-first-factor channels contribute o(1) by rank phase bound. This violates exterior weak rank tightness and shows the sign premise cannot be removed by ordinary coordinate-Ad positivity, exact fixed-length rank-small returns and a one-step centered gap alone. Tiny generic exponentially small perturbations restore algebraic flags without changing this limit, subject to the same full-gap generic density and quantitative perturbation bounds used in prior finite-field controls. Audit this adverse construction separately before promotion; no actual native counterexample.

Independent reconciliation analytic PASS on §§1–4, including accretive branch factorization, exact sign for nonnormal J, discarded spectral block phase, atomwise periodic dyadic shells, 2/3 exponent and dimension-free weighted trace-log ultra-close rounding. Sharp positive adverse: Q=I on the contact space (diagonal U and centered diagonal P), D=I, H=0, T_ns=0 satisfies the exterior condition exactly. J=ε I gives frozen coefficients r(1−q^m), so for every fixed q<1 the tail tends ∫w=8/3, and the q↑1 limit of the absolute tail is not zero. Thus one-sided sign and not absolute UI is a real boundary. The root independent finite program replays 900 determinant comparisons, 2100 nonnegative coefficient checks, 4 scalar negative-tail controls; all PASS. The bounded Lean source EntropyPVMPoleFinite proves only the seven explicit rational kernels (threshold, accretive and lens algebra etc.); full analytic matrix theorems remain in these proofs. No nonstandard axioms.
