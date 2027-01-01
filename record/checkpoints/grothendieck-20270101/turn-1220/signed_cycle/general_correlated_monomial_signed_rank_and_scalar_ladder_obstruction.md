# Correlated monomial design: signed extensive paired rank despite strong scalar ladders and projective gaps

**Scope.** This is an explicit general countermodel for attempted inference from *marginal* one-designs, broad scalar trace moments, projective crossed two-leg gaps and low-rank small-set expansion to a sublinear signed four-leg near-unit rank. It is not the literal native winding family. It lacks the literal structural fixed-label trace anchors and common actual leaf composition; no negative conclusion about BGS follows. The precise surviving obstruction is a common classical shift, whose four-leg invariant sector is entirely swap-even.

## 1. Exact paired channel and signed rank

Let N≥3 odd. On H=C^N set X e_i=e_{i+1}, indices mod N. Choose one uniform s∈Z_N and independent diagonal Haar phase matrices D_a,D_b. Use the paired gates

    U=X^s D_a,   V=X^(−s) D_b.

Only phases, not the shift, are independent. Each single marginal is an exact unitary one-design: average over diagonal phases dephases in the standard basis; average over s uniformly cyclically permutes the resulting diagonal. Thus E Ad U=E Ad V=Π_scalar, and for every deterministic contraction A, E |Tr A U|²=tr_N A*A≤1 (same for V).

The full balanced paired mean Φ=E Ad U⊗Ad V acts on End H⊗End H. Averaging the two diagonal phase families kills every entry except those diagonal in **both** physical factors. On the surviving diagonal it is the average of (i,j)↦(i+s,j−s). This average is the orthogonal projection onto functions of i+j. Its rank is exactly N. Every invariant f(i+j) is swap-even, since f(j+i)=f(i+j). Of the N-dimensional sector, the constant function is the scalar-scalar identity, and all N−1 zero-mean functions have both partial traces zero. Hence on End_0(H)⊗End_0(H), the true paired mean is a projection of rank N−1 and

    Tr(S Φ^h)=N−1     for every h≥1.                                 (1)

There is no sign cancellation, and even the near-unit singular rank criterion fails at extensive size. In an independent-block physical normalization with O(N) clocks and factor N^−2, this signed sector would contribute order one.

## 2. Uniform phase-sensitive projective crossed gap and arbitrary small subspace escape

Let R_s=U⊗conj(V) on H⊗conj(H), or replace conj(V) by V. For arbitrary unit x,y, exact independent phase orthogonality gives

    E |<y,R_s x>|² = N^−1 Σ_(i,j) |x_ij|² Σ_s |y_(i+s,j−s)|² ≤ 1/N.

Every s-orbit has N distinct elements. Thus for arbitrary label-dependent complex α, |α|≤1,

    || E α R_s ||_op ≤ N^−1/2.                                      (2)

The same proof for arbitrary rank-d orthogonal projections P,P' on the two-positive space (or crossed space): the dephased diagonal orbit mean E R_s P R_s* has each diagonal coordinate ≤d/N. Consequently

    d^−1 Tr(P' E R_s P R_s*) ≤ d/N.                                 (3)

This is uniform all-source/all-target low-rank small-set expansion with loss tending to one for any d=o(N). It is consistent with the entirely swap-even rank N−1 of the full four-leg channel; low-rank expansion cannot exclude these high-matrix-rank diagonal invariants.

## 3. Strong uniform scalar moments and true growing relative ladder

For fixed terminal contraction A, Y_s=Tr(A X^s D_a)=Σ_i A_(i,i+s) e^(ia_i). Let C_s=Σ_i |A_(i,i+s)|². Then C_s≤N and Σ_s C_s=||A||_HS²≤N. By Steinhaus phase orthogonality, for every integer p≥1,

    E_a |Y_s|^(2p) = Σ_(m_i≥0, Σm_i=p) (p!/∏m_i!)² ∏ |A_(i,i+s)|^(2m_i)
                  ≤ p! C_s^p.

For real r≥1 set p=ceil(r+1); Lyapunov's inequality gives E|Y_s|^(2(r+1))≤(p!)^((r+1)/p) C_s^(r+1), while Jensen gives E|Y_s|^(2r)≥C_s^r. If C_s=0 both vanish. Hence for y=Y_s/N,

    E_a |y|^(2(r+1)) ≤ (p!)/N · E_a |y|^(2r).

Average over s before any division: this gives the same relative ladder for the full single-gate distribution, uniformly all terminal contractions and all real r≥1. In particular at r≤c loglog N the adjacent gain is N^−1+o(1). The absolute bound by interpolating integer moments as above gives

    E |Tr(AU)|^(2r) ≤ ceil(r)! N^(r−2) Σ_s C_s ≤ ceil(r)! N^(r−1).

For p=2 the fourth moment is O(N), strictly stronger than the currently imported native N^(2−δ) bound for δ small. Arbitrarily high moment/tilted-tail controls at this scale do not fix (1).

One may also choose the phase distribution to be uniform on qth roots of unity for q>2ceil(c loglog N+2); the finite moment calculations and full channel remain exact. The phase-uniform projective norm proof needs only second phase moments. This gives a fully finite example rather than relying on continuous gate laws. Each marginal gate set contains the exact primitive Weyl Bott pair X,Z with Z_ii=e(i/N) when the discrete q is also a multiple of N, so existence of such test anchors *without quantitative native structural information* is not sufficient. No claim is made that the native individual fixed labels, arithmetic trace anchors, or continuous irreducible group closure hold in this comparator.

## 4. An intrinsic Frobenius floor at the actual finite winding scale

There is also a separate actual-scale obstruction to using a single paired HS norm estimate as a substitute for the near-unit singular rank cap. For any finite list of L genuine paired unitaries (U_l,V_l), let Φ_00 be the uniform paired channel on two traceless End spaces. Exact representation trace gives

    ||Φ_00||_(HS(HS))² = L^−2 Σ_(l,l') (|Tr U_l* U_l'|²−1)(|Tr V_l*V_l'|²−1).

Each diagonal l=l' contributes (N²−1)². For off-diagonal terms (a−1)(b−1)≥−a−b for a,b≥0. Therefore

    ||Φ_00||_(HS(HS))² ≥ (N²−1)²/L − E_(l,l')|Tr U_l* U_l'|² − E_(l,l')|Tr V_l* V_l'|².    (4)

For the true all-base broad winding squares R=floor(b_* N^(1+10^-62)), L=(2R+1)². The fixed-terminal scalar first-design bound of the sharp wound-rectangle theorem 6b1d2c85 §(3) bounds each subtraction in (4) by C, fixing l as deterministic unitary mark for l'. So the native single-step paired HS² has the unavoidable lower bound c N^(2−2·10^-62)−O(1). It can never be o(N) on this near-critical square, even under perfect cancellation off the diagonal. This does **not** prevent a sublinear near-unit singular rank; the large Frobenius mass can belong to very many small singular values. Higher products or the exterior-power rank bridge of micro_universality are genuinely necessary. The diagonal floor costs no assumed independence and applies directly to the actual opposite-fiber paired labels.
