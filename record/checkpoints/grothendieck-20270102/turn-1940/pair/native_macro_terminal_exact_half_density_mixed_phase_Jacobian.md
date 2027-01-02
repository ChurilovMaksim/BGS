# Exact half-density Jacobian of the actual infinite terminal holonomy and nondegenerate mixed action

Maintain the actual near-bare area-preserving map F, literal ordinary terminal mark F_{N,k} of TRACE1524, and its infinite terminal displaced root map H_v(x)=W^s(x)∩(W^u(x)−v), v=J k/N. This uses the genuine C¹ stable/unstable leaf graph parametrizations proved in that source and the actual stationary envelope of TRACE766 §4. We identify the real modulus and mixed phase exactly, not just their small-v flat expansion. This is the geometric Van Vleck half-density input for a possible local terminal Fourier integral frame; it does not assert that a full signed seam frame is inverted or that J2 is evaluated.

## 1. Leaf-holonomy derivatives of the actual displaced root map

Work in coherent real lift charts for small bounded v, so all relevant points and local holonomies are in fixed product charts. Let y=H_v(x), z=y+v; then y belongs to the true stable leaf of x, and z to the true unstable leaf of x. Choose locally consistently oriented unit stable and unstable vectors e_s,e_u, with ω_x=det(e_u(x),e_s(x)) positive uniformly. Write

    ω_zy=det(e_u(z),e_s(y)),
    α=ω_zy/ω_y,   γ=ω_zy/ω_z.

The near-bare cone bounds ensure all these quantities are uniformly positive. In particular α is the coefficient of e_u(y) in the stable/unstable decomposition of e_u(z), and γ is the coefficient of e_s(z) in the corresponding decomposition of e_s(y).

Let J^u,J^s be the positive one-step arclength multipliers on the actual unit vectors. For y on the stable leaf of x, the stable holonomy derivative between local true unstable transversals, in their unit-arclength coordinates, is

    a=∏_{j≥0} J^u(F^j x)/J^u(F^j y).

For z on the unstable leaf of x, the corresponding unstable holonomy derivative between stable transversals is

    b=∏_{j<0} J^s(F^j z)/J^s(F^j x).

These standard products here follow directly from the actual C¹ local product charts: apply F^T to the stable holonomy or F^−T to the unstable holonomy. Its derivative ratio obtains the indicated finite product of expanding arclength multipliers; the final local holonomy derivative tends to one as its two terminal points converge, by continuity of the C¹ chart derivative and unit-arclength normalization. The products converge because the corresponding stable/future or unstable/past distances contract exponentially and the fixed multiplier fields are Hölder. No derivative of the global structural conjugacy enters.

Vary x along the unstable curve through x, keeping its unstable leaf fixed. The translated image z=H_v(x)+v stays on that fixed unstable leaf, hence DH_v e_u(x) lies in the direction e_u(z). Comparing its unstable coefficient at y with the stable holonomy to the true unstable transversal through y gives that coefficient a: composition with the local stable projection removes only a stable tangent vector. Since its coefficient on e_u(y) is α times its norm with sign, we have DH_v e_u(x)=(a/α)e_u(z). Similarly varying x on its stable leaf keeps y on that fixed stable leaf; stable coefficient at z of the resulting tangent is b, giving DH_v e_s(x)=(b/γ)e_s(y). These relations also follow by differentiating the two intersecting transversal equations of TRACE1524. Thus

    Jac H_v(x)=(ab/(αγ)) ω_zy/ω_x.

Area preservation gives J^u(p)J^s(p)ω_{F p}=ω_p. Telescoping the past product for b, and using convergence of the two backward points, yields

    b=(ω_x/ω_z)∏_{j<0} J^u(F^j x)/J^u(F^j z).

Therefore the exact positive physical Jacobian is

    Jac H_v(x)=α^-1
        ∏_{j≥0} J^u(F^j x)/J^u(F^j y)
        ∏_{j<0} J^u(F^j x)/J^u(F^j z).                    (1)

This is a fixed-map local determinant identity, independent of semiclassical N.

## 2. Compare the multiplier product with the exact infinite terminal amplitude

The actual infinite shifted orbit tracks the original x orbit in both directions. At negative times its base trajectory is F^j z (j<0); at nonnegative times it is F^j y. The mark translation from z to y has derivative I. Its actual infinite unstable line before that mark is the true unstable line along the negative z trajectory, by uniqueness of the backwards-determined unstable graph under the fixed graph contraction. At the translated point y it is consequently spanned by e_u(z), not by e_u(y). The cumulative positive unstable expansion of the future shifted trajectory to time T is exactly ||DF^T(y)e_u(z)||. Decompose e_u(z)=α e_u(y)+b_0 e_s(y). Hyperbolic contraction/expansion gives

    ||DF^T(y)e_u(z)|| / ∏_{j=0}^{T−1}J^u(F^j y) → α.

The negative part's unstable expansion is the ordinary product on F^j z. Hence the limit of the shifted/ordinary expanding multiplier ratios over symmetric long cutoffs is

    α ∏_{j≥0} J^u(F^j y)/J^u(F^j x)
      ∏_{j<0} J^u(F^j z)/J^u(F^j x).                      (2)

This is exactly exp(L_v^∞(x)) of TRACE1524: its relative graph multiplier log is the infinite sum of per-step actual expanding multiplier logarithms. To see the normalization explicitly, start the negative cutoff with unit unstable vector along F^{-T}z and the ordinary unit vector along F^{-T}x. The accumulated positive norms telescope to powers on their true invariant directions, with the mark derivative identity at the seam. Any coordinate-based slope normalization factors at the remote two cut endpoints cancel in the limit because the shifted/reference points and their graph directions converge exponentially. Equivalently compare the finite stationary branch multiplier ratio on the true cyclic orbit and use TRACE1524's exponential periodization of the relative graph rates; the finite ratio is already its invariant expanding eigenvalue. Thus (2) uses the precise positive multiplier ratio, not a local unnormalized graph slope.

Combining (1) and (2) proves the exact identity

    exp(−L_v^∞(x))=Jac H_v(x).                               (3)

The actual terminal feedback factor exp(B_v^∞/N) has unit modulus; the magnetic factor has unit modulus on the real slice. Hence the full universal ordinary terminal mark of TRACE1524 satisfies

    |F_{N,k}(x)|²=Jac H_{Jk/N}(x).

In particular its normalized physical-area L² norm is exactly one, since H_v is a degree-one diffeomorphism. This strengthens the previously bounded positive density and small-v modulus comparison. The identity concerns the actual ordinary corrected universal terminal field. No literal independent-date analytic assertion about the true stable foliation is made.

## 3. Exact stationary midpoint envelope in the infinite phase

Write ξ=k/N as a real local parameter, v=Jξ, and remove the unit-modulus O(N^-1) feedback from the terminal mark. Its pure magnetic phase is exp(2πiN s(x,ξ)), with the consistent lift

    s(x,ξ)=ξ·x+(ξ·w_0^∞(x))/2−A_v^∞(x),   s(x,0)=0.

For finite ordinary rooted period points and their actual translated continuations, the physical generating-function stationary envelope of TRACE766 §4 gives the derivative of the normalized action with respect to ξ as the physical mark midpoint. The forward mark is translation −v, from y_m+v to y_m, so this midpoint is y_m+v/2. In TRACE1524's common branch gauge the phase difference from the ordinary action is the finite counterpart s_M of the displayed formula; parameter-independent deck scalar cancels. On a continuous real parameter lift around zero the equality is an equality of real actions (choose both zero at ξ=0); their quantized magnetic exponent is the stated ordinary mark. Thus

    ∂_ξ s_M(x,ξ)=y_m(x,ξ)+v/2.

TRACE1524's uniform periodization yields uniform convergence of s_M and y_m to s and H_v respectively, on compact small parameter boxes, along any sequence of ordinary periodic roots converging to x. Such roots with increasing periods exist by density/specification for the fixed Anosov map; the infinite quantities are continuous in x by the same source. Integrate the finite derivative along a straight parameter segment and pass to the uniform limit, for every pair of parameters in the box. Therefore

    ∂_ξ s(x,ξ)=H_{Jξ}(x)+Jξ/2.                             (4)

The actual leaf-intersection implicit equations of TRACE1524 are C¹ jointly in x,v: the fixed C¹ leaf tangent fields have C¹ parameter flows on the bounded graph intervals and the two-dimensional intersection contraction is uniform. Their base partial derivatives of the relative graph errors E_u(x,u), E_s(x,s) are O(|u|), O(|s|) by parameter differentiation of the leaf ODE from initial zero error. Since the longitudinal solution satisfies |u|+|s|≤C|v|, implicit differentiation gives D_x H_v(x)=I+O(|v|) uniformly small v. In particular the mixed derivative D_x∂_ξ s exists, is continuous, and equals D_xH_v. Integrating (4) also gives the first x derivative of s on the local lift; equality of the mixed derivatives follows directly from that integral representation. Thus

    det(D_x ∂_ξ s)=Jac H_v>0,
    |F_{N,k}(x)|=sqrt(det(D_x ∂_ξ s)),                     (5)

exactly the genuine nondegenerate mixed-action half-density, not a postulated flat Gaussian. The phase may change by a lattice lift under deck changes, with the original quantized label convention; all differentiations are on the chosen real lift.

The mixed derivative condition (5) suggests a local Fourier integral synthesis frame for the actual terminal marks at |v|=O(r_N), not merely Planck |k|=O(√N). It does not by itself prove a uniform L² frame inverse, higher mixed-degree estimates for summation by parts, or the true two-cut scalar marked recovery of the inverse-join phase. In particular no unjustified pure C² differentiability of the stable chart is used, and one may not replace the real phase by a flat quadratic when N r_N³ is large. Those signed/operator steps remain separate. The native distinct same-M pair, J2 and Sine₂ remain open.
