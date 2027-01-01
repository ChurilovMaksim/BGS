# Reversible fixed-seed diffusion: entropy controls two-sided logarithmic spectral alignment and earlier-seed Ward transport

**General tools for the remaining actual almost-Lie rounding.** Fixed-seed genuine/Brownian auxiliary covariance diffusion has only linear-time Ward cost (in contrast to the nonlinear self-driven flow). The following exact entropy alignment converts entropy increments into matching spectral bins between consecutive covariances. It does NOT itself give the near-Heisenberg self-bracket closure or endogenous exact-algebra approximation; an entropy-versus-time rate gap remains explicit below.

## 1. Relative entropy estimate for any reversible unital semigroup

On any finite Hilbert matrix space let mathsf T_t be a trace-preserving unital completely positive selfadjoint semigroup for ordinary HS inner product. The examples here are symmetric true conjugation Poisson generators and fixed covariance adjoint Brownian double-commutator generators, or their sum. For any density X put Z=mathsf T_{t/2} X, Y=mathsf T_t X. Then
                  D(X||Y)≤S(Z)−S(X)≤S(Y)−S(X).             (1)
For strictly positive densities, operator Jensen for logarithm gives log Y=log(mathsf T_{t/2} Z)≥mathsf T_{t/2}(log Z). Trace with X and selfadjointness yield Tr X log Y≥Tr Z log Z. Subtract Tr X log X to prove (1). For completeness the needed Jensen follows from the integral formula for log and operator convexity of inversion, applied to the unital CP Stinespring compression of Z+sI (or block Schur complement); unital CP and the resolvent identity apply on all s>0. For singular X replace by (1−ε)X+ε I/D; continuity of entropy and lower semicontinuity of relative entropy give the result, including support X⊂support Y as required. Entropy monotonicity of unital CP gives the second inequality.

Write eigenvalues λ_a of X, μ_b of Y with orthonormal eigenbases x_a,y_b. Relative entropy is Σ_ab λ_a |<x_a,y_b>|² log(λ_a/μ_b). Negative contributions have absolute sum ≤1/e, since λ log(μ/λ)≤μ/e and Σ_a overlap²=1. Thus
 Σ_ab λ_a |<x_a,y_b>|² |log λ_a−log μ_b| ≤ΔS+2/e,           (2)
where ΔS=S(Y)−S(X). Terms with zero λ have zero weight, positive-to-zero terms are absent by (1). Clipping logarithms above any fixed finite level only reduces the left side.

Consequently for a randomly shifted common log grid of width w, with X_j the unnormalized X spectral component and P_j^Y the corresponding Y spectral-bin projection,
 E_shift Σ_j Tr((I−P_j^Y) X_j) ≤ (ΔS+2/e)/w.                (3)
This is weighted actual cross-basis mismatch of X to Y, not a closeness assumption about eigenvectors. Note it is one-sided (weighted by X), so it alone does not bound Y mass outside the matched X ranges or their hard-projector distance.

## 2. Two-sided spectral mass matching under the actual diffusion's conjugation law

If mathsf T_t is a mixture of orthogonal/unitary conjugations (as are the fixed physical adjoint-coordinate semigroups here), let G be its random conjugating unitary on the coordinate Hilbert space. Define
 P_ab=E_G |<y_b,G x_a>|².
It is doubly stochastic and μ_b=Σ_a λ_a P_ab exactly, because Y=mathsf T_t X. Hence the nonnegative coupling λ_a P_ab has marginals λ and μ. Its expected log difference without absolute value is exactly
 Σ_ab λ_a P_ab log(λ_a/μ_b)=S(Y)−S(X),
by the marginal identity. Again the negative part ≤1/e. Thus
 E_shift E_G Σ_j Tr((I−P_j^Y) G X_j G*) ≤ (ΔS+2/e)/w.        (4)
Moreover the total variation (l¹) difference of the X- and Y-log-bin mass lists, for each fixed grid, is at most twice the mismatched coupling mass, directly by the two marginals. This is useful to select a heavy bin from both input and output simultaneously. It is not a statement that G can be taken to be identity or that the rotated seed remains a fixed seed of the unchanged diffusion.

## 3. Fixed-seed Brownian earlier-time transport on the coordinate sqrt covariance

Now take the Hermitian normalized-HS real matrix space h of physical N×N matrices. Let X be a fixed trace-one positive covariance with Casimir S1(X)=E_A A²≤C I for A drawn with its covariance. For B_A(Z)=i[A,Z] skew coordinate operator, freeze the linear auxiliary generator L_X=(1/2) E_A[B_A,[B_A,·]], add any symmetric actual physical adjoint Poisson generator M L_ν. This semigroup is reversible/unital and a convex mixture of physical adjoint-coordinate conjugations, e.g. via piecewise Brownian approximants. Write Y_t=mathsf T_t X and Q_s=mathsf T_s X. Let
 D_0(F)=E_X ||[B_A,F]||_F² + M E_ν ||u_g F u_g*−F||_F²
on coordinate operators F; for selfadjoint F this equals −2<F,(L_X+M L_ν)F> under the Frobenius metric. (The Poisson term uses symmetry.) At any t where entropy production is finite,
 D_0(sqrt Y_t)≤C' S'(Y_t)
by diagonal eigenbasis expansion and 4(sqrt λ−sqrt μ)²≤(λ−μ)(log λ−log μ). In particular for some t∈[T/2,T] it is ≤C ΔS_T/T where ΔS_T=S(Y_T)−S(X). No entropy gain beyond dimension log bound is assumed.

Choose independent A∼X and G from the true auxiliary conjugation law at earlier time s, so Ad_G A has covariance Q_s. For any real F, and u=Ad G, exact bracket covariance gives
 [B_{uA},F]=u[B_A,u* F u]u*.
Split u*Fu=F+E_u. The Casimir bound implies the superoperator estimate
 E_A ||[B_A,H]||_F² ≤ 16 C ||H||_F²
for every coordinate matrix H: both left and right terms are bounded using E B_A* B_A≤4C I, with ordinary Frobenius norm. Therefore
 E_{Q_s}||[B_D,F]||_F² ≤2 E_X||[B_A,F]||_F² +32 C E_G ||u* F u−F||_F².
For F=sqrt Y_t, selfadjoint semigroup and spectral theorem imply
 E_G||u* F u−F||_F²=2<F,(I−mathsf T_s)F>≤s D_0(F).
Hence
 E_{D∼Q_s}||[B_D,sqrt Y_t]||_F² ≤C(1+s)D_0(sqrt Y_t)
          ≤C'(1+s)ΔS_T/T                                    (5)
at the chosen time. This is faster than power when s≪T suitably. It is a stationarity test against the earlier evolved seed and does not presume it equals the final covariance.

## 4. Why this is relevant and the explicit remaining margin

The native initial rare curvature covariance and true frame Ward setup provide a tiny squared derivative defect, a trace-one Casimir-bounded covariance with rank top cap, and actual one-copy test laws. Fixed-seed long diffusion can preserve the Ward by a linear-time spectral estimate when the collective semigroup is symmetric; the underlying argument is in horizontal-index's fixed-seed Brownian packet. The entropy identity above says that after such a diffusion, logarithmic spectral bins of input/output can be matched on weighted *samples*, and (5) transfers very sharp stationarity from an initial seed to an earlier-time evolved seed. This suggests replacing the weaker nonlinear self-bracket flow by a succession of fixed-seed epochs and aligning their packets.

The missing quantitative step must not be hidden. Weighted log-bin matching across a width w costs roughly ΔS/w, while converting the same-bin hard eigenvalue comparison can cost exp(w). To absorb it in (5) one needs w smaller than log(T/s) by an adequate margin, or a more efficient weighted comparison that does not pay exp(w). Repeated fixed-seed epochs have total available log-time budget limited by the actual Ward exponent (<1 at existing calibrated rectangle scales), and total entropy gain bounded roughly (1+o(1))log N minus the initial rare-covariance entropy exponent. The latter is a very tiny positive exponent in the literal τ problem. The known growth exponent for near-critical curvature can exceed that entropy margin; do not assume the favorable inequality without proof. Alignment of a rotated seed in (4) also does not preserve exact coincidence with the current seed, and (5) does not compare the two covariances in positive order. Thus these are rigorous new general controls for a possible entropy budget attack, not a proof of actual self-Lie closure at a power, exact algebra support, Half or full universality.
