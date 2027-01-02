# Single-height signed entropy–Coulomb equivalence (strengthening 4b136d83)

**General exact theorem**, no native drift bound asserted. In the notation of 4b136d83, suppose the tight-frame port law has uniformly bounded marked entropy excess C_0 (Haar, or uniform second moments of N|h_j|²). No interval of heights is needed: for each fixed H>0 the following are equivalent for any sequence of finite unitary spectra:

    sup_N E_N(H)<∞   ⇔   inf_N D_N(H)>−∞,   D_N(H)=(1/4) L A_N(H).

In particular a lower bound for ONE signed scalar auxiliary generator at ONE fixed microscopic height forces unit component density of every stationary weak limit, first-count retention and uniform canonical form-factor bound. The scalar is the explicit signed log-Coulomb energy generator, not the complete local ratio stationarity hierarchy. Direct_micro independently found this one-height strengthening during audit of 4b136d83.

## Proof

The exact entropy identity D=S−E, nonnegative entropy S≥0, gives D≥−E. For the other direction, compare true circular Poisson fields at heights H and H+1. If x=H/N, y=(H+1)/N, then P_{e^{-x}}(θ)=sinh x/(cosh x−cosθ). Since y>x, the ratio P_x/P_y is increasing in cos θ (differentiate the elementary fractional linear expression), maximum at θ=0, equal to coth(x/2)/coth(y/2)≤y/x=(H+1)/H because t coth t increases on positive t (derivative [sinh t cosh t−t]/sinh²t≥0). Hence pointwise

    u_H≤C_H u_{H+1},  C_H=(H+1)/H.

Complete monotonicity of E gives −E'(H+1)≤E(H) by integrating −E' over [H,H+1]. Combining the exact derivative variance identity with positivity yields

    ∫u_H²≤C_H² ∫u_{H+1}²=C_H²(1−E'(H+1))≤C_H²(1+E(H)).

Thus the entropy excess bound and Jensen imply

    D(H)≤C_0+2log C_H+log(1+E(H))−E(H).                     (1)

If D(H)≥−M then E(H)≤C_0+M+2log C_H+log(1+E(H)). For x≥0, log(1+x)≤x/2+log2−1/2 by tangent concavity at x=1. Consequently

    E(H)≤2[C_0+M+2log C_H+log2−1/2].                       (2)

This explicit algebraic cap proves the equivalence. Now apply §§3–4 of 4b136d83 with H_1=H: the broad positive density variance for every H'>H is at most E(H)/(H'−H), count first-moment UI and all fixed Heisenberg-band V_N cap follow, and every weak limit has a.s. unit component intensity Λ=1. No need for any radial temperature ODE or prior count UI. Conversely (1) shows unbounded E(H) necessarily forces D(H)→−∞ along that subsequence, quantitatively D≤−E+O(log E). A strong negative signed global response therefore cannot be dismissed as an entropy term of comparable power. This precise single scalar law is an equivalence with Coulomb energy **boundedness**, not with Sine₂ or with exact generator vanishing. Proving the lower bound on D(H) on the literal map remains open; finite signed negative witnesses do not contradict a uniform lower bound if their size stays bounded.

Priority/scope of this equivalence: Coulomb boundedness is stronger than merely retaining one-point intensity or bounded energy in one proportional clock band. The comparator with a unit clock and √N adjacent points moved into one microscopic cluster has unchanged weak clock law and can have divergent E_N(H) because the regularized Coulomb sum also sees sub-Heisenberg dates. Thus the equivalence must not be stated as an iff for unit component density itself. No native failure is inferred from such a comparator.
