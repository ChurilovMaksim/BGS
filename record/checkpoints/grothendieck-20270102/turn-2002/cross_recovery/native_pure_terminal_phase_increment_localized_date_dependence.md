# Actual pure terminal phase increments have exponentially localized independent-date dependence

**Native analytic bridge for the pure ordinary terminal action only.** Maintain TRACE766/1524's exact ordinary terminal magnetic ratio and the cyclic independent-date analytic relative Green construction (372b4edc, extended to separated terminals by b336ba34). This proves the localized-date hypothesis (1) of 19fbf38c for one-grid increments of the pure ordinary prequantum phase on a fixed small macro-label box, including finitely many terminal cuts and finite products/differences on independent rooted libraries. It neither places the absolute high frequency in the Wiener norm nor treats shifted scalar entry histories, the literal W6 deck ratio, or the complete signed stationary sum.

Use unit physical torus coordinates x, and rescale to angular X=2pi x in the Wiener norm of 19fbf38c. Let the finite cyclic date set have a fixed number s of marked output cuts c_alpha. Write v_alpha=J k_alpha/N for ordinary integer guiding Fourier labels, with v in a fixed small real parameter box contained with fixed margin inside the uniform complex parameter domain. At the unmarked ordinary root, use formal independent torus coordinates X_j. The exact relative displacement w_j(v,X) from continuation of that same ordinary root solves

    w_(j+1)-L w_j = G_j(X_j,w_j) - Σ_alpha v_alpha 1_(j=c_alpha-1),
    G_j(X_j,w)=g_tau(X_j+w)-g_tau(X_j),

with the harmless coordinate scaling understood consistently. The bare cyclic Green inverse and the small derivative of G_j act on the fixed-width A_rho0 algebra of the independent dates, with the contraction and uniform local analytic derivatives of 372b4edc/b336ba34. Let C_R be the union of radius-R date neighborhoods of the c_alpha, and P_R the averaging Fourier projection onto functions depending on C_R only.

We claim that the pure noncharacter magnetic action angle can be written as N s_N(v,X), with real-on-real s_N and, on a fixed smaller complex parameter box,

    ||D_v^a s_N(v)||_rho0 <= C_a,
    ||(1-P_R) D_v^a s_N(v)||_rho0 <= C_a exp(-c R)               (1)

for every fixed multi-index a (constants independent of N, number of cyclic dates, and R). For actual integer labels the complete pure phase additionally contains the explicit character exp(i Σ_alpha k_alpha · X_(c_alpha)) and the fixed calibrated ordinary convention scalar, exactly as in TRACE1524/b336ba34. The pure connector ratio is used here, not the full complex half-density/feedback amplitude.

## 1. Truncate nonlinear date dependence, not the actual root on phase space

In the cyclic relative Green inverse, use a weighted date norm with weight exp(eta dist(j,C_0)), where C_0 is the finite set of cuts and eta>0 sufficiently small fixed. The kernel bound Ce^(-H dist(j,k+1)), H=log lambda>0, gives a uniform convolution norm by the distance triangle inequality, exactly as for one distinguished cut. Summing the finitely many marked impulses and applying the contraction gives

    Σ_j exp(eta dist(j,C_0)) ||w_j(v)||_rho0 <= C Σ_alpha |v_alpha|,

uniformly also for complex v in a fixed small box. The fixed number of cut dates incurs only a fixed factor. Norms and analyticity are before evaluation on any actual root.

Define w^R as the solution of the same relative Green fixed point with G_j replaced by zero for dates j outside C_R. Keep the bare linear Green inverse, the cyclic boundary condition and all the marked impulses unchanged. This truncated equation is a uniformly contracting map, and its iterates starting at zero depend only on the independent X variables in C_R. Hence the limit w^R belongs to that closed subalgebra, despite retaining all cyclic displacement components. Its weighted norm obeys the same uniform bound.

Subtract the full and truncated equations. Inside C_R the nonlinear difference is bounded by the fixed contraction derivative times the difference w-w^R. Outside C_R the omitted nonlinear forcing has total unweighted algebra norm at most

    Σ_(j outside C_R) ||G_j(X_j,w_j(v))||_rho0
        <= C Σ_(j outside C_R)||w_j(v)||_rho0
        <= C e^(-eta R) Σ_alpha |v_alpha|.

After the bounded Green inverse and absorption of the contraction term,

    Σ_j ||w_j(v)-w_j^R(v)||_rho0 <= C e^(-eta R) Σ_alpha |v_alpha|.    (2)

This is a full-date norm estimate, not merely a pointwise small displacement at a remote date. In particular P_R w^R=w^R, so ||(1-P_R)w||_(ell1 A)<=2 times the displayed difference. All constructions are holomorphic in v in the common fixed box by the uniform contraction iteration. Cauchy on a smaller box applies to the holomorphic difference (2), and gives the same exponential tail for every fixed parameter derivative, with fixed derivative-dependent constants.

## 2. Transfer the truncation to the actual connector action

Respecting the actual ordinary sign convention, the noncharacter connector action in radians can be written

    s_N(v,X) = π Σ_alpha (k_alpha/N) · w_(c_alpha)(v,X)
                  -2π Σ_j C_j(X_j,w_j(v,X)),

where k_alpha/N=J^-1 v_alpha, and C_j is the local true ribbon area as in TRACE1524/b336ba34. The formula is independent of any supposed global analytic structural conjugacy: it is the actual relative connector formula on the continued ordinary root branch, represented by the analytic independent-date functions. The ribbon C_j is polynomially small in w near zero (in fact cubic from its canceled linear self-wedge) and analytic with uniformly bounded fixed derivatives; in particular C_j(X_j,0)=0. Its magnetic triangle terms are precisely the explicit terminal terms above, not an additional fictitious coincident-Weyl multiplier. If the opposite orientation is used, all phases are conjugated consistently.

Define s_N^R by replacing w by w^R in the terminal terms and in the ribbon sum over j inside C_R, and omitting the ribbon terms outside C_R. It depends only on the variables of C_R. The full and truncated ribbon tails are bounded in fixed A_rho0 by the weighted localization of w and its truncated version. Uniform analyticity of the local ribbon on the common displacement ball and (2) give

    ||s_N(v)-s_N^R(v)||_rho0 <= C exp(-eta R).

The full norm ||s_N(v)||_rho0<=C follows from the unweighted summability of the same local ribbon terms and the finite terminal terms. Cauchy in the complex parameters on a fixed smaller domain transfers both bounds to every fixed parameter derivative. Contractivity of P_R then yields (1). When C_R contains every date the projected tail is of course zero. The same proof works for a fixed finite collection of phase functions on distinct independent root arrays, taking the union of their distinguished dates and translating between the unit and angular torus coordinates once.

No fixed number of differentiations in w has grown with M here. The proof uses the stipulated uniform analytic local maps of the actual relative Green equations, not derivative estimates on an exponentially long composition in the initial physical root coordinate.

## 3. Exact one-grid increments at fixed ordinary root branches

For a coordinate increment k_alpha -> k_alpha+e, where e is a unit coordinate vector or any fixed bounded integral vector, its v increment is delta=J e/N in the corresponding parameter slot. Assume the original and shifted labels stay in the fixed inner macro box. The actual pure phase ratio on the same continuing ordinary root reference is

    exp(i phi_(alpha,e)(v,X)),
    phi_(alpha,e)(v,X) = e·X_(c_alpha) + N[s_N(v+delta,X)-s_N(v,X)]

in the matched ordinary convention (plus at most the exact label-dependent scalar angle from a fixed Weyl cocycle if that cocycle occurs in the selected finite product). By the fundamental theorem of calculus in the fixed parameter slot,

    N[s_N(v+delta)-s_N(v)]
         = integral_0^1 D_(J e) s_N(v+t delta) dt.

Consequently this relative nonlinear angle is uniformly bounded in A_rho0 and its P_R tail is uniformly O(exp(-eta R)) by (1). It is real on real independent X by the actual real connector phase construction. The integral character term has bounded integer frequency supported at the distinguished cut. Any fixed finite product, signed difference or bounded number of fixed ordinary Weyl cocycle increments shares these properties. For the standard unwrapped ordinary Weyl bilinear cocycle in a fixed macro box, a unit label change contributes a bounded real scalar, which is independent of X and hence has zero projected tail.

Thus (1) of 19fbf38c holds for these actual ordinary **pure-terminal** phase increments, uniformly in the macro labels in the chosen box and total cyclic clocks. In particular its shrinking-strip functional calculus can be applied to their periodic analytic contact filters and to the strongly small complex guard, obtaining the stated relative algebra norms without expanding the absolute phase exp(i N s_N).

For discrete summation by parts on a local macro-label box, a smooth amplitude supported strictly in the inner box and any fixed number of grid shifts can be regarded as a finite zero-extended lattice sequence. The exact algebraic divergence then uses the actual increment ratios wherever the amplitude or its finitely shifted supports are nonzero, all inside the valid margin. This avoids an unjustified assertion of periodicity of a single root lift across the entire modular label boundary. Treating a full finite ordinary Weyl sum globally still requires the exact wrap/deck relabeling or a separate complete cover.

## 4. Remaining native scope

The source proves localized *dependence* in the independent-date algebra for the pure connector increments, stronger than merely a spatial localization of the continued displacements. It uses precisely the ordinary rooted continuation family and its real local connector action. The full signed use of the filter still requires the shrinking-strip actual sparse marked-word bound, the exact literal W6 ratio if used, and finite-shift control of every actual chronological history mark (not just the pure phase). No inference that the guarded contact region reconstructs the original independent source-target scalar follows without that separate argument. This is a native analytic input to collective signed localization, not a proof of the desired canonical limit or Sine2.
