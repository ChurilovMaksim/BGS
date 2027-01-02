# Two exact limitations of optical positivity: regular clock strict gap and sparse surgery

Companion to 2650ced673ddc28e15b04c4c51632e260a3ca0c1e4854c8f6ea31d2f71656cb4 and 73e8547d (independent analytic PASS). These are abstract deterministic countermodels, not changes to the literal native map. They distinguish necessary derivative inequalities from actual optical stationarity, and bounded optical stationarity from an unbounded canonical high-clock energy without intensity UI.

## 1. The derivative sandwich does not force J=0, even in the large-N limit

Consider the exact regular N-clock, all N equally spaced distinct eigenphases. With co-radial radii r=e^-H/N and s=e^-h/N, 0<h<H, put R=r^N=e^-H and S=s^N=e^-h. The root-of-unity product gives
    F_(s,r)=(R/S)| (1−S z^N)/(1−R z^N) |²,
where z is the uniform origin phase (up to a fixed clock rotation). The mean marked fields over the equally weighted eigenlabels satisfy the exact scalar formula
    N^-1 Σ_i H_(r,i) = (1+R z^N)/(1−R z^N),
and correspondingly at s. This follows by the geometric series and the exact sum of roots of unity. Thus the LOWER Jensen production |mean Δ|²/Q_H is precisely the one-dimensional optical production at radii R,S and uniform phase z^N.

In dimension one a rank-one pulse merely rotates the sole eigenphase. Uniform origin invariance makes its origin-averaged generator exactly zero, for every pulse level (and hence its cot integral). Therefore, after origin averaging, the LOWER Jensen bound is exactly the required negative coherent drift:
    E_Theta F |mean Δ|²/Q_H = −(∂_h+∂_H)L/2.
The independent-label upper bound is at least this number. In particular every derivative/positivity sandwich inequality of §3 in 2650ced6 holds for the regular clock at every N.

Nevertheless the ACTUAL Haar production is strictly greater than this lower bound for N≥2. The Jensen difference is the exact nonnegative variance
    E_p [ |Σ_i p_i(Δ_i−c h_i)|² / (Σ_i p_i h_i) ],
    c=(mean Δ)/Q_H.
It is strictly positive because the Möbius map
    Δ_i/h_i = (r−s)(ζ_i−r)/[(1−r²)(1−sζ_i)]
is injective on distinct spectral phases. Hence the numerator is a nonzero affine function on the interior of the Dirichlet simplex (its mean is zero, but it does not vanish identically). The actual clock J_Haar>0 by the exact optical formula.

This gap remains bounded below at fixed h,H as N→∞. By clock periodicity restrict the uniform origin to one unfolded cell with microscopic angular t∈[0,2pi]. Two neighboring labels then have bounded offsets x=t and x−2pi (up to sign). Uniformly on this compact interval, the two weights h_i/N converge to strictly positive 2H/(H²+x²), and
    Δ_i/h_i → −(H−h)(H+i x)/[2H(h−i x)]
with distinct values at the two neighboring offsets, uniformly separated. The exact mean c is bounded by the above scalar radius identity. Therefore for
    c_i=(Δ_i−c h_i)/N,
the sum Σ|c_i|² is bounded below by a positive constant: the two selected c_i cannot both be small because their ratios differ and the two h_i/N are bounded below. It is also bounded above uniformly, because along the regular clock, real Poisson kernels h_i/N and difference kernels |Δ_i|/N are bounded by C/(1+x_i²) in principal unfolded distance x_i, and c is bounded.

Let E_i be independent mean-one exponentials, S'=N^-1ΣE_i, H_x=Σ E_i h_i/N, Y=Σ E_i c_i. Then EY=0 and E|Y|²=Σ|c_i|²≥c0. The fourth moment is bounded by a fixed constant times (Σ|c_i|²)², by expanding the centered independent variables (or elementary fourth-moment inequality). Hölder therefore gives E|Y|≥c1>0. Also E(S'H_x)=(1+1/N)Q_H is uniformly bounded, either by exponential moments or direct multiplication. Weighted Cauchy yields the actual Jensen gap
    E |Y|²/(S'H_x) ≥ (E|Y|)²/E(S'H_x) ≥ c2>0.
The clock F=(R/S)|...|² has a uniform positive lower bound at fixed h,H. Consequently J_Haar of the regular clock is bounded away from zero positively, although both necessary derivative sandwich inequalities continue to hold exactly. This proves these positive comparisons are not sufficient for stationarity, even asymptotically. The precise pair integral equality is the additional essential condition.

## 2. Sparse spectral surgery preserves every fixed damped optical generator

Let U_N and U'_N have orthonormal eigenbases labeled in common, with spectra differing in at most M_N=o(N) eigenangles. No proximity in operator norm or eigenvector relation is needed for this purely spectral Haar-port assertion. Couple the Haar weights by the SAME independent mean-one exponentials E_i, normalized by S=Σ E_i, so that p_i are identical for the two spectra. Use the same common uniform origin, same fixed positive ratio list, and a reference height/offset for gauge removal.

At fixed positive heights the real Poisson kernel of a single spectral label has origin integral one (before microscopic normalization), and its gauge-free relative imaginary field difference between two fixed microscopic probes has absolute origin integral bounded by a fixed constant. More explicitly the kernel Re H_w or Im(H_w−H_ref) as a function of angle is bounded by C N/(1+N² dist²) for fixed heights and offsets, hence has L1 norm O(1). Since E p_i=1/N, changing M labels gives finite-list expected absolute centered-field difference at most C M/N, even if their new locations coincide. This is the exact same-origin gauge-free comparison, not control of the uncentered Hilbert transform.

Likewise F0 of any fixed positive ratio list has
    log F0 = -sum_j ∫_(h_j)^(H_j) Q_(height,offset_j) dt
with Q the unmarked normalized positive Poisson density. Each moved label changes the origin-L1 norm by O(1/N), uniformly over these fixed integration heights. Thus E|log F0−log F0'|≤C M/N. Since log F0≤0, the exponential is 1-Lipschitz there and E|F0−F0'|→0. The centered marked fields are tight from their reference positive density of mean one.

By the compact clipped optical continuity in 73e8547d, the compact real-level simultaneous production integrals for the two spectra agree asymptotically after averaging the same coupled weights and their respective F0. To pass to the full generator use that source's UNIVERSAL Haar weighted estimate E F0 R_v²≤C: conditionally E R_v²≤2 Q0² and F0≤exp(-c Q0). This holds for BOTH spectra with a constant depending only on the fixed probes, including arbitrarily concentrated replacement eigenvalues. Hence both optical real-level tails are O(1/M_level), and the weighted linear drift clipping tails O(1/K). Let the clipping thresholds go to infinity after N. The full fixed positive-ratio generator difference tends to zero:
    J_Haar(F0;U_N)−J_Haar(F0;U'_N)→0.                         (1)
No count UI or absolute gauge enters. This comparison extends to arbitrary fixed finite lists of positive ratios, not just q=1; it uses only the exact optical compact/tail proof. Thus if a spectral sequence has all these damped generator stationarity balances, any o(N)-label surgery retains them. This is an exact obstruction to recovering rare unbounded moments solely from those balances.

## 3. Yet sparse surgery can change the canonical value by a divergent amount

For any base sequence with bounded original canonical
    V_N=N^-2 Σ_m w(m/N)|p_m|²=O(1),
choose an integer M_N with sqrt N≪M_N≪N. Select a uniform subset S of exactly M_N old labels. For each clock the trace of the removed labels R_m=Σ_(i∈S) z_i^m has exact sampling second moment
    E |R_m|² = M + [M(M−1)/(N(N−1))](|p_m|²−N)
               ≤ M + C (M/N)² |p_m|².
Thus E[N^-2Σ_m w |R_m|²]≤C M/N+C(M/N)² V_N=o(1). There is a deterministic subset with this bound. Replace these labels by M phases within N^-3 of a common angle, making all replacement phases distinct and avoiding the remaining old phases if desired. All positive canonical clocks are O(N); their added trace A_m equals M e^(im theta0)(1+O(N^-2)) in additive relative size, uniformly. Hence its positive energy is
    N^-2 Σ_m w |A_m|² ∼ (8/3) M²/N →∞.
By the reverse triangle inequality for the weighted l2 trace norm, the retained old trace and removed trace have bounded energy norm and cannot offset this diverging added norm. Consequently V_N(U'_N)∼(8/3)M²/N diverges.

Equations (1) and this surgery show in particular: IF a base spectral sequence satisfies all fixed damped optical generator stationarity balances and has bounded canonical energy (as the native target would), then there is a spectral comparator with those same asymptotic balances and divergent canonical energy. There is no need to assume existence of such a sequence to prove the implication. More simply any bounded-canonical base (e.g. a regular clock) and its surgery have asymptotically identical optical test values but wildly different canonical energies, even when those values are not zero. This demonstrates that these bounded damped generator observations cannot by themselves be inverted into a canonical second-moment bound. The rare modified-label contribution is exactly a possible loss of local intensity square integrability.

This does not contradict a general theorem identifying weak Sine₂ from full stationarity: weak laws and bounded damped probes need not determine the unbounded canonical diagnostic. Nor does it rule out an actual native UI theorem or other fixed-map estimate. Exact q1 pair-integral equality is equivalent to that q1 Haar generator zero, but the simpler inequalities are strictly insufficient by §1, and even all the fixed-positive-ratio stationarity equalities do not automatically control the original J2 without a non-robust intensity/phase estimate.
