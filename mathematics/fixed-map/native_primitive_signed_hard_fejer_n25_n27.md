# Literal primitive signed mixed hard Fejér contrast: levels 25 through 27

**Claim ID:** BGS-TRACE-1001. 21 December 2026. Finite native theorem. Uses the identical native pair stencil, primitive positional center, time scales and full hard terminal of TRACE-995 / PR #388, and proves a separate phase-adapted version as well. This does not evaluate the asymptotic effective near model or any of the unprojected remainder.

## 1. Statement; what is signed and what is removed

Let p=41, n∈{25,26,27}, N=p^n, T=5N/41, h=8T, U=exp(iN·10^-80 A_N)M. Use TRACE-995's actual operators W1=Ad_U⊗I, W2=I⊗Ad_U, W=W1W2, and bare variants with M. The basis order is (+,−,+,−). D is the union of the two positional matching projections, F=D(I−Π_c) for the average Π_c of simultaneous translations by (N/41)Z_N. F lies in Q, the complement inside D of I and the swap; those two invariant lines reduce compressed causal blocks, so D or Q gives the same F matrix elements throughout. Let E be the exact full spectral cut |W−1|≤1/(2T); E°=E−1_{W=1}. Take the exact TRACE-995 stencil
   X=W1^b1 B(W1) W2^b2 B(W2)(I−W1^q)(I−W2^q),
   b1=(5N−1)/4, b2=(7N+1)/4, q=(N+1)/2,
   B(z)=Σ_{|s|≤8} s(9−|s|)z^s/240.
Use C(z)=D(I−zW)^−1D on ran D, G=C^−1, R(G,θ)=Σ_{j<h}(1−j/h)G_j exp(−ijθ). For a joint pair eigenquartet ψ_a, let Wψ_a=exp(iθ_a)ψ_a, Xψ_a=x_aψ_a, f_a=Fψ_a. The observable is
   Y=h Re Σ_{ψ_a∈E} x_a ⟨f_a,R(G,ϑ_a) f_a⟩,
where ϑ_a=0 is the original frozen TRACE-995 chronology and ϑ_a=θ_a is the physical phase-adapted chronology. We also allow the operator in the middle to be its Hermitian part, as in the original TRACE-995 definition, and E may be replaced by E° or by the cut that drops just its directed-opposite label quartets. The proven inequalities in all these choices are
   Y<−0.13333 N² at n=25, Y<−0.1333 N² at n=26, and Y<−0.1169 N² at n=27. For the frozen version at n=27 the strict bound is −0.1313 N². Sections 2–6 give the common comparisons and preliminary numerical guards at n=25,26. Section 7 strengthens the phase estimate and supplies the revised finite guards at all three levels.
For the original frozen version alone, the normalized full-cut error from exact bare is <1.25·10^-6 and <10^-4 at n=25 and n=26 respectively. No approximation of X by a magnitude has been made; |x_a|≤4 is used only to estimate perturbation errors. The model remains at exactly the same τ and native A_N.

## 2. Physical (not spectral-gauge) one-particle power bound

Use the level-uniform coarse arithmetic in TRACE-980 §3 (also used in TRACE-982) and the dynamical two skew gauges of TRACE-813 §§1–4 with the full low quadratic part kept. Then do the one-seam multicut static comparison in [TRACE-997](native_multicut_fixed_angular_transport_through32.md). Set Λ=100 at n=25, Λ=10^6 at n=26. On the fixed mean-cost admissible seam the comparison is
   ||U−ZΩZ*||_{1,norm}≤E_res/T,
   Ω=μ exp(i(D0+V0)/T), M=μ exp(iD0/T), [D0,V0]=0, ||V0||_{2,norm}≤γ.
Here D0 is 2π times a bare-grid lift, and Z is the product of the small skew gauges up to the commuting midpoint factor. The midpoint factor can be moved to the right of the gauge product, conjugating the other factors without increasing their HS sizes; it commutes with M and with V0 (it is scalar on each bare grid eigenspace), and can therefore be omitted. Then ||Z−I||_{2,norm}≤d_Z, the sum of the budgets on the two dynamic gauges and the static gauges. This keeps the physical position coordinates when comparing powers. It does NOT use an eigenvector alignment chosen by spectral transport.

For reproducibility, put s=N·10^-80, σ=66037/160000, κ=s²T, b=150s, hd=s sqrt(σ T/(8Λ)), d2=2b hd+bs, h2=180s²T/(2.8Λ), c=s+d2, γ=sqrt(σκ)+180κ/sqrt(Λ). Dynamic contribution to E_res is T[2b³+2b hd²+4b²hd+h2(2c+d2)+c d2]. The same-seam opening/midpoint bridge contributes at most 42Λγ sqrt(2Λ+1)/T. With S=Λ, repeat C=ceil(S/16), S←C until S=1; each discarded band contributes γ²[2sqrt(2C+1)+sqrt(2(S−C))]/(π sqrt(2C)) to E_res and γ/(π sqrt(2C)) to d_Z. Final C=0 contributes γ²(2+sqrt(2))/π and γ/π respectively. The exact static integration is exp(−K)(D0+Fband+Gband)exp(K)−(D0+Fband)=∫₀¹exp(−tK)([Fband,K]+t[Gband,K])exp(tK)dt, with [D0,K]=−Gband, K_j=−G_j/(2πj). These are unitary comparisons in normalized nuclear norm, not trace-only scalar estimates. In particular S is not re-cut on another seam. Exact inherited guard checks: with a=1.151, H=9/8+128(n−1), J=9/8+32(n−1), a²[sqrt(2H)+sqrt(2J)(1+6Λ/T)]<180, 125a<150, b<0.1, 4·41^floor(n/2)Λ<T<10^51 and T odd. The accompanying rational replay guards those conditions and the level-dependent constants.

Below all HS and nuclear norms and traces are UNNORMALIZED unless marked. Write (g*,e*,d*)=(1,7,2) and (1700,30,000,000,1020), respectively, for strict caps on (sqrt(N)γ, N E_res, sqrt(N)d_Z). For any integer m, t=|m|/T, physical telescoping gives
   ||U^m−M^m||_2 ≤ 2d*+g* t+sqrt(2e* t) ≤ A_m = a0+b0 t.
Indeed the reference-unitary power difference is bounded in nuclear norm by t e*, which converts to HS²≤2t e* since the unitaries have difference op≤2. The commuting onsite cost is ≤t g*. The pair (a0,b0) is (6,3) at level 25, using sqrt(14t)≤2(1+t), and (6000,5600) at level 26, using sqrt(60,000,000 t)≤3900(1+t). Inserting M powers on both sides does not change this norm comparison.

## 3. Nearest-grid angles and an actual positional occupancy cap

The bare grid is the T scalar-phase-shifted roots μ exp(2πil/T), including empty clusters if present. Assign each actual eigenphase to its nearest bare root and denote its signed radian displacement by δ_a∈[−π/T,π/T]. No equality of cluster multiplicities is needed. The reference Ω eigenangles carry onsite increments v_a/T with Σ |v_a|²≤Nγ². To compare Ω and Z*UZ, take a principal Hermitian logarithm K of (Z*UZ) Ω* so ||K||_1≤(π/2)NE_res/T. Along exp(itK)Ω, continuous eigenangle lifts may be taken locally analytically (use an arc logarithm and the finite-dimensional Hermitian analytic eigenvalue theorem). At regular points each instantaneous angle derivative is the diagonal expectation of K in an orthonormal instantaneous eigenbasis; at eigenvalue multiplicities use the diagonalization of the compressed derivative, and include only almost-everywhere derivatives. The sum of absolute derivatives is ≤||K||_1 and integrates to that same bound. Thus along a labeling from Ω to U the increments Δ_a obey Σ|Δ_a|≤||K||_1. Nearest-root rounding plus the triangle inequality in R/(2πZ) give
   Σ (Tδ_a)^2 ≤ Σ [2v_a²+2π T|Δ_a|] < D2=2g*²+10e*.
This uses a truncated displacement square, not the square of the large unnormalized transport length. No interpolation gauge is used when testing position components of actual eigenvectors.

Let q_l(x)=Σ_{a assigned l}|u_a(x)|², e_l(x) analogous bare. Let D_*=100,3200, respectively, and r=1−D_*/T. The ONE-STEP unrotated physical operator comparison ||U−M||∞≤1.151s gives T||U−M||∞<1,1030 respectively. For any angle α and position x, the true Poisson kernel density equals
   (1−r²)||(I−r e^(−iα) U)^−1 e_x||².
The resolvent factorization with bare resolvent on the right of an inverse, (I−r e^(−iα) U)^−1=(I−(I−r e^(−iα)M)^−1 r e^(−iα)(U−M))^−1 (I−r e^(−iα) M)^−1, bounds that quadratic quantity by c_P times the bare one; valid caps are c_P=11/10, 9/4. The scalar Poisson kernel at a displacement |δ|≤π/T is ≥(19/10)T/(D_*+1): write its numerator as d(2−d), denominator ≤d²+π²/T² with d=D_*/T<.1, and use π²<10≤D_*. The discrete bare-root Poisson convolution after division by T has row and column sums (1+r^T)/(1−r^T)≤(D_*+2)/D_*, using r^T≤exp(−D_*)≤1/(1+D_*). Hence q_l(x) is componentwise bounded by that positive convolution of e_l(x) with total mass cap
   J_*= (10/19)(D_*+1)c_P(D_*+2)/D_*.

Bare quadratic kernel facts from TRACE-995: write g_m=gcd(b_m,N) in the underlying S^m=[[a_m,b_m],[c_m,a_m]], with g=N for m=0 mod T. The bare support matrix is the indicator x≡y mod g scaled by g/N after absolute squaring, up to a row permutation (a_m≡1 mod g in the nonflat case). Across one period P=41, depth 0 has frequency 4/5, depths j=1,…,n−1 have frequencies 8/41^j, scalar has frequency 1/T. Its moments obey
   E_T g^.5<3, E_T g=8n+1, E_T g^1.5<10 sqrt(N).
The first and third follow immediately from the geometric sums and sqrt(41)>32/5. Bare diagonal e_l(x) is bounded by E_T sqrt(g/N)<3/sqrt(N), while Σ_{x,l} e_l(x)²=8n+1 by exact discrete Parseval. Therefore define S=3J_* sqrt(N), I_*=J_*²(8n+1), giving
   Σ_x max_l q_l(x)<S, and Σ_a Σ_x |u_a(x)|^4 ≤Σ_{x,l}q_l(x)²≤I_*.
The second inequality uses convolution ℓ² with the very same scalar row/column sum, not a basis-alignment assumption.

For any one fixed label among the four quartet slots and any one specified signed residue k modulo T of the four rounded bare labels, the total positional D weight of matching quadruples is ≤2S. To see it for D1, write I_ab=Σ_x p_xa p_xb with p_xa=|u_a(x)|². The D1 weight is I_ab I_cd. Sum three free labels: after fixing the first label, choose its partner and one label in the other pair arbitrarily; then the residue of the last label is fixed. The latter sum is ≤Σ_y p_yc max_l q_l(y), uniformly in the chosen residue. Sum the remaining free labels using bistochasticity, giving ≤S. Do the same for the switched pairing D2; D≤D1+D2. The estimate makes no conditional independence claim.

## 4. Hard terminal gate and mixed-arm HS comparison

Let P_T(z)=T^−1Σ_{j<T} z^j, P=P_T(W), E0=P_T(W0). For a quartet with nominal residue k centered in [−(T−1)/2,(T−1)/2], write Tθ=2πk+d modulo 2πT, d the signed sum of its four Tδ, so |d|≤4π. The pointwise bound
   |1_E−|P_T(e^(iθ))|²|≤16 d²/(1+k²)
holds. For k=0 and E true, average the cosines in the squared polynomial and use 1−cos x≤x²/2. For k=0 outside E, |d|≥1/2. For k≠0 and |d|≥π|k| the right side is ≥1. In the remaining case E is false, |2πk+d|≥π|k|, |2πk+d|/(2T)≤3π/4, hence the denominator |sin((2πk+d)/(2T))|≥|2πk+d|/(8T), while the numerator |sin((2πk+d)/2)|≤|d|/2. This gives the asserted constant since π²>2. Only |k|≤2 enter E, as E implies |Tθ|≤1 and |d|≤4π. On E also |Tθ|≤|d| (for k=0 equality, otherwise |d|≥2π−1). The centered representative cannot roll through ±2πT here. Sum the four slots using d²≤4Σ(Tδ_i)² and the bounded single-label shell; Σ_{k∈Z}(1+k²)^−1<5; also use the five possible E residues. In particular
   Tr(D |E−P*P| D)≤ B_H=16·16·5·2S D2,
   Σ_{ψ∈E} (Tθ_ψ)²||Fψ||² ≤ B_θ=16·5·2S D2.

We need true mixed arm phases, not just spectral angles. For physical two-arm matrices P1,P2 and a shifted positional matching, let a_x=(P1)_{x,x+d'}, b_x=(P2)_{x,x+d'}, d'∈(N/41)Z_N. Its exact translated diagonal trace is
   ||a||²||b||²+|⟨a,b⟩|²−Σ_x |a_x b_x|².
This follows by tracing the two positional matchings and subtracting their common diagonal. All three are four-linear in their displayed vectors and conjugates, bounded by the product of four ℓ² norms. If arms differ from bare M^u, M^v in HS by ≤A, the shifted-diagonal vectors differ by ≤A, while the bare shifted vectors have ℓ²≤sqrt(g_u), sqrt(g_v). Expand at A and average; a degree 3, 2, or 1 product of bare vector sizes is at most g_u^α+g_v^α for α=3/2,1,1/2, respectively, by the weighted arithmetic–geometric mean. The moments in §3 apply whenever each of u,v is uniformly distributed modulo T (no independence needed). F trace costs at most 2, by its difference of one untranslated and the mean of translated traces. A valid averaged F trace defect cap is thus
   C(A)=6[4A·20 sqrt(N)+6A²·2(8n+1)+4A³·6+A⁴].
The factor 6 is 3 terms times 2 for F. This sum, rather than bundling high powers of A with the worst g moment, is important at level 26.

In the double-time expansion of ||(P−E0)F||_2² the exact bare arm exponent is j−k (uniform). Actual term U^(j−k) and either mixed term are within A=a0+b0 of that same bare arm (e.g. M^−k U^j); compare their shifted F traces. There are three defects, so
   ||(P−E0)F||_2 ≤ B_P=sqrt(3 C(a0+b0)).
For each stencil monomial Xmon= W1^a W2^b, both arm exponents have |a|,|b|<19T. Expand
   ||(Xmon−Xmon,0)E0 F||_2² = 2 Tr(FE0 F)−2 Re Tr(F E0 Xmon,0* Xmon E0 F).
The double E0 average has physical arms M^(−j−a) U^a M^−k, M^(−j−b) U^b M^−k, both compared to M^(−j−k). It is crucial that these are the identical bare arm on the SAME physical position basis; the two bare time indices are uniformly distributed mod T. Thus
   ||(X−X0)E0F||_2≤B_X=4 sqrt(2 C(a0+19b0)),
since the stencil coefficient ℓ¹ mass is at most 4. All arm traces retain their complex phases until comparison, and no operator bound on hard spectral projection E−E0 is required.

Write B0=4sqrt(N), Bp=B0+B_P. From exact bare chronology F E0 F=F/T, ||E0 F||_2²=16N−8<16N. Thus ||P F||_2≤Bp. Insert P* X P and E0 X E0 in the comparison and use HS–HS bounds. Because X commutes P and E, the respective nuclear norm and positive part satisfy
   ||F X E F−F X0 E0 F||_1≤B_term=4 B_H+4(Bp+B0)B_P+B0 B_X,
   Tr(F E F)≤B_mass=Bp²+B_H,
   Tr((F E F−F/T)_+)≤B_plus=B_H+(Bp+B0)B_P.
For the hard replacement use the factorization through |E−P*P|^0.5 and ||X||∞≤4. For the last line repeat the same calculation with X=I. These statements concern the primitive F conditional mass, not D positivity alone.

## 5. True causal inverse, bare sign and phase-adapted drive

In the orthogonal decomposition D=D1⊕(D2\D1), direct bare W^m blocks are P0⊗P0 or restrictions, where P0=|M^m|² has nuclear norm g_m by the support fact in §3. Actual P1=|U^m|² differs in nuclear norm by ≤d_m=2sqrt(g_m)A_m+A_m²: the linear cross part follows by HS and √N rank and max |M^m|≤sqrt(g_m/N), the quadratic part by the entrywise ℓ¹ sum. A crossed block is a restriction of the matrix with (i,k) row equal to the vectorization of φ_ik φ_ik*, φ_ik(a)=(U^m)_{ia} conjugate((U^m)_{ka}). The sums of squared row-vector norms of φ and its bare version each equal N, and Σ_{ik}||φ_ik−φ_ik,0||²≤4 A_m² by the one-column unit rank-one differences. Summing the rowwise nuclear bounds on the vectorized outer-product differences hence costs ≤4sqrt(N) A_m per crossed block. Thus the total per-lag D block difference in nuclear norm is bounded by
   8 A_m g_m^1.5+12 A_m² g_m+8 A_m³ sqrt(g_m)+2 A_m^4+8sqrt(N) A_m.
Compression by Q cannot increase this bound. On ρ=e^(-1/h), put c_j=(a0+16b0 j)^j so ρ^m A_m^j≤c_j e^(-m/(2h)); as a direct arithmetic proof, apply exp(−x/(2j)) to a0+8b0 x and use x exp(−x/(2j))≤2j. Sum the 17 geometric periods, since (1−exp(−1/16))^-1≤17. The uniform radial difference satisfies
   ||C(z)−C0(z)||_1≤ B_rad=17T[80 c1 sqrt(N)+12 c2(8n+1)+24 c3+2 c4+8sqrt(N)c1].
Accretivity Re C≥I/2 on the disk yields ||G||∞≤2 and ||G−G0||_1≤4B_rad uniformly on this radius, also for the bare model.

Radial Fourier extraction uses the real even polynomial K_h(u) with coefficients (1−|k|/h) exp(|k|/h), |k|<h, and zero otherwise. In cycles, |K_h(u)|≤min(2h,e/(4h||u||²)): the coefficient sequence is discretely concave on [−h,h], so its total absolute second difference is 4a_(h−1)≤4e/h, and |e(u)−1|≥4||u||. Thus L¹ norm <2 sqrt(2e)<5, and the shifted common envelope over |θ|≤1/T has integral <5+16/π<11, by circular triangle and adding the central strip of width 2/(2πT). The ordinary boundary Fejér representation of R gives ||R||∞≤2 at every angle, because the ordinary kernel is nonnegative of mass one and the inverses are analytic bounded.

Bare on F one has G0(z)=(1−z^T)I, by F C0,m=C0,m F=0 except scalar clocks (exact quadratic positional translation fact of TRACE-995). Hence on F,
   R(G0,θ)=[1−(7/8)e^(−iTθ)]I, R(G0,0)=I/8.
The frozen error from bare therefore obeys
   |Y_frozen−Y_bare|≤2h B_term+ h·20 B_rad·4/T.
Indeed compare the terminal with true Ward bounded by 2, then compare the radial inverses on the bare terminal of op norm ≤4/T; coefficient extraction costs <5. Passing to the Hermitian part keeps these estimates.

For the PHASE-ADAPTED case do not compare the oscillatory phase against the full true inverse by a global derivative bound. Compare both inverses at the SAME shifted Fourier variable. For any matrix J and vector f, polar decomposition plus Cauchy–Schwarz gives
   |⟨f,J f⟩|≤⟨f,(|J|+|J*|)f⟩/2.
At each common radial integration point apply this to J=G−G0 and each terminal f_a. Extract the supremum of |K_h(u−θ_a/(2π))| over the hard tube. Majorize F E F≤F/T+Q_+, Q_+=(F E F−F/T)_+, whose trace is bounded in §4. Since ||J||∞≤4, ||J||_1≤4B_rad, |x_a|≤4 and the shifted envelope has integral <11, the total cost is
   h·44(4B_rad/T+4B_plus).
This proof applies unchanged to the Hermitian-part convention, since its diagonal magnitude is no larger. Having restored the bare inverse at each physical angle, ||R0(θ)−R0(0)|| on F≤(7/8)|Tθ|. Its residual contribution is at most (7/2)h sqrt(B_mass B_θ) by Cauchy–Schwarz over actual hard quartets. Finally compare the phase-frozen bare-Ward terminal with the bare terminal at cost T B_term, since hR0(0)|F=T. Total adapted error is the sum of these three explicit quantities.

Sign and normalization are exactly the TRACE-995 signed calculation, also recovered as follows. In the bare tube the stencil becomes |B(z)|²(2z^(−q)−1−z^(−2q)); its squared-stencil autocorrelation numerators c_l have c0=3936, Σ c_l=0, residues mod 5 equal (80,20,−60,−60,20), denominator 57600. The exact mixed diagonal dephasing after multiplying by T gives J(m)=(40/41)(2N²−N) at m=0 mod T, otherwise (40/41)·2(Ng_m+g_m²−g_m). Only l=j=0 is scalar among |l|≤16, j=0,1,2. Other supported residues have g=41 if 5|m, else g=1. Thus the actual bare signed value of the specified observable, for either meaning of Re and any chronology convention here, is
   Y_bare=(40/41)[20(L1−L0)−3936(L*−L1)]/57600,
   L0=2N, L1=2(41N+1640), L*=2N²−N.
Note that bare E=E0 here and is not punctured. The actual puncture is estimated next, not assumed to be closeness to a punctured bare model.

## 6. Removal of EVERY exact W=1 eigenquartet

TRACE-826 Theorem 1 at support 4 has common exceptional label set of size K=2(41^9−1), since 41^9>16·1024^4 and 41^(n−9)−2>4. It applies for the literal nonzero algebraic coupling, not just a generic one. Cancel equal labels across the two shores of an exact relation. After that all unmatched labels lie in this one exceptional set. If none are unmatched, the two patterns contribute at most 2(I_*²+I_*) to summed D weight (each pattern gives Σ I_aa I_bb and Σ I_ab², with I=(p_xa)^t(p_xa) positive semidefinite and bistochastic, Σ I_ab²≤Tr I). If there is no matched spectator and all labels are exceptional, total ≤2K² by bistochasticity after bounding by both matching contributions. If one matched spectator is left, the four possible matching positions contribute ≤4K(I_*+1): the matching containing it gives ≤K I_*, the alternate ≤K by summing partial row squares. This safely covers accidental relations, repeated labels within a shore, and even any surviving exactly equal eigenvalue relation. A simple spectrum assumption is not needed separately. Since F≤D, |x|≤4 and both temporal operator variants have norm ≤2, removal of every W=1 quartet costs at most
   8h [2(I_*²+I_*)+2K²+4K(I_*+1)].
The same bound covers any subset, including old directed-opposite subtraction. On these exact modes phase-adapted chronology is exactly phase zero.

The exact replay gives the following normalized strict error caps, after optionally subtracting any subset of exact W=1 quartets:
   n=25 frozen full vs bare < 1.25·10^-6; phase-adapted full vs bare < 1.5·10^-5; puncture < 10^-8.
   n=26 frozen full vs bare < 10^-4; phase-adapted full vs bare < .0125; puncture < 10^-8.
The stronger guards in §7 also use the exact rational bare value, not just the short decimal cap on it. The causal and terminal definitions above are identical for the native physical finite matrices. There is no statement for n≥28, no claim about the full sensor D/F complement, no connected long-minus-short cut, no implication for V_N, CUE/Sine2, or the open fixed-strength limit.

## 7. Strengthened phase-adapted bounds and level 27

### Literal multicut at level 27

Reuse the preceding §2 constructions with Λ=10^9, no need to have a perfect square Λ (directed square roots below; Λ integer). The guards confirm strict upper bounds g*=2,770,000 for sqrt(N)γ, e*=122,500,000,000,000 for NE_res, d*=1,930,000 for sqrt(N)d_Z. Directed approximate upper values are 2,762,199.313964, 122,312,411,443,556, 1,919,885.448452. Then A_m≤11,700,000+10,600,000|m|/T using sqrt(2e* t)≤7,830,000(1+t). The narrow Poisson IPR guard uses D_*=5,300,000, εT<1,730,000 and factor c_P=9/4 in preceding §3. Only this narrow comparison is used for the puncture IPR bound, and no small vertical localized bare-to-U gap movement is assumed in the physical coordinate basis.

### Wide radial positivity gives small one-label shell occupancy

This is a different Poisson comparison from the narrow IPR argument: it depends on an absolute diagonal return sum rather than positivity of a grid convolution. In root's wide radial recipe put d=1/(10sqrt(N)), r=1−d, α=π/T. As in TRACE-813 center the scalar of A if there is one, with bare global phase shifted consistently; W, X, F, the balanced exact atom relation and all probabilities are invariant under this convention. The actual one-step bound is ε≤1.151 Nτ, so ε/d<.01 and α/d<.01 at these levels, each verified rationally below, as is d<.01. Any one nearest-grid angular cell of width ±α has actual position mass q_l(x) bounded by the actual Poisson diagonal times (d²+α²)/(1−r²). Resolvent comparison to the bare M right column costs ≤(1−ε/d)^−2. Bare diagonal Poisson series is at most 1+2Σ_{m≥1} r^m |M^m_{xx}|. The exact Pell layer decomposition gives
   |M^m_{xx}|=N^−1/2 [1 + Σ_{a=1}^n (sqrt(41)^a−sqrt(41)^(a−1)) 1_{5·41^(a−1)|m}].
For L≥1, dΣ_{m≥1:L|m}r^m=d r^L/(1−r^L)≤1/L by the geometric sum. Consequently
   dΣ_{m≥1} r^m |M^m_{xx}|≤(1+sqrt(41)/5)/sqrt(N).
Combine these with sqrt(41)<13/2 to obtain q_l(x)<3/sqrt(N), uniformly actual l,x. Equivalently use the explicit sufficient check (100/99)^2 (10001/10000)(100/199)(47/10)<3. The bistochastic one-fixed-label and one-residue D mass in preceding §3 is therefore ≤2S with S=3sqrt(N). The narrower radial IPR argument and the exceptional 4-label support result of TRACE-826 are not replaced by this wide comparison.

### Sharp shell-wise hard gate and angular variance cap

Retain the preceding nearest-grid squared budget D2=2g*²+10e*, radian variables d equal to the signed sum of the four Tδ_a and |d|≤4π. The centered bare residue is k. For all relevant k,
   |1_E−|P_T(e^(iθ))|²|≤4 d² if k=0, and ≤4 d²/(π² k²) if k≠0.
For k=0 in E, bound 1−|P_T|² by the cosine variance ≤d²/12; outside E, |d|≥.5, so the first inequality holds. For k≠0 and |d|≥π|k| the right side is ≥1. In the remaining regime E is false and w=2πk+d has |w|≥π|k|. Since |w|/(2T)≤π/2+2π/T<sqrt(3), sin(x)≥x−x³/6≥x/2 on the relevant arc, while |sin(w/2)|≤|d|/2. Thus |P_T|²≤4d²/w², as stated. The sum of residue coefficients is <6, since Σ_{k≥1} k^−2≤2 and π²>9. This gives
   B_H = 6·16·2 S D2
in place of preceding's larger hard comparison constant.

On E the exact chord guard improves to |Tθ|≤.51: first |θ|≤π/(4T)≤1/T, then 2 sin(|θ|/2)≥ |θ|(1−1/(24T²)). For nonzero k in E, |d|≥2π−.51, so |Tθ|²≤.01 d². For k=0 the bound is simply |Tθ|²=d². Only k=0,±1,±2 enter E, hence
   B_θ =1.04·16·2 S D2
bounds Σ_{ψ∈E}|Tθ_ψ|²||Fψ||². Both checks are exact ACF weights; the phases are identical to the native X and W phases.

### Phase-adapted cost: stronger positive Ward majorant and true mixed stencil symmetry

All preceding terminal and radial nuclear bounds stay in force with these strengthened B_H,B_θ. For the common radial Ward difference, instead of subtracting F/T in trace norm, exploit the quadratic positive inequality
   FEF ≤ 2F/T + L,  L=2F(P−E0)*(P−E0)F + F|E−P*P| F,
   L≥0, Tr L≤B_H+2B_P².
This follows as a quadratic-form comparison first E≤P*P+|E−P*P|, then ||P f||²≤2||E0 f||²+2||(P−E0)f||². The same row-vector polar-decomposition trace argument in preceding §5 now gives common radial Ward difference ≤32h(8 B_rad/T+4(B_H+2B_P²)): the shifted kernel envelope has integral ≤5+16·.51/π<8, and the factor 32 includes |X|≤4, while 8 B_rad/T accounts for 2F/T and ||G−G0||_1≤4 B_rad. The op cap of the inverse difference remains 4. The integral change is justified on the circle by triangle distance, bounding the central strip by the kernel height 2h.

The residual bare Ω0 chronology is NOT estimated by a linear phase derivative. On all of the full hard-E comparison, exchange the two pairs. The pair-swap symmetry commutes with W,D,F and both full chronological inverses, and therefore with P,E and all temporal weight functions of θ, so X may be replaced by its exact symmetrization across z1,z2 without changing the signed full-cut trace. By odd real coefficients B(e^{iα}) is purely imaginary, and
   (z1^b1 z2^b2+z2^b1 z1^b2)/2
    =exp(i(b1+b2)(α+β)/2) cos(q(β−α)/2),
   (1−z1^q)(1−z2^q)=−4 exp(i q(α+β)/2) sin(qα/2)sin(qβ/2).
Thus the symmetrized x is e^(i b2 θ) times a REAL number, exactly (q=b2−b1, θ=arg(z1 z2)). Integer b2 makes this identity branch-safe. Since |x|≤4, |Re x|≤4 and |Im x|≤4 b2 |θ|. The bare scalar chronology difference on primitive F is (7/8)(1−e^(−iTθ)), so the real signed cost at one quartet satisfies
   |Re[x (7/8)(1−e^(−iTθ))]| ≤ [7/4 + (7/2)(b2/T)] (Tθ)² <55(Tθ)².
For the Hermitian-part convention the sine term is absent, so the same bound holds. The global phase-drive correction is therefore ≤55 h B_θ rather than order sqrt(B_θ B_mass). The remaining terminal-versus-bare cost is T B_term, as before. After this full-cut comparison, the all-exact-atom subtraction is separately charged using preceding §6, and does not require the removed subset itself to be pair-swap invariant.

### Exact outputs and scope

The n=27 normalized errors computed entirely rationally are frozen <.002, phase-adapted <.017, and all exact atom removal <10^-8. The more precise displayed bounds are 0.001954718577, 0.016359306748 and 3.76771775931·10^-11. These combine with the exact base bare value, not just its rounded decimal. The actual n=26 normalized frozen and phase-adapted errors are respectively <.00002 and <.00000125; full atom loss <10^-8. n=25 improves phase-adapted full error to <10^-7. Tr(FEF)<17N on all three levels. The directed ordinary and -OO runs of the following code both exit 0 with identical results. No result for n≥28 or an infinite subsequence follows from this multicut comparison, since its certified unnormalized angular transport cost still grows rapidly with n.

## 8. Exact portable arithmetic replay

Run the [reference verifier](../../computations/verification/replay_native_primitive_signed_hard_through27.py) with ordinary Python 3 and with `-OO`. Arithmetic comparisons are directed rational; printed decimals are for display.
