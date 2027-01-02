# Exact physical two-center absorption–phase current detecting the exceptional scalar

## Scope and normalization

Let U=U_N be the literal frozen native unitary, p_m=Tr U^m. For M≥2 put A_M=Σ_{m=1}^{M−1}p_m p_{M−m}; the exceptional scalar orientation is Im(A_M overline(p_M)). The exact split-independent first-entry target is t_M=p_M+O(1) on proportional clocks (as in 374f7e). The present identity concerns the exact quantum p_M, with no change of U, of the common angular origin, or of the clock. It does NOT prove the signed current estimate below or J₂.

## 1. Physical loss–phase current

For each physical vector x (not necessarily normalized), let P_x=xx*, z=−ε+iφ with ε≥0, and define the analytic rank-one perturbed matrix

    U_x(ε,φ)=exp(zP_x) U.
    D_M(x)=∂ε∂φ |Tr U_x(ε,φ)^M|² evaluated at ε=φ=0.

This is a derivative from the passive side of the physical absorption profile. For ε≥0, U_x is a contraction. The phase φ controls a unitary pulse in exactly the same physical port. The derivative is well-defined by the finite analytic extension, not by a presumed statistical law. Write h_m=x*U^m x. Exact expansion and cyclicity give

    Tr [(I+uP_x)U]^M
       =p_M+ M u h_M + (M/2)u² Σ_(m=1)^(M−1) h_m h_(M−m)+O_M,x(u³).

Indeed the ordered pair of pulse sites has M choices of first site and M−1 positive cyclic separations; divide by 2. Since exp(zP_x)=I+(z+||x||² z²/2+O(z³))P_x, the mixed derivative is

    D_M(x)=2M Im{ [Σ_(m=1)^(M−1) h_m h_(M−m)+||x||² h_M] overline(p_M) }.    (1)

In the product rule the two first derivatives, −Mh_M and iMh_M, have purely imaginary product and do not contribute. The analogous affine passive pulse I+zP_x has the same identity without ||x||² h_M. Formula (1) is polynomial in x and conjugate x; in particular no spectral simplicity or force regularization is required.

## 2. Exactly physical coherent-center interference contrast

Use the actual finite coherent Weyl translates v_c of any fixed normalized physical coherent vector v, with c uniform over the N² Weyl grid. By irreducibility/ordinary Weyl orthogonality the exact positive one-point moment is E_c v_c v_c*=I/N at every odd N. Independently sample d and α uniformly over {0,π/2,π,3π/2}. Define x=v_c+e^(iα)v_d. A four-phase physical superposition of two translated apertures uses the finite controls already available in the centered mark framework; x need not be normalized and its squared norm is at most 4. Set

    C_M = E_(c,d,α)[D_M(x)−D_M(v_c)−D_M(v_d)].

Writing A=v_c v_c*, B=v_d v_d*, X=v_c v_d*, the exact fourth phase rule gives

    E_α[P_x⊗P_x−A⊗A−B⊗B]
          = A⊗B+B⊗A+X⊗X*+X*⊗X.

Moreover X⊗X*=(A⊗B) Swap. Independence of the two translations therefore proves the exact operator tensor identity

    E_(c,d,α)[P_x⊗P_x−A⊗A−B⊗B]=2(I+Swap)/N².                    (2)

Importantly this is a signed contrast of physical pulse responses, not a claim that one coherent center is Haar, not an HS norm, and not a same-center positive frame. This tensor identity is used only to compute a scalar polynomial derivative. In particular

    E[h_m(x)h_n(x)−h_m(v_c)h_n(v_c)−h_m(v_d)h_n(v_d)]
       =2(p_m p_n+p_(m+n))/N².

The same formula with m=0 yields 2(N+1)p_M/N². The self-cycle additions are real after multiplication by overline(p_M). Inserting in (1) gives the promised exact scalar equality

    C_M = (4M/N²) Im(A_M overline(p_M)).                            (3)

All kernels and phases are literal one fixed U. No averaging of its spectrum over other dynamics occurs: the derivative is evaluated at the same fixed U, with the physical perturbations merely test directions. Global origin cancels in each derivative. The contrast is still meaningful for repeated eigenphases.

## 3. Force interpretation and minimal new dynamic condition

For a simple spectrum e^(iθ_i), F_i=Σ_(j≠i)cot((θ_i−θ_j)/2), the exact finite split sum from 374f7e gives

    A_M=(M−N)p_M−iΣ_i e^(iMθ_i)F_i.

Consequently (3) is equivalently the signed log-gas force current

    C_M=−(4M/N²) Re[ (Σ_i e^(iMθ_i)F_i) overline(p_M) ].

The polynomial derivative in (1) is an exact nonsingular representative of this potentially singular force readout; no cutoff of nearly colliding eigenvalues is needed. It gives the following precise *native physical* sufficient criterion on any proportional M interval [aN,bN] and bounded real clock weights w_M:

    (1/N²) Σ_M (N/M) w_M E_(c,d,α)[D_M(v_c+e^(iα)v_d)−D_M(v_c)−D_M(v_d)] → 0.    (4)

Indeed one quarter of (4)'s left side is exactly N^-3 Σ_M w_M Im(A_M overline(p_M)). For a fixed prescribed original t_M define D_M^(t)(x) instead as the mixed derivative of 2 Re(Tr U_x^M overline(t_M)). Formula (1) then holds with t_M in place of p_M, since the first-derivative cross term is absent. Its two-center contrast is exactly (4M/N²) Im[(A_M+(M+N)p_M) overline(t_M)], so subtract (4M/N²)(M+N)Im(p_M overline(t_M)) to obtain the exact exceptional marked scalar, without requiring that t_M=p_M. The physical response (3) is an exact direct detector of the literal quantum scalar; transfer of source amplitude from a different primitive source remains a separate requirement. A bound on the contrast by o(N) on average would suffice. Pointwise positivity of absorption, vanishing response of an ordinary one-copy trace, or an HS Swap-compatible contraction does not establish (4). In particular U_x is not asserted statistically invariant in φ or ε. Short-Egorov alone controls only short durations in the cyclic expansion; the missing term is a signed long-time two-port absorption–phase response, with both m and M−m proportional. One might seek a physically signed interference suppression estimate for that response, including the near-center and long-time returns, but it is not supplied here. The exact equivalence (3) avoids any false inference from complete frame Parseval to the exceptional scalar.
