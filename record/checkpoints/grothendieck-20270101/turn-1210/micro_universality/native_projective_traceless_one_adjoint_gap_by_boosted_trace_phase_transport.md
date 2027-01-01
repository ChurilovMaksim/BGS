# Actual phase-uniform traceless one-adjoint gap from nonzero-trace boosted anchors

**Native scope.** Use original literal τ=10^-80, true dual Bloch bundle and physical homoclinic holonomies W_l(b), N=41^n. The maintained all-base one-adjoint channel over the broad integer square Q_R (R=floor(b_* N^(1+10^-62))) contracts traceless HS by ρ≤1/8; previous fixed-fiber two-positive projective result concerns W_l⊗W_l, not Ad W_l on traceless operators. We give an inverse-log-squared **projective** gap for the genuine balanced single adjoint representation on an enlarged common ordinary square, permitting arbitrary per-label phases. It uses exact loop composition/covariance and the true nonzero Fourier traces of three fixed anchors. No claim of the mixed four-leg high-rank gap or native Half is made.

## 1. Statement and fixed trace anchors

There are finite constants C_R>1, c>0 independent of N,b so that for Q'=Q_(ceil(C_R R))

    sup_{|a_l|≤1} || E_(l∈Q') a_l Ad W_l(b) ||_(traceless HS→traceless HS)
           ≤ 1−c/(1+log R)².                                   (1)

The phases may be chosen after all actual loops are known. The unphased broad gap used is the true all-base bound from `native_polylog_holonomy_transfer_mixing_effective_curvature_variance.md` §1 (input all-base one-copy). The exact prior TRACE1308 fixed-label trace limit, uniform in b, and literal Fourier values TRACE1878 yield fixed a∈A={e2,7e1,Be2}, with B the true dual base, for which |tr_N W_a(b)|≥m_*>0 for large N. By the true exact covariance

    W_(B^t a)(B^t b)=V_b^[t] W_a(b) V_b^[t]*       (integer t),

the same lower normalized trace bound holds AT ALL bases for every signed clock boost B^t a, t∈Z, and for negative a by the conjugate nonzero fixed Fourier value. Fractional chart projective phases, if present, do not change absolute trace. The finite A generates Z²: e1=7e1−3Be2+9e2 in the actual B=[[3,2],[4,3]] convention. Thus any bounded integer digit can be represented as a uniformly bounded word in ±A; no assertion W_−l=W_l^* is made.

## 2. Additive paths inside a constant enlarged polynomial box

For every integer k with |k|∞≤2R, there is a path of O(1+log R) increments of form B^t a, a∈±A, integers t of size O(log R), whose total is k and whose every partial sum has |·|∞≤C R. Indeed write k=P_u k+P_s k. For the unstable component, round r_j=B^−j P_u k to an integer vector, 0≤j≤M+1 with M≈log_λ R+O(1) sufficient that r_(M+1)=0. The bounded integer differences d_j=r_j−B r_(j+1) cancel their exact unrounded parts, giving exact r_0=Σ_{j=0}^M B^j d_j. Similarly round v_j=B^j P_s k to integers for the stable component and use bounded e_j=v_j−B^−1 v_(j+1), giving v_0=Σ B^−j e_j. Add the bounded integer k−r_0−v_0, then decompose every bounded digit into ±A. Each resulting increment has length ≤C λ^|t| with |t|≤M; sum of all individual lengths is O(R), by the geometric series and bounded number per t. Thus all partial sums, in any chosen consistent order, lie in Q_(C R). Choose C_R sufficiently large so every translated path starting in Q_R stays in Q'. This is purely additive lattice geometry; no multiplicativity of fixed-fiber holonomies under label addition is used.

## 3. Vanishing phase-weighted singular deficit would force nearly constant phases

Fix b,N. Choose traceless HS-unit input X and phase-weighted mean whose norm is s>0; choose Y its unit output direction. One may maximize over unit phases, and if bounding the supremum it is sufficient to take |a_l|=1 by scalar alignment of the matrix element. With ε=1−s,

    E_(l∈Q') || a_l W_l(b) X W_l(b)^*−Y ||_HS² = 2ε.           (2)

Let D_X=(XX*)^(1/2), D_Y=(YY*)^(1/2). By Hermitian dilation of the rectangular modulus, exact unitary transformations of the left modulus have mean-square error ≤4ε. Both moduli have HS norm1. The UNPHASED one-copy channel on Q' contracts traceless with norm at most a fixed ρ'<1 because Q_R has fixed positive proportion of Q' and contraction of all other summands. Scalar/traceless decomposition of the averaged left modulus gives ||D_X−I/√N||_HS≤C√ε and then ||D_Y−I/√N||_HS≤C√ε. In detail the scalar normalized trace coefficient is nonnegative, the mean has inner product with D_Y at least1−2ε, and its norm is bounded by the squared-scalar plus ρ'^2 times remaining squared mass. Extend polar isometries to unitaries G,H:E_b->E_b; then X=G/√N+O_HS(√ε), Y=H/√N+O_HS(√ε). Define actual nonnegative defects

    e_l=|| a_l W_l(b) G W_l(b)^*−H ||_(2,N).

Equation (2) and the uniform polar errors give E_(l∈Q') e_l²≤C ε. This use of normalized HS incurs no N factor.

Let l,l+k∈Q'. Exact two-leaf composition from TRACE1253 is

    W_(l+k)(b)=S_l(b)^* W_k(b+b_l) S_l(b) W_l(b).

Writing H_l=S_l(b) H S_l(b)^*, use the two defects at l,l+k and the equality above. Unitary left/right transport and scalar multiplication preserve normalized HS, so

    || W_k(b+b_l) H_l W_k(b+b_l)^* − (a_l/a_(l+k)) H_l ||_(2,N)
          ≤ e_l+e_(l+k).

Now H_l is a true unitary. Multiply to turn this into closeness between H_l^* W_k H_l and (a_l/a_(l+k)) W_k, and take normalized trace (bounded by normalized HS). Therefore

    |a_(l+k)−a_l| |tr_N W_k(b+b_l)| ≤ e_l+e_(l+k).             (3)

The absolute trace coefficient is uniformly ≥m_* for each increment of the additive path in §2, because it is an actual boosted nonzero-trace anchor. This is the central new phase-propagation ingredient, not an assumption of a coherent affine phase label field.

## 4. Average phase transport and conclude the quantitative gap

For any fixed difference k of two core labels, choose its deterministic path from §2 with m≤C(1+log R), increments k_i and partial sums p_i. Every core l with l+k∈Q_R has all l+p_i∈Q'. Telescope a_(l+k)−a_l and use Cauchy plus (3):

    |a_(l+k)−a_l|² ≤ C m Σ_(i=1)^m (e_(l+p_i)^2+e_(l+p_(i−1))²).

Sum over such l; for each increment translation is injective into Q', so the sum of its e² is at most Σ_(Q') e². Hence the total per difference is at most C m² Σ_(Q') e². Sum over the at most C|Q_R| core differences and divide by |Q_R|². Since |Q'|/|Q_R|≤C fixed, we obtain

    E_(l,l' independently uniform in Q_R)|a_l−a_l'|²
            ≤ C (1+log R)² ε.                                (4)

If the RHS is small, choose one constant unit phase a* in the direction of the core mean; the exact phase variance identity gives E_core|a_l−a*|² ≤ C(1+log R)² ε. Returning to the original traceless X (not assuming polar G is traceless), (2) on the core and (4) yield

    || a* E_core Ad W_l(b) X − Y ||_HS ≤ C (1+log R)√ε.

Indeed the first contribution is the core original defect mean norm ≤C√ε, and the phase replacement term is bounded by Cauchy and ||X||=1. The left side is at least 1−ρ by the genuine unphased core gap on the exact traceless space. Therefore ε≥c/(1+log R)². If (4)'s RHS was not small, this same lower bound already holds by decreasing c. Equation (1) follows uniformly all bases. No variation of the literal coupling, true coordinate deck, or winding order is involved.

## 5. Scope

This gives a quantitative nonexistence of approximate projective scalar characters in the traceless adjoint representation, including arbitrary per-index phases. It consequently excludes Schmidt rank-one near-unit mixed adjoint pair inputs at the analogous logarithmic rate (fix one factor and use scalar phase supremum). It does not imply the complete paired Ad tensor near-unit singular rank cap (R) of the physical anti-return bridge: a projective gap on individual vectors need not prohibit high-dimensional matched irreducible subrepresentations. It does not close native Half, J₂, or weak Sine₂. The point is the exact phase-transport argument using boosted trace anchors, which can be reused in quantitative approximate-group analysis without requiring any timing recurrence of U_N eigenphases.
