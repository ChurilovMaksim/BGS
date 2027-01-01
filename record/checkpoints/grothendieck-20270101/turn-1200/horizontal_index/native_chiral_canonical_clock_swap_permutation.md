# Canonical chiral clock monodromy on the actual finite winding bundle: signed two-copy trace exactly one on 41^n

**Scope.** This uses the genuine scalar-free native cocycle U(x):E_x→E_{Lx} and finite forward/inverse logarithmic leaf connection, with independent forward and backward cutoffs. The clock exactly maps *different* cutoff pairs and anisotropic complex structures. On their generic stable elliptic balanced chiral kernels there is a canonical torsion-label basis, normalized by the intrinsic trace pairing, and even a canonical Gram-orthonormalized comparison. The clock permutation and its tape-swap trace are exact at every finite N,m; for N=41^n the signed comparator trace is 1 for every integer m. This is a new topological **clock** refinement of the earlier no-clock signature and relative determinant results. The canonical identification is not the fixed-ambient-fibre physical chronology; no equality with the exp-thin signed anti-root pulse or actual Half/J₂ is claimed.

## 1. Exact asymmetric finite cutoff covariance

On the native winding base x∈R²/Z², use the physical rank-N degree-one bundle lift and exact End deck conjugations of `native_elliptic_chiral_rank_and_permutation_signature.md` §2. Let L=M^-1=[[3,-4],[-2,3]], with real stable/unstable directions v_s,v_u chosen so Lv_s=λ^-1 v_s, Lv_u=λ v_u, λ=3+2√2. (If the opposite dual chart is used, transpose/invert all labels consistently.) Exact scalar-free U(x+z)=G_{Lz}U(x)G_z* ensures the physical End clock below is well-defined; no vector-bundle scalar lift of U is required.

For p,q nonnegative integers define the actual finite products

    P_p(y)=U(L^(p-1)y)...U(y),
    Q_q(y)=U(L^(-q)y)^*...U(L^-1 y)^*.

Empty products are identity. Use the same scalar degree-one connection and directional coefficients Ω_{s,p}=P_p*∂_s P_p, Ω_{u,q}=Q_q*∂_u Q_q as in the actual finite Wilson construction, now with separate cutoffs p,q. On End E (the scalar connection cancels) set D_{p,q,a}=∇_{s,p}+i a ∇_{u,q}, a>0, and let E_{p,q,a} denote the holomorphic physical bundle. The corresponding complex structure on the base is constant. The generic anisotropy theorem SHA86af0369 extends verbatim to every fixed (p,q): its irrational stable pure-gauge proof uses only the forward p and its small-a smooth-curvature argument allows arbitrary fixed smooth unstable coefficient. Thus the stable parameters a form the complement of a discrete set, and can be chosen arbitrarily near any given positive a at each cutoff pair.

Write Q for the physical clock on End sections, (Q f)(Ly)=U(y) f(y) U(y)*. It is unitary for the winding base volume and original Hermitian End metric, and multiplicative with exact trace preservation pointwise. The product identities

    P_p(Ly) U(y)=P_{p+1}(y),
    Q_q(Ly) U(y)=Q_{q-1}(y)    (q≥1)

are literal actual-cocycle composition, without a long-word approximation. The stable derivative is ∇_{s,p} f=P_p*∂_s(P_p f P_p*)P_p; similarly unstable. Differentiate in x=Ly, noting L^-1 v_s=λ v_s and L^-1 v_u=λ^-1 v_u. Hence exact identities

    ∇_{s,p} Q = λ Q ∇_{s,p+1},
    ∇_{u,q} Q = λ^-1 Q ∇_{u,q-1},
    D_{p,q,a} Q = λ Q D_{p+1,q-1,a λ^-2}.                       (1)

They hold also on all balanced tensor powers by Leibniz and independent copies of the SAME physical clock, not independent trajectories. Thus a forward clock sends the input triple (p_0,q_0,a_0) to (p_0−1,q_0+1,λ²a_0) when p_0≥1. Its mth power sends to (p_0−m,q_0+m,λ^{2m}a_0) whenever both cutoffs stay nonnegative. The inverse follows from the same identities. For arbitrary fixed N and integer m choose p_0,q_0≥|m| (even if m grows with N, no uniform cutoff bound required for this finite algebraic statement). If the initial E is stable, the transported End has exactly one holomorphic section, the identity, by (1). Its physical E at the new parameters is thus indecomposable and stable (rank-degree coprime genus-one theorem), not an independently chosen generic parameter. This proves stability along the entire exact cutoff/anisotropy clock chain. No assertion of exact (1) at equal finite forward/backward cutoffs on both sides is made.

## 2. Canonical torsion lines and phase-free two-copy basis

Use Atiyah 1957 Lemma22, printed p439, primary scan SHA5ff77d419…, DOI10.1112/plms/s3-7.1.414, as previously verified. For each stable input E on its elliptic base, F=End E decomposes as the direct sum of all N² distinct N-torsion holomorphic line bundles, each with multiplicity one. Label A=Hom(Z²,μ_N)≈(Z/N)² by the associated flat torsion characters. Such flat lines on a fixed complex torus are distinct holomorphically: a holomorphic section of a flat unitary degree-zero ratio line is parallel (scalar flat Bochner identity, or lifted Fourier expansion), hence a nontrivial character has no nonzero section. There are exactly N² N-torsion labels on every elliptic dual torus, so this gives the same fixed abstract A at every anisotropy.

The embedded line subbundles F_c⊂F are **canonical**, not just an arbitrary Atiyah splitting: Hom(L_c,F) is one-dimensional since Hom of distinct degree-zero torsion lines vanishes. Every nonzero morphism has the same line-image F_c (and is unramified since equal-degree line map is an isomorphism onto its summand). In particular F_0 is the scalar-identity line.

The holomorphic nondegenerate symmetric trace pairing tr_N(XY) on F vanishes between F_c and F_d unless c+d=0 (a morphism of nontrivial degree-zero line to O vanishes). It is therefore nondegenerate on every paired F_c⊗F_{-c}. Define t_c as its unique holomorphic section with pointwise trace pairing 1. Equivalently t_c is the inverse of that perfect line pairing, independent of any frame of either line. This supplies a canonical basis of H^0(F⊗F), because the only trivial summands are the paired labels c,-c. Tape swap S sends t_c→t_{-c} exactly by symmetry. For the normalized trace tr_N, t_0=I⊗I; with ordinary trace the corresponding factor is 1/N. Choice of that common trace convention has no effect on the permutation. No arbitrary scalar phase or holomorphic metric choice occurs.

## 3. Exact clock action and signed trace

The clock base map L is biholomorphic from the input complex structure a_0 to output λ²a_0 in (1). A flat character c is pushed to c∘L^-1, i.e. Bc in column label convention with B=L^-T mod N. Hence Q(F_c)=F'_{Bc} as holomorphic embedded lines. Because Q preserves actual trace pairing, its balanced two-copy action maps

    (Q⊗Q) t_c = t'_{Bc}                                         (2)

exactly, with NO projective scalar residue. Iterating gives (Q⊗Q)^m t_c=t^{(m)}_{B^m c} between the chiral kernel at the starting parameters and that at the translated parameters. In particular canonical identification of each chiral kernel with C^A by these basis vectors gives a true permutation matrix for the clock comparison. The signed character of the resulting endomorphism is

    Tr(S M_c^m) = #{c∈A : (B^m+I)c=0}.                          (3)

It is an integer topological fixed-label count, not the physical trace on a priori fixed same-cutoff anisotropy kernel without comparison. In the native N=41^n tower, the mod-41 eigenvalues of B are 3±2√2=3±34, i.e. 37 and 10; √2=17 mod41. Both eigenvalues have order 5 (37=-4, (-4)^5=1 mod41; 10 is inverse, and neither is 1). They are distinct in F41. Thus B^m has no eigenvalue -1 mod41 for ANY integer m (order divides odd 5). det(B^m+I) is a unit modulo 41^n, consequently the only solution is c=0. Equation (3) is exactly 1 for all m, including m=0 and negative m. For other odd N the count may be larger; no assertion along all odd dimensions of this special fixed-point arithmetic.

## 4. Canonical isometric comparison, without hiding its physical gap

The canonical basis {t_c} need not be orthogonal for the actual original Hermitian metric; stability of the holomorphic structure does not make the actual connection Hermitian–Einstein. Let G_j be its positive Gram matrix at the j-th exact clock parameters, using the original L² metrics. Let T_j:C^A→H^0(F_j⊗F_j) be its basis map and W_j=T_j G_j^-1/2 the unique positive-Gram orthonormalization (physical isometry). From exact unitary Q and (2), G_{j+1}=P_B G_j P_B*, with P_B the label permutation, as direct expansion in t_c confirms. Thus functional calculus gives

    (Q⊗Q) W_j = W_{j+1} P_B.

Because physical tape swap is a unitary exact symmetry and acts as label inversion on T_j, each Gram commutes with inversion, so S W_j=W_j S_A. The canonical comparator J_{0,m}=W_0 W_m* is a unitary between these finite chiral kernels (partial isometry if extended by zero to ambient L²). Therefore even the isometric comparison has exact signed trace

    Tr_{H^0(F_0⊗F_0)} S J_{0,m} (Q⊗Q)^m = Tr_{C^A} S_A P_B^m =1

on the tower. This does NOT make J_{0,m} the ambient physical identity, or a prescribed real horizontal projector product. The holomorphic basis Gram can be ill-conditioned in N, and the anisotropies differ by λ^{2m}, potentially huge. No physical small-motion bounds for J_{0,m}, no comparison of its domain with the same isotropic chiral kernel, and no quantum heat clock-semigroup equality are inferred. If m∼N one can choose large finite cutoffs for the exact permutation statement, but the earlier uniform finite curvature energy bound grows with cutoff; it cannot be used there without a new estimate. The theorem preserves a genuine canonical signed monodromy despite quadratically many chiral modes. Bridging it to the literal anti-root chronology remains open and is the necessary next step, not a resolved Half/J₂/BGS claim.
