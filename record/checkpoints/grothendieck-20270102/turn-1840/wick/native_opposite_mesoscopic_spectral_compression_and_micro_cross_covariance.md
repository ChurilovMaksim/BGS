# Actual opposite-band mesoscopic spectral compression law and microscopic–mesoscopic physical overlap

**Native candidate (independent review required).** Keep the literal native odd U_N, actual generic fixed-center shrinking physical aperture C=AW(g_N) of 2aaf71fc/286ebfe0, with a=tr_N C inverse iterated logarithmic (so a^-A=log^{o(1)} N for each fixed A), 0≤C≤I, and τ=lim tr_N C²/a>0. The width of the **opposite selected-eigenstate strip** is this same a. For fixed real smooth compactly supported nonnegative f,g on R let

    E_{θ,f}^{(s)} = f_s(arg U−θ),
    f_s(t)=Σ_{ℓ∈Z} f((t+2πℓ)/s),
    I_f=∫_R f,  I_g=∫_R g.

These are exact positive spectral multipliers, not spectral count asymptotics. Radians convention, normalized tr_N=Tr/N. Then on the literal tower N=41^n (the exact short-supertrace source TRACE1540 is recorded on that tower), for fixed b and every θ, uniformly as N→∞,

    a^-3 tr_N(C E_{θ,f}^{(a)} C E_{θ+ab,g}^{(a)})
         → τ I_f I_g/(4π²) + (1/(2π)) ∫ f(x)g(x−b) dx.                (1)

For every fixed angular separation ω bounded away from 0 modulo 2π, in particular antipodal ω=π, the second term is zero and

    a^-3 tr_N(C E_{θ,f}^{(a)} C E_{θ+ω,g}^{(a)})
         → τ I_f I_g/(4π²),                                          (2)

uniform θ,ω on that set. Thus the actual centered normalized physical compressions of these two disjoint mesoscopic bands have asymptotically zero trace covariance (for hard aperture P the normalization inside its rank-r space is 1/r, and τ=1). At this width this is a full uniform native θ result, not a phase-averaged Bloch ensemble or a local count premise.

There is also a signed physical micro–mesoscopic overlap law with one common uniform Θ, on the same tower; its proof does not use TRACE1540 or a nonzero-net short trace bound, and therefore applies on any odd-dimensional realization with the maintained GK/Egorov inputs:

    a^-2 E_Θ Tr(C E_{Θ,f}^{(1/N)} C E_{Θ+ω,g}^{(a)})
        → τ I_f I_g/(4π²)                                           (3)

for fixed-separated ω, especially ω=π. For ω=ab on the mesoscopic displacement scale, add (1/(2π)) I_f g(−b) to the right of (3). These statements give the actual leading unweighted covariance between the native microscopic local aperture and the exact antipodal mesoscopic strip of selected eigenstates in 77f805ca/b42418fb. They retain all eigenvector off-diagonal overlaps, with no count UI, relative QE at micro level or independent BGS input. They do NOT evaluate the bounded optical F-weighted signed covariance or the first-order majority flip generator. All formulas extend to sharp bounded interval f,g by positive monotone squeezing at continuity endpoints of the displayed limits (for the micro same-meso-center cross use smooth g at b or a continuity point of unit step). Opposite strip formulas have no shared-endpoint issue.

## 1. Native short-clock marked trace bound at the mesoscopic Fourier range

For fixed arbitrarily large A>1 set D=ceil(a^-A)=log^{o(1)}N. The periodic Fourier coefficient of f_s is

    α_{s,f}(d)=s/(2π) fhat(s d),   fhat(ξ)=∫ f(x)e^{-iξx}dx.

For s=a, all moments are finite, Σ|α|=O_f(1), sup|α|≤C a. By choosing any fixed large Schwartz exponent, its ℓ¹ tail |d|>D is o(a^M) for any specified fixed M. Thus the mesoscopic multipliers can be truncated at D with operator error o(a^M), using exact norm-one U^d and no absolute root entropy estimate. For s=1/N, sup |α|≤C/N; do not truncate the microscopic multiplier unless the other factors allow it.

We record the actual nonzero-net short signed marked estimate, uniformly 0<|q|≤2D and |d|≤D:

    |tr_N(C U^d C U^{-d} U^q)| ≤ N^{-1+o(1)}.                          (4)

First actual ordinary Weyl/AW product and Egorov calculus through D=log^o(1)N (far below its valid log corridor) compares C U^d C U^-d to Op(h_d) with h_d=g_N·(g_N∘F^±d), op error N^-1+o1. All needed finite derivatives of g_N are fixed polylog N; iterating the fixed smooth map through D costs exp(C_j D)=N^o1. Exact Weyl multiplication/pullback errors are therefore O(N^-1+o1), including negative dates by inverse unitary Egorov. Fixed-order Fourier absolute moment of h_d is N^o1. Next apply the existing exact determinant-cancelled short-clock supertrace TRACE1540 to every guiding Weyl residue. In its notation ||p_q−u_q||_ℓ²≤C[(q+1)/N²+2^-q/N] for q≤CN. Its root vector p_q(k) has normalized pointwise absolute bound N^-1 exp(Cq), uniformly all principal k, by the genuine translated root cover count O(exp(Hq)) and the corrected half-density bound (the simplified determinant-cancelled weights in TRACE1540, not a large-clock omitted determinant approximation; any finitely small q bounded by the same uniform hyperbolic denominators). Thus for |q|≤2D, every normalized physical Tr(W_k U^q) is N^-1+o1; negative q by adjoint and label reversal. Expanding Op(h_d) in ordinary integer Weyls with their exact unitary alias phases and total Fourier mass N^o1 proves (4). This is a whole signed trace estimate in the required very short range; no stationary-phase approximation through proportional q is invoked.

## 2. Positive diagonal return sum and exact phase-frequency cancellation

Put R_C(d)=tr_N(C U^d C U^-d)≥0, real even. The actual short Egorov comparison just used and the generic-center absolute Green–Kubo estimate 2aaf71fc/286ebfe0 give

    R_C(0)=tr_N C²=τ a+o(a),
    Σ_(1≤|d|≤D) |R_C(d)−a²|=o(a).                       (5)

Indeed the classical sum of absolute nonzero covariance over all d is o(a) at the generic center; D errors N^-1+o1 are negligible. Exact trace mean a differs from area mean by N^-1+o1 or smaller alias error; replacing it in D covariance terms remains negligible. This uses the genuine radial ball recurrence result, not classical independence of orbit points. If only inverse-iterated-log radius is specified, choose the actual profile/generic center for which that prior result is established.

Expand the two mesoscopic multipliers, with α_d=α_{a,f}(d), β_e=α_{a,g}(e), truncate both ranges |d|,|e|≤D, and preserve the actual e^{-i(d+e)θ-ieω} phase. By cyclic order each inner trace is tr_N(C U^d C U^{e})=tr_N(C U^d C U^-d U^{d+e}). For d+e≠0, (4) and the bounded ℓ¹ coefficient sums give O(N^-1+o1) even after all phases, uniformly θ,ω; this is o(a³). Exactly zero net clock e=−d leaves the positive scalar R_C(d), and phase e^{idω} independent θ. Hence

    tr_N(C E_{θ,f}^{(a)} C E_{θ+ω,g}^{(a)})
      = (R_C(0)−a²) α_0 β_0 + a² Σ_d α_d β_{−d} e^{idω} + o(a³),      (6)

uniformly θ,ω. Here the nonzero centered error is bounded by sup|α_d β_{−d}| O(a²) times (5), which is o(a³); restore the tails of the constant baseline by the same Schwartz ℓ¹ bound. The sum in (6) is the exact scalar Fourier overlap (2π)^−1 ∫ f_a(t)g_a(t−ω)dt. For ω=ab at fixed b and small a, compact profiles imply this integral is a/(2π)∫f(x)g(x−b)dx with no overlapping extra periodic copies. For fixed separation away zero it is exactly zero eventually. α0β0=a² I_f I_g/(4π²). Insert (5) to get (1)–(2). This mechanism evaluates the *actual* nonzero net-clock signed transfer on the stated 41-power tower in a log^{o1} short corridor and the zero-net absolute classical covariance; no assumption on Heisenberg-time marked traces or independent microscopic eigenphases.

## 3. Exact common-origin micro–mesoscopic law without long-clock Egorov

For the first E use s=1/N, α̃_d=1/(2πN) fhat(d/N). Keep all its Fourier modes. Average over Θ: exact circle orthogonality kills all d+e≠0 without using (4) at microscopic clocks. The mesoscopic β tail forces d small: with |R_C(d)|≤a by positivity and C≤I, omitted |d|>D terms cost ≤C a/N Σ_{|d|>D}|β_d|=o(a²/N) by choosing M>1. Now apply (5) directly and obtain

    E_Θ tr_N(C E_{Θ,f}^{(1/N)} C E_{Θ+ω,g}^{(a)})
      = (R_C(0)−a²) α̃_0 β_0 + a² Σ_d α̃_d β_{−d}e^{idω} +o(a²/N).

The first term is τ a²/N·I_f I_g/(4π²)+o(a²/N). The scalar overlap is zero for separated ω. For ω=ab fixed b it is (2πN)^−1 ∫ f(x) g(x/(Na)−b)dx → (I_f g(−b))/(2πN) in the sense of leading coefficient. Multiply ordinary trace by N to get (3). No spectral projection count comparison or UI enters. In particular for positive f,g proxies of intervals, this identifies the mean physical selected-index overlap

    E_Θ Σ_{i,j} |C_{ij}|² f_{1/N}(θ_i−Θ) g_a(θ_j−Θ−π)
        ∼ a² τ I_f I_g/(4π²).

Here both near-origin i and selected antipodal j remain in actual Floquet eigenbasis; this is a genuine two-scale physical phase correlation. It is not the scalar unweighted product of microscopic and mesoscopic counts; nor does it factor an additional local observable F(U,Θ). Such an additional multiplier destroys the exact angular net-clock restriction and is precisely the remaining signed difficulty for J_N.

## 4. Hard aperture and sharp intervals when desired

For the actual hard aperture P from 62959c7c, its thin smooth AW approximation C of the same generic center can have η_N=||P−C||_1/N smaller than any chosen fixed inverse polylog power by taking the thinner inverse-polylog margin as in c39439a3. This profile still satisfies the radial generic-ball short-recurrence and layer-cake GK estimate (2aaf71fc) with τ→1 (single unit plateau plus vanishing relative boundary). Rank fractions differ by ≤η_N; use the exact hard aperture fraction in spectral scaling, which differs by o(a^M) any required fixed M and does not change the estimates or constants. In mesoscopic (1),(2), operator norm of multipliers bounded fixed f,g, hence ordinary trace telescoping error ≤C N η_N; choose η_N=o(a³). For the micro–meso averaged (3), a stronger error follows from positivity. Write M=E_micro and B=E_meso, with ||B||≤C and M≥0. For one difference term Tr[(P−C) M P B], cyclicity and HS Cauchy give bound C ||(P−C) M^1/2||_2 ||P M^1/2||_2 (insert B in operator norm); similarly the other term. Since E_Θ M=(I_f/(2πN)) I exactly, averaging yields C/N·||P−C||_2 (||P||_2+||C||_2) ≤ C sqrt(η_N a), using ||P−C||≤2 and their trace ranks. Choose η_N=o(a³), then this is o(a²). Thus formulas transfer to actual P, τ=1, precisely in the native physical aperture used for majority flips.

To pass to sharp finite intervals choose smooth nonnegative upper and lower profiles f±,g± with arbitrarily small integral difference, exact pointwise ordering on the line (and periodicization). Since for positive C E_f C, the trace against positive E_g is monotone in E_f and E_g separately, bracket all expressions by these profiles, with the displayed leading constants converging. For separated windows the overlap integral is zero on all upper/lower profiles eventually. For the mesoscopic same-shift limit the overlap integral converges by dominated approximation, and micro against sharp meso at a continuity point −b similarly. This supplies true spectral-projector versions at the opposite strip.

No cancellation of the F-weighted native generator is inferred from this unweighted quantitative phase control. J₂ and Sine₂ remain open.
