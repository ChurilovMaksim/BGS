# The large-fixed-microscopic-time compact ramp is an exact mesoscopic density criterion

Scope: arbitrary deterministic circular spectra, including multiplicities and the actual native odd family. A new quantitative equivalence between a large-fixed-positive-time averaged compact ramp value near the ramp/plateau transition and the original relative L¹ density condition. No actual native lower ramp or central signed cancellation is established. This is separate from the existing arbitrary-start upper-energy cap and from finite-time retrospective Sine₂ statements.

## 1. Exact positive representation and a universal large-time sharp upper envelope

Use normalized heat E B_t=e^{-t/2}I and t=4π²s/N. Let w≥0 be a fixed continuous compactly supported weight in (0,∞), with w≥c_w>0 on [1−δ,1+δ] for some 0<δ<1/4. Let
    V_{N,w}(s)=N^{-2}sum_{p≥1} w(p/N) E|Tr(B_{4π²s/N} U)^p|²,
    C_{N,w}=N^{-1}sum_{p≥1}w(p/N)min(p/N,1),
    E_{N,w}(S)=S^{-1}∫_S^{2S} V_{N,w}(s) ds.
The reference C_{N,w} is the exact finite Haar value. Let ν_{N,h}=sum_d|β_d(h)|²δ_{d/N} denote the genuine finite Blaschke Fourier probability at radial height h. It has mean one by winding/Parseval. With u=p/N and h=2π²s u, the exact moving-degree identity (2) of `global-character-new/time-averaged-heat/positive_blaschke_moving_diagonal_time_average_and_radial_flux.md` is
    V_{N,w}(s)=N^{-2}sum_p w(u)|β_p(h)|²/[4sinh²(h/N)]
                      +N^{-1}sum_p w(u) E_{ν_{N,h}} min(u,Y).      (1)
This is inherited exact finite algebra, not a new character expansion.

Average the first positive term over s∈[S,2S]. For w supported on [u_0,u_1]⊂(0,∞), it is bounded by C_w/S² uniformly in all U,N,S>0: substitute h=2π²s u, ds=dh/(2π²u), use N sinh(h/N)≥h, h≥2π² S u_0, total probability sum_p|β_p(h)|²≤1 and an integration interval of length O_w(S), with prefactor 1/S. Since min(u,Y) is concave in Y of mean one, the second term is bounded by C_{N,w} pointwise. Thus
    0≤E_{N,w}(S)≤C_{N,w}+C_w/S².                                 (2)
This is an unconditional asymptotically sharp upper envelope, stronger than a uniform compact-band energy cap. The lower ramp is not universal.

Let
    g_{N,h}(u)=min(u,1)−E_{ν_{N,h}}min(u,Y)≥0,
    d_{N,h}=E_{ν_{N,h}}|Y−1|≤2.
At u≤1, g=E(u−Y)_+ increases with slope between 0 and 1; at u≥1, g=E(Y−u)_+ decreases with slope between −1 and 0, using the exact mean one. Thus g(1)=d/2 and
    ∫_{1−δ}^{1+δ}g_{N,h}(u)du ≥ c_δ d_{N,h}².                (3)
Indeed g≥(d/2−|u−1|)_+, integrate its triangle (if d/2>δ use d≤2). Write J_{N,w}(S) for the time-averaged weighted Jensen gap N^{-1}sum w(u)g_{N,h}(u). From (1) and the first positive bound,
    0≤J_{N,w}(S)≤(C_{N,w}−E_{N,w}(S))_+ + C_w/S².           (4)

## 2. Finite quantitative transfer from near-saturated heated energy to original density

Choose H_-=2π²S(1+δ), H_+=4π²S(1−δ); H_+−H_- is a positive fixed multiple of S. For all h in [H_-,H_+] and u in [1−δ,1+δ], the corresponding s=h/(2π²u) belongs to [S,2S]. Therefore the change of variables in J gives
    J≥(c_w/S) ∫_{H_-}^{H_+} (1/N)sum_{u in [1−δ,1+δ]} g_{N,h}(u) dh.
The uniform Lipschitz bound and bounded values of g permit its grid Riemann sum to be replaced by the integral with error O(1/N), uniformly in h,U. By (3), some h_*∈[H_-,H_+] satisfies
    d_{N,h_*}≤C_w[(C_{N,w}−E_{N,w}(S))_+ + S^-2+N^-1]^{1/2}. (5)
No atom or weak convergence issue occurs in this finite argument.

Let X_{N,h}(x) be the original (unheated) Poisson density at unfolded uniform origin x, exact mean one. Its Fourier probability ν_{N,h} has characteristic function
    E exp(2π i tY)=E_x exp(2π i ∫_0^t X_{N,h}(x+v)dv)
by the ordinary finite Blaschke phase derivative/correlation identity. The Poisson convolution L¹ translation bound gives
    E_x |X_{N,h}(x+v)−X_{N,h}(x)|≤C |v|/h
for 1≤h≤N; this follows by integrating the exact kernel derivative, whose L¹ norm is O(1/h). Thus
    |E e^{2πitX_{N,h}}−e^{2πit}| ≤ C(t²/h+|t|d_{N,h}).
Average the real part of this difference after multiplying by e^{-2πit} over |t|≤1/α. The elementary function 1−sin(2πy)/(2πy) is bounded below for |y|≥1. It follows
    P(|X_{N,h}−1|>α)≤C(d_{N,h}/α+1/(hα²)).
By positivity and mean one, E|X−1|=2E(1−X)_+≤2α+2P(|X−1|>α). Choose α=√d_{N,h}+h^{-1/3} (if this is large use the trivial bound 2):
    e_N(h):=E|X_{N,h}−1|≤C(√d_{N,h}+h^{-1/3}).              (6)
In the opposite direction the same phase identity gives |φ_ν(t)−e^{2πit}|≤2π|t|e_N(h). Applying the same sinc argument and mean-one bound for Y yields d_{N,h}≤C√e_N(h), even without a second moment.

Poisson convolution is a semigroup in h; its normalized L¹ density deviation e_N(h) decreases with h. As long as S≥1 and H_+≤N, combine (5)–(6) and monotonicity:
    e_N(H_+)≤C_w[((C_{N,w}−E_{N,w}(S))_+ + S^-2+N^-1)^{1/4}
                       + S^-1/3].                            (7)
This is a finite quantitative conversion of a **lower** heated compact ramp near u=1 to the actual original slow density. In the reverse direction, for h≥2π²S u_0 use d_{N,h}≤C√e_N(2π²S u_0) and g_{N,h}(u)≤d_{N,h}/2, together with (1), to obtain
    (C_{N,w}−E_{N,w}(S))_+ ≤ C_w sqrt(e_N(2π² S u_0)).
Thus (7) is not just a one-way necessary test.

## 3. Exact limiting equivalence and quantitative deficit under loss of ergodic intensity

The original relative density target (D) (box-count normalized L¹ deviation tends to zero in the fixed-then-large-window order) is equivalently lim_{h→∞}limsup_N e_N(h)=0 by the maintained TRACE-1599 flat Clark first-return theorem, eq. (4)–(5); it also handles repeated spectra via the flat spectral measure. Equations (2),(7) and the reverse estimate prove the following equivalence for any diverging sequence N:
    (D)  iff  lim_{S→∞}limsup_N |E_{N,w}(S)−∫ w(u)min(u,1)du|=0. (8)
For (D)→the energy limit use the reverse bound and (2) at fixed S before letting S grow. For the reverse use (7) with H_+=c_+S; since e_N(h) is decreasing, these heights going to infinity suffice. This does not exchange the N and S limits or assume count-moment UI.

There is a complementary intrinsic limiting description. Suppose a subsequence of original rooted weak local laws tends to a stationary random locally finite measure Ξ of mean intensity ≤1. Let Λ be its conditional intensity given the translation-invariant sigma field. For each fixed h, the Blaschke ν_{N,h} converges weakly along this subsequence to ν_h with characteristic function
    E exp(2π i tY)= E_Ξ exp(2π i ∫_0^t (K_h*Ξ)(v)dv),
where K_h is the line Cauchy kernel with Fourier transform exp(−h|ξ|). This is the established ordinary Blaschke weak-limit identity, or follows directly by compact cutoff with uniform first-intensity tails. The mean of ν_h need not be one if intensity is lost. Broad Cauchy averages K_h*Ξ converge in L¹ to Λ as h→∞ by the stationary mean ergodic theorem (smooth first, express the broad Cauchy kernel as a positive mixture of symmetric interval averages with weights escaping bounded lengths). Thus ν_h⇒law(Λ), by the characteristic function identity. No claim of mean retention is used.

For each fixed S, the averaged second term in (1) has a limit along this subsequence. Change h=2π²s u; for each fixed h, E_{ν_{N,h}}min(u,Y) converges uniformly on compact u intervals by boundedness and its 1-Lipschitz dependence on u. The resulting u-grid Riemann sum has only the two moving interval-edge discontinuities at u=h/(4π²S), h/(2π²S), and is uniformly bounded on the finite h interval. Dominated convergence therefore gives its exact limit
    S^{-1}∫_S^{2S}∫ w(u) E_{ν_{2π²s u}}min(u,Y) du ds.
The first term need not be evaluated at finite S; its time average is universally O(S^-2). Consequently
    lim_{S→∞} limsup_{N in subseq}
       |E_{N,w}(S)−∫ w(u) E min(u,Λ)du|=0.                    (9)
The same result with liminf holds by the absolute estimate. It is valid even under lost intensity and nonergodicity. In particular at the ramp transition u=1 the deficit from the CUE benchmark is d=E(1−Λ)_+≥(1/2)E|Λ−1| since EΛ≤1. The function min(u,1)−E min(u,Λ) is nonnegative, increases up to u=1 and decreases thereafter, each side 1-Lipschitz, so its integrated w-deficit is ≥c_w min(d²,δd). It is zero only if Λ=1 a.s. for w positive near1. This also explains why the original canonical w supported strictly ABOVE 1+δ cannot by itself detect all slow density fluctuations: if EΛ=1 and Λ≤inf support(w), its limiting plateau benchmark in (9) is unchanged even if Λ is nonconstant.

For comparison, (D) itself is equivalent to Λ=1 for every subsequential unheated weak limit. The forward direction follows by lower semicontinuity of the Poisson absolute deviation, then h→∞. Conversely (D) failure gives an increasing sequence N_j with widths h_j→∞ and e_{N_j}(h_j)≥c. Poisson L¹ monotonicity forces the same lower bound at every fixed h eventually. Extract a weak local limit. If its Λ=1 a.s., its intensity is exactly one, so weak convergence of the nonnegative Poisson statistic and equality of means give convergence of its L¹ absolute deviation for each fixed h. Then e_Ξ(h)≥c all h contradicts broad ergodic convergence. This is consistent with the older flat-Clark criterion, not a claim of a new general ergodic theorem.

## 4. Exact low-p seam for flat transition weights and native limitation

There is a useful exact identification in the actual character grouping, not a new approximation of the signed unmatched remainder. Choose w with w(v)=w(1)>0 for v∈[1−2ε,1+2ε], w(v)=0 near [0,ε], ε<1/4, compact support in positive frequencies. In the maintained lower mixed-hook heat channel of `native_fixed_micro_heat_lower_calendar_signed_reversal.md` (general weight version of its (1)), use p≥1, L angular degree, q=p+N−1−L and coefficients c_{p,L}; the lower score is
    N^-2 sum_{p,L≤N−2} [w(p/N)−w(q/N)]exp(−4π²s p q/N²)c_{p,L}.
For p≤εN, every nonzero lower term has L≤2p−2, hence q/N∈[1−ε,1+ε] (finite ±1/N endpoints fit the wider flat interval). In this range the entire unweighted p-character response is exactly the heated |p_p|²−p: there is no upper/central shell in its own p-row and no pole tail, since 2p−2<N−1. Therefore the exact total contribution from these low-p lower cells to the highpass discrepancy is
    −w(1) N^-2 sum_{1≤p≤εN} [ E|Tr(B_{4π²s/N}U)^p|²−p ].     (10)
The sign and full low-clock dependence are explicit. The other lower cells p>εN remain in the full signed sum and may compensate this negative low response. Neither a uniform bound nor a sign for that complement follows from the actual matched-background O_s(N^-1) estimate. In particular the maintained two-single feedback controls fixed macroscopic selected period cells, not every infrared calendar, and it cannot be used to delete all other sign contributions. Fixed-s positive compact-band caps are upper bounds, and the large-S limit (2) is also an upper bound; neither proves the lower ramp needed in (7)–(8). Even an exponential spectral gap for the p>ε true character rates does not supply uniform in N amplitudes of their signed coefficients before taking S large.

For the literal native map, the established short trace prefix yields density on the broad logarithmic scale only, and the pre-Heisenberg fixed-fraction logarithmic energy cap is not available. The new equivalence (8) and the negative seam (10) identify a concrete alternative: prove the actual averaged heated **lower** ramp near u=1 in the large-fixed-S order, with adequate full signed compensation, to obtain (D) without a separate count-moment or microscopic weak law assumption. We have not proved this lower ramp or bounded the remaining native signed seam complement. No positive-time highpass upper bound is promoted to a local density statement, no new comparator is needed for this limitation, and no BGS conclusion is asserted.
