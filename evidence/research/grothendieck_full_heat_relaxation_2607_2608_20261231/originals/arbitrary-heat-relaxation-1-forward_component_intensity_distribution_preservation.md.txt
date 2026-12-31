# The rooted microscopic Dyson weak semigroup preserves the complete ergodic-intensity distribution

**Statement.** Let mu be any realizable stationary rooted weak point-process law under the forward clipped-source theorem `native-time-mixture-new/root_gauge_forward_weak_continuity.md`, including lost first intensity. Let Lambda(mu) denote the random nonnegative conditional mean intensity of its ergodic component, i.e. E_mu[C_{[0,1]} | translation-invariant sigma field]. Then for every fixed microscopic s>=0,

                 Law(Lambda(T_s mu))=Law(Lambda(mu)).                   (1)

In particular neither density mixing nor lost average intensity can be concealed or repaired by fixed microscopic heat. This preserves the *law* of component intensity, not necessarily every other aspect of the ergodic decomposition and not a statement of full output ergodicity for ergodic input. No actual native initial density bound is proved.

## Finite generator estimate, uniformly in arbitrary starting spectrum

Use normalized matrix Brownian time t=b/N and microscopic parameter b=4pi^2 s, and G=L_N/N. For positive dimensionless radial height H with 1<=H<=N, the positive field X_H(x)=Re C_H(x), C_H=N^-1 sum_j(1+e^{-H/N} e^{2pi i x/N}lambda_j)/(1-e^{-H/N} e^{2pi i x/N}lambda_j), has exact common-origin mean one. For D>0 put F_H(U)=E_x exp(-D X_H). The exact generator identity G C_H=(1/2) C_H partial_H C_H, Cauchy-Riemann partial_H C_H=(i/(2pi))partial_x C_H, and gradient bound ||grad_scaled X_H||^2<=C X_H/H^3 are the already established equations in `groth-next/fixed-microscopic-heat-slow-density/sublinear_poisson_log_slow_density_factor.md` §4 and `native-time-mixture-new/forward_poisson_convex_ui.md`. In particular

 G X_H=(1/2)X_H partial_H X_H - (1/(4pi))Y_H partial_x X_H,
 partial_x Y_H=-2pi partial_H X_H, |partial_H X_H|<=X_H/H.

For checking directly with F_H, apply the generator chain rule: the first-order term from X_H partial_H X_H is bounded by (D/2H) E_x[X_H^2 exp(-DX_H)]<=C_D/H. The Y_H term is -(1/(4pi))E_x Y_H partial_x exp(-D X_H), equal by circle integration by parts to -(1/2)E_x exp(-DX_H) partial_H X_H; its absolute value is <=C_D/H. The sign of this latter term is immaterial for the estimate, but it follows from the indicated Cauchy-Riemann relation. The chain rule quadratic term is bounded in absolute value by C_D E_x[X_H exp(-DX_H)]/H^3<=C_D/H^3. Everything is smooth at any finite N,H including coincident eigenvalues; no count tails used. Thus

                 ||G F_H||_infty <= C_D/H.                            (2)

By the exact finite semigroup and its supremum contraction, at every b>=0,

 |E_{heat,x} exp(-D X_H(B_{b/N}U,x))-E_x exp(-D X_H(U,x))|
                                     <= C_D b/H.                     (3)

This also applies after averaging arbitrary random starts and arbitrary independent b with finite mean, replacing b by its mean. For N-dependent H_N in [1,N], if b_N/H_N->0 then the input and heated positive Cauchy densities at height H_N have asymptotically identical marginal laws (all Laplace tests; tightness by exact mean one). No bounded-time or prelimit UI premise is required for this finite comparison. It is not a claim that the fields at each individual origin are close.

## Pass dimensions first, then the broad widths

Choose any realizing sequence for mu; its fixed-s heated rooted law converges to T_s mu by the forward weak theorem. For each fixed H>=1, the periodized positive Poisson density X_H converges in law to the line Cauchy integral \int K_H(u) dxi(u) at the origin of the corresponding limiting stationary process. Here the normalization has scale H/(2pi) in unfolded x (integral K_H=1). Proof: use compact cutoffs and local kernel convergence, with discarded tails controlled in mean O_H(1/L) uniformly in N by exact first intensity one; the same holds for the limiting process by its intensity at most one. Nonnegativity and bounded Laplace tests require no retention of first mean. Apply (3) and pass N->infty for fixed H before letting H grow, obtaining

 |E_{T_s mu} exp(-D K_H*xi(0))-E_mu exp(-D K_H*xi(0))|
                              <= C_D (4pi^2 s)/H.                   (4)

Both stationary limiting processes have finite intensity. In either, as H->infty the positive broad Cauchy integral tends in L1 to Lambda: express the broad symmetric Cauchy kernel as a positive probability mixture of uniform symmetric interval averages. For example for a differentiable radial decreasing probability density K_H(r), the mixing density over interval radius r is -2r K_H'(r), with integral one by integration by parts, and by scaling its mass on bounded radii tends to zero. Stationary mean ergodic theorem in L1 for unit-window counts gives normalized symmetric interval counts tending to the invariant conditional intensity; expectation of either nonnegative count average is bounded by the fixed intensity. Bounded convergence of the L1 errors in this radius mixture then proves the assertion. This argument works if the limiting intensity is less than one or zero, and conditional intensities may be >1 on some components.

Let H->infty in (4), use bounded Lipschitz exp(-D x), and Laplace uniqueness for every D>0. This proves (1); Tonelli or ordinary expectation of the equal distributions proves equality of total intensity, and Λ=1 a.s. is preserved in both directions. The assertion refers specifically to the common-root weak semigroup, not configuration-wise dynamics before the limit or recovery of the original hidden second moments.

**Dependencies and boundary.** Exact source SHA `74fa969c71094d1dd2d1bd4e91448b886a141c262baec18fc892ba59425b1e99` for forward continuity, and SHA `9de07de07901045f65d2babf1116c984033b9a576e4dfa39b85be15cec1ef912` for generator/gradient/Poisson convex identities. The finite slow-density source gives the generator estimate in its own notation; the addition is applying it to the full weak limiting ergodic density distribution (allowing lost intensity), and explicit arbitrary-age comparison (3). No native density, J2, or Ward conclusion is asserted.
