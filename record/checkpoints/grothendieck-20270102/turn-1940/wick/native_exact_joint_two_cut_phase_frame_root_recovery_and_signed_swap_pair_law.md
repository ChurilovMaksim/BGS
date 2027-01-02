# Actual joint two-cut quantum phase frame with signed root recovery and complete swap-pair cancellation

**Native candidate; independent review required.** Keep literal zero-twist U_N, ordinary physical W_k, corrected real packet graph E_N and exact finite band B_N, Φ,Π as in TRACE766/1493/1496 and Half 5e55c374. For proportional m,n and M=m+n, define actual two-cut **translated rooted coefficient** Z_{M;m,n}(k,l) for the physical ordered word W_k U^m W_l U^n, for all centered ordinary Weyl labels. This is the exact corrected stationary-root coefficient sum with the same exponentially negligible vertical determinant omitted as TRACE766; no primitive truncation or arbitrary literal W6 replacement is made.

We prove an actual joint two-copy root matrix reconstruction in normalized Hilbert--Schmidt and operator norm, and an exact complete complex phase-frame cross law. The frame may be twisted by the genuine local half-action phase sampled on the two-copy finite symbol grid, preserving tightness. The signed cross pairing of the full frame, including all actual translated-root marks, tends to the real swap baseline N after dividing by N. This is a genuine orientation cancellation for the COMPLETE framed crossed trace, not just a positive frame bound. **It is not the scalar original mixed cubic:** the scalar product p_m p_n overline{p_M} is a single contraction along the identity matrix mark, not the complete Parseval frame cross pairing. The theorem does not show that the actual scalar four-root marked seam is resolved by this frame; it also does not replace the ordinary-root corrected terminal phase by a literal χ times the unchirped scalar mark.

## 1. Actual pure-guiding finite-band map in ordinary HS norm

Write

    Ecal(Y)=Φ Π (Y⊗I) Π Φ^-1,     B=B_N=Φ Π E_N Π Φ^-1.

TRACE766 §1 / TRACE1493 direct marked-band identification gives exactly ||Ecal(Y)−Y||op≤C N^-2||Y||op uniformly all finite guiding Y. It follows directly, with ORDINARY finite HS norms,

    ||Ecal−id||_(HS→HS)≤ C N^-3/2.                             (1)

Indeed output HS≤√N output op, input op≤input HS. Thus the bilinear trace-dual map Ecal^vee (defined by Tr(Ecal(Y)X)=Tr(Y Ecal^vee(X))) has the same HS operator norm distance from identity; this follows from Hilbert-space adjoint and the adjoint isometry relating bilinear and sesquilinear pairings. Tensoring two copies on the ordinary HS tensor product gives

    ||Ecal^vee⊗Ecal^vee−id||_(HS(H⊗H)→HS(H⊗H))≤ C N^-3/2       (2)

by the ordinary Hilbert tensor norm property, with no assertion about completely bounded trace-class norms.

Let S_m=N^-1Σ_k Z_m(k) W_k^* be the exact single translated-root matrix of 5e55c374, with Z_m corrected physical ordinary one-marked coefficients. For m proportional, the exponentially small inner-gap and vertical determinant corrections of TRACE766 give uniformly k

    Z_m(k)=Tr(Ecal(W_k) B^m)+O(exp(−cN)).

Here and below harmless polynomial prefactors are absorbed by reducing c. By Weyl orthogonality the matrix of the residual coefficients has ordinary HS norm ≤√N exp(−cN). Since ||B^m||op≤exp(Cm/N²), its HS norm O(√N); applying (1) gives the genuinely stronger common-band estimate

    ||S_m−B^m||_HS≤ C/N.                                       (3)

The actual single ordinary-root reconstructed matrix T_m=Σ_x β_m(x) M_N(x) of 5e55c374 differs from S_m by exponentially small HS uniformly proportional m (universal terminal ratio TRACE1524), so (3) also holds for T_m. This is not a claim that ||T_m−U^m||_HS=O(N^-1); the comparison B^m−U^m still costs O(N^-1) in op, O(N^-1/2) in HS.

## 2. Joint two-cut translated root matrix at the same actual finite band

On H_N⊗H_N let Swap denote the exact unitary Hermitian interchange. Define

    K_{m,n}=N^-2 Σ_(k,l) Z_{M;m,n}(k,l) (W_k^*⊗W_l^*).

The actual pure-guiding two-mark graph trace is valid at ALL centered ordinary labels by TRACE766 §§1–2: the two translations have derivative I, preserve the marked connection with exact Weyl phases, and the same fixed cone/fibre contraction controls the graph vertical correction uniformly. Because both clean gaps m,n are proportional, insert Π+(I−Π) in both gaps. Any term with an inner gap is exponentially small by the inner trace-norm decay and bounded pure guiding matrices and remaining band powers. The all-outer trace is exactly

    Tr(Ecal(W_k) B^m Ecal(W_l) B^n)
      =Tr_⊗[(Ecal(W_k)⊗Ecal(W_l)) (B^m⊗B^n) Swap].

The elementary tensor trace identity uses the stated right-to-left ordered word convention. Consequently k,l uniformly,

    Z_{M;m,n}(k,l)
      =Tr_⊗[(Ecal(W_k)⊗Ecal(W_l)) (B^m⊗B^n) Swap] +O(e^−cN).

The ordinary HS norm of the matrix formed from the error coefficients N^-2 times W_k^*⊗W_l^* is at most N exp(−cN), because the tensor Weyl matrices have norm N and there are N⁴ labels. Thus by exact trace duality and (2),

    ||K_{m,n}−(B^m⊗B^n) Swap||_HS≤ C N^-1/2.                  (4)

Indeed the source tensor band unitary approximation has HS norm O(N). In particular since B^j−U^j=O(N^-1) in op uniformly proportional clocks, the common-band result implies

    ||K_{m,n}−(U^m⊗U^n) Swap||op≤ C N^-1/2,
    ||K_{m,n}−(U^m⊗U^n) Swap||HS≤ C.                         (5)

For arbitrary joint trace-class Y on H⊗H we have the exact physical marked readout

    Tr_⊗(Y K_{m,n})=Σ_(k,l) y_(k,l) Z_{M;m,n}(k,l),
    y_(k,l)=N^-2 Tr_⊗((W_k^*⊗W_l^*)Y),

and its difference from Tr_⊗[Y (U^m⊗U^n)Swap] is at most C N^-1/2||Y||_1. This includes genuinely entangled Y; no product decomposition estimate or loss for its Schmidt rank was used. For marks supported in small/Planck Weyl labels the true two-separated-terminal factorization of Half gives the actual conversion of each translated-root coefficient to ordinary-root continuation with the two distinct local terminal phases. For general labels retain the exact translated rooted graph, not an unproved ordinary-root quadratic approximation.

## 3. Complete signed source/target phase-frame cross orientation

Let A_{m,n}=T_m⊗T_n with the actual ordinary-root matrices T from §1, and A_B=B^m⊗B^n. Exact tensor HS norm multiplicativity and (3) give

    ||A_{m,n}−A_B||_HS≤C N^-1/2,       ||A_B||_HS=O(N).

Together with (4),

    Tr(A_{m,n}^* K_{m,n})
       =Tr(A_B^* A_B Swap)+O(sqrt N)
       =Tr[(B^{*m}B^m)(B^{*n}B^n)]+O(sqrt N)
       =N+O(sqrt N).                                       (6)

The middle trace is exactly real (trace of a product of two positive Hermitian matrices). The last equality follows from each B^{*j}B^j=I+O(N^-1) in op, so its trace product differs from N by O(1). Uniform-proportional estimates ensure the same result after any bounded averages in m,n. Equation (6) is a genuinely signed COMPLEX framed cross law:

    N^-1 Tr(A_{m,n}^* K_{m,n})=1+O(N^-1/2).

It uses actual marked traces and the exact joint quantum interchange relation on the same band, rather than a positive abstract pairing or a presumed Hermitian scalar splice mark.

For explicit physical phase-frame tests, let ψ_c be the actual coherent frame with Σ_c |ψ_c><ψ_c|=N I. On H⊗H take F_η=|ψ_c><ψ_d|⊗|ψ_e><ψ_f|, all four center labels independently. Their exact HS frame bound is N⁴: first for a single copy by applying the coherent resolution on left and right, then tensor. Thus for arbitrary X,Y,

    N^-4 Σ_η overline{Tr(F_η^* X)} Tr(F_η^* Y)=Tr(X^*Y).

Now choose the genuine physical local half-action phase χ=exp(iφ/2) of the physical four-corner ratio r of cecf2e24/pair local_half_action_gauge, sampled on the local two-copy finite physical midpoint symbol grid, and extend by any unit-modulus values outside the chosen chart. Define the finite symbol-multiplication map M_χ by the EXACT raw finite midpoint symbol isometry (as explicitly in pair local_half_action_gauge §2), multiply each grid value by χ, and convert back to the SAME physical operator. This is HS-unitary because pointwise phase multiplication is unitary on the finite symbol ℓ² and the raw finite symbol transform is an isometry up to its constant normalization. The ordinary W labels used in every root readout remain the ordinary physical convention, with the exact parity relabeling between raw symbol Fourier and ordinary Weyls; no raw graph phase is substituted. The χ-twisted marks are F_η^χ=M_χ F_η, and are exactly tight with the same bound, irrespective of variable χ.

Define their actual signed source and target amplitudes

    a_η=Tr[(F_η^χ)^* A_{m,n}],
    b_η=Tr[(F_η^χ)^* K_{m,n}].

The source is an exact sum on the two independent ordinary-root libraries using their universal terminal matrices M_N(x)⊗M_N(y), and the target is exactly the joint translated-root readout in §2. Hence

    N^-5 Σ_η overline{a_η} b_η =1+O(N^-1/2).                  (7)

This is the promised actual complete oscillatory phase-frame cross orientation cancellation, with signed marked recovery and tightness. No approximation of the rapidly varying physical phase by a constant is needed to define the frame. The exact transformed marks are generally complex/entangled; their scalar physical root readout is the corrected terminal mark, not automatically the product χ times an uncorrected classical entrance weight.

The complete frame recovery error is also controlled directly by Parseval. For example relative to the common-band target A_B Swap,

    N^-4 Σ_η |Tr[(F_η^χ)^*(K_{m,n}−A_B Swap)]|²=O(1/N),

uniformly χ by (4). The same holds for the source A_{m,n}−A_B. This is strong aggregate signed recovery, not an error per chosen frame mark multiplied by the number of coherent centers.

## 4. Precise relation to the original scalar skew and limits

The scalar product p_m p_n overline{p_{m+n}} is the exceptional identity-mark contraction Tr(A_0) overline{Tr(A_0 Swap)} for A_0=U^m⊗U^n. It is not Tr(A_0^* A_0 Swap). A single rank-one test in the HS operator space, involving I, may fail to commute with right multiplication by Swap even though full Parseval contraction does commute. The actual scalar same-clock source/target marks of 6049ff4c and the split-independent delayed companion db8c8f0e similarly have a genuine rank-one skew form, not the complete frame sum (7). To apply (7) to that problem one would need a further exact/signed frame reconstruction of the ORIGINAL scalar marked pair or a mechanism bounding its exceptional contraction. In particular phase-twisting the complete frame and retaining corrected joint root marks does not by itself identify literal χb of the classical local half-density involution on unrestricted physical root contact charts. No scalar mixed cubic orientation, J₂/Sine₂, or form-factor closure follows. The concrete advance is a native finite-band joint entangled marked operator, a strong common-band reconstruction estimate and an actual complete complex phase-frame sign law.
