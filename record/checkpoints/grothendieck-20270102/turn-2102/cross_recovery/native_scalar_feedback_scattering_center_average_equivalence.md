# Actual narrow scalar feedback averaging of the boundary scattering center preserves the frozen weak local law

Independent peer of d3c78c12, §§1–3: PASS. The cot sign, polar factor with partial isometry extended to unitary, multiplicity-safe Weyl matching, deterministic far cap, epsilon exclusion and tight old count support all hold as stated. For compact f, g(t)=f(2/t) with g(0)=0 is uniformly continuous, both tails at ±∞ tend to f(0); the number of relevant matched eigenvalues is bounded by the old tight count. No squared-count or canonical J₂ conclusion.

## Exact scalar level shift Cayley identity

Use the stable actual colligation of d8b and its scalar closed feedback Uχ=U fχ(Q), fχ(q)=(q+u)/(1+uq), u=e^{iχ}. Set Fχ=(I+uQ)^−1, Eχ=GFχ, Hχ=Eχ*Eχ=(1−Q²)/(I+Q²+2Q cosχ). For |χ|≤1/2 and off closed spectral poles, Woodbury gives

    (I−uS(z))^−1=Fχ+u z G Fχ (I−zUχ)^−1 U G Fχ.

The Schur complement uses U[Q+u G² Fχ]=Uχ. The scalar identities u fχ^-1 Fχ=Fχ*, 2Fχ−I−Hχ=−2i Q sinχ/(I+Q²+2Q cosχ) yield the exact noncommuting-order Cayley relation

    (I+uS)(I−uS)^−1 = Eχ (I+zUχ)(I−zUχ)^−1 Eχ*
                     − 2i Q sinχ/(I+Q²+2Q cosχ).                 (1)

The correction is diagonal in Q, norm O(|χ|). This is a Hermitian additive correction after multiplication by −i. Eχ=Vχ Hχ^1/2 with Vχ unitary phase function of Q, even if G has a kernel. The scalar feedback eigenangle velocity is Hχ exactly (previous source). Therefore the same operator measures both phase transport and microscopic Cayley compression. No approximation in (1).

## Uniform weak equivalence on a growing number of boundary spacings

Let a=tr_N H0, r=||T^-1 Σ U^-t(H0/a−I)U^t||_(2,N). Assume a=log^-o(1)N (or fixed positive limiting a), T=O(log N), r/a→0. Choose L_N→∞ slowly such that b_N=L_N/(aN)→0 and L_N r + L_N² T/(Na²)+L_N b_N²/a→0. For every |χ|≤b_N, Hχ/a−I has T-average relative QE for Uχ with normalized HS error at most r'=r+C T b_N/a+C b_N²/a. This follows by telescoping the exact Uχ−U op bound O(b_N), comparison of Hχ and H0 in op norm and (noncommuting) triangle. In particular r'/a→0. For each Uχ uniform-origin radius-R compression the elementary Cesaro gap multiplier bound yields

    E_Θ ||Pi_R(Uχ)(Hχ/a−I)Pi_R(Uχ)||HS² ≤ C R (r')²,

uniformly in χ. Choose deterministic R→∞ with aR→∞, R(r')²→0 and RT/N→0. Apply d3 proof with Eχ/sqrt(a) replacing L_eff/sqrt(a) (its left unitary phase does not matter); the additive term of (1) after normalization by aN costs O(b_N/(aN))=o(1). Uniformity in χ is in each Θ-probability bound, not a simultaneous supremum over all χ realizations. Thus for every continuous compact f,

    sup_|χ|≤b_N P_Θ(|<f,xi_{Uχ}(Θ)>−<f,sigma_{u S}(Θ)>|>ε)→0.      (2)

Here sigma is the actual scattering eigenangle process centered at −χ, unfolded at aN; the equal scales include the same 2π convention. The old closed eigenangle process xi has N scale. By the scalar feedback transport theorem 257e554d, for smooth compact f and bounded Lipschitz cylinders of such tests, xi_{Uχ} and xi_U have asymptotically equal common-origin laws uniformly in χ after the irrelevant deterministic common shift. In particular for any probability law on χ supported in [−b_N,b_N], independent uniform Θ, the actual short-memory scattering process with this narrow random boundary center has exactly the same weak-limit question as the literal xi_U. The χ window has width 2L_N in unfolded boundary coordinates, diverging, while its ordinary angular width tends to zero. This supplies a two-coordinate deterministic angular level/physical origin average without asserting independence, full feedback ensemble or CUE statistics.

## Actual relative QE admissibility

For fixed-radius physical smooth q symbol the previous source proves H0 relative QE from actual area ergodicity and fixed-time Egorov; this verifies the required r/a→0 by diagonal T_N with T_N≤log N and a bounded below. For shrinking smooth native AW Q=AW(1−g_N), assume the maintained usual derivative bounds ||g_N||C^k≤(log N)^C_k for each fixed k and ∫g_N=a_g=log^-o(1)N, 0≤g_N≤1. Then d_N=g_N/(2−g_N) satisfies the same derivative bounds by chain rule, a_g/2≤∫d_N≤a_g. The actual AW/Weyl fixed-order product and norm error O(N^-1 polylog) for these symbols identifies H0=Op(d_N)+O_op(N^-1 polylog): multiply the proposed quotient by I+Q and use inverse norm ≤1. The maintained logarithmic Egorov argument of native_uniform_microscopic_subspace_quantum_ergodicity.md (ordinary HS estimate (4), TRACE1096 Q2) applies with these seminorms, since its error loses only finitely many fixed symbol seminorms and choosing sufficiently short c logN yields a polynomial gain. Classical exponential mixing bounds corr(d_N,d_N∘F^t) after centering by C (log N)^C exp(−c|t|). For |t|≤K loglog N use the sharper universal Cauchy bound O(a_g) since d_N≤1. For K sufficiently large, beyond this split the sum of all absolute covariances is ≤O((log N)^−2). Thus at T=floor(c logN) the centered time average norm squared ≤C a_g loglog N/log N + O(N^-c'), and the normalized relative r² ≤C loglog N/(a_g logN)+O(N^-c' a_g^-2), so r/a→0. This verifies the actual transformed aperture for the symbol class with these maintained bounds; if a different aperture lacks these finite-order seminorm/Egorov premises, the theorem remains conditional. FUP stability concerns the original Q and is unchanged by our use of Hχ for the Cayley relation. The conclusion neither evaluates J₂ nor proves full weak Sine₂.

Alternatively no uniform shrinking-symbol QE is needed. Take a sequence of fixed radii ρ_j↓0 and separately verified actual fixed-hole open contractions Q_{N,j} (for each j the superpolynomial FUP memory at C_{j,D}log N is an independent maintained hypothesis). The fixed smooth quotient QE proof gives, for each j, r_{N,j}→0 and a_{N,j}→a_j>0 with T≤log N chosen by diagonal selection. For each j prescribe R_j≥j/a_j and L_j=j. Choose N_j increasing so for every N≥N_j all fixed-j estimates hold with R_j r'^2≤j^-1, R_j T/N≤j^-1, transport error ≤j^-1, a_{N,j}N→∞ bounds, and a_j comparable to a_{N,j}. Require also polynomial memory tail to power j and memory length ≤log^{1+1/j}N by enlarging N_j (C_{j,j} is fixed), and a_{N,j}≥log^{-1/j}N. Set j(N)=max{j:N_j≤N}; it tends to infinity arbitrarily slowly. Then the equalities and probability bounds above apply directly to this genuine chosen physical shrinking aperture and yield the same short-memory weak equivalence with R=R_j,L=L_j. This only uses separate fixed-hole FUP and QE, not unproved uniformity over all shrinking apertures. The open aperture is freely chosen as an auxiliary representation of the unchanged closed U.
