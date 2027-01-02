# Exact rank-two Woodbury secular comparison of a physical majority flip and the isospectral eigenstate flip

Companion to actual `native_physical_aperture_majority_flip_first_order_cot_generator_identity.md` 77f805ca. Fix the literal native U (the following finite algebra holds for any unitary), an actual normalized eigenvector e with eigenvalue λ, and any h⊥e of norm one, in particular the h Haar in the actual physical P∩e^⊥ of 77f805ca. For 0<a<1 put v=√(1−a)e+√a h and R_v=I−2vv*. Let U_e=R_e U. A rotation S on span(e,h) taking e to v is identity elsewhere, and S U_e S* is exactly isospectral to the one-level π flip U_e. The actual majority flip R_v U is not this conjugate in general.

## Exact rank-two Woodbury formula

In the orthonormal order (e,h), R_v R_e is the real unitary rotation

    T = [[1−2a, −2√(a(1−a))], [2√(a(1−a)), 1−2a]],

and R_v U=T U_e. Since U_e preserves both e and e⊥, the 2×2 compression of z U_e (I−zU_e)^−1 to (e,h) is diagonal, with entries

    q_e=−zλ/(1+zλ),
    q_h=〈h,zU(I−zU)^−1 h〉.

The matrix determinant lemma (or finite rank Woodbury) gives, for |z|<1,

    det(I−z R_v U)/det(I−z U_e)
          = det(I_2−(T-I_2) diag(q_e,q_h))
          =1+2a(q_e+q_h)+4a q_e q_h
          = 1−a+a H_h(z)/H_e(z),                         (1)

where H_h(z)=〈h,(I+zU)(I−zU)^−1 h〉, H_e(z)=(1+zλ)/(1−zλ). The last equality uses 1+2q_e=1/H_e and 1+2q_h=H_h. Thus for any complete paired determinant-ratio test the actual signed majority-v versus isospectral one-level-flip comparison is given by the exact product of ratios of these factors at its radial probes (and their conjugates). There is no unknown cross matrix element between e and h: exact eigenstate decomposition removes it. No actual eigenvalue simplicity is required.

For fixed microscopic positive height s, z=e^{-s/N+iΘ}, the possible small denominator H_e is centered at the *opposite* phase zλ≈−1, not the original eigenpole zλ≈1. In the native physical aperture, a=(logN)^-o(1), so typical selected eigenvector is far from this opposite microscopic origin, but the strip with angular width O(a) where H_e=O(a) contains an O(a) fraction of uniformly selected actual eigenstates by the deterministic macro interval discrepancy. In that strip the rank-two numerator a H_h and H_e can compete at order one. Off the strip a H_h/H_e is an ordinary small perturbation when H_h is bounded. This is the precise rare-resonance origin of the finite Poisson phase mixture and the signed cot-generator term; it cannot be removed by comparing the rotation T in op norm O(√a) or by its exact π-flip conjugation endpoint.

Formula (1), together with exact cot-level interlacing and the quantitative physical sampling argument of 77f805ca, identifies the normalized a^-1 signed difference on smooth positive ratio tests with J_N/π+o(1). It does not show J_N=0, nor permit assigning the actual h spectral weights an unverified independent Haar law. The native physical approximation and uniform escaped-gauge generator passage are genuinely needed as in that source. This note gives the explicit Schur/Woodbury form of the remaining term, not its evaluation.
