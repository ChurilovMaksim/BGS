# Dimension-free correlated Wick product bound removes logarithmic losses from the native independent Lie covariance iteration

**Status.** Addendum to the independent Gaussian bracket noncollapse theorem 4e9cb479 and growing common-tangent construction bc4b3213. A finite Gaussian product estimate controls the coherent vector/matrix mean by row–column Cauchy, with no operator-norm moment or log N cost. This improves the true independent-bracket lower bound to c kappa_N²−C h, and the per-layer Ward/Hellinger/rank recurrence to K_N=C/kappa_N². The same genuine common tangent and conditional gap follow for an even deeper growing family, with m_N proportional to log N whenever the native dispersion constant is bounded away from zero. The result is a dimension-free rate improvement, not rank amplification beyond N or an actual lower bound on kappa_N independent of N.

## 1. Correlated Gaussian products, bounded second moments only

Take deterministic matrices A_i with uniform row and column variance bounds

    sum_i A_i* A_i <= V I,    sum_i A_i A_i* <= V I,

and deterministic compatible rectangular matrices T_i. Both Gaussian fields A=sum_i z_i A_i and T=sum_i z_i T_i use the **same** independent standard real coefficients. With the ordinary compatible Frobenius norm (or the same scalar-normalized Frobenius norm for all products), the exact real fourth moment identity gives

    E||A T||_F²
     = sum_ij ||A_i T_j||_F² + Re sum_ij <A_i T_j,A_j T_i>_F
         + ||sum_i A_i T_i||_F².

The first sum is at most V sum_j||T_j||_F² by the column variance; the middle sum is at most the first by scalar Cauchy and exchanging i,j. For the coherent mean form the block-row M=[A_1 ... A_d] and the block-column Tcol=[T_1;...;T_d]. Its squared Frobenius norm ||M Tcol||_F² is at most ||M||op² ||Tcol||_F² <= V sum_i||T_i||_F² by the row variance. Therefore

    E||A T||_F² <=3 V E||T||_F².                                      (1)

Similarly E||T A||_F²<=3 V E||T||_F² for opposite-compatible rectangular shapes, by adjoint. This is the exact estimate missing from the crude conditional Cauchy using Gaussian operator-norm fourth moments. It allows arbitrary deterministic linear correlations between A and T, provided they have this common Gaussian expansion (a Gaussian law with general joint real covariance is accommodated by a common coefficient representation). In particular all Hermitian Gaussian A with E A²<=V I meet both variance conditions. This bound does not require either Gaussian field to have independent matrix entries.

## 2. Sharper genuine native independent bracket noncollapse

Use the notation of 4e9cb479 §1. B has covariance trace one and S_Y<=C I, C is an independent copy, B_g=gBg* for fixed actual g. Let eps=E||[B,C]||²_(2,N), eps_g=E||[C,B_g]||²_(2,N), D_g=i[B,B_g], M_g=E_B D_g, and h_g the actual covariance square-root discrepancy. The independent square-root coupling still gives eps_g<=2eps+C h_g. Gaussian Wick still gives E||D_g−M_g||²<=2eps_g, exactly as (2) of 4e9cb479.

The Jacobi derivative of the same-leaf bracket contains products of B or B_g with [C,B] or [C,B_g]. Conditional on each realized independent C and on g, these fields are linear in the same Gaussian coefficients of B, and the A-factor B or B_g has both matrix variances bounded by C I. Thus (1) and the squared triangle give directly

    E_(B,C)||[C,D_g]||²_(2,N) <= C0 (eps+eps_g).

Jensen and the trace cyclicity argument of 4e9cb479 (4) now yield

    ||M_g||²_(2,N) <= C1 sqrt(eps+eps_g)

with no log N factor. Averaging the centered Wick variance and applying the actual uniform native Lie-dispersion lower kappa_N as before gives

    kappa_N <= C [eps+h+sqrt(eps+h)],
    hence eps>=c kappa_N²−C' h.                                       (2)

As before constants depend only on a fixed matrix variance bound and the fixed mixture weight of the true dispersion law, not on rank, base or covariance spectrum. This strengthens the actual subpower lower and removes the entire logarithmic loss. The separate exact symmetric-word bracket-energy transfer of 4e9cb479 remains valid with this improved lower bound. Consequently its genuine independently sampled seed-versus-long-prefix bracket covariance has mass >=c kappa_N² and power relative leakage into the same actual restart tangent. No independent physical-shore assumption is used.

## 3. Exact dimension-free independent Ward update and deeper growing covariance family

For independent Gaussian B,C of covariance Y and S_Y<=2I, the actual collective derivative obeys E J(B)^2<=C I on its physical four-slot Hilbert space, by the four-term squared triangle and the individual variance bound. Thus

    E||J(B)J(C)Psi||² <= C E||J(C)Psi||²,
    E||J(C)J(B)Psi||² <= C E||J(B)Psi||².

Use the exact Lie identity to conclude E||J(i[B,C])Psi||²<=C Tr(T Y) **without operator-norm moment estimates**. This is a quadratic covariance identity for the resulting bracket, so it transfers to any independent laws with the same covariances. The genuine independent broad refresh still costs at most C/W times the actual e² state deficit because the normalized bracket matrix variance is <=C I/W. Consequently all recurrences of bc4b3213 (7) hold with the sharper

    K_N = C_*/kappa_N² >= 4                                          (3)

for sufficiently large fixed C_* (absorbing true mixture weights and all preceding constants), provided h_i remains polynomially small. In particular E_(i+1)<=K_N(E_i+e²), h_(i+1)<=K_N h_i, ||Y_(i+1)||op<=K_N||Y_i||op; the near-flat refreshed matrix variance remains I+o(N^-9). Justification of these unchanged other recurrences is the positive bracket covariance Bessel bound, independent coupling Hellinger transfer and true broad refresh in bc4b3213 §§2–3. The normalization W_i now has the stronger genuine uniform lower c kappa_N² once h_i is polynomially small. No additional moment estimates on correlated repeatedly applied physical fields are required.

Keep the same actual prefix seed, E0<=N^-3/4+o, h0<=N^-1/4+o, and ||Y0||op<=N^-epsilon_*+o. Choose gamma as in the final restart, and d_*=min(epsilon_*/8,1/100). To keep the domination loss polynomially below the coarea capture error even when κ is constant, set

    m_N=max(0, floor(min(d_* log N/log K_N, (gamma/100) log N/log 2))−1).

Then m_N→∞ because log K_N=o(log N) by the true dispersion rate; K_N^(m_N+1)<=N^d_* and 2^(m_N+1)<=N^(gamma/100). If kappa_N is bounded away from zero, m_N>=c log N eventually, in contrast to the earlier log²-losing recurrence. If it decays at a subpower rate the same expression gives the corresponding growing depth. Induction as in bc4b3213 (8) gives the same polynomial Ward, Hellinger and covariance bounds for the whole family, with enough slack to validate (2) at every layer. The law and all scalar normalizations remain computed from actual covariance tests independently of any horizontal frame state.

Repeat the final Heisenberg-budget restart of bc4b3213 §4 on Y_(m_N+1) with auxiliary scale N^-3/20, restart alpha=N^-1+gamma, and beta=N^-gamma/8. All earlier rank, Ward, true-label and weighted generator bounds hold unchanged for the final seed and its selected common P. For every earlier layer and every refreshed bracket law, domination factor now at worst N^(gamma/100), rather than N^o; thus trace containment loss <=N^(-23gamma/200+o(1)), and relative infinitesimal-normalizer loss <=N^(-1/5+3gamma+gamma/100+o(1)). The raw pre-refresh laws differ in trace by a fixed much smaller power as in bc4b3213 §5; the same clipped-Casimir coupling transfers their generator control. By positive bilinear covariance order the worst cross-pair factor is 2^(2(m_N+1))<=N^(gamma/50), so the entire common-P independent cross-bracket leakage is <=N^(-21gamma/200+o(1)), uniformly over every layer pair. The improved same-layer lower (2) is still subpower, so relative leakage follows at this power for same-layer independent brackets. For arbitrary mixtures of the earlier layers, the scalar-orthogonal square-root Casimir witness of conditional-gap source 026a8f9c has generator bound N^(-7/10+gamma+gamma/100+o(1)); since gamma is an arbitrarily small fixed power, it retains the same conditional gap content with this explicit correction.

This completes a dimension-free refinement to the actual approximate Lie structural inverse. Neither bounded normalized matrix variance nor independent bracket noncollapse alone forces the next covariance's effective rank to increase. Establishing the actual mixed Casimir gap or a quantitative rounding theorem remains necessary; no unheated full universality is deduced.
