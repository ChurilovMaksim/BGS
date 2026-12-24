# Actual native critical Jackson count-covariance defect recovers near-gap profile, including Pell-resolved signed increments and an explicit canonical divergence test

**Stable claim:** BGS-TRACE-1182


## 1. Exact critical cutoff covariance and weight limit

Keep actual H from TRACE-1158 (H~log N, pressure-envelope cutoff), L=N²/H, T=5N/41, z_m=m/T mod1. Write p_m=Tr U_N^m. For fixed c>0 take Jackson cutoff K=⌊cL⌋, with exact taper c_{K,m} as TRACE-1156. Its continuous limit is
C(x)=1−(3/2)x²+(3/4)x³ for 0≤x≤1,
C(x)=(2−x)^3/4 for 1≤x≤2,
C(x)=0 for x≥2.
Indeed TRACE-1156 exact discrete cubic with n=K+1 and D_n=(2n³+n)/3 gives c_{K,m}→C(m/K) uniformly on bounded m/K (including seam; denominator asymptotics). Define A_c(t)=(1−C(t/c)²)/t², continuous value 3/c² at t=0. For fixed 0<c<Ccut<∞, A_{c,Ccut}=A_c−A_Ccut=(C(t/Ccut)²−C(t/c)²)/t²≥0, compact support t≤2Ccut. Both derived from monotone discrete Jackson. Bounds |A_c(t)|≤C_c min(1,t^−2); discrete A_{N,c}(m/L)=(1−c_{K,m}²)/(m/L)² same envelope uniformly m≥1 by exact inner formula (1−c²)≤C min((m/K)²,1). For t away0 on compact intervals uniform convergence; no need uniform at t=0. Exact integrals:
I_0:=∫_0∞ A_1(t)dt = 12 log2−43/8 = 2.9427661667...
∫ A_c=I_0/c, ∫ A_{c,Ccut}=I_0(1/c−1/Ccut).
Also ∫ t A_{c,Ccut}(t)dt=log(Ccut/c) (difference of scaled cutoffs, integral of C² difference over dt/t, use cutoff ε then scale, C(0)=1, compact support). I_0 algebra from direct polynomial integration of (1−C²)/x² on (0,1),(1,2), plus 1/2 tail; exact symbolic replay produced 12log2−43/8.

Let X_I be literal sharp rooted count on fixed unfolded interval I; Jackson-smoothed count X_{I,K}=J_K*X_I using normalized kernel c_{K,m}. Parseval with uniform root dx/N gives exact mean-preserving second moment deficit
D_N(c;I,J):=E[X_I X_J−X_{I,K}X_{J,K}]
=2 Re Σ_{m>0}(1−c_{K,m}²) |p_m|²/N² hat1_{I,+}(m/N) overline{hat1_{J,+}(m/N)}.
For self I=J positive. To compare K_c,K_Ccut, use D_N(c,Ccut;I,J)=E[X_{I,K_Ccut}X_{J,K_Ccut}−X_{I,K_c}X_{J,K_c}] (same formula with taper difference c_{K_Ccut,m}²−c_{K_c,m}²). Both exact physical. All sums absolutely convergent for fixed N (sharp BV coefficients O(1/m), finite p_m≤N).

Write endpoint incidence s_I(v)=−1 left, +1 right; zero interval cancellation. Then hat1_{I,+}(m/N)/N=(2pi i m)^−1 Σ_v s_I(v) e( m v/N). Therefore with A_{N,c} discrete weight,
D_N(c;I,J)=1/(2pi² L²) Σ_{m>0} A_{N,c}(m/L)|p_m|² Re Σ_{v,w}s_I(v)s_J(w)e(m(v−w)/N).
In self length ℓ, this is 1/(pi² L²) Σ A_{N,c}|p_m|² [1−cos(2pi mℓ/N)]. Same identities for finite cutoff increment using A_{N,c,Ccut}.

Weight transfer to critical limits rigor: TRACE-1158 uniform shifted block bound L^−2Σ_{m in any block length≤L+2}|p_m|²≤C controls t>R tail by Σ j^-2. Near t≤δ, A_{N,c} bounded and critical full rectangular limit mass≤δ along profile subsequence; send δ→0. On compact δ≤t≤R, uniform taper convergence. Magnitude-one endpoint phases/residue tests do not affect errors. Hence all formulae below apply to these continuous but noncompact weights. For W6 diagonal with finite Ccut compact support, error sum o(1) as in TRACE-1158; for sharp infinity cutoff do NOT separately subtract divergent all-clock diagonal.

## 2. Endpoint-shifted profile representation, exact recovery and threshold

Along any native subsequence extracting critical gap profile η_0 from TRACE-1158, one may extract shifted profiles η_d for any fixed countable collection of unfolded offsets d (not only Pell c_r): η_{N,d}=(H/N)(y→(N/H)[y−d]_N)_*ν_N. Same centered arc cap and kernel estimate as TRACE-1158 yields full twisted critical energy limit F_d(t)=∫ e( t u)dη_d(u) for phase multiplier e(−m d/N). Reflections η_{−d} mirror, so Re sign immaterial. Thus for fixed intervals I,J and finite cutoff or sharp deficit,
D_N(c;I,J)→1/(2pi²) Σ_{v,w}s_I(v)s_J(w) ∫_0∞ A_c(t) Re F_{v−w}(t)dt.
For self length ℓ,
D_N(c;I,I)→pi^−2∫ A_c(t)[F_0(t)−Re F_ℓ(t)]dt.
If ℓ is not an atom of a further coarse gap profile ζ from TRACE-1159, then η_ℓ=0 by collapse to atom, giving pure η0 term. Since ζ finite, all but countably many ℓ are suitable; better use following interval-length average avoiding endpoint choice.

For any fixed 0<ℓ_a<ℓ_b, average self length ℓ∈[ℓ_a,ℓ_b] uniformly, write overline D_N(c). Oscillatory cos average over ℓ bounded C min(1,N/m), so on compact positive critical t=m/L it tends zero since N/L=H/N→0; small t and tail controlled as §1. Therefore along scalar profile,
overline D_N(c)→D(c)=pi^−2∫ A_c(t)F_0(t)dt (nonnegative actual limit).
Similarly finite cutoff increment average→pi^−2∫ A_{c,Ccut}F0. Since 0≤F0(t)≤η0(R),
η0(R)≥pi² c D(c)/I_0.
Moreover scale t=c s and dominated convergence yields exact recovery
lim_{c↓0} pi² c D(c)/I_0=F0(0)=η0(R), taking critical subsequence n→∞ at every fixed c first. Direction c↓0 important. For any fixed c, D(c)=0 iff η0=0 (F0 continuous nonnegative, A_c>0 a.e.). If D(c)>γ_3 I_0/(pi² c), where γ_3=35−20√3≈.35898 from strongest TRACE-1159 autocorrelation-mixture conditional threshold, then η0>γ_3, so liminf H V_N/N>0 by that existing compactness bridge. Numeric threshold constant ≈.107/c. No premise D(c)>threshold, or even D(c)>0, proved. This is exact alternative observable: native count variance lost at resolution 1/L, rather than direct rare-gap counting.

## 3. Complete critical Pell-resolved deficit and relation to TRACE-1156

Use common joint profile from TRACE-1158: positive joint clock/residue measure L^−2Σ|p_m|²δ_(m/L,z_m)→G(t,z)dt dz, G continuous 0≤G≤1, F_r(t) Fourier coefficients, Ση_r masses≤1. G(0,0)=Σ_r η_r(R), and for all t,z, G(t,z)≤G(0,0) by absolute bound on F_r. For fixed arc Jres⊂R/Z, restrict D_N to clocks z_m∈Jres, average interval length as §2. Then
overline D_N(c;Jres)→D(c;Jres)=pi^−2 ∫_{Jres}∫_0∞ A_c(t)G(t,z)dt dz.
Arc boundaries limit-null by continuous density; average cos error same absolute bounds. Define B_c(z)=∫ A_c(t)G(t,z)dt continuous. Uniform in z,
lim_{c↓0} c B_c(z) = I_0 G(0,z)
by continuity of G on [0,δ]×circle plus uniform dominated tails. Thus recover *entire* critical Pell-shift mass sequence η_r(R) as Fourier coefficients of this limiting density. In particular iterated small fixed arc Jres about z=0 then c↓0 yields total shifted mass G(0,0)=Ση_r(R) (either order of these iterated limits after N→∞ works by uniform convergence/continuity). At any fixed c,Jres,
G(0,0)≥pi² c D(c;Jres)/(I_0 |Jres|).
Hence if residue-averaged native deficit per arc length exceeds γ_P I_0/(pi² c), where γ_P≈.3795457 from TRACE-1159 all-Pell-shift quotient criterion, full canonical V_N diverges at order N/H (positive liminf H V_N/N). This may detect mass spread among shifted Pell gaps even when direct near-zero mass below γ_3. Again unverified premise.

For intervals whose all endpoints belong to one common Pell-spaced lattice (differences v−w=r D with D=41/5), no interval averaging needed: endpoint factor E_{IJ}(z)=Re Σ s_I(v)s_J(w)e(r z). Critical-resolved deficit on fixed Jres→(1/(2pi²))∫_{Jres} E_{IJ}(z) B_c(z) dz. For finite c<Ccut replace A_c by A_{c,Ccut}; here complete W6 SAME-GEOMETRIC subtraction has joint density t by TRACE-1158, so exact distinct-geometric signed increment limit is
(1/(2pi²))∫_{Jres} E_{IJ}(z)[B_{c,Ccut}(z)−log(Ccut/c)]dz,
B_{c,Ccut}=∫ A_{c,Ccut}G.
This supplies full signed residual at CRITICAL cutoffs cL,Ccut L; the known supercritical TRACE-1156 term with −log ratio appears as its diagonal baseline. For interval length-average, general endpoints cos averages vanish; diagonal averaging gives log(Ccut/c) by same compact weight and oscillation estimate (use m diagonal, on small t near zero controlled by t A bounded). Thus averaged signed self increment limit on Jres =
pi^−2∫_{Jres}[B_{c,Ccut}(z)−log(Ccut/c)] dz.
In particular observed limit of signed averaged increment S(c,Ccut;Jres) satisfies
G(0,0) ≥ [pi² S/|Jres|+log(Ccut/c)] / [I_0(1/c−1/Ccut)].
If RHS>γ_P forces canonical divergence via exact actual 1159; this restates threshold directly in terms of COMPLETE distinct W6 signed energy above diagonal baseline, computable on critical band. No selected positive proxy. Taking Ccut→∞ at fixed c makes B_{c,Ccut}→B_c uniformly by bounded G and ∫(A_Ccut)→0, while signed diagonal log diverges; cannot subtract diagonal in the infinite sharp version without retaining finite cutoff.

## 4. Compatibility with native reduced primitive determinant

Optional additive comparison (from audited TRACE-1148): physical X_{I,K} vs symmetrized corrected projected-zero Jackson polynomial at SAME K=cL differs in L¹ O_I(1/N). Indeed angle matching gives O(1/N) for sharp projected counts, convolution with positive Jackson contracts L¹; radial two-direction Taylor gives O_I(α_j² K/N)=O_I(1/(NH)) because α_j=O(1/N), K~N²/H, kernel bound |α_j|K/N=O(1/H) within prior allowed range. Sup both O(N/H) by sharp local cap and kernel shell bound, hence pair product L¹ difference O(1/H)=o(1). Previous TRACE-1148 primitive library deletion coefficient L² estimate (C) applies at cutoff K≤2N² with identical BV test and |c_m|≤1, summing fewer terms; its error times O(sqrt(N/H)) norm gives o(1), and repeat correction sup small as before. At sharp endpoint use existing symmetric corrected cutoff N² approximation with O(1/N) L¹ and product o(1). Thus scalar D_N(c;I,J) and finite cutoff increments can be computed from difference of corresponding reduced corrected primitive determinant count products, additively o(1), even if true variances unbounded. This is not evaluation of reduced products, and for residue-restricted Fourier covariance apply Parseval projection contraction in L² to removal, but angular/radial L¹ transfer alone may not control residue-projected products (projection may enlarge sup); no residue-restricted corrected transfer asserted here.

## 5. Precise barrier from supercritical information and short pressure

TRACE-1156 supercritical K0≫L to K1≫K0 diagonal cancellation gives full increment o(1). It does NOT force B_c=0 or η mass small because for fixed c increasing, ∫A_c=I_0/c→0, so full critical-to-sharp deficit vanishes as c→∞ for EVERY admissible G, even saturated. Likewise negative signed diagonal baseline beyond critical clocks contains no lower bound on residual B_{c,Ccut} at fixed c,Ccut. Positive native premise must evaluate critical deficit or signed residual at fixed normalized cutoffs, not just extend existing supercritical cancellation. TRACE-651 stronger log prefix can tighten absolute local cap relative H/H' if one insists using old H, but doesn't create positive η. No genuine native numerical mass or exact signed deficit bound has been obtained here. This is a measurable, exact actual bridge and diagnosis of what further estimate suffices.


**Subsequence scope.** A violation for one extracted limiting profile entails the stated positive lower limit along that extraction only; a uniform whole-tower conclusion requires the uniform inequality for all limiting profiles.
