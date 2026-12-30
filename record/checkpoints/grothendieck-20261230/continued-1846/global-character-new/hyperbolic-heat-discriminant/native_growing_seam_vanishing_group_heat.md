# Actual divergent signed Heisenberg seam under vanishing ordinary-group heat: common-time mixtures and pressure-localized whole complement

**Native scope and result.** For the untouched actual all-odd fixed BGS operator U_N and the established almost-power-full level-one dimension echo sets, a diverging NEGATIVE complete signed sum of heated trace second moments minus the CUE reference is localized to a growing but sublinear band about clock N. Crucially this survives a mixture of the SAME ordinary-group Brownian time for all clocks. The heat time tends to zero, but microscopic heat time still tends to infinity, and the band shrinks relatively around the Heisenberg seam (not the canonical compact macroscopic frequency band). No claim of fixed microscopic Sine₂ failure, native J₂ limit, or intersection with the tower 41^n is made.

## 1. Inputs and exact signed conclusion

Use normalized group Brownian E B_t=e^{-t/2}I and p_d=Tr U_N^d. TRACE113 (unchanged actual all-odd map) gives constants C,1<a_*<√λ, λ=3+2√2, with |p_d|≤C a_*^d for every d≥1 and every sufficiently large odd N. Write q=log a_*>0. Also use `native_unmarked_level_one_echo_escape_many_dimensions.md`, Eq. (8), for a fixed multiple D of 8 and 0<β<1. Set

 M=M_N=floor(β log log N/(2 log λ)).

On its explicitly defined actual dimension-only set E=E_{D,β}, for all M<m<2M,

 p_m=R^m e(mω)+o(1), uniformly, with a fixed R>1+38·10^-80.

The set has at least B exp(−C(log B)^β) integers in [√B,B] for all sufficiently large B, and consists of odd dimensions. In particular M→∞ there. The two inputs together imply R≤a_*: apply the pressure bound to m=2M−1 and take mth roots along E. No numerical size of the pressure gap is assumed.

Fix 0<κ≤2. Write

 b_N=R^{-κM}, η_N=(log log N)^(-1/2),
 W_N=ceil(N exp[−(1−η_N)b_N log N/q]), δ_N=W_N/N.

Then b_N→0, b_N log N≫loglog N, W_N→∞ and δ_N→0. Indeed b_N is within fixed positive factors of (log N)^(-α), α=κβ log R/(2 log λ)<1/2 by R≤a_*<√λ and κ≤2. The seam has relative width exp[−(1−o(1)) b_N log N/q], with the harmless ceiling negligible. Let

 H_N(b)= Σ_{p≥1,|p−N|≤W_N} [E|Tr(B_{2b} U_N)^p|²−min(p,N)],
 A_N=(1/b_N) ∫_{b_N}^{2b_N} H_N(b) db.

For each b this uses ONE ordinary group time 2b across the entire clock sum; the integral is the uniform mixture of those times. The theorem is

 A_N ≤ (1+o(1))/(8 b_N²) − (1−o(1)) R^{4M−2}, N∈E.           (1)

In particular for κ=2, limsup along E of b_N² A_N ≤1/8−R^-2<0, and A_N→−∞. Here R^-2>1/λ>1/8. For 0<κ<2 the stronger b_N² A_N→−∞ follows. The normalization b_N² measures the anomaly against the natural radial Poisson energy scale 1/(4b_N²). The guaranteed divergence is not claimed of the ordinary canonical N^-2 normalized pair energy or the relative total Haar seam value (of order N W_N); the bound alone does not give a nonzero limiting ratio at those scales.

## 2. Complete finite identity at a common radial height

From the complete moving Blaschke heat identity (prior verified), for height h>0 and any p≥1,

 D_p(h)= E|Tr(B_{2h/p} U_N)^p|²−min(p,N)
       = |β_p(h)|²/(4 sinh²(h/N)) − T_p(h),
 T_p(h)= Σ_{k>p}(k−p)|β_k(h)|²−(N−p)_+ .                     (2)

Here β_k(h) are Taylor coefficients of the ordinary finite degree-N inner Blaschke. Exact mass and mean are Σ|β_k|²=1 and Σ k|β_k|²=N. Thus each T_p(h)≥0: for p≥N this is the upper stop-loss directly, and for p<N it equals Σ_{k<p}(p−k)|β_k|² by mass/mean. Repeated eigenangles cause no issue. Moreover, at h=N b with b>0,

 Σ_{p≥1} T_p(Nb) = [Σ k² |β_k(Nb)|²−N²]/2
                  = Σ_{d≥1} e^{-2bd}|p_d|².                   (3)

The first identity is the exact sum of triangular stop-losses. The second follows from Parseval on the logarithmic angular derivative of the inner function, which is a sum of Poisson kernels with Fourier coefficients e^{-b|d|}p_d (up to conjugation/sign convention) and constant N. Since the inner modulus is one, its derivative has the same L² norm. For finite N,b these series converge absolutely, even repeated roots. This is the complete, not truncated, character/inner sum; the matched universal reference has already been subtracted in (2).

## 3. Native annulus pressure and a strongly localized complete stop-loss

For each u>0 write the inner B_{Nu}(z) divided by a fixed unit phase and z^N. Self-inversivity identifies this Laurent function on e^{-u}<|z|<e^u exactly as

 C_{N,u}(z)=exp[Σ_{d≥1} e^{-ud} (p_d z^d−overline(p_d)z^{-d})/d].

This follows by expanding the two logarithms of ∏(1−e^{-u}λ_j z) and ∏(1−e^{-u}overline(λ_j)/z) in their convergent annulus; no branch issue since each factor is inside its radius. Its Laurent coefficient at offset k is β_{N+k}(Nu) up to unit phase, with coefficients zero if N+k<0.

Take ε_N=η_N b_N/4. The estimates below apply uniformly for u∈[(1−δ_N)b_N,2(1+δ_N)b_N], which for large N lies inside (ε_N,3b_N). Let c=u−ε_N>0. For sufficiently large N, c<q/2 and c≥(1−δ_N−η_N/4)b_N≥b_N/2. For z on the annulus e^{-ε_N}≤|z|≤e^{ε_N}, use native pressure and unitarity to bound

 log |C_{N,u}(z)| ≤ 2 Σ_{d≥1} e^{-cd} min(C e^{qd},N)/d.

Take L=floor(log N/q). The short part, dropping 1/d≤1 and summing the reversed geometric series with ratio e^{-(q−c)}≤e^{-q/2}, is at most C_q e^{(q−c)L}≤C_q N e^{-cL}. The long part, dropping 1/d and summing e^{-cd}, is at most C N c^-1 e^{-cL}. The two give the uniform bound

 log sup |C_{N,u}| ≤ C_q N b_N^-1 exp[−(1−δ_N−η_N/4)b_N log N/q].       (4)

The floor causes only a bounded factor e^c. This holds regardless of source gaps. In particular its ratio to ε_N W_N tends to zero. To see directly, δ_N/η_N→0, and by the formula for W_N this ratio is bounded by

 C η_N^-1 b_N^-2 exp[−(3η_N/4−δ_N)b_N log N/q] →0,

since η_N b_N log N≫log(1/b_N)+log(1/η_N). All constants are fixed by the native pressure input, not by N or on/off the echo set. Cauchy on the two annulus boundaries yields for |k|≥W_N and N sufficiently large

 |β_{N+k}(Nu)| ≤ exp(o(ε_N W_N)−ε_N|k|) ≤ exp(−ε_N |k|/2).      (5)

Uniformly u in the enlarged interval, the full omitted stop-loss over p outside the seam tends to zero. Indeed use the upper tail expression from (2) for p>N+W_N and the lower version for p<N−W_N. Summing both over these p bounds the omitted sum by

 Σ_{|k|>W_N} (|k|+1)^2 |β_{N+k}(Nu)|²
   ≤ Σ_{|k|>W_N} (|k|+1)^2 e^{-ε_N |k|} = o(1).               (6)

For example split e^{-ε_N|k|} as e^{-ε_N W_N/2}e^{-ε_N|k|/2}, giving C ε_N^-3 e^{-ε_N W_N/2}→0; negative k below −N is zero. The omitted positive diagonal sum is similarly ≤C b_N^-2 ε_N^-1 e^{-ε_N W_N/2}=o(1). The uniform annular estimates do not require EPSILON_N-independent analyticity or a pointwise moving-index comparison. They show full hyperbolic-height signed error is localized quantitatively to the stated seam.

## 4. Common-time mixture: exact change of variables, not a moving-parameter pointwise inference

In H_N(b) the ordinary time is 2b. Formula (2) therefore uses height h=bp, i.e. the radial parameter u=bp/N. For p in the seam, p/N∈[1−δ_N,1+δ_N]. Change variables separately in each term, db=(N/p) du. For the positive diagonal part of A_N, enlarge all transformed integration intervals to J^+=[(1−δ_N)b_N,2(1+δ_N)b_N], bound Jacobian by (1−δ_N)^-1, and sum using Parseval. The result is

 A_N^+ ≤ [b_N(1−δ_N)]^-1 ∫_{J^+} (4 sinh² u)^-1 du
        = (1+o(1))/(8 b_N²).                                (7)

Indeed sinh u=u(1+O(b_N²)) uniformly there, and the integration endpoints differ from b_N,2b_N by relative o(1); integration of u^-2 gives 1/(2b_N)(1+o(1)). This controls the positive moving-index diagonal only in the common-time mixture, not at every particular time.

For the negative stop-loss part A_N^- use positivity of every T_p, restrict all transformed intervals to the common interior J^-=[(1+δ_N)b_N,2(1−δ_N)b_N], and bound the Jacobian below by (1+δ_N)^-1. Equations (3),(6) give

 A_N^- ≥ [b_N(1+δ_N)]^-1 ∫_{J^-} [Σ_{d≥1} e^{-2ud}|p_d|²−o(1)]du.   (8)

The omitted o(1) uniform in u is an absolute error. On E take d=2M−1, which lies strictly in (M,2M) for M≥2. The actual echo above gives |p_d|²=(1+o(1))R^{4M−2}; uniformly in u∈J^-, exp(−2ud)=1+o(1), because b_N M→0. The inner sum in (8) is nonnegative, so retain just this term. The interval length is b_N(1−3δ_N). Hence

 A_N^- ≥ (1−o(1))R^{4M−2}.                                  (9)

Since A_N=A_N^+−A_N^-, inequalities (7),(9) prove (1). All estimates keep the actual traces intact. The proof does not compare the variance-corrected static Gaussian to this varying slow heat scale, does not truncate native W6 calendars, and invokes no microscopic noise removal at times diverging with N. Both the exact complete heat identity and native pressure are essential: the former transfers the physical logarithmic-clock enhancement into the total stop-loss at common height, and the latter confines the signed effect to a sublinear Heisenberg seam. Time mixing then legitimately removes the clock-dependent hyperbolic timing by one-sided variable changes, a conclusion unavailable from a large moving diagonal derivative bound.

## 5. Precise limit and barrier toward fixed microscopic time

The ordinary group time t=2b is in [2R^{-κM},4R^{-κM}] and tends to zero on all these sequences. Unfolded microtime tN/(4π²)= bN/(2π²) tends to infinity. Even the shortest time guaranteed by the sign estimate (κ=2) remains inverse polylogarithmic in group time, and the pressure-annulus tail requires b_N log N≫log(1/b_N) for this method. At fixed microscopic time the radial exponent u≈1/N, where native trace cap a_*^d is useful only at logarithmic clocks and the annulus majorant (4) is no longer small relative to ε_N W_N for any sublinear W_N. The mechanism also localizes about p=N, while the canonical weight is supported strictly above it on [5N/4,7N/4]. Formally extrapolating either the localization or sign to that band is invalid.

Inequality (1) is a true divergent negative **unnormalized complete signed seam aggregate**, with the nonvanishing comparison on the explicitly stated radial scale b_N²; it does not lower-bound normalized free-energy or canonical pair discrepancies at scales N^-2 or (NW_N)^-1. The same actual heat mixture does have local Sine₂ and every fixed bounded-window count-power UI by the existing slow relaxation theorem FLOW014, independent of the seam estimate: apply U1–U4 directly to uncentered U_N with κ_N=0, J_N=floor(c log N), d_N=C N^-1/40 (as the direct application in `microscopic_noise_removal.md`). Keep g_N=4 log J_N/J_N. Since b_N≫loglog N/log N, all t∈[2b_N,4b_N] satisfy 8g_N≤t≤1 eventually. The U2 error is decreasing in t (with fixed d_N,J_N,κ_N=0), U3 is fixed and v_N/t decreases, and Nt increases. All estimates thus hold uniformly from the previously verified threshold 8g_N onward on this interval. In particular U23 gives uniform convergence and boundedness of the local rescaled determinantal kernel on each fixed observation window. By Hadamard, each fixed factorial count moment is uniformly bounded (and converges by uniform kernel convergence); taking the next integer moment yields UI for every fixed power, also after mixing the times. The known repeated-start extension uses the same uniform estimates, so no simplicity assumption is needed. Consequently the divergent negative high-clock seam correction here coexists at the very SAME noisy time mixture with verified weak local Sine₂ and all fixed-window count UI. It is not a failure of fixed-window local spectral universality. The remaining native fixed-microtime compact-band cancellation is open.
