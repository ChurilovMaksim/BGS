# Actual prepared open width entropy: dyadic Carleson packing gives logarithmic UI and Haar transfer

**Actual scoped native estimate; closed no-vacuum still open.** Use the exact native short closed aperture preparation of TRACE2011 on N=41^n, with the original literal fixed U_N as passive unitary and no change of its spectrum. For any fixed M>0, the complete empirical width entropy F_N(M)=N^−1Σ_j min(M,−N log|λ_j(C)|) of its genuine prepared rank-one open compression has expectation differing by o(1) from the Haar-aperture comparator, and for one frozen pulse the same comparison holds in probability. The resulting successive-limit deep-width fraction obeys the sharp leading upper bound [C+(1/2)log(1+M)]/M from the Haar theorem. No density or count hypothesis on the old closed spectrum is used. The result actually holds uniformly for arbitrary prescribed passive matrices before the true native preparation. The key distinction from a direct small-ball transfer is that native fixed-degree design need NOT control tiny-threshold logarithms; instead a uniform dyadic Carleson estimate for actual open roots removes the possible logarithmic mass concentration. This supplies a new physical spectral entropy observable; no actual native lower comparison or BGS universality is deduced.

## 1. Mark moment and exact flux inputs

Use the one-column native closed-pulse moment estimate of TRACE2011, `native_short_closed_pulse_full_weak_spectral_law.md` Eq. (2). For any deterministic old eigenbasis, the scaled weights W_i=N|<v,e_i>|² have all fixed balanced moments equal to their Haar values up to arbitrary inverse powers, uniformly in the chosen labels and their repetitions. In particular for every deterministic subset J of n≥1 old labels and every fixed integer k≥1,

    E |Z_J/n−1|^(2k) ≤ C_k n^(−k)+O_{k,A}(N^(−A)),
    Z_J=Σ_{i∈J}W_i.                                         (1)

For Haar, represent the weights by independent mean-one exponentials divided by their sample mean T. The centered normalized sum over n labels has 2k-th moment O_k(n^−k) before this normalization (singleton indices vanish); the full mean T has the corresponding O_k(N^−k) centered moments. On T≥1/2 the relative normalized error is at most twice the sum of these errors. On T<1/2, the relative normalized weight is at most N/n, while that event has arbitrary inverse-power probability by the same centered moment estimates at a sufficiently high fixed order. This proves the claimed Haar bound. Expanding the normalized 2k-th polynomial in the actual native weights transfers it by the fixed-degree design: there are at most n^{2k} terms but the factors n^−j cancel the count in each degree j, so the error remains arbitrary inverse-power. This argument also applies to the Haar case throughout this source. In particular, if n≥2K, then

    Pr(Z_J≤K) ≤ C_k n^−k+O_{k,A}(N^−A).                     (2)

Use the exact Clark flux of TRACE2038 `native_prepared_open_resonance_all_moment_anticrowding.md` Eq. (3), for the true compression of the fixed U by this aperture (noncyclic and repeated input allowed). For any angular arc J, the sum of the normalized harmonic masses of interior compression eigenvalues in J is at most the old label count n(J)+1; the harmless constant drift and dark old term in that identity can only improve this upper bound. Explicitly each interior root λ contributes (2π)^−1 ∫_J P_λ(θ)dθ, and the inequality holds with arbitrary endpoint conventions up to the exact Abel limits. At any nonzero inside compression root λ, the marked Herglotz field satisfies H_v(λ)=1 by the exact scalar cofactor/Schur identity. These are deterministic statements for genuine individual openings, not for averaged models.

Unfold angular coordinates in turns so the circle has length N; root widths are y=−N log|λ|. Use periodized distance d_N(x,x_j). For fixed M>0 set r=e^(−M/N) and, for each strictly interior root λ, define

    g_{M,λ}(x)=−log |(r e^(2πix/N)−λ)/(1−bar λ r e^(2πix/N))|≥0.

For dark roots set g=0; zero roots have constant g=M/N. The exact Blaschke Jensen identity gives each such contribution root mean min(M,y)/N, and the total

    G_{N,M}(x)=−log|S_v(r e^(2πix/N))|=M/N+Σ_λ g_{M,λ}(x),
    E_x G_{N,M}=M/N+N^−1 Σ_λ min(M,y).                     (3)

Here the initial M/N is the extra zero at the disk origin. Integrability at an exact angular coincidence with a resonance at radius r follows from the usual logarithmic singularity; eigenvalues are counted algebraically. The task is to prove asymptotic uniform integrability of G_{N,M} over native pulse AND root for every fixed M, without using any tiny-threshold mark density estimate.

## 2. Positive width bands: local count control gives logarithmic L² control

Discard all roots y<ε for temporarily fixed 0<ε<2M: their total expected contribution in (3) is≤ε deterministically for every spectrum. For roots ε≤y≤2M, partition the unfolded circle into unit bins I (N integer). By Poisson kernel lower bounds on fixed positive-width regions, the flux inequality of §1 bounds the number n_open(I) in this compact width band by C_(ε,M)(n_old(I)+1). If the bin is occupied, any one such open root has H_v(λ)=1, and its marked Poisson kernel is ≥c_(ε,M)N on every old label in I. Thus the corresponding scaled mark sum Z_I≤C_(ε,M). For a bin with n_old(I) large, (2) makes this event probability at most C n_old(I)^(-k)+O_A(N^−A). For small n_old the deterministic bound suffices. Choosing k≥3, and A large, gives uniformly over every bin and spectrum

    E n_open(I)^2 ≤ C_(ε,M).                                (4)

This is the simple annealed compact-width version of the previously verified TRACE2038 mechanism; no growing-width estimates are inferred from that source.

For a compact-width λ centered at x_j, the identity for the squared Blaschke modulus gives

    g_{M,λ}(x)= (1/2)log[1+(1−r²)(1−|λ|²)/|r e^(2πix/N)−λ|²]
      ≤ C_M log[1+C_M/d_N(x,x_j)²].                         (5)

Indeed the denominator has the radial-square term plus the angular chord squared, and all radii in this band tend to one; numerator ≤C_M/N². Bound the exact d=0 value by the integrable singularity. For each root the L² norm of (5) over a neighboring unit bin is bounded by a constant because ∫_0^1 log²(1+C/t²)dt<∞; over a distant bin at distance l≥2 it is O_M((1+l²)^−1). By Minkowski over the roots, then discrete convolution Young inequality in the circular unit bins and (4),

    E_{v,x} [Σ_{ε≤y≤2M} g_{M,λ}(x)]² ≤ C_(ε,M).            (6)

The normalization is ordinary L² root integral divided by N. This controls actual logarithmic singularities even at exact radial coincidences.

## 3. Deep widths: remove rare overloaded dyadic nodes, retain Carleson-packed actual roots

Widths y>N/16 (including infinite width) have |λ|≤e^(−1/16); for sufficiently large N relative to fixed M, each g_{M,λ}≤C M/N pointwise by the same squared Blaschke formula and the radial distance from r. Their total contribution is uniformly bounded by C M. Consider the remaining deep band 2M≤y≤N/16. Use the genuine dyadic partitions of the length-N circle, bins of length ℓ=N/2^j. Assign each root to the unique level with ℓ/2<y≤ℓ, using a fixed endpoint convention, and to its angular bin I on that level. Thus ℓ≥2M and ℓ≤N/8. For each such bin let J_I be the concentric three-bin union, length3ℓ (periodized). Every angular point of I is at distance O(ℓ) from every point of J_I. The exact two deterministic statements are:

(a) If I has any assigned open root, its width y∈(ℓ/2,ℓ], H_v(λ)=1, and the old Poisson kernel at that interior point is ≥c N/ℓ at all old labels in J_I. Hence Z_{J_I}≤Cℓ.

(b) The total number of strictly interior open roots with angle in I and width y≤ℓ (with no lower width restriction) is at most C(n_old(J_I)+1). In fact each such root has Poisson harmonic mass ≥c>0 inside J_I, since J_I contains a surrounding interval of radius ℓ about its angular center, and y≤ℓ. Apply the exact flux inequality to that enlarged arc. All constants are absolute on ℓ≤N/8. To verify the kernel bounds directly, |λ|=e^(-y/N) and y in (0,ℓ]; numerator 1−|λ|² is comparable y/N; denominator is comparable (y²+d_N²)/N² on fixed chart, with the shortest-angle sine inequality. For (a) y comparable ℓ gives the lower Poisson height N/ℓ. For (b) integrate within unfolded radius y of the root to obtain fixed harmonic mass, including y arbitrarily small. Zero roots do not occur in this band.

Fix D sufficiently large (D≥2C in (a)). Remove the deep roots assigned to any occupied I with n_old(J_I)>Dℓ. At such a deterministic candidate bin the occupancy implies the event Z_{J_I}≤Cℓ<n_old(J_I)/2. By (2) and (b), its expected number of removed assigned roots is bounded by

    C(n_old(J_I)+1)[C_k n_old(J_I)^(-k)+O_A(N^−A)].

At each fixed dyadic level each old label belongs to at most three J_I, and the number of bins is N/ℓ. Divide by N and sum over deterministic bins with n_old(J_I)>Dℓ to bound the expected removed fraction at this level by C(k,M)(Dℓ)^−k+O_(M,A)(N^−A). (The term 1/ℓ is bounded for fixed M.) Summing geometrically over ℓ≥2M gives

    limsup_N E_v [fraction of removed deep roots] ≤ C_(k,M) D^−k.      (7)

This remains uniform over the passive spectra, and the inverse-power errors are summable over the O(log N) levels. No independence of bins or stages, no growing-degree designs, and no spectral-rank assumption is used.

For a fixed realized aperture, let m(I) count the remaining assigned roots of each dyadic bin. If I is occupied after removal, n_old(J_I)≤D|I|, and every root assigned to a dyadic descendant I'⊂I has width ≤|I'|≤|I| and angular center in I. Thus by (b), Σ_{I'⊂I}m(I')≤C(D|I|+1)≤C_M D |I| (occupied bins have length≥2M). If I is not occupied, cover its occupied descendants by the disjoint maximal occupied descendants and apply the preceding inequality there. Consequently the remaining actual deep roots satisfy the deterministic dyadic Carleson packing

    Σ_{I'⊂I} m(I') ≤ C_M D |I|                            (8)

for EVERY dyadic I, including scales on which no root was assigned. This is a true positive packing of actual root labels (with algebraic multiplicity), not an assumption of independent positions.

## 4. Carleson packing controls the deep logarithmic potential in L²

For the remaining deep roots with 2M≤y≤N/16, the radial gap satisfies |r−e^(−y/N)|≥c y/N. The same modulus identity as (5), log(1+t)≤t, and the angular chord bound give

    g_{M,λ}(x) ≤ C M y/(y²+d_N(x,x_j)²).                    (9)

Let f≥0 be a square-integrable function on the length-N circle. For a root assigned to I, ℓ≈y, split the Poisson envelope in (9) into angular shells of radii 2^l ℓ about x_j (stop when the circle is covered). Their integral against f is bounded by a fixed M times Σ_l 2^(−l) average of f over the corresponding enlarged arc. Every enlarged arc contains I after a harmless fixed enlargement, hence its average is bounded by C inf_{t∈I} 𝓜 f(t), where 𝓜 is the ordinary uncentered circular Hardy–Littlewood maximal operator. Thus

    ∫ g_{M,λ}(x) f(x) dx ≤ C M inf_I 𝓜 f.

By layer cake and (8), Σ_I m(I) inf_I 𝓜 f ≤ C_M D ∫ 𝓜 f: for each level t, the maximal dyadic intervals with inf_I 𝓜 f>t are disjoint, all their descendants' counts are bounded by (8), and their union lies in {𝓜 f>t}. The standard L² Hardy–Littlewood maximal inequality has absolute constant on the circle by scaling (it follows from the one-dimensional interval covering weak (1,1) bound and integration). Normalize root measure by N and apply Cauchy–Schwarz. For the good deep potential V=Σ_good g_{M,λ},

    (1/N)∫ V f ≤ C_M D ||f||_(L²(dx/N)).

Duality gives a deterministic L² bound ||V||_(L²(root))≤C_M D, uniform in every retained native realization. Bad removed roots, by (3), have total expected L¹ contribution ≤M times their expected removed fraction, at most C_(k,M) D^−k in the limsup by (7).

Combine (6), the L² estimate of V, the pointwise bounded widths>N/16 contribution, the extra M/N, shallow-width expected contribution≤ε, and bad-root expected contribution O_(k,M)(D^−k). For any fixed ε>0,D, write G_{N,M}=G_good+G_bad with E G_good²≤C_(M,ε,D), limsup E G_bad≤ε+C_(k,M)D^−k. For threshold K, use

    E G 1_{G>K} ≤ E G_good 1_{G_good>K/2}
          + E G_good 1_{G_bad>K/2}+E G_bad,

bound the first two terms by L² and Markov, then send K→∞, and finally ε↓0,D→∞. This proves precise asymptotic logarithmic UI:

    lim_(K→∞) limsup_(N→∞) E_native,root [G_{N,M} 1_{G_{N,M}>K}] = 0.    (10)

The same proof holds for Haar marks and is independent of every property of the original closed spectrum. Unlike log small-ball arguments, (10) uses the exact true positive-root flux, fixed-degree relative mark concentration and the dyadic Carleson structure. Deep roots escaping every compact positive-width band are explicitly included; the result does not assume their tails already controlled.

## 5. Physical entropy comparison, frozen-pulse version and native deep tail

For any bounded Lipschitz function of the full incoming Herglotz field at a fixed positive microscopic probe, prepared expectation and Haar expectation over one root differ by o(1) uniformly over all prescribed spectra. This is the simpler unrestricted field version of the previously proved `native_prepared_aperture_bounded_phase_ratios_Haar_transfer_without_density.md`: keep the deterministic unmarked H_0 (including any escaped imaginary gauge) unchanged; truncate only the centered marked tail beyond fixed R in unfolded angular position, whose mean-square error is O(1/R)+o(1) by the exact Dirichlet covariance and design degree two. Restrict to at most K labels inside that window at cost O(R/K) by exact common-origin first count. Conditional on each retained root the truncated field is an affine function of ≤K marks, with uniformly bounded coefficients, and its bounded Lipschitz expectation compares by fixed-K exponential mark convergence from (1)'s underlying moment design. Uniformity includes the deterministic shift H_0 even when large because the test is globally bounded Lipschitz. Send R→∞ and K≫R after the finite-dimensional limit. The same comparison holds in probability for the frozen native root average: for fixed R,K, two disjoint root windows use disjoint lists whose joint law converges uniformly to independent exponentials by the 2K mark moment design, and their overlap probability O(R/N) controls the variance of the truncated root average. The mean-square far-field estimate and count cutoff remove truncations in probability. No almost-sure rate is needed.

For each finite truncation L>0 use the function

    φ_L(H)=min(L,−log|(H−1)/(H+1)|), value L at H=1.

It is globally bounded Lipschitz on the closed right half-plane: the Cayley map S=(H−1)/(H+1) is 2-Lipschitz there, and min(L,−log|S|) on the closed unit disk is e^L-Lipschitz, extended at zero. Thus both annealed and frozen comparisons apply. Then (10) removes the truncation in expectation or in probability by Markov. Finally use exact (3) to obtain the asserted physical entropy transfer

    E_native F_N(M)−E_Haar F_N(M) →0,
    F_N(M; frozen native pulse)−E_Haar F_N(M) →0 in probability.     (11)

F_N(M;v) denotes the normalized empirical width sum at fixed v. In particular from the Haar entropy theorem `general_Haar_open_width_entropy_sharp_deep_tail_and_vacuum_detector.md`, for any fixed M≥1 along the actual native tower,

    limsup_N E_native [# {λ:−N log|λ|≥M}/N]
         ≤ [C+(1/2)log(1+M)]/M.                           (12)

This is a new actual prepared deep-width tail, uniform in the old spectrum in the successive-limit sense. No rate with M growing arbitrarily with N, and no almost-sure entropy comparison, is claimed. If actual closed weak law were total vacuum, its actual prepared empirical width entropy would tend to zero in expectation and in probability by (11) and the Haar vacuum theorem. Under the separate first-mark renewal Sine₂/vacuum mixture classification, (11) transfers the exact same scalar entropy detector: actual prepared liminf E F_N(M)≥F_Sine(M) at ONE fixed M would eliminate vacuum. The native lower comparison, actual phase-flatness/mark renewal, and J₂ remain open. No change of the original fixed U_N, averaging over nonnative spectral parameters, or independent spatial origins was used.
