# A positive bare static-exterior comb witness and exact native stationary-subtracted canonical nonvanishing

**Registry:** BGS-TRACE-1961. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Scope.** This is an actual structural phase-family statement on the literal tower, using the exact generator-diagonal Schur exterior, not a phase-mark ensemble or nearby comparison unitary. A quantitative lower bound at the **bare endpoint of its exact algebraic phase family** proves that the true stationary-subtracted signed static canonical sum at the nonzero algebraic literal coupling cannot be exactly zero. The bare lower bound does NOT transfer metrically to that coupling. It is an exact nonattainment/qualitative transcendence statement only; the true signed sum may tend to zero.

## 1. Literal phase family, rank and exact stationary multiplicities

Use N=41^n, exact algebraic Hermitian generator A_N, bare M_N, U_N(t)=exp(i t N A_N) M_N (t=τ=10^-80 literal). In the actual generator eigenbasis choose the scalar-centered diagonal interior of dimension d=N−1, and its exterior of dimension N²−N on the centered End Hilbert space. Both spaces admit algebraic orthonormal bases: choose algebraic orthonormal generator eigenvectors and ordinary algebraic Gram–Schmidt on centered diagonals. The blocks A_b,B_b,C_b,D_b of the bare adjoint Q_b=Ad M_N restricted to traceless End have algebraic entries. By the native generator-diagonal singular gap the interior A_b is strictly contractive for all large N. Its norm is phase independent because conjugation by the diagonal kick is the identity on the diagonal algebra. The exact actual static scattering identity ([native unconditional static scattering signed positive transfer](https://github.com/ChurilovMaksim/BGS/blob/main/mathematics/fixed-map/native_unconditional_static_scattering_signed_positive_transfer.md), section "Exact phase family of the static exterior") is
\[
 S_b=D_b+C_b(I-A_b)^{-1}B_b,\quad
 S_0(t)=\Omega(t)S_b,\quad
 \Omega(t)E_{ij}=e^{itN(a_i-a_j)}E_{ij}\ (i\ne j).             \tag{1}
\]
Here a_i are the literal real algebraic generator eigenvalues; S_b is algebraic, and S_0(t) is a unitary for real t. Thus after expanding a fixed finite power, Tr S_0(t)^m is a finite exponential polynomial with algebraic coefficients and real algebraic frequencies. At literal τ the exact simple native Floquet spectrum ensures stationary dimension N−1 for Q_τ on traceless End, hence for S_0(τ), because the Schur elimination at 1 gives the bijection y↦((I−A_b)^{-1}B_b y,y). At t=0 the same argument gives the bare centered-adjoint stationary multiplicity q_0 for S_b. This multiplicity is much larger and must not be subtracted instead of N−1 when forming the analytic family for the actual stationary subtraction.

The matrices W_b=I_d⊕S_b and Q_b are unitaries of the same (centered) dimension. Direct block factorization gives
\[
 Q_b-W_b
   =\binom{A_b-I}{C_b}\left(I\quad -(I-A_b)^{-1}B_b\right),
        \quad\operatorname{rank}(Q_b-W_b)\le d.               \tag{2}
\]
The same rank bound holds for every real t with actual blocks; only bare t=0 is used below.

### Sharp arc-rank bound

If two same-size unitaries differ by rank at most d, the discrepancy in counts on any single circular arc whose complement has nonempty interior, including singleton atoms and the open grid gaps below, is at most d. To see this choose a point outside the closed arc avoiding both spectra, and apply the same Cayley transform at that point. The transforms are Hermitian, and their difference has rank ≤d by the inverse-resolvent identity (the constant term cancels). For a Hermitian difference of rank r≤d let its positive and negative inertia numbers be p,q with p+q=r. The cumulative interval counts of the Hermitian pair differ by a quantity in [−p,q] (up to reversing sign): split the perturbation into its positive and negative parts, each changing a cumulative count by at most its rank by min-max/intersection. Thus the difference of cumulative discrepancies at any two endpoints has modulus at most p+q, giving the arc statement by monotonicity of the Cayley coordinate. Limits or offsets avoiding spectrum handle closed/open endpoints and singletons. This sharp d bound, rather than estimating two endpoints independently by 2d, is important for the bare witness.

## 2. Native bare arithmetic comb

The exact split-prime cat computation in TRACE1458 ([native joint kick bare phase stripe uncertainty](https://github.com/ChurilovMaksim/BGS/blob/main/mathematics/fixed-map/native_joint_kick_bare_phase_stripe_uncertainty.md), Bare arithmetic multiplicities) identifies bare M_N, up to scalar, with the cyclic dilation permutation, having at every depth s=1,…,n exactly eight cycles of length T_s=5·41^{s−1}, plus one fixed position. Thus its eigenvalues lie in the T-grid T=T_n=5N/41 with multiplicities r_λ. At a grid phase first appearing at depth s, r_λ=8(n−s+1)+1_{λ=1}. The bare adjoint Q_b has its entire spectrum on the same grid; its centered stationary multiplicity is
\[
 q_0=\sum_{\lambda}r_\lambda^2-1=\frac{42}{5}(N-1),\qquad
                   q_0/N\longrightarrow42/5.              \tag{3}
\]
For the exact identity, the sum of squared multiplicities counts ordered pairs of bare cycles with a common eigenvalue. Two cycles at depths s,t have gcd(T_s,T_t)=min(T_s,T_t) common roots, since the lengths are nested. The one fixed position contributes 16n+1 including its own diagonal pair; centering subtracts one. Thus q_0(n)=64∑_{s,t≤n}min(T_s,T_t)+16n. On adding the (n+1)-st depth, with the old N=41^n, we have T_{n+1}=5N and ∑_{s≤n}T_s=(N−1)/8, so q_0(n+1)−q_0(n)=64[5N+2(N−1)/8]+16=336N. At n=1, q_0=336; induction yields (3). For every other grid angle, its Q_b multiplicity q_l≤q_0+1 by Cauchy–Schwarz on the two shifted multiplicity lists; centering affects only the zero angle. Set δ=2π/T.

The stationary multiplicity of S_b is exactly q_0, by §1. At every nonzero grid atom it has count ≤q_0+1+d, and in every open gap between successive grid atoms it has count ≤d, by the sharp arc bound for W_b,Q_b (the I_d added block at zero belongs to none of these selected sets). No claim that S_b is periodic or that its whole spectrum lies on the grid is made.

## 3. Quantitative bare canonical witness

For the literal nonnegative piecewise quadratic compact clock test w(t)=16(1−4|t−3/2|)_+² let F_N(θ)=∑_{m≥1}w(m/N)e^{imθ}. Then F_N(0)/N→8/3, and |F_N(θ)|≤F_N(0). Also
\[
             |F_N(\theta)|\le
                    \frac{512}{N|1-e^{i\theta}|^2}.           \tag{4}
\]
Indeed the distributional second derivative of w has ordinary density 512 on the two half-intervals of combined length 1/2, plus one delta atom −256 at the center; total variation 512. The slopes vanish continuously at the two support endpoints. With mesh 1/N the sum of absolute second differences of the samples is at most 512/N by convolution with the triangle kernel of height 1/N and width 2/N (their translates sum to height 1/N), then twice discrete summation by parts gives (4).

The signed real canonical trace of S_b equals the sum of Re F_N over its eigenangles; it is real because S_b respects Hermitian adjunction, or one may take its real part in all estimates. For centered angular distance |θ|≥kδ, 1≤k≤(T−1)/2, the normalized kernel bound from (4) is
\[
 |F_N(\theta)|/N\le \frac{512}{4N^2\sin^2(\pi k/T)}
                 =:b_{k,N},\quad
 b_{k,N}\to\frac{3200}{1681\pi^2 k^2}.                       \tag{5}
\]
For all these k it is bounded by 32(5/41)²/k² using sin(πk/T)≥2k/T. Thus the limiting sum in k is justified by summable domination.

At each pair of nonzero grid atoms at angles ±kδ there are at most 2(q_0+1+d) S_b eigenangles counting multiplicity. For the central two open gaps between zero and ±δ there are at most 2d eigenangles, each with kernel real part at least −F_N(0). In all other open gaps with |θ|≥kδ up to the next grid point there are at most 2d eigenangles for each k (the gap at π can be split into two halves and counted twice, harmless). Therefore their entire potentially negative normalized score is bounded by
\[
 N^{-2}\left[2d F_N(0)+2(q_0+1+2d)N
                   \sum_{k=1}^{(T-1)/2} b_{k,N}\right].
\]
The stationary S_b contribution is exactly q_0 F_N(0), so after subtracting the stationarity dimension of the ACTUAL phase family, N−1, the bare normalized canonical polynomial
\[
 H_N(t)=N^{-2}\sum_m w(m/N)
                         [\operatorname{Tr} S_0(t)^m-(N-1)]
\]
satisfies
\[
 \begin{split}
 \liminf_{N\to\infty} H_N(0)
 &\ge (42/5-1)\cdot8/3 - 2\cdot8/3
      -2(42/5+2)\frac{3200}{1681\pi^2}\sum_{k\ge1} k^{-2}\\
 &=\frac{72}{5}-\frac{33280}{5043} > 7.7.                    \tag{6}
 \end{split}
\]
Here ∑ k^-2=π²/6 is only a convenient evaluation of the explicit elementary convergent bound; alternatively ∑k^-2≤2 and π²>9 also give a strictly positive lower bound. No numerical S_b diagonalization or approximate uncoupled phase model enters the inequality.

## 4. Consequence at the literal algebraic coupling, and strict limits

From (1), H_N(t) is a finite exponential polynomial with real algebraic frequencies and algebraic coefficients; the compact-clock weights w(m/N) and subtraction are rational. The qualitative evaluation lemma in the W6 signed-cross companion (EXT-POPESCU-2023 Theorem 3.2, primary [PDF](https://arxiv.org/pdf/2306.14352), v2) says that if H_N(τ) is algebraic then H_N(t) is constant and equals the exact bare value H_N(0). By (6), the true ACTUAL stationary-subtracted signed canonical static score therefore cannot be exactly zero for any sufficiently large N. More generally it cannot equal an algebraic number distinct from its exact bare polynomial value. If it tends to zero as demanded by the maintained static transfer (TRACE1450/1451), it is necessarily transcendental for all sufficiently large N. Equation (6) provides a quantitative witness at t=0 only; it gives no quantitative lower bound, no sign and no convergence conclusion for H_N(τ). The complete native signed canonical and full BGS remain open.

Dependencies: exact native static phase-family/Schur count ([native unconditional static scattering signed positive transfer](https://github.com/ChurilovMaksim/BGS/blob/main/mathematics/fixed-map/native_unconditional_static_scattering_signed_positive_transfer.md), TRACE1450/1451), bare multiplicity arithmetic TRACE1458, native simple spectrum, registered EXT-POPESCU-2023 Theorem 3.2. Rank arc argument, discrete variation and geometric series elementary, with separate finite control and narrow Lean constituents only.
