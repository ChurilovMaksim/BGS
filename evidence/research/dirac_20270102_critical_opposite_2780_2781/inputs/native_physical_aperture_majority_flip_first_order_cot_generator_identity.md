# Actual physical-aperture majority eigenstate flip: first-order comparison to the exact isospectral one-level flip

**Native candidate (independent review required).** Keep the literal native odd U_N, actual hard moving aperture P of 62959c7c/758071db at inverse-iterated-log radius, rank r=Na, a=(logN)^-o(1)→0, and their native relative QE/time-average defect σ²≤(loglogN)^C/(a logN)+o(log^-D N). Let J be uniform over the actual eigenbasis (independent of the common uniform microscopic origin Θ). Conditional on J choose h_{P,J} Haar in the actual physical P H orthogonal to e_J (dimension r−1 unless Pe_J=0) and set

    v_J=√(1−a) e_J+√a h_{P,J},
    R_v=I−2vv*.

For every fixed product F_N(U,Θ) of the maintained aligned positive two-height microscopic determinant ratios, the true physical majority-reflection satisfies

    (1/a) E_{Θ,J,h}[F_N(R_v U,Θ)−F_N(R_{e_J}U,Θ)]
                = J_N(F;U)/π + o(1),                         (1)

where J_N is the exact cot-level Lebesgue principal-value generator of the maintained gauge-free rank-one source (full Haar direction in its definition). In particular the entire first-order difference from the exact diagonal one-level π flip is the genuine signed generator, not automatically zero from physical relative QE or ordinary conjugation. This is a new actual fixed map comparison using physical aperture vectors; Haar is not the physical input premise. No stationarity is asserted: proving the left side vanishes would give the missing actual generator identity. No count UI or unit component density is assumed for (1).

The proof combines a first-order accurate physical majority probe comparison and a new uniform Poisson-mixture to cot-generator estimate even in the presence of the escaped Hilbert gauge. This is stronger than the fixed-ε general comparison 2a1154c4.

## 1. Quantitative native macro discrepancy and physical Haar cot coupling

Let T=floor(c logN) with small fixed c. TRACE113 genuine |Tr U^j|≤C ρ^j on 1≤j<T and elementary Erdős–Turán interval discrepancy inequality for circle characters give

    D_N:=sup_arc |N^-1 #{θ_j in arc}−Haar(arc)| = O(1/logN).

Indeed choose c so ρ^T=o(N/logN); the finite Fourier bound is C/T+C Σ_{j≤T}|TrU^j|/(Nj). Thus D_N=o(a). All macro arc placements, including those depending on Θ, obey this deterministic bound.

From the actual 758071db local projected Gram coupling take v Haar PH and h_* full Haar H with the same Θ. Conditional marginals are always exactly Haar in their spaces (so each is independent of Θ marginally). Write F_v(ϑ)=Σ_j |〈v,e_j〉|² cot((ϑ−θ_j)/2), fixed sign convention. We need the quantitative improvement

    sup_{|x|≤X} E min(a^-1, |F_v(Θ+x/N)−F_{h_*}(Θ+x/N)|) = o(1),             (2)

with X=(logN)^{1/16} (fixed constants absorb 2π). Here is a direct audit of the earlier coupling at this moving window and truncation. Put R=(logN)^{1/4} and η=(logN)^−1/8. Let J_loc denote original labels within R/N of Θ. The maintained relative time-average defect and spectral stripe imply

    E_Θ ||a^-1(〈e_i,P e_j〉)_(i,j∈J_loc)−I||_HS² ≤ C R σ²,
    E|J_loc|≤C R.

On the event that the Gram operator error is ≤1/2, the Gaussian coupling of 758071db, with scaled coordinates Y_i=√N〈e_i,v〉 and Z_i=√N〈e_i,h_*〉, gives E_good Σ_{i∈J_loc}|Y_i−Z_i|²≤C(Rσ²+R/r). On the bad event (probability O(Rσ²)) use arbitrary coupling, paying at most a^-1 in (2), hence o(1). Exclude a pole within η/N of ϑ=Θ+x/N, probability Cη by exact intensity (uniform x); its truncated cost η/a=o(1). On remaining events local cot difference is bounded in absolute value by ||Y−Z|| times the square root of Σ(|Y_i|+|Z_i|)² |cot((ϑ−θ_i)/2)/N|². The expectation of the latter sum on distances ≥η/N is ≤C/η by exact uniform origin, conditional Haar second moments p_i/a and 1, and Σ p_i/a=N. Cauchy–Schwarz bounds the expected local error by C sqrt((Rσ²+R/r)/η)=o(1), uniform |x|≤X.

For the far part use the original 758071db conditional Haar quadratic-form variance, with the omitted angular region defined by J_loc; |x|≪R leaves the distance cutoff ≥R/(2N). Conditional fluctuations have integrated variances ≤C/(aR) and C/R, respectively. Their expected absolute sizes vanish. The full deterministic mean difference is the cot transform of the signed weights d_j=p_j/r−1/N, total absolute mass ≤σ. The exact weighted Cot/Cauchy law, splitting positive and negative signs, gives tail ≤Cσ/u; hence its absolute expectation truncated at a^-1 is O(σ(1+log(1/(aσ))))=o(1). Subtracting the local deterministic mean difference costs at most C sqrt(Rσ²/η) off the same pole event, using the local Gram diagonal square and the same exact cot-square integrated bound (without random weights). Bad-event truncation handled as above. This proves (2). All rates here use a,σ from the actual iterated-log physical aperture, not QE at a polynomial or Planck aperture.

## 2. Remove the selected local direction at cost o(a)

Let q_J=P e_J/||P e_J|| if nonzero. From v define h=(v−q_J〈q_J,v〉)/sqrt(1−|〈q_J,v〉|²), conditional Haar on PH∩e_J^⊥; if Pe_J=0 set h=v. This is exactly the required physical majority direction distribution. Choose J independent of conditional v,h_* given Θ (equivalently by the quantile below using a fresh independent T). Since v conditional Θ is Haar, v,J are independent of Θ in their marginals. Uniform conditional E_v ||h−v||≤C/√r follows from the Haar first-coordinate square mean 1/r and the elementary normalized projection estimate. The two spectral weight arrays have total variation difference ≤2||h−v||. Conditional on fixed v,J, their signed cot transform under uniform Θ therefore satisfies weak-L¹ bound C||h−v|| by the exact weighted Cauchy law for positive and negative weights. This remains true at any offset x. Consequently

    sup_x P(|F_h(Θ+x/N)−F_v(Θ+x/N)|>b_N)
                ≤ C/(b_N √r)=o(a),                        (3)

for instance b_N=N^-1/8. This removal estimate is uniform even for the J values that are resonant in the subsequent secular comparison. It does not presume independence of h and J or ignore the projection Pe_J.

## 3. First-order exact majority flip comparison with the Haar Poisson mixture

At each angle ϑ, exact π-reflection secular field is

    F_{v_J}(ϑ)=(1−a)cot((ϑ−θ_J)/2)+a F_h(ϑ),

because h⊥e_J. Let u_J=−(1−a) cot((Θ−θ_J)/2)/a. Conditional on Θ,v,h_* the selected J is uniform and independent of v,h_*; by uniform macro discrepancy the distribution function of u_J differs by O(D_N) from the centered Cauchy distribution of scale s=(1−a)/a (cot preimages of real intervals are circle arcs). Couple it by a fresh common quantile T to an independent Cauchy u of scale s. Then for any real threshold depending on Θ,v,h_* but not T, the two cutoff indicators for u_J and u differ with probability ≤C D_N conditional on these variables. This works at all offsets with the same T; conditional J is uniform so the independence required in §2 is preserved.

For |x|≤X exclude dist(Θ,θ_J)≤a², unconditional probability O(a²)=o(a), because J independent of uniform Θ. Off this event the change in scaled cot-level from Θ to Θ+x/N is at most C X/(N a^5)=o(1), by the cot derivative bound (the offset ≪a²). Also exclude the physical removal error event (3). Thus the sign test for F_{v_J}(Θ+x/N) at zero differs from the sign test for F_{h_*}(Θ+x/N) at u_J only if u_J lies between F_v and F_{h_*} with endpoints enlarged by o(1)+b_N. Conditional on Θ,v,h_*, the probability of this event is bounded by

    C a min(a^-1, |F_v−F_{h_*}|+o(1)+b_N)+C D_N,

because the fresh target Cauchy law has density ≤C a and empirical discrepancy O(D_N). By (2) its expectation is o(a), uniformly |x|≤X. Compare u_J to the independent u using quantile threshold discrepancy, another O(D_N)=o(a). All estimates used only finite actual fields; no fixed-level infinite process convergence is needed. The phase ψ defined by cot(ψ/2)=u has density P_{1−2a}(ψ)/(2π), exactly the Poisson law by the elementary Cauchy transformation.

Exact interlacing expresses the count-step difference between a reflection and original spectrum as the secular sign indicator plus an irrelevant common step constant, for each interval and one consistent orientation; multiplicities leave the unchanged labels. Thus for the complete positive ratio test F=e^{-Σ_j g_N(x_j)}, difference of the exponents of two reflected arrays is bounded by the integral of |g_N'| times their endpoint-indicator disagreement (integrate by parts in the periodic count-step representation; constants vanish). The fixed radial profiles have uniformly bounded derivative L¹ and unfolded tail ∫_{|x|>X}|g_N'|≤C X^-2 by the exact Poisson kernels, as in the maintained generator source. Both F are in [0,1], so their difference is bounded by the exponent difference. Integrate expectations; the inner-window mismatch is o(a) uniformly, outer contribution O(X^-2)=o(a). We have proved

    E F_N(R_v U,Θ) = E_{Θ,h_*,ψ∼P_{1−2a}} F_N(R_ψ(h_*) U,Θ)+o(a).         (4)

The diagonal J-flip changes just one original eigenangle by π; its expected effect on the positive profile exponent is ≤C/N (old and new single-particle profiles have uniform O(1) unfolded integral), hence on F likewise o(a). This is the exact comparison with the isospectral conjugation of the diagonal flip: if S is any unitary taking e_J to v, then S R_{e_J}U S*=R_v S U S* is isospectral to R_{e_J}U. Formula (4) compares R_v U to that spectrum at the correct first-order scale; it does not erase the difference through an invalid conjugation argument.

## 4. General uniform Poisson-mixture to cot-generator convergence, including the escaped conjugate gauge

This argument works uniformly for EVERY finite spectrum, any N, and a→0, for any fixed maintained product of aligned positive ratios F. Use notation from `gauge_free_cot_level_rank_one_levy_generator.md`: for full Haar marks and fixed Θ, put Y=Im H_{h_*}(w_0), Z(w)=−(Im H(w)−Y)+i Re H(w), and p(u)=P_Z(u)−1, where P_Z is its finite ratio update at translated real cot level u=z+Y. Interlacing gives bounded |p|≤C, F≤e^{-c R_N} for the original reference positive density. With W=max|Z(w)|, the prior exact centered field comparison and Haar conditional moments give E_v W^k≤C_k R_N^k for each fixed integer k. On |u|≥2W ordinary rational Taylor gives |p(u)|≤C W/|u| and |p(u)+p(−u)|≤C W²/u². Thus F-weighted symmetric absolute expectation is uniformly O((1+u²)^−1) (use conditional Markov on the complementary event, exactly the prior gauge-free generator estimate). Also E F²(1+W)^2 is uniformly bounded. For the uncentered gauge Y, conditional on any fixed direction the interior Herglotz field is the Poisson harmonic extension of its positive probability spectral measure and conjugate part; the scalar circle Hilbert transform weak-(1,1) estimate applied to the nonnegative Poisson-smoothed density of mass one gives P(|Y|>M)≤C/M uniformly in N and direction. This is the same classical weak-L1 fact as the earlier determinant phase transfer. No absolute first moment of Y is assumed, and Y need not have a canonical weak limit.

The Cauchy target density g_a(z)=s/[π(z²+s²)] with s=(1−a)/a yields normalized density f_a(z)=g_a(z)/a = [π(1−a)]^-1 (1+(z/s)²)^−1. By exact determinant ratio formula and u=z+Y,

    (E F_after−EF_before)/a = E F ∫_R p(u) f_a(u−Y)du.     (5)

Split integral into symmetric and antisymmetric parts on u>0. The symmetric part uses (p(u)+p(−u)) times (f_a(u−Y)+f_a(−u−Y))/2. The weight is uniformly bounded, and for any fixed u it tends to 1/π in probability uniformly over spectra by the weak-L1 bound on Y. Since p is bounded, compact u integration is uniform; tail is controlled by the preceding symmetric absolute expectation. This converges to J_N(F;U)/π up to o(1), uniformly (J_N itself depends on N,U).

For the antisymmetric part, use |p(u)−p(−u)|≤C min(1,W/u) (increase C at W=0). Split on |Y|≤s^β, fixed β∈(0,1), and its complement. On the good event, for u≤2s the weight difference is ≤C |Y|/s by bounded derivative of f_a; the integral of min(1,W/u) up to 2s is ≤C(1+W)log(2+s). For u>2s, |Y|≤s/2 eventually and the derivative is bounded C s²/u³, so the weighted antisymmetric integral is at most C(1+W)|Y|/s, by integrating u^-4. Thus its expected F-weighted absolute size is O(s^{β−1}log(s+2))=o(1). On the bad event, the sum of absolute weights is bounded by two translated positive Cauchy envelopes. Uniformly in translation Y, the integral of min(1,W/|u|) times such envelope over the real line is at most C(1+W)log(s+2): both nonnegative majorants are symmetric decreasing about their centers, so their overlap is largest when centers coincide (prove by intersecting centered interval superlevel sets and layercake), and the centered integral is elementary. Cauchy–Schwarz and weak gauge tail therefore bound this bad contribution by C log(s+2)s^-β/2=o(1). This proves from (5)

    sup_{N,U}|a^-1(EF_after−EF_before)−J_N(F;U)/π| →0.     (6)

The limit a→0 is genuinely uniform over finite spectra, including those with escaped Hilbert gauge or lost weak intensity. It is not a weak semigroup stationarity theorem; it is a uniform one-step generator approximation. The translation by Y is used only inside the analysis of the independent target integral; the applied phase was the independent Poisson law, never chosen adaptively from Θ.

## 5. Conclusion and actual remaining term

Combine (4), the O(1/N) harmless selected diagonal flip, and (6) at the actual aperture fraction a. This proves (1). In particular, relative QE and physical localized probe construction do not by themselves make the first-order difference from exact one-level π flip vanish; the remaining term is precisely the realization-independent signed cot generator J_N. Establishing o(a) of the left side's unnormalized signed expectation by actual physical dynamics would give the full desired J-stationarity hierarchy, without a separate escaped-gauge or full Haar-probe hypothesis. The previously maintained density detector and generator-core theorem would then apply if their actual premises are verified. No such cancellation is established here, so neither J₂ nor Sine₂ is claimed.
