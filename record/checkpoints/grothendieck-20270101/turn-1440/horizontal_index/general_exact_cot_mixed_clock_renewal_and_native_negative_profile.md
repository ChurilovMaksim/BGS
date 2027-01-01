# Exact mixed-clock cot renewal conservation, universal zero-output source, and actual negative lower-clock balanced profiles

**General exact theorem and actual signed consequence.** For arbitrary finite U(N), genuine shared Haar rank-one reflection and cot phase measure, all mixed-sign Haar cycles have a precise **output-clock** decomposition: the net-zero resulting-clock contribution is a universal positive source, while every completed nonzero resulting-clock contribution is a nonpositive renewal transfer from the sign-preserving coefficient at that earlier clock. The renewal has total mass one, so each fixed geometric first-occurrence primitive profile's entire nonzero mixed transfer cancels its own sign-preserving unweighted log-energy cross mass across all output clocks exactly. This is not a coefficientwise positivity assertion of raw W6 terms. For the actual balanced return-free chart libraries of 4c3a8f05, 57ab4462 and 9de27c02 we identify a genuine **negative** mixed-sign physical subfamily at EACH proportional positive output-clock offset, with an explicit negative continuum clock kernel. Its positive complement in the genuine all-mixed sector is forced by exact positivity and O(1) complete band cap. It does not compensate the positive sign-preserving superlinear family (that cancellation lies within other SP families), and does not evaluate the complete cot generator or prove native BGS/Sine2.

## 1. Exact formal factorization preserves signed resulting clocks

Use the already verified `../spectral_positive/general_all_mixed_cot_log_kernel_positive_Beta_resummation_and_absolute_cross_cap.md` §3 single-Beta identity, and `general_positive_mixed_sign_cot_cross_sector_absolute_bound_and_weak_transfer.md` §1 completed nonnegative sectors Q_m^sp,Q_m^mix. For a finite unitary with roots a_i, let q_i=z a_i/(1−z a_i), tilde q_i=ζ bar a_i/(1−ζ bar a_i), x=zζ. The complete cross is

    Q_m/m²=(4π/N)[z^m ζ^m] ∫_0^1 (1−u)^N/u² [G_all(u;z,ζ)−1+uΣ_i(q_i+tilde q_i)]du,
    G_all=Π_i(1+u(q_i+tilde q_i))^-1.

Here all series finite at each fixed coefficient in z,ζ, Haar denominator (N)_(j+l) common; the factors are actual shared-vector contractions. Its sign-preserving subset is G_sp=A_u(z)Atilde_u(ζ), A_u(z)=D_U(z)/D_U((1−u)z), as in that source. In their difference subtraction terms cancel identically; pure terms do not reach any m≥1 neutral coefficient.

Set c=1−u and define the formal analytic root C(x,u), C(0,u)=1,

    C²−[1+(2c−1)x]C+c² x=0,
    C=[1+(2c−1)x+√((1−x)(1−(2c−1)² x))]/2,
    a=c/C.                                                    (1)

Square-root branch analytic for |x|<1 with value1 at 0. C is nonzero there: for 0<c≤1 a zero would imply x=0, impossible on branch; c=0 branch C=1−x. The exact elementary factorization for each λ=a_i is

    1+u(q_i+tilde q_i)= [1−c(zλ+ζ λ^-1)+(2c−1)x]/[(1−zλ)(1−ζ λ^-1)]
                      = C(1−a zλ)(1−a ζ λ^-1)/[(1−zλ)(1−ζ λ^-1)].

Thus

    G_all=C^-N [D_U(z)/D_U(a z)] [D_{U*}(ζ)/D_{U*}(a ζ)].      (2)

This is formal in both z,ζ, not merely a neutral real slice. Taking the normalized formal log gives

    log G_all=−N log C+Σ_{d≥1} (a^d−1)[p_d z^d+bar p_d ζ^d]/d. (3)

Interpretation precisely preserves the original **signed output clock** of every Haar cycle. In original log expansion Σ_{r≥1}(−u)^r Σ_i(q_i+tilde q_i)^r/r, each cycle yields output charge sum positive durations minus negative durations, carried by a power λ^d for that eigenvalue (d signed); all additional neutral exponents are x powers. The elementary scalar logarithm identity preceding (2), expanded for each Laurent λ, identifies its zero-output-clock series with −log C, and each signed nonzero output d with (a^d−1) z^d/d or its negative-shore counterpart. Laurent coefficient identity holds formally (finite at each z,ζ order), so summing by resulting output d is not cancellation between different primitive profiles or an assumption of algebraic independence of physical traces. Exponentiating gives exactly all unordered output cycle collections with their correct combinatorial factors. Zero-output p0=N cycles remain in common C^-N. In the sign-preserving case a=c, C=1, the analogous log has only unmixed signed clock terms.

For neutral extraction at x real in (0,1), take z=√x e^{iθ}, ζ=bar z and average the **same** θ. Put v=1−a, W_p(v)=|[z^p]A_v(z)|²≥0, W_0(v)=1. Then neutral series G_all^0=C^-N Σ_{p≥0}x^p W_p(v), G_sp^0=Σ_{p≥0}x^p W_p(u), where resulting total positive and negative output clocks both p. In the original Haar expansion a genuinely mixed cycle with both sign durations decreases original total on both grouped shores by its positive common minimum; zero count contributes p0=N. Thus p=m occurs ONLY in the sign-preserving sector, and all mixed terms have m>p. Formal coefficient identity ensures this classification even with multiple mixed cycles, cancellations, zero output cycles and repeated old spectra.

## 2. Exact renewal transfer and universal zero-output term

At each fixed radial x∈(0,1), write q=x/(1−x). From C a=c in (1), C[1−2a x+a²x]=1−x, hence

    C=(1−x)/(1−x+xv²),
    u=v(1+qv)/(1+qv²),
    (1−u)^N C^-N=(1−v)^N.                                  (4)

The change v∈[0,1]→u∈[0,1] is a strictly increasing bijection: derivative of reciprocal gives

    du/u²=J_q(v) dv/v²,
    J_q(v)=(1+2qv−qv²)/(1+qv)²,
    J_q(v)−1=−x v²/[1−(1−v)x]².                             (5)

Indeed J>0 (numerator≥1 on [0,1]) and J≤1. This is a genuine old ratio substitution, not an independence approximation.

First consider **nonzero resulting p**. The common profile amplitude W_p(v) vanishes at least quadratically as v→0, p≥1, because A_0=1. For fixed x,N, Parseval and smooth A_v(z) on radius √x give Σ_{p≥1}x^p W_p(v)=O_{N,x}(v²), making both integrals finite. Positivity allows Tonelli for all p. Using (4),(5), complete mixed radial contribution from p≥1 is exactly

    (4π/N) Σ_{p≥1}x^p ∫_0^1 (1−v)^N W_p(v)(J_q(v)−1)dv/v²
      = −(4π/N) Σ_{p≥1,n≥1} x^(p+n) n ∫_0^1 (1−v)^(N+n−1) W_p(v) dv.    (6)

Thus each completed nonzero resulting-clock p contribution is NONPOSITIVE at every m=p+n. No signed Laplace inference: all negative-coefficient series explicitly expanded x/[1−(1−v)x]^2, and absolute convergence at every x<1 follows by nonnegative Tonelli. The same coefficient formula applies linearly to a fixed selected signed primitive profile within W_p(v) (first occurrence or common spectator completed), whenever it is a finite polynomial coefficient selection at fixed p with vanishing O(v²); its output sign need not be nonpositive unless selected W_p≥0 or another actual signed proof applies.

The p=0 constant W_0=1 needs one boundary correction: individually the ∫du/u² integrals diverge, so use their exact difference from G_all−G_sp before substitution. With cutoff u≥ε, let vε be inverse of ε, vε=ε−q ε²+O(ε³) by (4). Then

    E_0(x)=∫_0^1 [(a(x,u))^N−(1−u)^N]du/u²
           = lim_{ε↓0}[ ∫_{vε}^1 (1−v)^N J_q(v)dv/v² −∫_ε^1 (1−v)^N dv/v²]
           = q + ∫_0^1 (1−v)^N (J_q(v)−1)dv/v²
           = x/(1−x) −x∫_0^1 r^N/(1−rx)^2 dr
           = Σ_{m≥1} [N/(N+m)]x^m.                         (7)

The small lower interval ∫_{vε}^ε (1−v)^N/v²→q, since 1/vε−1/ε→q and remaining O_N(log(ε/vε))→0. All other terms integrable by (5); no illegal divergence cancellation. The p=0 piece consists precisely of cycles with all individual output clocks zero; original nonzero p pure/mixed clocks cannot cancel across the neutral product while resulting total p=0 except every cycle zero. Thus universal positive term originating from ZERO output clocks is independent of U.

Combining (6),(7) and coefficient uniqueness gives for every m≥1, with previously defined positive Q_mix,

    Q_m^mix/m² = 4π/(N+m) − Σ_{p=1}^{m−1} T_{p,m-p},
    T_{p,n}:=(4π/N) n ∫_0^1 (1−v)^(N+n−1) W_p(v) dv ≥0.       (8)

The full mixed sector remains coefficientwise nonnegative by the earlier sum-of-squares proof; hence each column Σ_{p<m}T_{p,m-p}≤4π/(N+m). The positive mixed residual is a universal source minus completed nonzero-output-clock loss. This result is stronger than merely positivity of the total mixed coefficient. The exact same p contributes a positive sign-preserving mass

    S_p:=Q_p^sp/p²=(4π/N) ∫_0^1 (1−v)^N W_p(v) dv/v².

Since Σ_{n≥1} n v²(1−v)^{n−1}=1 for 0<v≤1, positive Tonelli proves

    Σ_{n≥1} T_{p,n}=S_p.                                      (9)

For S_p>0, normalized T_{p,n}/S_p is a mixture of the probability law n v²(1−v)^{n−1}, n≥1, with v distributed by normalized (1−v)^N W_p(v)dv/v². Thus the EXACT common-Haar cot mixed sector is a **conservative renewal redistribution** of sign-preserving cross log-energy, negative transfers to later output clocks and universal positive zero-clock injection. Both Q_sp,Q_mix themselves still nonnegative as earlier; no claim that negative transfers are separately positive or that all raw orbit products at fixed p have one sign. For any one fixed chosen primitive profile W_{p,profile}(v), ∑_n abs transfer ≤(4π/N)∫(1−v)^N |W_{p,profile}(v)|dv/v² finite by O(v²) and bounded finite W6 coefficients. Identity (9) holds exactly also for these real/complex signed coefficients by absolute Fubini, so its integrated SP plus all nonzero-output MIXED transfer sum is identically zero at fixed p (before any m-dependent external weight). This does NOT allow summation over all p at x=1 without convergence; nor include universal p=0 sector, linear drift, or native stationarity. Radial weighted version follows directly with kernel 1−J, no asymptotic.

## 3. Exact profile specialization to actual selected physical primitive libraries

In the original literal W6 identity p_d=Σ_{γ:eγ|d} eγ Tr T_γ^{d/eγ}, use separate formal marker per primitive to expand (3). For a primitive γ period d, its positive output nonzero cycle series exponent is Σ_{r≥1}(a^(rd)−1)(z^d)^r Tr Tγ^r/r. Its exponent is exactly the local Fredholm ratio det(I−z^d Tγ)/det(I−a^d z^d Tγ) (formal). Marker-degree-one coefficient is (a^d−1) z^d Tr Tγ, negative counterpart conjugated coefficients. Thus if we select disjoint upper/lower distinct primitive collections each appearing exactly once and equal total output periods p (same balanced return-free geometric library as previous physical sources), its exact coefficient in Σ x^p W_p(v) is x^p times original signed physical pair amplitude multiplied by ∏_(upper cycles C)[(1−v)^(d_C)−1] ∏_(lower C')[(1−v)^(d_C')−1]. This is intrinsic original **resulting signed output-clock and primitive name** selection before grouping into scalar transform, not an independently rephased or arbitrary artificial subseries. The factor C^-N represents all zero-output cycles while coefficient x^n (n≥1) after exact subtraction captures precisely additional genuinely mixed insertion clocks. Distinct p or target profiles disjoint in this representation, regardless of original insertion order and input output-clock m. Its signed negative transfer is therefore an actual additive selected subset of the full mixed physical coefficient. This proof uses only first-occurrence target names (no extra common multiplicities); completion with additional common spectators is allowed in the literal formula for any fixed coefficient selection but not needed here.

Use the true actual geometry of 4c3a8f05/57ab4462 and the same sign-twisted class P_k^+(T,T';d) = (1/k!) Σ_{σ,τ} f(σ^-1τ)∏_{σ cycles}(T^{d_C}−1)∏_{τ cycles}(T'^{d_C'}−1), f=∏Z_ℓ, Z1=0. Full geometric label quotient exact k! from intrinsic maximal long-run/cut recovery across both unordered primitive target collections, proper kept chart cells, all durations d split into p, each≫√N. Same connector actual W6 after positive source weight transfer and phase calibrations. Singly rooted Fredholm ground coefficient P_1 uses Tr Tγ, not p_m's rooted d factor (those are canceled by cycle insertion log weights as above). The previous direct physical matched-source trace pair coefficient arises from mixed derivative P_k^+ at T=T'=1, producing d_C d_C' for one-cycle shores and eliminating all other cyclic collections. Exact variable-duration hook identity (sign twist transposes hooks) is

    P_k^+(T,T';d)=k! Σ_r s_(hook transpose r)(Z)/d_r² Tr[M_r(T)M_r(T')^T],
    d_r=binom(k−1,r),  M_r'(1)=−(p/k)I.                        (10)

The bar on original coefficients conjugates physical phases, not formal variables. Actual phase winding difference in original W6 coefficients is retained in connector K_N or exact K_h; common total-clock scalar ζ_N^p cancels. Sign twist (−1)^(#σ+#τ)=sgn relative π exact. In fixed shrinking-ε regime of 9de27c02, R=loglog N, ε=R^-γ, 2/3<γ<1,

    K=floor(A_*R^(2−2γ)), t=p/N, z=εt, M_c=−Z_2 z²≍R^(2−2γ),
    d_i≥L=ceil[(1−ε)p/k], Σ d_i=p, s=p−kL=εp+O(k),
    nDur=binom(s+k−1,k−1), dmax≤Cp/k, nDur k!/N^k=(k/N) z^(k−1)(1+O(K²/(εN))).

All prior uniform chart analytic log H(z)=exp ΣZ_ℓ z^ℓ/ℓ on fixed disk with H^+(z)=exp(M_c/2+o(1)), G(z)~exp(M_c/2)/M_c, D_c≍R², D_c z³→0. If using exact K_h from 57ab instead of first-jet K, same flat Fourier Gram comparison and small-disk Bass bounds apply: additional actual local amplitude e^{T_Δp/2}=1+O(N^-2 logN), phase e^{iT_θh}=1+O(N^-1 logN), HS discrepancy O(√D_c N^-1 logN), negligible for slow chart, pinching and block norms unchanged. Alternatively use earlier reviewed corrected K with uniform relative physical W6 transfer; below absolute budget controls its errors. Thus prior direct selected pair at input p,c, normalized N², is

    P_{p,c}=N^-2 Σ_{k=3}^K N^-k nDur·k! Σ_r [s_(hook transpose r)/d_r²] (p/k)² d_r
            ∼ t²/(N z) e^(M_c/2)/M_c >0.                     (11)

For output m=p+n with ℓ=n/N in fixed positive compact, define the actual selected physical mixed transfer **negative sign as in (6)** (thus its contribution to Q_mix,m/m², not to Q_mix,m/N²) by exact formula after geometric transfer:

   B_{p,n,c}^{mix}=−(4π n/N) Σ_{k=3}^K N^-k nDur·k!
             Σ_r [s_(hook transpose r)/d_r²] E_d B^new_r(d;n),
   B^new_r(d;n)=∫_0^1 (1−v)^(N+n−1) Tr[M_r(1−v)^2]dv.        (12)

No v^-2, no high insertion factorial estimates; all finite colored permutations, mixed clocks, zero-output-cycle common contribution and resulting profile extraction performed exactly in (2)–(7) first. Original normalized output pair generator contribution is (m/N)² times (12). Both control signs of selected mixed coefficients at exact clocks, not full mixed sector (positive via completed sum of squares).

## 4. Endpoint evaluation of actual negative selected output-clock coefficient

Use the PSD wedge identity in 9de27c02 §3 (independent audit 37d6fbaf): for T=1−v, 0≤M_r≤2 min(1,v dmax) I. Thus uniformly in r,d, n∼N,

    B^new_r ≤C d_r dbar²/(N+n)^3, dbar=p/k.                  (13)

For r=0, M0=avg_i[1−(1−v)^d_i]. Taylor with nonnegative v gives 0≤M0≤dbar v and 0≤dbar v−M0≤C dbar dmax v² (elementary 1−(1−v)^d ≥d v−d(d−1)v²/2, by binomial two-term Bonferroni or derivative). Squared error bounded C dbar² dmax v³. Beta integrals ∫(1−v)^(N+n−1) v²dv=2/[(N+n)(N+n+1)(N+n+2)] and cubic analog give

    B^new_0 = 2 dbar²/[(N+n)(N+n+1)(N+n+2)] [1+O(1/k)].     (14)

For last r=k−1, M_last=(1−v)^p[avg(1−v)^(-d_i)−1]. Put w=−log(1−v), dv=e^-w dw. Bracket dbar w+O(dbar dmax w² e^(dmax w)), bounded dbar w e^(dmax w); squared error C dbar² dmax w³ e^(2dmax w). Weight e^−(N+n+2p)w, and N+n+2p−2dmax≥N+n. Therefore

    B^new_last = 2 dbar²/(N+n+2p)^3 [1+O(1/k)].               (15)

Both leading scalar factors independent of individual actual d_i. Error uniform (dmax≲p/k with p,n∼N), n,p fixed compact normalized bands. A finite small k list controlled by (13) and polynomial R coefficient bound.

Nonendpoint derangement hook estimate Σ |s_r|/d_r≤C h_k^+/k, compound Poisson inverse moments Σ h_k^+ z^k/k²≤C e^(M/2)/M² as prior source. With composition count and (13), nonendpoint and O(1/k) endpoint errors in (12) ≤C/(N² z) e^(M/2)/M², because compared to direct P scale we gain 1/N from n/N times Bnew/dbar²~1/N³ and base N^-2. The last row's leading term (15) multiplies original ROW sign h_k(Z), not absolute h^+. Through the same duration count, its signed series ∑h_k z^k/k=∫_0^z(H(v)−1)dv/v=O(1+log(M+2)), finite omitted k polynomial, tail from fixed multiple shrinking disk exp(CM)2^-K. This contribution ≤N^-2 poly(R), negligible relative P/N. The base column portion of (11) equals full P up to relative O(1/M)+o(1) by same interior and signed row bounds. Thus (14) gives

    B_{p,n,c}^{mix} = − [8π n N/((N+n)(N+n+1)(N+n+2))] P_{p,c}
                       [1+O(1/M_c)+o(1)]
                   = −(8π/N) ℓ/(1+ℓ)^3 P_{p,c}[1+O(1/M_c)+o(1)].     (16)

Uniform all charts and fixed positive compact p/N,n/N. Sign strictly negative for sufficiently large N. This is the actual **physical mixed** subset with output resulting-clock p shorter than original input insertion clock m=p+n, thus belongs to the genuine mixed cycle sector and does not include sign-preserving cycles at m.

Physical coefficient error budgets: for each raw target collection pair, the exact mixed output weight in (12) magnitude ≤(4π n/N)∫(1-v)^(N+n−1) min(1,pv)^2 dv ≤C/N (p,n∼N), using at least one cycle each shore. The sign-preserving raw weight for Q_p^sp/p² ≤C (previous beta bound). At each p,n,c raw absolute chart throughput for coefficient (12) is therefore N^-2+o from k! quotient/composition and Δ^(2k); all source/collar shadow errors exp-small after exp(O(KlogN)) schedules. Previous uniform relative literal W6 transfer gives N^-3+o error per p,n,c; summing ≤CN charts still N^-2+o per p,n, negligible to actual negative P/N scale (global P superconstant). Summing O(N²) p,n clocks gives at worst N^o error, negligible relative selected superlinear magnitude. If using 57ab common literal source density and exact K_h as above, dropping R_N incurs O(kN^-3/2), so per p,n,c N^-7/2+o; across O(N³) charts,p,n global N^-1/2+o=o(1), actual exponential transfer errors still negligible. This optional absolute refinement uses exact pressure zero and common density, not relative first jet for whole sums. All sign grouping occurs after exact finite Haar/clock transform; no asymptotic high insertion expansion. Physical label uniqueness at each resulting p and mixed output m follows by recovered geometric profile and distinct formal output-clock coefficient; different p contribute disjoint resulting clock groups, thus can be summed additively.

For fixed original output band m/N∈[5/4,7/4], choose e.g. resulting p/N∈[1/2,3/4], so ℓ=(m−p)/N∈[1/2,5/4], all within fixed positive compacts. Same chart/source geometry and analytic theorem applies to these smaller p (min periods≫√N). Positive aggregate P_p=Σ_c P_{p,c}≥exp(c R^(2−2γ))/R^C uniformly by chart count ≥cN/R^C and (11). For each output m in band, sum (16) over this p interval (Θ(N) integer clocks), multiply (m/N)² for Q_mix,m/N², obtaining actual signed negative selected contribution ≤−exp(c'R^(2−2γ))/R^C→−∞ uniformly. Summing canonical positive w over O(N) original m gives negative superlinear magnitude. By previous completed positive mixed cap O(1) in canonical band, its genuine OTHER mixed complement must be positive with absolute residual O(1). The universal p=0 term alone is O(1) in this band from (8), so this massive compensating positive contribution necessarily arises from other primitive profiles within **nonzero resulting clocks p>0** (before completed block sign negativity). This explicitly locates one negative mixed physical subfamily, rather than identifying a full mixed positive sector with a negative obligation. It does not compensate the sign-preserving positive library at fixed output m, which previous analysis shows must be compensated within other SP source families.

Finally for a fixed input p profile, (16) on proportional offsets matches exact conservation (9): limiting transfer shape in ℓ is (2ℓ/(1+ℓ)^3), positive density with integral 1, but no extrapolation of asymptotic (16) to arbitrary huge or vanishing ℓ is needed for either exact conservation or canonical negative mixed family. The unweighted cancellation across ALL output n for any fixed profile follows directly from (9), no uniformity-in-n approximation. Still open: full native sign-preserving output distributions, density detector lower bound, mixed generator stationarity and complete closed Sine2/J2.

## 5. Independent exact finite controls

`verify_exact_cot_mixed_clock_renewal.py` SHA256 `30f51731151589983fd2a5b4ca0faa54bfad0927d775f2b0a2c4032da592e259`; output `exact_cot_mixed_clock_renewal_finite.json` and optimized output both SHA256 `595c95e49d9c0557295e8f0cd21276a47ce38725de27074c4edd99a60dd8cc2c`, byte-identical normal/O PASS. Exact Gaussian-rational circle roots (including nontrivial phases and repeated roots) N=1..5, m=1..5, no floating tolerance. Independently enumerate old mixed sum-of-squares multiindices g_i(v,z)^α times A_v(z), integrate exact Beta polynomials, compare new renewal formula and verify column capacity, 100+100 checks. Build C(x,u) from quadratic recurrence in formal x with polynomial u, C^-N zero-output coefficients integrated exactly to N/(N+m), 70 checks. Random signed polynomial profiles divisible v² (not all positive) transformed directly via C^-N W(1−(1−u)/C) and independently via negative output-offset series, 240 checks all n=0..5. Exact finite row cutoff plus tail identity for negative-binomial kernel and endpoint masses, 120+50 checks. Total 680 checks. These establish exact finite algebra consistency; the physical asymptotic sign and source membership are analytic arguments above, not inferred from finite replays.
