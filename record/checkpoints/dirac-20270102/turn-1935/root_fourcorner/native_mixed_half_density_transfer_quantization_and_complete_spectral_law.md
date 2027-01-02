# Complete mixed coherent seam transfer: the actual local leaf-area algebra in normalized traces

**Candidate companion** to 1ec6a0fb and 2520275d. The latter establishes C^{1,γ} actual stable/unstable charts for every γ<1 by pointwise area bunching, and hence all fixed positive Schatten moments. Here the exact true four-corner Fourier transfer is a single *commutative physical area algebra* in all mixed normalized traces, even with complex signed marks, arbitrary loading on the incoming/outgoing shores, and noncommuting finite operators. The geometric kernel itself does not have free/random matrix moments. This pertains to the true physical isolated encounter transfer, not independence of the global signed root amplitudes.

## 1. Mixed quantization operators

In one fixed actual chart rectangle with dm_0=ρ du ds, Φ(u,s)=∫∫ρ, let f,g be fixed complex compactly supported C^γ physical marks (choose γ arbitrarily close to one for any fixed word; in particular smooth physical marks qualify by C^{1,γ} chart). Define T_N(f):L²(ds)→L²(du) with kernel √ρ f(u,s) exp(2π i N Φ(u,s)), and

    A_N(f,g)=N T_N(f) T_N(g)*.

All are trace class (even for complex f,g); A_N(f,f)≥0. For every fixed k≥1 and complex marks f_j,g_j, the exact mixed leading normalized traces are

    (1/N) Tr [∏_{j=1}^k A_N(f_j,g_j)] → ∫ ∏_{j=1}^k f_j \bar g_j dm_0.     (1)

The order of operators on the LHS is retained; the RHS is commutative. For k=1 this is the exact Hilbert–Schmidt trace pairing at every N. For k≥2, apply the proof of 1ec6a0fb §2 without replacing all amplitudes by a single w. The factor kernel of T_N(f_j)T_N(g_j)* is ∫√ρ(u,s)ρ(v,s) f_j(u,s) \bar g_j(v,s) exp(2πiN(Φ(u,s)−Φ(v,s))) ds. After the same strictly monotone change in s it has uniform C^γ compact amplitude and Fourier bound C(1+N|u−v|)^−γ. Choose γ>1−1/k by 2520275d, so the cyclic product is integrable after scaled differences as in that proof. Pointwise the j-th kernel tends to Fourier transform at y_j−y_{j+1} of ψ_j(u,r)=f_j(u,s(r)) \bar g_j(u,s(r)), r=∂_uΦ; these are uniformly compactly supported C^γ. Generalized Young and smooth approximation give their mixed convolution at zero as ∫∏ ψ_j dr. Dominated convergence and dr=ρ ds give (1), including arbitrary complex signs. No positivity of the marks or replacement of their times occurs; only isolated leaf area and half-density enter.

In particular the mixed law for f_j,g_j also applies to oriented reverse arrows by the exact adjoint A_N(f,g)*=A_N(g,f), and linear combinations of any finite such operators. For real bounded w, 2520275d establishes the full weak trace-weighted positive spectral law. The following consequences of mixed (1) emphasize the distinct underlying algebra.

## 2. Multiplicativity and asymptotic commutation in normalized HS

For compact complex marks a,b, set A_N= A_N(f,g), B_N=A_N(h,k) with symbols a=f\bar g, b=h\bar k. Choose a smooth compact χ identically one on the support of a,b (within the fixed chart), and C_N=A_N(a b,χ), symbol a b. Then

    (1/N) ||A_N B_N−C_N||_HS² →0.                              (2)

Indeed expand the square as the four traces A B B* A* etc (or B* A* A B) and the two cross traces C* A B, plus C*C. Formula (1) gives identical limits ∫|ab|² for each, so their signed combination is zero. This also proves symbol independence in normalized HS for any two pairs with f\bar g equal. Likewise (1/N)||[A_N,B_N]||_HS²→0 by comparing both products to C_N. Uniformity here is for every fixed family, not N-dependent arbitrary long time mark operators, and no operator norm approximation is claimed. In these normalized trace ideals this is a full positive area quantization, unlike the free independent Planck clock law at a completely different scale.

For H_N=A_N(f,f) positive, normalized trace moments of H_N and their mixed versions all converge. Let t>0 a continuity threshold for |f|² under physical area. The spectral projection E_N=1_{H_N>t} has rank O(N) and

    rank E_N/N → m_0{|f|²>t}.

One way: the finite positive measures ν_N=(1/N)Σ_{λ>0} λ δ_λ have total mass exactly ∫|f|² and all moments by (1), so converge weakly to the pushforward of |f|²dm_0 under |f|². The function x^-1 1_{x>t} is bounded off zero with only a possible discontinuity t and tends to zero at infinity. Integrate with ν_N. This also identifies trace-weighted spectral moments and rank above any fixed positive threshold. It ignores the infinite zero/near-zero spectral sector rather than making an ill-defined normalized identity trace.

## 3. Complete mixed positive functional calculus and joint Fredholm symbols

Let H_{j,N}=A_N(f_j,f_j) for finitely many complex marks, and any fixed bounded continuous functions p_j:[0,∞)→C with p_j(0)=0, such that |p_j(x)|≤C_j x for x∈[0,1] (including resolvent difference, heat difference, clipped Lipschitz sensors). For any fixed sequence of these operators, repeated indices and any order,

    (1/N)Tr ∏_{j=1}^k p_j(H_{j,N}) → ∫ ∏_{j=1}^k p_j(|f_j|²) dm_0.       (3)

To check polynomial approximation without an infinite-rank constant term, choose q_j(x)=p_j(x)/x for x>0. If q lacks a continuous extension at zero, first replace p by a continuous p^δ vanishing near zero with |p−p^δ|≤C_j x on [0,2δ]. For all fixed integer r≥2, (1/N)Tr |p−p^δ|^r≤C δ^{r−1}(Tr H/N), so this error vanishes in normalized Schatten r independently N; for r=1, use weak convergence of ν_N with ν_limit({0})=0, hence small trace uniformly eventually. For r≥1, the operator p itself has bounded normalized Schatten r from p(x)≤C min(x,1). Now choose fixed R above sup |f_j|², approximate p^δ(x)/x uniformly on [0,R] by polynomial q. On [0,R], resulting p^δ−xq bounded by ε x. On (R,∞), p^δ bounded and polynomial grows at most C_q x^d; the normalized tail trace moment of any fixed power tends to zero: by ν_N weak and all higher moments from (1), limsup ∫_{x>R} x^m dν_N=0 (use higher moment UI). Thus for any fixed integer r, normalized Schatten r error ≤C ε+o(1) plus near-zero term; polynomial approximation parameters held fixed before N. The mixed trace polynomial replacement follows by Schatten Hölder of normalized traces with exponent k (for k=1 just trace norm), giving (3). The output symbols are exactly p_j(|f_j|²), regardless operator ordering.

Also for any fixed finite marks f_j and complex z_j such that Re z_j≥0, define H_N(z)=Σ z_j H_{j,N} (accretive). For every fixed **real nonnegative** z_j, the positive operator H_N(z) has all normalized moments given by ∫(Σ z_j |f_j|²)^m. Its positive trace-weighted law therefore yields

    N^-1 log det(I+H_N(z)) → ∫ log(1+Σ z_j|f_j|²) dm_0.              (4)

More generally for complex z_j in the product right half-plane Re z_j>0 (and locally uniform there), the finite Fredholm determinant has a canonical analytic log obtained from

    log det(I+H)=∫_0^1 Tr[H(I+tH)^−1]dt.

The inverse is a contraction for accretive H; thus |N^-1 log det(I+H)|≤Σ |z_j| Tr H_j/N, uniformly bounded on compact poly-half-planes. Holomorphic normal-family/Vitali argument in each coordinate yields locally uniform convergence to the stated analytic integral, using (4) on all real strictly positive z (iterated one-variable uniqueness on boxes). This gives a single joint logarithmic determinant symbol, with true complex phases and no claim on the negative real singular set. At z_j≥0 real boundary (4) already proved; do not extend analytically through possible zeros. This is a general finite physical leaf-transfer law; full primitive orbit amplitudes are nowhere assumed to be arbitrary smooth compact marks.

## 4. Shrinking fixed-shape physical marks

For shared center and scale δ_N→0 with Nδ_N²→∞, all the same mixed formulas apply in the rescaled chart with effective large parameter M_N=Nδ_N² in place of N. The rescaled T operator is δ_N times the unitary-equivalent scaled transfer T̃ (two L² changes contribute √δ each); hence A_N=N δ_N² T̃(f)T̃(g)*=A_{M_N}(f̃,g̃). For normalized traces T/(Nδ_N²), the limiting area is the scaled first-jet chart with its constant limiting density along any converging center subsequence. Equivalently for ordinary normalized traces Tr/N, the difference from the true chart integral is o(δ_N²) for fixed-shape marks (also for (2) scaled squared norm). Proof: all Hölder majorants under rescaling remain uniform, and pointwise rescaled profile convergence at subsequences applies as in 1ec6a0fb. The zero cutoff and errors in (3) are taken in the order N first then approximation; scaled trace moments bounded by the same uniform compactness. This supports mesoscopic physical seams down to valid δ_N≫N^-1/2, but no assertion for exact Planck scale Nδ_N² bounded.

This all-order mixed result strengthens isolated four-corner detailed balance: the genuine local action transfer has a deterministic commutative classical-area calculus including joint determinants. It does NOT supply a signed evaluation of arbitrary distinct four roots in Grothendieck c9b1672b with nonseparable target joined history factors and shifted actual clocks. Those source phase amplitudes might concentrate in singular trace-negligible sectors; a bound on them at matching normalization is still needed. The remaining J₂/Sine₂ claim is open.
