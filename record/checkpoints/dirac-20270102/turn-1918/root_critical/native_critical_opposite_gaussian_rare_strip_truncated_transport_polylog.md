# Rare-strip-strength native critical opposite Gaussian real-cot coupling

**Candidate, independent audit required.** In cc3466d5, 8860468f, 986e8d9d, and 0b5b74c6, the actual root-dependent structured Gaussian at original opposite strip width a was coupled to a full independent Haar probe including real cot fields, in probability. Here strengthen this to the truncated first-moment scale required by the *rare* majority-reflection transfer. Let a be the literal inverse-iterated-log aperture fraction, Θ common uniform; g fixed nonnegative smooth compact support, c_g>0, ω uniformly separated. All notation as before. There is a coupling of v=ξ/||ξ|| (actual critical covariance B=P E_{Θ+ω,g}^{(a)} P) and independent full Haar h such that, at each fixed real unfolded offset u,

    E min(a^-1, |Σ_j (N|v_j|²−N|h_j|²)k_N(u,x_j)|) → 0.             (1)

In fact the estimates are uniform for |u|≤(log N)^{1/16} (individual expectation, not supremum over u), and for ω in a fixed separated compact. This is stronger than convergence in probability; it enables integration over a uniform selected eigenlabel threshold whose rare strip has width a. It still does not assert invariance, stationarity, or a majority reflected generator value without the required label/probe construction.

## 1. Quantitative asymmetric window covariance estimate

For definiteness fix large finite constants B,J>0; let the large spectral window M_* of radius R_*=(log N)^2 around Θ, and any small interval I contained in it, length ℓ with a^J≤ℓ≤2R_* (constant factors allowed), center u relative to Θ. Let M_I be its sharp projection. Then uniformly these windows, and uniformly separated ω, for some η'>0 depending only on the native positive recurrence exponent,

    E || M_*(R_Θ−I_N) M_I ||_HS² ≤ C ℓ a^{2η'},   R_Θ=B_Θ/(a² c_g).       (2)

The symbol R_* for window width is not R_Θ matrix. To verify (2), repeat 8860468f §1 using the actual Wick auxiliary-window proof from 3c474cef turn-1854. Put D=P(E_opp−a c_g I)P, a fixed smooth micro profile f≥1 on I after scaling ℓ/N, and the same auxiliary positive profile S of width b=a^K around the shifted origin at center u. It dominates the whole M_* since R_*/N≪b, valid uniformly including the smallest ℓ. Then Tr(M_I D M_* D)≤Tr(M_f D S D) by positivity in each of the two projections (D Hermitian). The Fourier coefficients of M_f are (ℓ/N) fhat(ℓ q/N)/(2π), so all tail and hard/soft errors of that source are scaled by ℓ, including α→α_0 replacement O(ℓ²(D0+b^-2)/N)=ℓ N^-1+o(1) for ℓ≤2R_*. The separated two-pair calculation gives squared scalar [Σ_{d≠0} β_d e^-idω' r_d]^2=O(a^{4+2η_0}) where r_d=a²+cov and Σ_{1≤|d|≤D0}|r_d−a²|=O(a^{1+η_0}); the one-sided constant baseline is O(a³) or smaller. Decrease η_0<1 if necessary. Choose b exponent K sufficiently bigger than A+2+2η_0 for the close-pair error to be O(a^{4+2η_0}); all other negligible errors beat any fixed power a as in that proof. Thus E||M_* D M_I||²_HS≤C ℓ a^{4+2η_0}. Shifting origin by 2πu/N leaves separation uniform. For P-aI decompose via K_T(P); on ran M_* all U^t close to central phases by O(T R_*/N), so E||M_*(P-K_T)M_I||²_HS≤C ℓ(T R_*/N)^2. For K_T-aI use E Tr(M_I (K_T−aI)^2 M_I)=ℓ tr_N(K_T−aI)^2, and quantitative relative QE in turn-1627 §1 makes this smaller than ℓ a^L for any fixed L. Combine with R_Θ−I = D/(a² c_g)+(P-aI)/a. This proves (2). The implicit constants can depend on fixed B,J, but no condition number or count moments enters. The same proof with both windows equal I holds at every center whose angular distance from Θ is at most fixed fraction of the opposite separation, for any ℓ∈[a^J,1] and larger fixed width, with quantitative (2) and trace-norm by exact expected rank ℓ. In particular

    E Σ_{j∈I}|R_jj−1| ≤ C ℓ a^{η'},     E Tr(M_I R)≤C ℓ.            (3)

## 2. One Gaussian coupling controlling *all* meso-to-submicro bins

Couple z*=M_* z=S_*^{1/2}G_* with G_* standard, S_*=M_*R M_*, and extend full z and independent reference Gaussian G by conditional Gaussian disintegration as before. Crucial stronger inequality is the operator functional-calculus bound (S_*^{1/2}−I_*)²≤(S_*−I_*)², because (√λ−1)²=(λ−1)²/(√λ+1)²≤(λ−1)² for λ≥0. Consequently each I⊂M_* satisfies

    E || M_I (z−G) ||² ≤ E ||M_*(R−I) M_I||²_HS ≤ C ℓ a^{2η'}.

E||M_I z||²=E Tr(M_I R)≤Cℓ, E||M_I G||²=ℓ by (3). Cauchy yields EΣ_{I} ||z_j|²−|G_j|²|≤C ℓ a^{η'}, in the SAME coupling for every such I. This row-local control rules out the loss of a large-window global coupling estimate at rare pole intervals.

Fix |u|≤(log N)^{1/16}, let δ=a^J with J>2, choose R=a^-B (B>0). The common origin has P(any level within δ of u)≤2δ. On complement split δ≤|x_j−u|≤R/2 (R≪R_*, so these bins lie in M_*) in dyadic annuli lengths between δ and R (two intervals per scale). Use |k_N(u,x)|≤C/dist and the above coupling bounds on each dyadic interval; total expected absolute difference in this local truncated sum is O(a^{η'} log(R/δ))=o(1). Same holds for the mean correction R_jj−1 by (3). On the pole event, truncation at a^-1 costs ≤2δ/a=o(1). No global L1 assertion at the poles is made.

## 3. Far centered stochastic tails at real offsets

The centered variables d_j=|z_j|²−R_jj obey exact conditional Wick covariance |R_ij|² as in 8860468f. Outside R/2 the growing-width estimate there and conditional Minkowski argument apply also for the real kernel, now away from poles, giving mean absolute centered fluctuation ≤C R^-1/2+O(N^-1/4/a); same for independent G. Thus the entire difference F_z−F_G differs from the deterministic mean field F_R−F_I by a truncated L1 term o(1), from §2 and the far centered tails. We must control the full real deterministic mean field at this stronger scale; a mere weak-convergence argument is insufficient.

## 4. Mean field: scale-uniform Hilbert defect and a microscopic smoothing cutoff

Let ε=a^K' with K'>J+2 fixed; use (3) also for widths ε, increasing the fixed J in (2) if necessary. Define F^ε(Θ)=Σ(R_jj−1)k_N(u+iε,x_j). The imaginary kernel is bounded by C ε/(ε²+dist_N(x,u)²) uniformly N. Cover the region within fixed angular separation radius by intervals of width ε centered on shifted origin windows; (3) gives expected absolute mark error≤C ε a^{η'} per interval. Sum integrable kernel envelope to obtain E|Im F^ε|≤C a^{η'}+O(ε/N) (far macro total ETr R=N). The exact Fourier sign-defect proof 986e8d9d §§1–3 remains valid uniformly for w=u+iε: factors exp(i2π q u/N)exp(−2πε q/N) have modulus ≤1, and for q≤D can be replaced by 1 at error O((1+|u|)D/N), uniformly for |u|≤(log N)^{1/16}, independent of ε. The pure imaginary q=0 trace term λ−1 has E absolute smaller than any fixed power of a by quantitative relative QE turn-1627 §1 and cc3466d5 §2. The nonpositive sign defect is O(a^{η_1}) for some η_1>0 (zero-net GK plus Abel O(a), nonzero short marked traces and tails superpoly in a). Therefore the weak-type calculation gives

    P(|Re F^ε|>t) ≤ C a^{η_2}/t  for all t>0,

with decreased η_2>0 (bounded defect also satisfies weak bound), constants uniform as above. Integrating min(1,C a^η2/t) for 0<t<a^-1 yields E min(a^-1, |Re F^ε|)≤C a^η2(1+log(1/a))→0.

On complement of the δ pole event use cot difference bound C ε/dist²; cover the inner angular region by δ-width bins (3) for absolute positive marks R and 1, giving EΣ_{dist≥δ}|R_jj−1||k_N(u+iε,x_j)−k_N(u,x_j)| ≤ C ε/δ+O(ε/N). Pole event truncated cost O(δ/a). Thus E min(a^-1,|F_R(u)−F_I(u)|)→0. Combine with §3 to get the same truncated transport between unnormalized z and G at real u.

## 5. True unit norm and reference Haar

Quantitative mean concentration λ−1 in L1 beats every fixed power of a by previous relative QE and D_N/a. Gaussian norm residual has mean deviation O(L_N^-1/2), also beats every fixed power a. Therefore for any fixed M, P(|Z−1|>a^M)=o(a^M), using a sufficiently high power in the mean bound; same for ||G||²/N. The independent G real cot field has weak-L1 norm uniformly bounded: G/||G|| is full Haar independent of Θ and independent of ||G||, and the exact weighted Cot–Cauchy identity gives Cauchy for normalized weights; multiply by independent positive norm factor of expectation one. On good normalization event, if Δ=F_z−F_G then F_v−F_h is bounded in absolute by 2|Δ|+C a^M |F_G|. Its truncated expectation tends to zero from transport of Δ (changing truncation by constant preserves o(1)) and integrating the Cauchy weak tail; bad event costs o(a^M)/a. Take M>2. This proves (1), genuinely at critical opposite width with no count UI or stationarity. Every rate used is a positive power of a or better, so the truncation a^-1 is essential and valid; no extrapolation of the off-real convergence rate to real poles without a pole exclusion.
