# Signed original window through 3^108 and its infinite shrinking-coupling arithmetic law

This note gives an independent estimate of the full signed statistic through its true spectral transport. Quantitative result: literal τ=10^-80, Q_N/W<−.43 for N=3^j, 100≤j≤106; <−.38 at j=107; <−.10 at j=108, using the public finite ternary atom replay. Coupling is held fixed and the whole signed original open window is retained; no fixed-pin limit follows. More generally, if N=3^j→∞ and |τ_N|N^{3/2}√log N→0, then Q_N converges to the full explicit bare weighted atom sum minus W, not just to a negative bound. This is a new passage for this unbounded squared-trace statistic; the stronger-scale previously established weak local point-process limit alone does not imply it.

## Inputs and sinc envelope

Bare M has simple spectrum on a rotated R=4N/3 clock. Indeed, summing K_k=|Tr M^k|² over one period gives RN by the [exact ternary order and kernel count](physical_ternary_post_heisenberg_negative_20261202.md). Orthogonality on the rotated clock therefore gives sum of squared grid multiplicities N, equal to their sum, so each occupied site is simple. The public convolution replay for w=(φ*φ)²/(4I⁴) and W=∫_1^2w gives the stronger majorant
    t² w(t)/W ≤ 8 sinc²(t−1),  1≤t≤2, sinc(x)=sin(πx)/(πx).
For 1≤t≤3/2 use published cell upper hi[i]·((i+1)/800)²/WL and lower sinc≥1−π²(t−1)²/6. For 3/2≤t≤2 the concavity of log φ on (−1,1) places its product maximum at t/2 for each admissible pair. Hence (φ*φ)(t)≤(2−t)exp(−32/7); using sinc(t−1)≥(2/π)(2−t) and t≤2 shows ratio ≤π² exp(−64/7)/∫(φ*φ)² <7.4. Every input can be rounded rationally, see companion replay. This pays both w and t²w.

For any finite complex signed atomic measure ν on the circle, put νhat(m)=∫e(mθ)dν(θ), e(s)=exp(2πis). The sinc majorant and elementary triangular Fourier transform give
    Σ_m sinc²(m/N−1) |νhat(m)|² ≤ N E_shift Σ_C |ν|(C)² .
Indeed the modulated kernel is N times e(Nd)(1−N||d||)_+; the triangular factor is the probability that two points belong to the same cell C of a uniform randomly translated N-bin partition, including the circular seam. Absolute values give the inequality. The sum is over all integer frequencies, so this bounds every partial positive subset after inserting its weight.

## Matching measured by the actual spectral overlaps

Use both eigenbases and coupling q_{ih}=|<u_i,v_h>|² with all row/column sums 1, total mass N. Let δ=θ_i−φ_h be shortest signed displacement of the physical phase θ relative to bare φ in turns, ℓ=|δ|. With probability q/N its chord power E|e(kδ)−1|² is exactly d_k²=||U^k−M^k||_{2,N}². This requires neither simple physical spectrum nor a bound for one selected eigenvector. The Fourier change is exactly the q-weighted sum of e(mθ_i)−e(mφ_h).

Split at short ℓ≤1/(2R). Put E_s²=N Σ_short q ℓ² and L=Σ_long q ℓ (mean unfolded long-pair cost). On short pairs |sin(πRδ)|≥2Rℓ, so E_s≤(N/R)d_R/4. On long pairs take J=floor(1/(2ℓ))≤R, J≥1/(4ℓ); for 1≤k≤J, sin²(πkδ)≥4k²ℓ². Therefore
    L ≤ (N/4) Σ_{k=1}^R d_k²/k² .
The linear error involving d_R occurs ONLY on the short branch and enters its Fourier amplitude linearly, not via a second square root from long counting.

During linear interpolation of all short pairs, each bin length 1/N receives weight ≤3: the starting clock lies in the enlarged interval of length 1/N+1/R, containing at most floor(R/N+1)+1=3 sites, and the total mass of a start is 1. Apply the sinc bound to the short derivative ν_s=Σ_short q δ δ_{φ+sδ}; Cauchy in each bin yields Σ_C |ν_s|(C)²≤3 Σ qℓ². Integration in s and the m-derivative factor 2πim show normalized weighted Fourier-change RSS for short pairs ≤2π√24 E_s.

For long pairs let k be their total mass; k≤2R L. Each start bin has long weight ≤2, hence Σ starting-bin weights²≤2k. For an end bin of length 1/N and mass K, winning distinct clock sites have capacity 1 each. For any b≥0 toral b-neighborhood of the bin has ≤1+R/N+2Rb starting sites (if it covers the circle the count still holds). Layer cake gives total cost in that bin ≥∫_0^∞(K−1−R/N−2Rb)_+db, but the sharper fractional indexing gives K²≤(1+2R/N)K+4R Σ_i q_i ℓ_i for integer K. For a fractional K this sharper formula also holds up to an additive term per K: see next paragraph. All costs attach to the pairs ending in this one cell, so summing the inequality over end cells is legitimate.

Detailed fractional argument: Order ALL bare starts by their distance to the chosen bin and write K=n+s, n=floor K, 0≤s<1. The j-th ordered distance, j starting at 1, is at least (j−1−R/N)/(2R), irrespective of when that bound is negative. The cheapest placement of mass K under unit capacities loads the first n sites and fraction s of the next. Hence 2R times the cost is ≥ n(n−1)/2+s n−(R/N)(n+s)=[K(K−1)+s(1−s)]/2−(R/N)K; the fractional correction has the favorable sign. Thus the same K² inequality holds exactly without additive bin constants even for K<1. Sum to bound Σ K²≤(1+2R/N)k+4RL.

Apply the same squared-sinc estimate separately to the long signed starting and ending measures, then triangle. With R/N=4/3, the normalized weighted Fourier-change RSS is bounded by
    sqrt8 (sqrt(16/3)+sqrt(136/9)) sqrt L .
Here 136/9=(11/3)(8/3)+16/3. With the short estimate:
    [Σ_{N<m<2N} w(m/N)|p_m(U)−p_m(M)|²/(N²W)]^{1/2}
    ≤ 2π√24·(3/16)d_R + √8(√(16/3)+√(136/9))√L .
Weak local convergence alone gives no such estimate, and no truncation of the number of phase points is made.

## Quantitative and asymptotic evaluation

Use the repository's already proved partial-time real chronological bound, mathematics/fixed-map/all_odd_one_spacing_void_20261130.md, sections “Spectral matching from partial-time overlaps” and “The first signed trace is exactly zero”; inputs established in prime_power_chronological_return_20261130.md:
    d_k²≤a²(k/R)+20ab(k/R)^{3/2}+(20/7)b²(k/R)² .
In that finite range H_R≤125, Σ_{k≤R} k^{-1/2}≤2√R. Thus
    d_R≤sqrt(a²+20ab+20b²/7);
    L≤(3/16)(125a²+40ab+20b²/7).
For p=3, using the full-interval (not just one-short-block) constants, the cited article and exact replay give a(109)<0.010753, b(109)<0.004684. The actual a scales with N^{3/2}; b is a constant times N³ sqrt(1+2j/3). Hence for 100≤j≤108 use arms .010753·3^{3(j−109)/2}, .004684·27^{j−109}. The dimension threshold j≥100 suffices since the independently tested unitary normal-form or previously tested finite Weyl estimates handle the lower exponents; alternatively check the published replay's assumptions if using this argument on small N. The full R>8192 threshold always holds at j≥100.

Excluding rounding, normalized RSS bounds at j=106,107,108 are respectively <.006963, .036525, .197561. With bare squared quantity ≤.558784+20/N in W units and open-window background ≥1−20/N, obtain the three assertions. For all lower exponents j≥8 use [the chronological Bessel certificate](physical_ternary_chronological_bessel_20261203.md); the smaller exponents retain its weaker stated numerical margins.

For unbounded ternary j at varying τ_N use same inequalities with H_R=O(log N), a=O(|τ_N|N^{3/2}), b=O(τ_N²N³√log N). The stated condition gives d_R→0,L→0; the normalized physical window and its bare window therefore have the same limit. Bare atoms t_{k,d}=4k/3^d, 3^d/4<k<3^d/2, 3∤k, weights 9^{1-d}, all d≥1; sum is absolutely summable by comparison to Σ3^{-d}. Thus
    lim Q_N = Σ_{d≥1}9^{1-d} Σ_k w(4k/3^d) − W .
The published conservative bound puts the normalized limit between −.4840 and −.4412. This does not imply anything about the limiting sign at literal fixed τ. Effective finite results concern the original unbounded post-Heisenberg scalar, not an earlier bounded void or local encounter count.


[Exact rational replay](../../computations/verification/heis_physical_fractional_transport_replay_20261203.py).
