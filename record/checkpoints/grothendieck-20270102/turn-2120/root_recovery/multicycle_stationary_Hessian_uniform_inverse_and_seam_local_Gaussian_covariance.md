# Uniform inverse of the multicycle stationary Hessian and seam-local Gaussian covariance

**General exact linear/analytic theorem for the actual near-bare cyclic Green system.** The previous multicycle determinant theorem17fc and exact symplectic inverse463b/12713 were stated for fixed q. Here the inverse Hessian has a stronger uniform row-sum bound and nearest-neighbor seam structure, independent even of the number q of cycles (within the valid cyclic relative Green chart). This follows by solving one joined linear Green problem rather than multiplying exponentially large segment matrices or relying on q*tau smallness. It is an important ingredient for eventual *growing*-order stationary control, not a claim that full growing-q stationary remainder, scalar correlation or BGS universality is already proved.

## 1. Exact linearized segment/gap map and cyclic Green inverse

Use the stationary joined target chronologies as in17fc. Write t_i=m_1+...+m_i modulo M, t_q=0, with q distinct cuts t_1,...,t_q (positive integer segment lengths). Along the actual reference joined path write D_t=DF(X_t), including the exact actual integer deck convention. More generally the same coefficients may be evaluated on the independent-date arrays. They obey the maintained near-bare analytic estimate D_t=L0+E_t with fixed integer hyperbolic symplectic L0 and ||E_t|| in the fixed date algebra uniformly tiny (actual literal tau). In the complex relative algebra the linear cyclic difference operator

    (mathcal L r)_t=r_t−D_(t−1)r_(t−1), periodic t mod M,

has an inverse Green kernel G(t,s) with

    ||G(t,s)||_(rho0) <= C exp(−c dist_M(t,s)),                             (1)

and uniform row sum <=C, for every M. Indeed conjugate the bare stable/unstable Green kernel by the usual exponentially weighted convolution Neumann correction for the small E_t, choosing a mildly weaker exponential weight; the fixed cyclic contraction constants are independent of number of forced dates. This is the same actual linear relative Green input used for the finite source impulses. In the native independent-date algebra this is a bound on the actual matrix coefficients, not merely pointwise physical norms.

Let A_i=D_(t_i−1)...D_(t_(i−1)) be the true long-segment derivative. At fixed stationary label deviations dv_i=J dxi_i with sum_i dv_i=0, source-root shifts dx_i obey

    (A_i-I) dx_i=dv_i,     dw_i=A_i dx_i−dx_(i+1)                        (2)

(cyclic indices). Independent stationary gradient coordinates dg_j, j=1,...,q−1, are precisely cumulative gaps, so set dg_q=0 and recover

    dw_i=dg_i−dg_(i+1), cyclic i; in particular dw_q=−dg_1.              (3)

This is the triangular gradient-gap relation of17fc, including the dependent last source label and correct Weyl cocycle sign; no independent dv_q is added.

Given ANY dg, solve the single joined linear cyclic equation with impulses −dw_i at the seams t_i:

    r_t = −sum_{i=1}^q G(t,t_i) dw_i.                                    (4)

With x_i=r_(t_(i−1)) the segment propagation gives r_(t_i)=A_i x_i−dw_i, so (2) exactly holds with the actual cyclic indexing. Define

    dv_i=x_(i+1)−x_i+dw_i,     dxi_i=J^-1 dv_i.                          (5)

Then ∑dv_i=0 and (A_i−I)x_i=dv_i. Thus (4)–(5) are an exact solution of the original source-root linear equations with the given gradient. Each A_i−I is invertible by the maintained symplectic cone, and all equations are on the same actual branch. Conversely any solution yields (4) by uniqueness of the joined Green problem. Therefore this explicitly computes the inverse of the actual Hessian H_join(q) on its q−1 independent covector coordinates. No approximate small action or block-commutation assumption appears.

## 2. Uniform analytic row sum and operator conditioning

Use the norm of an operator-valued block matrix given by max block row sum of the fixed date-algebra matrix norms (any fixed two-dimensional matrix norm; constants only from base dimension). Each dg_j appears at most twice in the discrete difference (3). By (1), the sum over the DISTINCT cuts t_i of ||G(t,t_i)|| is <=C independent of q, because it is a subset of all periodic dates. Inserting (3) into (4) shows that the map dg→r_t has analytic block row sum <=2C, for every t. Equation (5) then gives

    max_i sum_{j=1}^{q-1} ||(H_join(q)^-1)_{ij}||_(rho0) <= C',           (6)

with C' independent of q,M and segment lengths as long as stationary branch equations and cyclic Green inverse apply. This is stronger than pointwise invertibility: it is an actual fixed-strip block norm bound from the localized kernel; no unjustified implication from an abstract Banach operator norm to coefficient row sum is made.

The Hessian is symmetric on the real slice by the exact ordinary marked action. For the independent-date extension choose the algebraic block Hessian from the exact symplectic segment products and cocycle (Half463b/Cross1271): every S_i=(A_i-I)^-1 obeys S_i J+J S_i^T=-J, so the source Hessian (S_i+I/2)J is symmetric even off-root, and the constrained source sum plus cocycle is symmetric. Equations (2)–(5) still hold algebraically there. Its inverse is symmetric, so the column sum equals row sum in transpose-invariant block norm. In particular for every actual real branch the ordinary Euclidean operator norm of H^-1 is bounded by an absolute C'' (Schur block row/column), uniformly in q. The signature is balanced (q−1,q−1) by the exact symplectic homotopy determinant from the prior q theorem. The Hessian itself need not have bounded Euclidean norm as q grows; the dependent last covector and cumulative gaps may enlarge it. Formula (6) gives the uniform NONDEGENERACY margin that stationary expansion actually needs.

## 3. Nearest-neighbor seam covariance up to exponentially small row error

Let m_min=min_i m_i. At the target cut t_i, the only impulse with zero distance is dw_i. All other cuts have distance at least m_min, and by summing the exponential tail over the integer dates (not multiplying by q),

    r_(t_i) = − G(t_i,t_i) dw_i + E_i(dg),
    ||E_i||_{row,rho0} <= C exp(−c m_min).                                (7)

When q=2 the two cut distances obey the same bound, and for q=1 no nontrivial Hessian is present. Formula (5) becomes

    dv_i = (I−G(t_i,t_i)) dw_i + G(t_(i−1),t_(i−1)) dw_(i−1)
                                  + E_i−E_(i−1).

Insert (3). The principal inverse-Hessian block row depends on ONLY dg_(i−1), dg_i, dg_(i+1), with cyclic indexing dg_q=0 and the fixed J^-1 factor. The remainder has analytic block row sum O(exp(−c m_min)). Hence the true inverse Hessian equals a cyclic tridiagonal/local seam matrix (with the dependent q-th gradient pinned to zero), up to a row/column-summable exponentially small correction. The actual diagonal Green matrices are retained; they are not replaced by a global frozen stable tensor. In the long-segment regime this gives a genuine local structure of the physical stationary Gaussian covariance. Since Gaussian Wick contractions use H^-1 entries, each cross-seam contraction beyond immediate neighboring seams is exponentially small in the shortest physical flight, with a bound that does not count all pairs of seams. This remains true for q growing if m_min→∞ and the underlying actual branch/chart remains valid.

## 4. Determinant and what is not yet a growing-order theorem

The exact q determinant quotient has absolute value |det(A_q...A_1−I)|/prod |det(A_i−I)|. Cyclic cone-rate reset differences have log ratio O(q) in actual fixed strip (each seam affects a summable neighborhood), and endpoint (1−Lambda_i^-1) factors are uniformly near1 for long segments. Thus the determinant factor and its inverse are bounded by exp(Cq) in the appropriate coefficient norms, rather than by raw exponentially large segment matrices. Together (6)–(7) provide a much better starting point for uniform analytic Gaussian moment bounds and connected seam cluster expansions than an unspecified q-dependent inverse. They also show that locality of the physical stationary covariance is a genuine exact consequence of relative hyperbolicity, not generic random phases.

For FULL growing-q signed stationary sewing additional estimates remain: chart size for the dependent last label (sum of q−1 deviations), q-seam branch/deck folding and exact marker transfer, external lazy-walk dimension and change of strips, combinatorial counts of actual history derivatives/clock profiles, growing-dimensional stationary polynomial errors, and signed transfer with a uniform trace budget. None are claimed here. The exact local Gaussian covariance does not control the independent exceptional unmarked scalar source/target phase product. Native J₂/Sine₂ remain open.
