# Native finite scalar erasure sign through level 29: proof and exact replay

Registered scope: **BGS-TRACE-980**.

This is a fixed-strength finite assertion, not a tower limit. Let N=41^n, T=5N/41, U(s)=exp(isA)M be the original zero-character native matrix, A centered, M^T=ωI, and s=N·10^-80. For Bernoulli coordinate retention p=exp(−x/N), write a_m(x)=E Tr[(P_SU(s)P_S)^m]/N. For every integer 1≤n≤29 and 1≤k≤14,

    Re[ω^(-k) a'_(kT)(0)] < 0.

At n=28 it is <−4.5e−12 and at n=29 <−2.6e−15. All powers, phases, normalized norms, and finite budgets below refer to the unmodified native matrix. The spectral and matrix reductions are comparisons in norm, not changes to the task. Nothing here determines V_N on the infinite fixed-strength tower.

## 1. Phase, arithmetic, and actual deletion survival

Raw metaplectic convention, up to common unit phase η_N: M_xy=η_N N^(-1/2)e_N(−(3x²−2xy+3y²)/8), with division modular. In particular M_00−M_11=η_N N^(-1/2)(1−e_N(−1/2)), of absolute size 2 cos(π/(2N))/sqrt(N). The induced S on Weyl labels is [[3,2],[4,3]] (the transposed coordinate convention replaces the two unit off-diagonal entries); use Weyl covariance M W_v M^*=W_(Sv). Its split multiplier λ=3+2√2 has residue powers 37,16,18,10,1 at p=41 (√2=17 mod p); the lift √2=58 mod p² gives λ^5≡1+2p mod p². Thus the split order is T, and ⟨λ^5⟩ is the full principal-unit group. In particular M^T is scalar.

The centered A uses the same 32 raw Gaussian-integer coefficients divided by 4000 as TRACE-813. They are regenerated in the verifier. Their squared norm is 6603300/4000², ||A||op≤4744/4000<6/5, and their Wiener sum is <a=1.151. All mark norms y²−2x² are units mod 41, and distinct integer norms are distinct residues. For n≥2 the full orbit key is the integer norm and the five-point residue orbit mod p: necessity is immediate since the integer norm range [−162,1] embeds modulo N; sufficiency follows from matching one unit split coordinate by a principal unit, with the other then forced by the norm. There are exactly two non-singleton buckets: {(−1,−1),(−1,1)} and {(1,−1),(1,1)}; their two exact one-step overlaps give Gaussian numerator −56. Thus in normalized trace, tr_N A_jA_l is zero at all distinct nonadjacent cyclic lags and equals −56/4000² at ±1, where here A_j=M^jAM^−j is chronological. At n=1 use the separate exact modular lag enumeration included in the script. In mode projection, those same two alias pairs cost at most 400/4000² in squared mass. Hence every bare frequency has normalized squared HS mass at most σ_*/T, σ_*=(66033+4)/160000.

Let P project onto one native coordinate, Q=I−P, F=QU, and s_t=||F^tP||_F² in ordinary Hilbert–Schmidt norm. If u_d=(U^d)_jj and b_d are the scalar first-return coefficients, return-vector norm losses give s_t=1−Σ_(d≤t)|b_d|². Separately I−FF*=P yields ||F^m||_F²=N−Σ_(t=0)^(m−1)s_t, and ||(QUQ)^m||_F²=||F^m||_F²−s_m. For W=ω^(-k)(QUQ)^m on rank N−1, expand ||W−I||_F² to get

    Re Tr W ≤ N−1−(1/2) Σ_(t=1)^m s_t.

In the scalar renewal identity b=(G−1)/G, G(z)=Σ u_d z^d and u_0=1. The scalar first-return function b is Schur with b(0)=0 (compression colligation, or Re G>1/2). Thus ||1/G||∞=||1−b||∞≤2. Analytic lower truncation commutes with removing the high-order part before multiplication: P_(≤L)b=P_(≤L)[P_(≤L)(G−1)/G]. This proves

    Σ_(d≤L)|b_d|² ≤ 4 Σ_(d≤L)|u_d|²,

without asserting G−1∈H² globally.

For bare M^d, coordinate covariance gives |(M^d)_jj|≤√(g_d/N), g_d=gcd(N,(S^d)_21)=gcd(N,(S^d)_12) in the raw label convention above: the coordinate-diagonal labels have second entry zero and the shift is the second entry; both off-diagonal entries of S^d differ by a factor of two, a 41-adic unit. The modulus of M^d e_j is constant on cycles of the conjugated Weyl shift, of length N/g_d. Split LTE gives g_d=1 if 5 does not divide d, otherwise g_d=41^min(n,1+v_41(d)). Expanding g_d as 1+Σ_(h=1)^n(41^h−41^(h−1))1_(5·41^(h−1)|d) yields Σ_(d≤L)g_d≤(1+8n)L.

At current s and d≤T, ||Σ_(j<a)A_j||₂≤√(a/2) for a≤d, by the lag census and negative off-diagonal overlaps. Write R_j=∏_(i<j)exp(isA_i) in increasing chronological order. Exact telescoping and summation by parts give

    U^d M^(−d)−I = Σ_(j<d) R_j(exp(isA_j)−I),
    Σ_(j<d) R_j A_j = R_(d−1)S_d + Σ_(j<d−1)(R_j−R_(j+1))S_(j+1),

where S_a=Σ_(j<a)A_j. Unitary Duhamel gives ||R_j−R_(j+1)||op≤(6/5)s and the one-factor quadratic remainder ≤(18/25)s². Hence

    ||U^d−M^d||₂ ≤ s√d [(1+(6/5)sd)/√2+(18/25)s√d] ≤ s√d

when s≤1/100 and sd≤1/4 (use 1/√2<5/7 and s√d≤1/20). Norms here are normalized Schatten. Squaring diagonal entries and averaging gives

    E_L := E_j Σ_(d≤L)|u_d(j)|² ≤ 2(1+8n)L/N + s² L(L+1).

Choose L=min(floor(1/(4s)),floor(N/[128(1+8n)]),T). Averaged monitored survival is at least 1−4E_L through L≤m. The full scalar derivative is N^-2 Σ_j Tr[(Q_j U Q_j)^m]−a_m(0). It follows that its phase-unwound real part is at most ε_m−D_L, where

    ε_m = 1−Re[ω^(-k) tr_N U(s)^m],
    D_L = [1+(L/2)(1−4E_L)]/N.

Use the explicit upper bound on E_L in D_L, making D_L a certified lower deficit. This is a comparison with actual deleted contractions, not with their bare versions.

## 2. Full real-trace loss through level 26

The same Abel argument for m=kT gives ||S_m||₂≤k√(T/2) and all prefix ||S_a||₂≤(k+1)√(T/2). With u=sN,

    sqrt(N)||ω^(-k) U(s)^m−I||₂
    ≤ uk/4+(6/5)u²(5k/41)[(k+1)/4+(3/5)/sqrt(N)].

Unitarity makes ε_m exactly one-half the squared normalized HS norm on the left before multiplication by sqrt(N). Using k=14 gives a monotone upper bound for all k≤14, while D_L does not depend on k. The portable guard checks ε_m<D_L individually for n=1,…,26.

## 3. Transfer of TRACE-813 gauge bounds to n=27,28,29

Take Λ=10^18, J=16, Q_*=1. The structural input is TRACE-813 Sections 1–5 and 8, physical_native_41_n33_full_M_orbit_local_trace.md, with dimension-independent gauge identities and Fourier envelope arguments. Replace that source's level-33 numerical estimates by the dimensions and explicit caps below. The largest inherited arithmetic input is the primitive/inverse orbit projection estimate. Its proof: for a pair of raw primitive labels and lag d, output o=S^d u+v has a split norm const+Aλ^d+B/λ^d with A,B units. A norm collision factors into two root differences. If separation valuation is t, maximum orbit multiplicity is ≤2·41^min(t,floor(n/2)); for high t the two roots coincide in a ball mod 41^ceil(n/2). This uses floor(n/2) for even n as well. If output is nonprimitive, exact inverse alignment is one of 0,±1, by the two alias pairs and antipodal symmetry. Those exact commuting centers contribute zero. After dividing a positive valuation e from the output, its split norm is a unit multiple of y²/(1+41^e y), with y a unit, so there are at most two solutions to a norm collision in the finer modulus. Projection onto an output orbit of length T/41^e has normalized HS norm 41^(e/2)/√T and is rank one in a compatible mode. Use Cauchy over colliding input lags before summing different orbits orthogonally. Both tangent and inverse divisibility layers are single progressions mod 5·41^(j−1), and multiplying by their valuation-layer weights gives (41^j−41^(j−1))/(5·41^(j−1))=8.

**Dynamic caps.** Denote the full skew generator W=isA, R=W_≤Λ, D_h=W−R, and H_j=(D_h)_j/(1−e_T(j)) on high modes. Then H is skew, Ad_M H=H−D_h, and the conjugated step is e^(−H)e^W e^(H−D_h)M. It is the exact left-generator ordered evolution with −Ad_(exp(−tH))D_h on [0,1] and Ad_(exp(−H))W on [1,2]. Expanding its linear term to first order in H and evaluating its quadratic term at H=0 gives R+Y with Y=−[H,W]/2−[H,R]/2+[W,R]/2. The unitary error is at most 2b³+2b h²+4b²h in normalized trace norm, where b=150s and h=s√(σ_*T/(8Λ)) bounds ||H||₂. The 2b³ term is the small-skew ordered-product/Magnus error in operator norm; conjugation by exp(H) itself need not be small. The other errors follow from ||[H,[H,W]]||₁≤4||W||op h² and normalized HS–HS bounds. b=150s dominates the inherited 125as Dirichlet bound, since log T<121.

The h and mixed F time-lag weights, with B=T/Λ, have base square sums ≤B/8 and nonnearest progressive square sums ≤16B/q and ≤4B/q on spacing q. These are the geometric/Abel finite Fourier estimates from the respective cap-and-decay envelopes min(2,B/(2D)) and min(1/2,B/D), where D is circular distance to lag zero. For regular nearest terms use the crude 4·41^floor(n/2)<B, with no cancellation assumption. Inverse exact nearest centers are omitted because their brackets vanish. Including the base sum, nearest bound and up to n−1 tails gives below H_c B and F_c B, where H_c=9/8+128(n−1), F_c=9/8+32(n−1). The third [W,R] weight contributes at most 6/B times the mixed cap. The output Fourier projection described above, Weyl commutator coefficient ≤2, raw Wiener sum a, and the half coefficients give

    ||Y_j||₂ ≤ a²(√(2H_c)+√(2F_c)(1+6/B)) s²/√Λ < 180s²/√Λ.

Do a second high dynamic gauge H₂_j=Y_j/(1−e_T(j)) at |j|>Λ, with h₂=180s²T/(2.8Λ) bounding its HS norm by exact divisor summation and √8>2.8. Write d₂=2bh+bs and c=s+d₂. Two skew Lie-product comparisons, grouped first as e^(−H₂)e^(R+Y) and then with e^(H₂−Y_h), give per-step trace-norm error ≤2h₂ c+c d₂. The surviving low correction Y_≤Λ now costs at most m(180s²/√Λ)√(2Λ+1) by ordinary unitary telescope. This leaves e^R M.

**Phase and one seam.** At a bare-energy seam q choose M=μ_q exp(2πi R_q/T), R_q the integer lifts, D₀=2πi R_q. Open R only by removing blocks crossing the seam. The expected crossing trace norm is ≤√2 Λ||R||₂/T by HS-block orthogonality and the averaged crossing rank. The ascending product has chronological factors Ad_(e^(j D₀/T))R'_q. Changing to midpoint sampling is one common unitary conjugation by e^(D₀/(2T)), not repeated error. The continuous right-generator equation E'=E·T Ad_(e^(tD₀))R'_q has exact solution E(t)=exp[t(TR'_q+D₀)]e^(−tD₀). Multiplying M^m on the right cancels the last factor. For m=kT, μ_q^m=ω^k, so the resulting phase-unwound trace is compared to exp[ik(D+V'_q)], D=2πR_q and V=sT A_≤Λ. The midpoint HS error plus averaged seam cost is ≤42Λ||R||₂ for k≤14. The seam is chosen only after summing all remaining nonnegative seam charges below.

**Static caps and final loss.** Put V_l=V_≤J, and cyclic skew K_j=−V_j/(2π j) on J<|j|≤Λ, zero otherwise. Opening makes [D,K'_q]=−V'_{h,q} exactly, so integrating e^(−tK'_q)(D+V'_q)e^(tK'_q) yields D+V'_l plus the convex conjugated combination of [V'_q,K'_q] and [V'_l,K'_q], with weights t and 1−t. The cyclic lag coefficient of each commutator is Σ e_T(−rd)/(2πr) over the actual intersection J<|r|≤Λ and ν−r in the input band. No modulo wrap occurs because 4Λ<T. The full/low caps are 14 and 1/5, and their harmonic envelopes are (T/J)/(6D_d) and (T/J)/(12D_d), by a geometric sum on each monotone sign interval (the low case has only one). Square sums are ≤(T/J)/18. For nonnearest progression spacing q, cap M plus envelope B_J/(aD_d) gives ≤(8M/a)B_J/q; use 14²·41^floor(n/2)<B_J=T/J for regular nearest terms. The layer caps thus give weighted squared sums bounded by S B_J and S_l B_J, with S=19/18+(8·8·14/6)(n−1), S_l=19/18+(16/15)(n−1). The normalized mode caps of the full/low commutators are therefore <250 and <22 times s²T/√J. The cyclic half-sum Z has mode ceiling z=136s²T/√J.

For the averaged errors set v=s√(σ_*T(2Λ+1)), v_l=s√(σ_*T(2J+1)), k_*=s√(σ_*T/(18J)), b_v=s(Λ+1), b_k=2s. They bound the broad/narrow linear HS norms, cyclic skew norm, and mean crossing HS norms of V,K. Replacing open commutators by cyclic commutators costs ≤2(k_* b_v+v b_k). Removing the conjugations costs ≤k_* (250s²T/√J)√(4Λ+1). The mean opening cost of Z itself is ≤5zΛ^(3/2)/T. For Q_*=1 the second static skew norm is ≤z/4. It removes high Z at error ≤z_l+(z/4)(2v_l+3z_*), where z_l=z√3, z_*=z√(4Λ+1): integrate the conjugation of D once and of the perturbation once, using [D,K_2]=−Z_high and HS–HS trace norm. Multiply all static charges by k≤14. Mean seam charges for this stage and the physical opening above are one nonnegative sum, so one seam has a total no larger than their mean.

Finally the pure low static model satisfies e^(ikD)=I exactly and

    1−Re tr_N exp[ik(D+V'_l)] ≤ (k²/2)||V'_l||₂² ≤(k²/2)v_l²

by unitary Duhamel and the normalized HS identity for real trace loss. No individual spectral displacements or model level-count assumptions enter.

## 4. Replay and limitation

Run `python computations/verification/replay_native_finite_erasure_flux_through29.py` and repeat with `python -OO`. The structural proof above supplies the comparison lemmas; the verifier independently reconstructs the native mark/census inputs and certifies every numerical inequality in integer/Fraction arithmetic. Printed decimals are diagnostic only. It also executes n=30 but only as a **failure of this sufficient bound**: deletion deficit about 1.603e−18 versus comparison loss about 1.140e−12. This yields no sign at n=30. Even shrinking J to zero does not remove the quadratic upper loss from the nonzero resonant mode; current order-one survival would require new microscopic information or cancellation common to full and deleted traces. Positional Poisson-density UI can supply such survival but is a separate open native input.
