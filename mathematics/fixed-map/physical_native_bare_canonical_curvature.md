# Entire actual canonical-band bare coupling curvature on the 41-power tower

Registered scope: **BGS-TRACE-939**.

**Scope.** This is a new fixed-symbol theorem about the complete canonical form-factor function differentiated at the bare endpoint, not a sector and not a claim about its value at the fixed literal nonzero coupling. It gives a quantitative obstruction to extending quadratic finite-n arithmetic extrapolation. Let p=41, N=p^n, a=Σ_v|c_v|<1.151, U(s)=e^(is A_N)M_N, z_m(s)=Tr U(s)^m/N, and F_N(s)=Σ_m w(m/N)|z_m(s)|² for w(t)=16(1−4|t−3/2|)_+². Here s=Nτ; the physical value is F_N(N·10^−80). For the complete band,

    limsup_(n→∞) F_N''(0)/N ≤ −73,     and     |F_N''(0)|=O(N).

Its normalized limit exists, and the exact series and rational replay in Sections 6–7 enclose it in (−326.218,−319.014). The second derivative in τ is N² times this derivative. In particular the true second Taylor polynomial in τ tends to −∞ at τ=10^−80, whereas the physical form factor is nonnegative. This does not decide the asymptotic physical form factor. For |s|≤1/N, the even Taylor remainder is O(N³log(2N)s⁴); hence if 0<|s_N|=o(1/[N√log N]), the symmetric second difference divided by N s_N² differs from F_N''(0)/N by o(1). The quadratic curvature points to the formal scale τ N^(3/2), but the justified shrinking window does not reach that scale.

## 1. Exact differentiation and insertion phase

Use the modular periodic Weyl basis, in canonical (q-frequency,p-frequency) label order v=(k,l); write D_vD_u=e_N(ω(v,u)/2)D_(v+u), where ω is the chosen cocycle form, e_N(x)=exp(2πix/N), and division by 2 is modular. M_N D_v M_N* = D_(Lv) for L=((3,2),(4,3)) in these labels (transpose/inverse conventions are equivalent after transforming all marks and ω). The ordinary/periodic Weyl conversion changes some coefficient signs but not moduli. The native symbol of fixed_map_path_model.md has zero constant coefficient, since ∫r=1 and the other terms have zero mean; its other marks have |k|≤9, |l|≤1. Both split components of each mark are units at p=41: the conserved norm is Q(v)=l²−2k², and none of twice the squares 1,...,9 is 1 mod 41. The two coefficients at v=(±7,0) are real 9/20 in either Weyl convention. The actual l1 bound a<1.151 is the native exact Fourier bound in TRACE-672/806.

Let d_m=1 if 5 does not divide m, and otherwise d_m=p^min(n,1+v_p(m/5)); write T_e=5p^(e−1) and c=5/41. TRACE-786 gives |Tr M_N^m|=d_m and primitive mark period T_e modulo p^e. Put
    X_m=Σ_(0≤ell<m) Σ_(a,b) c_a c_b Tr(D_aD_(L^ell b) M_N^m)/Tr(M_N^m).
Exact cyclic differentiation gives
    z_m'(0)=i m tr_N(A_N M_N^m),       z_m''(0)=−m z_m(0) X_m,
    F_N''(0)=Σ_m w(m/N)[2m²|tr_N(A_N M_N^m)|² − 2m (d_m/N)² Re X_m].
Indeed ∂_s Tr U(s)^m=i m Tr(A U(s)^m), and differentiating the latter trace gives the displayed m terms.

For v=a+L^ell b the normalized ratio is zero unless d_m divides both coordinates of v. If nonzero, solve v=(I−L^m)u modulo N. Weyl covariance and Tr(D_u M_N^m D_u*)=Tr M_N^m give
    Tr(D_aD_(L^ell b) M_N^m)/Tr M_N^m
       =e_N([ω(a,L^ell b)−ω(u,v)]/2).                    (A)
Different solutions u differ by kernel vectors (N/d_m)Z_N², so the phase is independent of the chosen solution. For the zero condition one may use TRACE-786 (1), or conjugate the insertion by the kernel Weyls. The positive derivative term vanishes when d_m≥41: the constant is zero and every mark is primitive. When d_m=1, |Tr(A_N M_N^m)|≤a. Thus this entire positive part is at most 2a² Σ_m w(t)t², t=m/N; divided by N, the limsup is ≤2(53/40)(361/60)<16. Here ∫w(t)t²dt=361/60.

## 2. Every non-scalar positive-valuation shell: a complete Gaussian bound

Take d=p^e, 1≤e<n, q=N/d=p^k, m=rT_e, p∤r. Fix native a,b. The insertion survives either never or in exactly one residue ell_0 mod T_e, by the primitive period and the endpoint constraint. Choose 0≤ell_0<T_e, b_0=L^ell_0 b; then b_0≡−a mod d. The dates are ell=ell_0+hT_e, 0≤h<r. Work over Z_p, with P=L^T_e=I+d C, C_m=(I−L^m)/d. The split diagonal of C mod p consists of opposite nonzero entries, by the LTE identity in TRACE-786; C_m≡−rC mod p and is invertible. Let R(h)=(a+P^h b_0)/d. Formula (A) is
    e_q(G(h)),   G(h)=ω(a,P^h b_0)/(2d) − ω(C_m^−1 R(h),R(h))/2.
The exponential P^h=exp(h log P) makes this a restricted integral p-adic series. In fact (P^h−I)/d≡hC mod p coefficientwise, because for degree j≥2 the log-exponential coefficients after division by d have valuation ≥(j−1)e−v_p(j!)≥1 and tend to infinity. Thus R(h)≡R(0)+h Cb_0, the first phase term is affine mod p, and the second gives unit quadratic coefficient ω(b_0,Cb_0)/(2r) mod p. It is a unit since b_0 has both split coordinates units and C has the opposite nonzero split diagonal.

If G(h)≡g_0+g_1h+g_2h² mod p coefficientwise, g_2 a unit, then for every j modulo q
    |Σ_(h mod q) e_q(G(h)+j h)|=√q.                    (B)
To see this, square the modulus and take differences t. For t≠0 mod q, the restricted integral series [G(h+t)−G(h)]/t reduces mod p to an affine function with unit slope 2g_2. It is a bijection modulo each p^a, since the nonaffine coefficientwise p-divisible term is p times an integral Lipschitz series. Thus the inner h sum cancels modulo q/gcd(q,t), and only t=0 remains. The mod q periodicity of e_q(G) follows from the same integrality.

For a consecutive run of r terms, split the full periods and complete the remainder b. The Fourier l1 cost of an interval of length b<q is at most b/q+H_((q−1)/2): pair ±j and use |sin(πj/q)|≥2j/q for 1≤j≤(q−1)/2. Hence its full sum has bound (r/q+H_((q−1)/2))√q. Since r/q=t/c≥41/4 in this band, this is at most r a_q, with a_q=(1+4H_((q−1)/2)/41)/√q.

Only pair labels congruence-compatible modulo 41 enter. Their total coefficient modulus is <23/25: of the unrestricted a²<53/40, exclude the two ordered identical pairs a=b=(+7,0), a=b=(−7,0). Neither can satisfy L^ell b=−b mod p since the bare action has odd order 5 modulo p, and their excluded mass is 2(9/20)²=81/200. Thus |X_m|≤(23/25) r a_q in every shell 1≤e<n. Define L_q=q^−1 Σ_r (cr/q)²w(cr/q), extending to all integral r for an upper bound. The function t²w(t) is increasing to t=3/2 and decreasing thereafter on its support, so its total variation is 72 and integral 361/60. The elementary interval Riemann comparison gives L_q≤(361/60)/c+72/q<52 for q≥41. Therefore the absolute normalized shell total with q fixed is at most
    (2/c)(23/25)·52 a_q.
The sum over q=41^k, k≥1, has a_q total <.284: use H_((q−1)/2)≤1+log q, log41<15/4, and r0=5/32>1/√41, then sum (1+4/41) r0/(1−r0)+(15/41) r0/(1−r0)². Hence **all** the non-scalar positive-valuation shells cost <223 in F_N''(0)/N. No limit in q or unjustified absolute summation across tail clocks is required.

## 3. The 5∤m shell is o(N) for the signed second trace term

Now d_m=1 and L^m−I is a unit matrix over Z_p. Write the split diagonal of L as (λ,λ^−1), λ mod p of order 5, let w_0=λ^m, z=λ^ell, and choose split eigenvectors so ω=κ times the determinant, κ a p-adic unit. Write a=(u_a,v_a), b=(u_b,v_b) here. Formula (A) yields, apart from an ell-independent phase, the phase polynomial
    A z+B/z,   A=−κ v_a u_b/(1−w_0),  B=−κ w_0 u_a v_b/(1−w_0).
Indeed the product Weyl phase contributes [κ(u_a v_b/z−v_a u_b z)]/2, and the Cayley term contributes −κ(1+w_0)/(2(1−w_0)) times (u_a+u_b z)(v_a+v_b/z). Both A,B are units in this shell. Split ell modulo 5 and absorb the fixed λ^ell_0 into A,B. Then z=(λ^5)^h=Λ^h, and after removing the constant, the exponent is e_(N/p)(J(h)), J(h)=[AΛ^h+BΛ^−h−A−B]/p. This is a restricted integral series, and J'(h)=η(AΛ^h−BΛ^−h), η=(log Λ)/p a unit.

Let k=n−1, j any Fourier twist modulo p^k, a_0=ceil(k/2), b_0=floor(k/2) (the following only needs b_0≥1). In the complete h sum modulo p^k, take h=h_0+p^a_0 y. Modulo p^k only the linear Taylor term in y survives. The sum over y vanishes unless J'(h_0)+j=0 mod p^b_0. In u=Λ^h_0 this is a quadratic ηA u²+ju−ηB=0 mod p^b_0, with unit leading coefficient. Completion of its square bounds the number of roots by 2p^floor(b_0/2). Each u has ≤p^(a_0−b_0+1) preimages h_0 mod p^a_0, because Λ has order p^(b_0−1) at precision p^b_0. Hence each complete Fourier-twisted sum is ≤2p^(a_0+floor(b_0/2)+1)=O(p^(3k/4)). The same interval Fourier completion used above costs O(log N), since each chronological progression has O(N/p) terms. Uniformly for 5∤m in the band, |X_m|≤C N^(3/4)log(2N). As d_m/N=1/N, this whole part of F_N'' is O(N^(3/4)log N)=o(N).

## 4. Scalar shell and comparison

At q=1, m=k'T_n, k'=11,12,13,14. A surviving endpoint pair satisfies a=−L^ell b mod N, so every ratio in (A) is 1. Each compatible pair occurs exactly k' times. Form native Cartan orbits O modulo N and let C_O=Σ_(v in O)c_v; Hermiticity implies C_(−O)=bar C_O. Then X_m=k'ρ_N with ρ_N=Σ_O|C_O|². The conserved norm l²−2k² equals −98 only for (±7,0) among the marks, and when n≥2 the modulus N exceeds the whole norm spread. These two marks are in different mod-41 orbits because the order 5 is odd. Hence ρ_N≥81/200. The normalized scalar second term is
    −(2/c)ρ_N L_1,     L_1=134572000/2825761>47.
The rational numerator follows from 16·25 Σ_(k'=11..14) k'² (41−2|10k'−123|)² /41^4. Its absolute coefficient exceeds 312.174. Combine with <223 from §2, <16 from the positive term, and o(1) from §3 to get limsup F_N''(0)/N≤−73. The same estimates and ρ_N≤a² prove |F_N''(0)|=O(N). Moreover F_N(0)=O(1) and Σ_m w(t)|z_m(0)|=O(log N), by shell counts O(q) at d=N/q, and F'_N(0)=O(1) since z'_m(0) is zero at d≥41 and bounded at d=1 with |z_m(0)|=1/N there. In the actual τ coordinate, the quadratic polynomial therefore has O(1)+O(Nτ)−(36.5−o(1))N³τ² upper bound. Its negative divergence at the fixed literal τ cannot equal the nonnegative full physical value.

## 5. Remainder on a genuinely justified shrinking window

The last-mark saving in TRACE-786 §1 applies to the actual chronological Taylor coefficients of z_m(s). With c=5/41, each degree j≥1 coefficient has modulus ≤(cN)^−1 (a m)^j/j!: use the endpoint-divisibility trace factor d_m/N, then for fixed first j−1 choices the last date occurs at most m/(c d_m) times. This is a coefficientwise bound, not a scaled asymptotic use of its exponential telescope. Consequently for |s|≤1/N and j=1,2,3,4, |z_m^(j)(s)|≤C_j N^(j−1) uniformly in the canonical band; also |z_m(s)−z_m(0)|≤C/N. Thus Σ w|z_m(s)|=O(log N). In the fourth derivative of |z_m|², the term z_m^(4) bar z_m sums to O(N³log N); the z_m''' bar z_m' and |z_m''|² terms each sum to O(N³). Symmetric Taylor remainder at |s|≤1/N is O(N³log(2N)s⁴). In particular it is o(Ns²) for s=o([N√log N]^−1). The fixed coupling s=N·10^−80 is outside this regime eventually. No continuity mechanism through the nonperturbative range is claimed.

## 6. Exact convergent coefficient formula

The strict limsup can be strengthened to existence of a finite limiting second-curvature coefficient, certified in Section 7.

In the modular Weyl convention the exact native coefficients (each divided by 4000) can be enumerated as follows. Put R_0=4, R_±1=2, R_±6=R_±8=−1, R_±7=−2, and all other R_k=0. At l=0 the real numerator is 2000·1_(|k|=7)+100R_k−400·1_(k=0), and the imaginary numerator is 5(R_(k+1)−R_(k−1)). At l=±1 the numerator is R_k(−3−4il): the half-period shift of r cancels the ordinary/modular conversion sign (−1)^(kl). There are 32 nonzero entries. The form Q(k,l)=l²−2k² is the conserved norm above. Group first by norm, then within each norm by the length-five L orbit mod 41. For n≥2 the actual Cartan orbits restricted to the native support are these latter classes: equality mod 41 is necessary, norm equality is necessary mod N and hence exactly, and the only two classes with multiple marks are {(-1,−1),(-1,1)} and {(1,−1),(1,1)}, with exact integer lag ±1. The latter follows either by the 32-entry replay described below or by L(−1,1)=(−1,−1), L(1,−1)=(1,1) after checking no other mod-41 alias at equal norm. All other classes are singletons.

Let γ=Σ_Q|Σ_(v:Q(v)=Q)c_v|², and ρ_Q=Σ_(O:Q(O)=Q)|C_O|², ρ=Σ_Qρ_Q. A short exact replay:

    for k=−9,...,9 and l=−1,0,1 take the nonzero numerator a+ib
    orbit key = (Q, min_(j=0,...,4) (41·((L^j(k,l))_1 mod 41) + ((L^j(k,l))_2 mod 41)))
    group and sum a,b, then take a²+b² and divide by 4000²

The numerator of γ is 13202016 and of ρ is 6603188. The ρ_Q numerators in Q order −162,−128,−127,−98,−97,−72,−71,−50,−8,−2,−1,1 are respectively
    50,20200,100,6480000,400,20200,100,50,200,80800,288,800.
The compatible-mod-p absolute upper bound in §2 remains valid even when distinct Q collide mod p; the more specific grouping here only concerns e≥2.

Let mathcal B=(log L^5)/p in M_2(Z_p), and Γ_O=ω(a,mathcal B a)/2 for any a in O. This depends only on Q since mathcal B=β[[0,1],[2,0]] with β∈Z_p a unit and ω((k,l),(k′,l′))=lk′−kl′. For fixed q=p^k (k≥1), take n→∞ so e=n−k>k and e≥2. Every surviving pair a,b then has an exact integer ell_*∈{−1,0,1} with L^ell_* b=−a. Indeed it is an actual norm class and mod 41 orbit match; the preceding list is exhaustive. In (A), put ell=ell_*+hT_e. The h interval is 0,...,r−1 or 1,...,r according to the sign of ell_*; endpoints h=0,r have the same phase 1, so sums agree. As (L^T_e−I)/p^e≡mathcal B mod q and p^e=0 mod q, the exact phase from §2 reduces to Γ_O h(h−r)/r mod q. Thus for each fixed q the contribution to F_N''(0)/N agrees eventually exactly with

    L(q)=−2/q² Σ_(r:p∤r) t w(t) Σ_O |C_O|² Re Σ_(0≤h<r) e_q(Γ_O h(h−r)/r), t=cr/q.       (C)

The sum over r is only the finite canonical support; q=1 was handled separately. Uniform summability in §2 justifies summing these limits.

For the positive term in §1, only 5∤m matters. From (A) with a single inserted mark, its phase is an invariant coefficient proportional to Q(v)(1+w_0)/(1−w_0), w_0=λ^m, with proportionality a p-adic unit (apart from the harmless sign). Consequently equal norms give the same phase exactly, while an unequal-norm cross term has phase f(m)=α(1+w_0)/(1−w_0) with α≠0 and valuation at most 1 (the norm differences have magnitude <2p² and here in fact ≤163). On each m residue class r_0=1,2,3,4 mod 5, set w_0=λ^r_0 Λ^j, Λ=λ^5, and factor p^(1+v_p(α)) from f(m)−f(r_0). The resulting restricted integral series H(j) is affine mod p; after subtracting its constant and linear term and dividing by p, the reduction is unit quadratic. Its quadratic coefficient is a unit multiple of λ^r_0(1+λ^r_0)/(1−λ^r_0)^3; both factors 1±λ^r_0 are units (order five). Higher coefficients are p²-divisible before this last division, by log Λ valuation one and geometric expansion of the unit denominator. More explicitly the coefficient of j^d before the first division has valuation at least v_p(α)+d−v_p(d!), by differentiating f(w) with the integral vector field w∂_w on the unit-denominator circle; this also follows from the power series as a composition in Λ^j−1. For d≥3, the stated p² divisibility follows.

A complete Fourier-twisted sum of H mod q'=N/p^(1+v_p(α)) has modulus ≤√(p q'): square as in (B), and after removing the linear term use the unit-slope difference of the quadratic remainder. Every displacement t not divisible by q'/p gives zero, and there are at most p remaining t. Interval completion gives O(√N log N) on each m branch, uniformly in its start; summation by parts applies the fixed bounded-variation weight t²w(t). Thus every unequal-norm term is o(N). The equal norms give the exact positive limit 2(4/5)γ∫t²w= (8/5)γ·361/60.

Combining, the exact curvature constant is
    lim_n F_N''(0)/N = (8/5)(13202016/16000000)(361/60) − (2/c)(6603188/16000000)L_1 + Σ_(k≥1) L(41^k).
This is an absolutely convergent real series. No assertion about F_N(Nτ) follows from this explicit endpoint limit.

## 7. Exact rational enclosure of the full endpoint coefficient

The all-q coefficient from §6 lies strictly between −326.218 and −319.014. The companion replay uses the first two non-scalar shells and a rigorous absolute tail.

For q=41,1681, use β=[(L^(5·41^(k−1)) mod q²)_(1,2)]/q, respectively 17,58 (binary powering with the representation L=3+2J, J²=2). This equals the p-adic log coefficient mod q. The following replay formulas make the enclosure independent of numerical trig:
* The alternating 24-term bounds on arctan(1/5), arctan(1/239), combined as 16 arctan(1/5)−4 arctan(1/239), put π between P_−=3141592653589793238462643383279/10³⁰ and P_+=P_−+10⁻³⁰.
* For 0≤i<q, take c_i=floor(10¹² times Σ_(j=0)^20 (−1)^j x^(2j)/(2j)!), x=2P_− min(i,q−i)/q, computed by exact Fractions. The cosine at 2πi/q differs from c_i/10¹² by <2·10⁻¹²: the angle error is ≤10⁻³⁰, the Taylor tail bounded by P_+^41/41!<10⁻²⁵−10⁻³⁰, and floor costs <10⁻¹².
* Let n_Q=16000000 ρ_Q from §6, and f_j=Σ_Q n_Q c_(βQ·2^−1·j mod q), all integers. For each 0≤r_0<q, p∤r_0, compute A=Σ_(0≤h<q) f_(h(h−r_0)r_0^−1 mod q) and B the same sum for 0≤h<r_0. For a=10,...,14, r=aq+r_0, set u_r=max(0,41q−2|10r−123q|), J_r=80r u_r². Accumulate S=Σ_r J_r(aA+B) and W=Σ_r J_r r. This uses exactly t w(t)=J_r/(41q)³, and the term count r from the corresponding phase row.
* The rational approximation is −2S/[q²(41q)³·16000000·10¹²], with absolute error strictly below 4Wρ/[q²(41q)³·10¹²]. Exact fraction guards give L(41)∈(−8232171/10⁶,−8232169/10⁶), L(1681)∈(99/10⁶,100/10⁶). Observed error radii <6.522·10⁻¹⁰ in each case.

For q≥41³, the fixed-q grouped input to the same completion bound in §2 costs ρ, not 23/25, since every identical orbit combines to |C_O|² and has the same phase in (C). With r_0=5/32, take the exact rational bound
    E=(2/c)ρ·52 [(1+4/41) r_0³/(1−r_0) + (15/41)(3r_0³/(1−r_0)+r_0⁴/(1−r_0)²)] < 3.600703.
Add and subtract E from the two finite interval endpoints and the exact scalar+positive coefficient in §6. The endpoints so obtained lie strictly between −326218/1000 and −319014/1000. This computation was executed with integer/Fraction arithmetic and no float-dependent acceptance; displayed decimal forms are outward weaker bounds.
