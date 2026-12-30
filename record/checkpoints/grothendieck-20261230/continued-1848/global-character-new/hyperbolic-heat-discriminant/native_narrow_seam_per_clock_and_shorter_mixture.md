# Actual narrow Heisenberg seam: divergent deficit per clock after common vanishing ordinary-group heat

**Native scope.** The unchanged all-odd fixed BGS operator U_N, on the previously proved almost-power-full level-one dimension echo sets. New simple phase-derivative inequality controls every clock in a polylogarithmic-width Heisenberg seam, and a shorter common-time mixture controls the average per clock in the same kind of seam. Unlike the preceding whole hyperbolic-height seam localization theorem, no annular pressure tail estimate or moving-radial derivative stability is needed for this negative narrow-band result. Times have diverging unfolded microtime; frequency band is near N, not canonical [5N/4,7N/4]. No statement of initial or fixed-microtime Sine₂ failure, J₂, or tower intersection is made.

## 1. Exact Fourier-to-stop-loss inequality for an arbitrary spectrum

Use normalized circular Brownian E B_t=e^{-t/2}I and p_d=Tr U^d. The independently audited complete moving-Blaschke character identity gives, for p≥1 at ordinary normalized time 2b>0, with radial parameter u=bp/N,

 D_p(b):=E|Tr(B_{2b}U)^p|²−min(p,N)
       = |β_p(Nu)|²/(4 sinh² u)−T_p(Nu),                     (1)
 T_p(h)=Σ_{j>p}(j−p)|β_j(h)|²−(N−p)_+.

Here β_j(h) are Taylor coefficients of the ordinary degree-N inner Blaschke B_h. They have exact mass 1 and degree mean N. At any u>0, on the circle write

 C(z)=B_{Nu}(z)/(unit-phase z^N)
     =exp[Σ_{d≥1}e^{-ud}(p_d z^d−overline(p_d)z^{-d})/d]
     =Σ_{k∈Z} c_k z^k,

so |c_k|=|β_{N+k}(Nu)| (zero if N+k<0). Laurent series and all derivatives converge absolutely on the unit circle at fixed finite N,u because the source factor poles are strictly separated from it. Let K be the centered degree variable with probability |c_k|² on k∈Z. Then E K=0, E|K| finite.

Use the angular coordinate θ in **radians**, z=e^{iθ}; the Fourier basis is e^{imθ} under measure dθ/(2π). Differentiating the exponential shows that (1/i)(dC/dθ) overline(C) has Fourier coefficient e^{-um}p_m at each positive m. The equality uses |C|=1. Expanding absolutely convergent Laurent series independently gives the same coefficient Σ_k k c_k overline(c_{k-m}), with NO extra 2π factor in this radian convention. Hence

 e^{-um}|p_m| ≤ Σ_k |k| |c_k||c_{k-m}|
             ≤ (1/2)Σ_k |k|(|c_k|²+|c_{k-m}|²)
             ≤ E|K|+m/2,                                    (2)

by 2xy≤x²+y² and |j+m|≤|j|+m. This is a global inequality on the actual inner-function phase, not a local truncation of secular coefficients. It holds with repeated eigenangles too.

By mean zero, T_N(Nu)=E K_+=E K_-=E|K|/2. For p=N+k≥N, T_p(Nu)=E(K−k)_+. For p<N it is E(k−K)_+ by exact mass/mean. Each of these tail functions differs from its value at k=0 by at most |k|, by elementary 1-Lipschitz continuity of x_+. Combining with (2) gives the desired general estimate

 T_{N+k}(Nu) ≥ (e^{-um}|p_m|)/2−m/4−|k|,      N+k≥1.         (3)

No approximation, minimum spacing, local-count hypothesis or random-source model is involved.

## 2. Actual inputs and a narrow per-clock deficit at every common time

As in the companion seam paper, fix 0<β<1 and a multiple D of 8. The actual level-one echo theorem `native_unmarked_level_one_echo_escape_many_dimensions.md` gives a dimension-only set E=E_{D,β}, containing at least B exp(−C(log B)^β) integers in [√B,B] for all sufficiently large B, on which for M=M_N=floor(β log log N/(2 log λ)), λ=3+2√2,

 p_m=R^m e(mω)+o(1), uniformly M<m<2M,
 R>1+38·10^-80.

Actual TRACE113 cap |p_m|≤C a_*^m, a_*<√λ, implies R≤a_* by taking m=2M−1 and mth roots along E. Thus 1<R<√λ<3 and R^M→∞, however ineffective its onset. Put A=R^{2M−1} and m=2M−1, so |p_m|=(1+o(1))A on E. We have A=N^{o(1)} and A/M→∞. All errors below are along this same literal dimension set.

First take b_N=2R^{-M}, L=floor(A/8) and every p=N+k with |k|≤L. For every b∈[b_N,2b_N], u=bp/N=b(1+k/N)=(1+o(1))b uniformly, and um=o(1). Therefore (3) gives

 T_{N+k}(Nu) ≥ (3/8−o(1)) A.

The positive diagonal in (1) is at most (4 sinh² u)^-1≤(1+o(1))R^{2M}/16 by exact mass ≤1 and u≥(1−o(1))2R^-M. Thus uniformly in EVERY indicated common time and EVERY clock in this growing narrow seam,

 E|Tr(B_{2b} U_N)^p|²−min(p,N)
      ≤ −[3/(8R)−1/16−o(1)] R^{2M}.                         (4)

The bracket is bounded below by a strictly positive absolute constant for large N, since R<3 gives 3/(8R)>1/8>1/16. This is a genuine per-clock diverging negative absolute CUE correction; the average divided by number 2L+1 of these clocks diverges negatively too. The band width ≍ R^{2M} is polylogarithmic in N (exponent β log R/log λ<1/2), not the large sublinear band of whole-pressure localization. No pointwise comparison of the moving-height coefficients at a fixed common height is used.

## 3. Shorter common-time mixture, still divergent per-clock average

Now choose b_N=2R^{-2M} and L=floor(A/2). At every common b∈[b_N,2b_N] and p=N+k, |k|≤L, the same uniform um=o(1) proves

 T_{N+k}(Nu) ≥ A/2−|k|−o(A),

and exact positivity of T is not needed to sum this lower bound. On this band the sum of |k| is L(L+1), hence

 Σ_{|k|≤L} T_{N+k}(Nu) ≥ (2L+1)A/2−L(L+1)−o(A)(2L+1)
                          = (1/4−o(1)) A².                 (5)

For the positive diagonal, average b uniformly over the common time band. With δ=L/N=o(1), change u=bp/N separately in each term; db=(N/p)du. The transformed intervals are enclosed in [(1−δ)b_N,2(1+δ)b_N]. Bound Jacobian by (1−δ)^-1 and use the exact mass Σ_p|β_p(Nu)|²=1 at each _common_ u. This gives

 (1/b_N)∫_{b_N}^{2b_N} Σ_{|p−N|≤L}|β_p(bp)|²/(4 sinh²(bp/N)) db
   ≤ [b_N(1−δ)]^-1 ∫_{(1−δ)b_N}^{2(1+δ)b_N} (4 sinh²u)^-1 du
   = (1+o(1))/(8b_N²) = (1+o(1))R^{4M}/32.                 (6)

There is no assertion of a pointwise positive diagonal bound independent of number of clocks; the time average and change of variables are essential. Combining (1),(5),(6), the actual complete signed narrow seam satisfies

 A_N := (1/b_N)∫_{b_N}^{2b_N} Σ_{p=N−L}^{N+L} D_p(b) db
       ≤ −[1/(4R²)−1/32−o(1)] R^{4M}.                      (7)

The bracket is strictly positive uniformly because R²<λ<8 (so 1/(4λ)>1/32). Dividing by 2L+1=(1+o(1))R^{2M−1} still gives a negative divergence of order at least R^{2M}. In particular there is a fixed c>0 so this actual common-time mixture and clock average is ≤−c R^{2M} for all sufficiently large N∈E. The raw sum has negative divergence at least order R^{4M}, and the natural radial-reference normalization b_N² times raw sum is bounded above by a strictly negative constant. This improves the preceding growing whole-pressure-seam theorem in the width and in the per-clock normalization. The pressure-localization result remains useful for the separate complete hyperbolic sum across all other clocks, but is unnecessary for (7).

## 4. Same-time local Sine₂ and meaning of the anomaly

Both time ranges have ordinary group t=2b→0, yet corresponding microtime tN/(4π²)=bN/(2π²)→∞. In fact b_N at the shortest range is a fixed constant times a power of log N with exponent −β log R/log λ >−1/2. It exceeds the verified slow threshold 8g_N with g_N=4 log J_N/J_N and J_N=floor(c log N), up to constants eventually. The actual uncentered U_N satisfies FLOW014 U1–U4 with κ_N=0,d_N=C N^-1/40 (direct application in `microscopic_noise_removal.md`). Keep its g_N; the general U2 error decreases in t≥8g_N, U3 is fixed and v_N/t decreases, and Nt increases. For these t≤1 uniformly, U23 bounded local kernel and convergence to sine apply at each common time, also after mixing the second time range. By Hadamard, every fixed factorial count moment is uniformly bounded and converges on fixed windows; the next higher moment yields UI for every fixed count power. The existing repeated-start extension uses the same uniform estimates.

Thus (4) and (7) coexist at the same actual time ranges with verified local Sine₂ and every fixed-window count UI. The signed anomaly survives averaging by the **number of seam clocks**, and the per-clock absolute second-moment deficit diverges. It is not asserted to remain nonzero after standard division by N (relative to min(p,N)), nor after the canonical N^-2 clock weighting; the quantitative bound guaranteed here is polylogarithmic in N, whereas those normalizations involve powers of N. The clocks p=N+O(R^{2M}) are also far outside the canonical weight supported on [5N/4,7N/4]. This is a true physical signed Heisenberg seam obstruction beyond the known unmarked logarithmic-clock echo, not a fixed-window universality obstruction.

Toward fixed microtime, (3) alone controls a negative term of order A on each clock and (5) order A² on the narrow seam. The positive denominator in (1) scales u^-2; per-clock mass≤1 and mixed seam Parseval therefore require u of order at least A^-1/2 and A^-1 respectively to compare these particular lower bounds. At u≈1/N neither estimate is adequate. Sharper positive moving-index upper bounds or actual long-clock phase information would be required. No claim is made that this scale restriction is optimal for the physical operator, or that fixed-microtime cancellation fails.
