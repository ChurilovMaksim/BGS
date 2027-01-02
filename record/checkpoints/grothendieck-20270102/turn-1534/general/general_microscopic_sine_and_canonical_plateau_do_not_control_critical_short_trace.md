# Exact cold microscopic universality and canonical plateau can coexist with an arbitrarily large logarithmic short-trace defect

**General adverse theorem, not a literal BGS counterexample.** On the same size tower N=41^n, for every integer d_N comparable to log N and every a_N->0 with a_N sqrt(N)->infty, there exist deterministic unitaries X_N such that:
- common-origin local weak law is Sine2, with local squared UI and canonical V_N->8/3;
- |Tr X_N^(d_N)|=(1/2+o(1))a_N N, in particular not o(sqrt N);
- for ALL 1<=m<d_N, the trace magnitude is smaller than every inverse polynomial in N (indeed a superpolynomial uniform remainder below).

This separates the genuinely missing actual critical-short-trace estimate in the physical half machinery from the ultimate unheated universality goal: it is not a necessary consequence even of the stronger square-integrable Sine2 limit. It does not show the actual literal BGS violates that estimate. It is not a license to discard a short-trace contribution in an exact signed formula without evaluating it.

## Construction and weak law
Write N=KM with K=41^floor(n/2), M=41^ceil(n/2). Choose deterministic templates of M points on a circle of circumference M whose single-uniform-origin laws approach Sine2 and have uniformly bounded fixed-window third count moments. Their existence is proved in the established Hilbert 3720f6c5, turn1220 audit/sharp_diverging_port_rank_for_full_cold_sine_and_canonical_replacement.md §2 (periodize and density-correct a generic stationary Sine2 realization). Repeat one template exactly K times around the length-N circle, obtaining phases theta_j. Common-origin local laws and count moments of this repeated multiset coincide exactly with the circled template at every N (periodized observation); hence they satisfy the stated limits. Its p_m=0 whenever K does not divide integer m by summing the K equally spaced angular phase copies. In particular p_d=p_{2d}=0 eventually.

Push each angle by the same orientation-preserving circle diffeomorphism
\[
  T(\theta)=\theta+(a_N/d_N)\sin(d_N\theta),
\]
with T'=1+a_N cos(d_N theta)>0 eventually. In unfolded coordinates T still has derivative in [1-a_N,1+a_N]. A uniform new origin pulled back to the old coordinate has density T'/N, at total variation <=a_N relative to uniform origin. In a bounded unfolded observation window, differences from the old recentered coordinates are <=a_N times old distance, uniformly in origin, by the mean-value theorem on the lifts. For compact continuous test functions the resulting integration error tends to zero in probability, using the modulus of continuity times counts in a fixed slightly enlarged window and the exact fixed-window first moment bound. Thus the vague local law is unchanged asymptotically. The new fixed window counts are bounded by old counts in an enlarged fixed window with origin density <=1+a_N, giving squared UI (indeed bounded cubes). The established local-square UI canonical packet transfer (Hilbert §3) yields V_N->8/3 also after T. No assumption of independence of the repeated cells is needed; the new law uses one uniform origin.

## Exact high trace and entire earlier prefix
At d=d_N, a=a_N, phased Taylor gives
\[
 p_d'=p_d+{a\over2}(p_{2d}-N)+E,\qquad |E|\le Na²/2,
\]
because e^(i d T(theta))=e^(id theta)e^(ia sin(d theta)) and i sin(v)=(e^(iv)-e^(-iv))/2. Thus p_d'=-aN/2+O(Na²), exactly as asserted.

For all m<d use the exponential Taylor expansion of exp(i (ma/d) sin(d theta)) through degree J=floor(K/(2d)), with uniform remainder <=e^a a^(J+1)/(J+1)!. Every polynomial term times e^(im theta) is a linear combination of modes m+jd, |j|<=J. None equals zero for m strictly between 0 and d; all absolute frequencies are <K for large N. The corresponding base trace vanishes exactly. Therefore
\[
 \max_{1\le m<d}|p_m'|\le Ne^a {a^{J+1}\over(J+1)!}=o(N^{-C})
\]
for every fixed C, since J grows like sqrt(N)/log N. The comparison retains the actual critical clock and earlier traces, not just fixed m. The later post-Heisenberg canonical band converges by the local pair UI theorem, notwithstanding this planted signed logarithmic-scale Bragg mode.

These are unitaries with explicit eigenphase construction, not the physical kicked-cat family. Consequently any proposed implication 'full microscopic Sine2 and even canonical pair convergence plus earlier vanishing traces imply actual o(sqrt N) critical trace' is false for deterministic spectra in general. A native short-trace proof, if needed to evaluate a true half-hinge identity, requires an independent physical input, or a mechanism retaining compensating terms rather than separately suppressing this short observable.
