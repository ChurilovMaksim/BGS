# Large fixed microscopic Dyson heat relaxes every realizable unit-component-density rooted law to Sine2

**General theorem.** Let P be any stationary realizable weak common-origin law on locally finite point configurations on the line (multiplicities allowed). Assume its ergodic-component intensity is one almost surely. Let T_s P be the exact forward weak-law circular Dyson semigroup from TRACE2490 (normalized matrix Brownian time t=4π²s/N). Then
\[
                        T_s P\ \Longrightarrow\ \mathrm{Sine}_2
                        \qquad(s\to\infty).                          \tag{1}
\]
There are no initial second-count, spectral-ramp, counting rate, or mesoscopic-regularity hypotheses. In particular Sine2 is the unique invariant law for this weak common-origin heat semigroup among realizable laws of unit component intensity. The statement concerns the iterated dimension-first large fixed microscopic time, not claiming a joint-time assertion with arbitrary rate for the original raw arrays. It is not a proof of native unit intensity, native heat stationarity, or native BGS/J2.

The crucial independent input now available is TRACE2575, exact source universal_joint_mesoscopic_dyson_free_density_sine.md SHA 101599506b4739693f669566381084985c98be574b2d7296d31d7d49a32bd06d. That theorem gives full one-terminal weak local Sine mixture at the exact endogenous free density for any deterministic arrays at jointly diverging normalized microscopic age Nt→∞. We use its actual finite circular statement with a diagonal dimension choice and a new elementary free-density pin, rather than importing a long-time theorem for symmetric/pathwise line configurations or treating the endogenous density as automatically fixed.

## 1. Broad-density convergence at a single rooted point, no second UI

Write
\[
 c_H(x)=\frac{2H}{H^2+4\pi^2 x^2},\qquad X_H(\Xi)=\sum_{x\in\Xi}c_H(x),\quad H>0.
\]
The kernel has integral one. For P, E X_H=1, and
\[
                         E_P|X_H-1|\longrightarrow0
                         \qquad(H\to\infty).                       \tag{2}
\]
Indeed for unit spatial component intensity, symmetric interval count averages converge almost surely to one by the stationary ergodic theorem. Their means equal one; hence convergence also holds in L¹ by positivity and convergence of expectations. The Cauchy kernel, even and decreasing for positive x, is a positive mixture of those normalized interval kernels: write c_H(x)=∫_{r≥|x|}[-2r c'_H(r)](1/(2r))dr, the mixing measure being a probability. Its mass on every bounded r-range tends to zero as H→∞ by dilation of the kernel; the interval-average absolute deviations are at most two in mean. Dominated tail splitting proves (2). The same proof works with arbitrary stationary finite-intensity P and component density Λ, giving L¹ convergence to Λ; the unit premise here is used in the free-density pin below.

Let the raw realization be fixed deterministic N-dimensional spectra (prefer any odd N subsequence if working in the original repository), angular empirical probability μ_N, independent uniform angle θ, and common rooted processes P_N⇒P. If the available realization has only even dimensions, add one arbitrary eigenlabel at each dimension and unfold on the resulting odd circle of length N+1. Coupling with the same uniform angular origin, the added label hits any fixed compact window with probability O(1/N); the original coordinates are multiplied by (N+1)/N, which preserves the same weak rooted limit by compact test continuity and first-count tightness. Thus an odd realizing sequence is available, and semigroup realization-independence permits its use. If the realizing arrays are random, the same integrated arguments apply with their extra expectation. At height H/N the initial positive-real Herglotz quantity R_N(θ,H/N) from TRACE2575 satisfies exactly
\[
 R_N(\theta,H/N)= X_H(\Xi_{N,\theta})
\]
by periodization of the Cauchy kernel, where the N eigenangles are unfolded by N/(2π). For each FIXED H the right side converges in law to X_H(P). Truncate the field to a compact interval and then remove its discarded tail: by exact first intensity one its expectation is O_H(1/K) outside [-K,K] uniformly over every N, and the same holds for P. Endpoint truncations can be smooth. Both finite and limiting nonnegative variables have mean one. Hence convergence of expectations of |X_H−1| follows by first-moment uniform integrability at this single height (nonnegative distribution convergence with matching means). No second-count moment is asserted.

## 2. Two initial Poisson heights pin the exact endogenous free density in measure

For any N, normalized time t>0 and atomic angular probability μ_N, use the exact free boundary root of TRACE2575:
\[
 b_0(s)>0:\quad R_N(s,b_0(s))/b_0(s)=2/t,
\]
and b_0(s)=0 if no positive solution. Its boundary map Θ_0(s)=s+t J_N(s,b_0(s))/2 is a strictly increasing degree-one circle homeomorphism with global Lipschitz constant at most two (the positive-height regularized maps have 0<Θ'_y≤2, and converge uniformly to the boundary map as shown there). The target free density is d_N(Θ_0(s))=2b_0(s)/t, including its zero-height edges. Monotonicity of R_N(s,b)/b is strict for b>0 by the positive Poisson formula.

Fix 0<δ<1, put b_-=(1−δ)t/2 and b_+=(1+δ)t/2. If at a given source s,
\[
 |R_N(s,b_\pm)-1|<\delta/2,
\]
then R_N(s,b_-)>1−δ=2b_-/t and R_N(s,b_+)<1+δ=2b_+/t. Strict monotonicity and continuity of R_N(s,b)/b therefore imply existence of the positive root and b_-<b_0(s)<b_+. It follows that |d_N(Θ_0(s))−1|<δ. The target exceptional set is contained in the image of the failing source set under Θ_0, so its normalized circle measure is at most twice the source exceptional measure (global Lipschitz; the assertion remains true for measurable sets by outer measure). In particular
\[
 \operatorname{Leb}\{|d_N-1|\ge\delta\}
 \le \frac{4}{\delta}\left(E_s|R_N(s,b_-)-1|+E_s|R_N(s,b_+)-1|\right). \tag{3}
\]
This test only uses two fixed source heights at each chosen microscopic age; it does not demand an all-angle upper/lower Poisson estimate, a regular curved boundary, or simultaneous source equicontinuity.

## 3. Correct diagonal dimension choice, arbitrary sequence of ages

Take ANY sequence s_k→∞. We show T_{s_k}P⇒Sine2. Fix the realizing sequence P_N⇒P and choose a weak metric on local point-process laws, for example use the countable convergence-determining family of bounded compact Laplace tests on the vague space. By TRACE2490 each fixed s_k has convergence of genuine finite heated common-origin laws to T_{s_k}P as N→∞ along this realization.

For each k choose δ_k↓0 sufficiently slowly that
\[
 E_P|X_{2π²(1-\delta_k)s_k}-1|+
 E_P|X_{2π²(1+\delta_k)s_k}-1| = o(\delta_k).                         \tag{4}
\]
This is possible directly from (2): both widths are ≥π²s_k for δ≤1/2, so the supremum of the deviation over all H≥π²s_k tends to zero; take δ_k at least its square root, plus any positive slowly vanishing sequence, bounded ≤1/2 eventually. For the finite normalized time t_{k,N}=4π²s_k/N one has N b_\pm=2π²(1±δ_k)s_k, both FIXED as N→∞ for that given k. Choose N_k increasing along the realizing dimensions sufficiently large that t_k=t_{k,N_k}≤1; the weak metric between the actual heated law and T_{s_k}P is ≤1/k; and the total difference of the two finite initial E_s|R_N(s,b_\pm)-1| from the limiting counterparts in (4) is ≤δ_k/k. Such N_k exists by fixed-s forward continuity and fixed-height convergence in §1. We may choose t_k→0 by increasing N_k further, though not needed. Crucially N_k t_k=4π²s_k→∞. Combining (3) and (4) gives d_{N_k}→1 in measure on the target circle.

Apply TRACE2575 to this diagonal sequence of actual arrays and times t_k. Its integrated bounded Laplace comparison with Sine at density d_{N_k} has error tending to zero. Sine_d compact Laplace functionals are continuous at d=1 (dilation of the reference unit sine law; for positive compact continuous tests use conditional Campbell first moment and dominated convergence); they are bounded by one. Therefore the mixed free-density reference converges to ordinary Sine2 and the actual finite heat converges to Sine2. The chosen weak metric distance shows the same for T_{s_k}P. Since the sequence s_k→∞ was arbitrary, (1) follows.

For any invariant realizable P with this density condition, T_sP=P at every s, so (1) immediately yields P=Sine2. This uniqueness uses only the already verified **weak-law** semigroup, not identification with a particular labeled infinite SDE, a Gibbs uniqueness proof, or a uniqueness theorem for the rank-one bead chain. To use it for the small-angle rank-one route, one still needs to show that the candidate stationary law is actually stationary for this heat semigroup, not simply that it annihilates an unspecified generator subdomain. For the literal native map the missing physical premises include actual unit-component-density and positive microscopic heat stationarity or direct comparison; the theorem cannot be applied to assume those premises.

## 4. Attribution and exact dependencies

The finite circular Dyson determinantal mixture input is the project TRACE2575 with cited primary circular convolution kernel Kieburg–Li–Zhang–Forrester arXiv:2012.11993; the endogenous free multiplicative heat geometry is classical (Ping Zhong, arXiv:1211.3160). Forward weak continuity and exact time normalization are from TRACE2490 (root_gauge_forward_weak_continuity.md SHA74fa969c71094d1dd2d1bd4e91448b886a141c262baec18fc892ba59425b1e99). This theorem's new inference is to select a diagonal sequence preserving any chosen dimension-first microscopic heat ages, use unit component density to test precisely the two bounding boundary-root heights, and invoke the uniform true circular joint-time mixture result. It does not import the recently advertised long-time theorem from Assiotis–Li arXiv:2609.26386v1 (whose statement concerns symmetric initial configurations at power-law counts); no novelty claim over such other frameworks without an explicit comparison. No claim about native heat/pair uniform integrability, only full weak long-time relaxation of the realizable density-one limit law.
