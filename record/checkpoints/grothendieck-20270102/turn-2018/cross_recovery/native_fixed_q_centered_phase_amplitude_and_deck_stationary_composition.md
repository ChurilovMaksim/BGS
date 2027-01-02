# Actual fixed-q centered pure action, relative vertical amplitudes, deck wrap and stationary composition

**Native all-fixed-order analytic companion to 17fc293a, retaining the corrected ordinary convention.** Fix q>=2 independent of N, all source clocks m_i in a fixed proportional corridor and M=sum_i m_i. Use the actual fixed-q relative Green construction, exact stationary geometry and Hessian determinant of 17fc293a; the true ordinary magnetic and envelope laws of TRACE766/1524; and the actual finite cyclic contracting vertical graphs and rate amplitude formula of TRACE765/1517/1496. We prove the centered independent-date phase, localized relative amplitude and ordinary combined deck covariance needed for fixed-q corrected unmarked stationary sewing. We also give the stationary-composition consequence under the specified genuine fixed-q mixed signed contact-transfer and complete branch-reindexing premises. This does not identify the original exceptional independently localized scalar projection or extend to growing q.

## 1. Centered covector action on the actual joined target arrays

For a fixed actual ordinary M-root Z choose its q chronological segment start points x_i=Z_(t_(i-1)), t_i=Σ_(j<=i)m_j, x_(q+1)=x_1 in a consistent continued lift. The exact stationary translations are v_i^*=x_(i+1)-x_i, xi_i^*=J^-1 v_i^*, with sum xi_i^*=0 after retaining the actual winding information. For independent small covector deviations u_1,...,u_(q-1), put u_q=-Σ_(i<q)u_i. At u=0 every segment is a genuine translated source cyclic graph closed by its baseline translation -v_i^*.

When the translation is changed to -(v_i^*+J u_i), the relative displacement w^(i)_j on the true target segment satisfies the actual cyclic relative equation with only the extra impulse -J u_i at its terminal edge. Subtracting the reference path cancels the baseline translation. Each equation uses local analytic nonlinear differences G_j(X_j,w) at the independent dates in that target segment. Thus the fixed-point solution at u=0 is identically zero even on the formal independent-date arrays. The weighted cyclic Green contraction gives bound C_q |u| for the full weighted displacement norm with neighborhoods of all q seam dates, and the nonlinear truncation argument of cce2dd8c gives exponentially small fixed-algebra projected tails for those displacement sequences. The reference segments' wrap neighborhoods are contained in the union of adjacent true seam neighborhoods in the joined index, with a fixed one-date margin.

For every actual target reference Z, the exact q-source marked action including the ordinary reverse-product Weyl cocycle has the cumulative-gap derivative of 17fc293a equation (2):

    partial_(xi_j) S_total = Σ_(i=j)^(q-1) (x_i(u)+v_i-x_(i+1)(u)),
           j=1,...,q-1.

Subtracting the critical baseline telescopes this to

    G_j(X,u) = w^(j)_0(u_j)-w^(q)_0(u_q) + Σ_(i=j)^(q-1) J u_i.

This is represented by the analytic relative functions in the full independent-date algebra before evaluation on any root, and all its constant terms are identically zero. Define the scalar analytic lift

    S_rel(X,u)=∫_0^1 Σ_(j<q) u_j·G_j(X,t u) dt.                    (1)

On every actual target root this equals exactly the full physical normalized action difference from its critical value, by the true envelope gradient, including the cocycle. It agrees in the small complex parameter neighborhood by analytic continuation in u. Formula (1) does not claim that the off-root formal vector G is globally integrable; it is a scalar analytic extension with the correct rooted value for every parameter.

In a fixed small complex box, uniformly for the compact clock corridor,

    S_rel(X,0)=D_u S_rel(X,0)=0,
    ||S_rel(u)||_R0 <= C_q |u|²,
    ||(1-P_R)S_rel(u)||_R0 <= C_q exp(-cR)|u|².

Every fixed complex parameter derivative has a corresponding full-algebra bound and localized tail by Cauchy. These follow from the displacement estimates and the radial integral, and the pure real phase is real on the real slice. The leading contact angles can be taken from 2pi D_u S_rel, which equal the actual cumulative-gap angles on the true root arrays. They are identically centered, have the actual near-bare nondegenerate linearization, and carry the same projected dependence estimates. The genuine discrete one-grid angle differs from this principal one by O_A(1/N) with the same localized tail, by the exact analytic finite parameter difference. It need not vanish at u=0 and is not discarded.

The exact critical phase is that of the joined ordinary target by the q polygon magnetic identity in 17fc293a. The affine anchor appears only in the actual chart lift and the external integer character; it is not analytically extended as a periodic affine coordinate on inconsistent independent dates.

## 2. Hessian signature throughout the genuine near-bare cone

The exact determinant quotient of 17fc293a requires no commutativity of the actual segment derivatives. We record a direct signature argument that does not require estimating a large-q Hessian perturbation against the bare eigenvalue gap, though all analytic chart constants here are still for fixed q.

For any real symplectic A with A-I invertible, set S=(A-I)^-1. From A J A^T=J,

    (A-I)J(A-I)^T+(A-I)J+J(A-I)^T=0.

Multiplying on the left by S and right by S^T gives S J+J S^T=-J. Hence (S+I/2)J is symmetric. Each single-source phase Hessian is precisely this symmetric matrix, and the quadratic ordinary cocycle on the constrained variables xi_q=-Σ xi_i is itself a real scalar quadratic form. Thus the total Hessian of the constrained gap formula is symmetric for any such symplectic segment matrices, independently of actual action integrability off-root.

For each actual segment derivative A_i=∏ DF(X_j), interpolate each constituent symplectic one-step matrix from L0 to DF(X_j) in the maintained small symplectic positive hyperbolic cone. One explicit choice uses L0 exp(t log(L0^-1 DF(X_j))) for t∈[0,1], with the near-identity real symplectic logarithm; the known smallness keeps every step in the same cone. Equivalently use the actual small-coupling symplectic derivative family at the fixed reference coordinates if desired. The intermediate points need not themselves form trajectories: only their linear maps and the uniform cone enter this interpolation. All individual segment products and the total product remain hyperbolic with no eigenvalue one throughout. Therefore the exact determinant quotient

    |det H_q| = |det(A_q...A_1-I)| / ∏ |det(A_i-I)|

is nonzero continuously along the interpolation, and the symmetric Hessian inertia cannot change. At the bare endpoint the segment maps share the genuine symplectic eigenbasis; the constrained source Hessians and cocycle have only stable/unstable mixed blocks, and the same nonzero determinant gives invertible off-diagonal block. Hence the exact signature is (q-1,q-1) throughout that cone. This is a fixed-q statement for the analytic stationary application; uniform inverse-chart constants or estimates for q growing with N are still not claimed.

## 3. Actual relative vertical amplitude and full date dependence

Let xi^0 be the genuine ordinary joined M-cycle vertical graph. Let xi^s be the q separately closed translated source-segment vertical graphs over the above relative displacements, indexed by the target chronology. On every interior edge their difference obeys the actual contracting fiber inequality

    ||xi^s_(j+1)-xi^0_(j+1)|| <= q0 ||xi^s_j-xi^0_j||+C||w_j||,

q0<1 fixed. At each of the q seam transitions permit a bounded forcing because the separate predecessor differs from the joined predecessor. The actual translations act trivially on the vertical fiber. The cyclic contracting Green estimate with the union of q seams then gives full exponential date-size localization of the graph difference with bounded weighted l1 norm C_q(1+|u|). The local integrated scalar rate differences have the same size-localization and total O_q(1+|u|) norm.

For full independent-date dependence, truncate the relative rate sum to the union of radius-R/2 neighborhoods of the seams. Approximate each needed joined and separate vertical value by beginning at one fixed admissible constant vertical graph value and following the last floor(R/4) predecessors. Every encountered date lies within the union of radius-R seam neighborhoods, including any segment wrap from one seam to another, and fixed adjacent rate variables are covered by the same margin. The true contraction gives O(q0^(R/4)) approximation error in the actual fixed algebra. Replace the shifted segment base displacements in these finite iterates by their truncated-core approximations, which themselves depend only on this core and have exponentially small full-algebra discrepancy. The base derivative bound and fixed fiber contraction sum those errors geometrically. The finitely iterated relative scalar approximation now depends only on the active core, and its total discrepancy from the full relative rate sum is O_q((1+R)exp(-cR)), absorbable in another exponential. By contractivity of P_R this gives the genuine projected dependence bound, not merely smallness at distant real dates. Uniform holomorphy in u and Cauchy transfer it to all fixed parameter derivatives.

Use the actual corrected ordinary amplitude formula A_gamma=Lambda_gamma^-1/2 (1-Lambda_gamma^-1)^-1 exp(B_gamma/N), with Lambda_gamma=lambda^clock exp(2Σ a_gamma). The common lambda powers cancel since M=Σ m_i. Therefore the exact relative amplitude is

    A_rel(X,u)= exp[-(Σ_i Σ a_i-Σ a_M)+(Σ_i B_i-B_M)/N]
                   × (1-Lambda_M^-1)/∏_(i=1)^q(1-Lambda_i^-1).           (2)

The exponent consists of the bounded localized true relative rate sums just proved. Each determinant denominator differs from one by exp(-c m_i) in the fixed algebra; the m_i are proportional to M, so the determinant corrections have the same exponential projected-tail control for R<=M (and zero projection error once all dates lie inside the core). The amplitude ratio and its inverse are uniformly bounded on a smaller fixed parameter box, holomorphic and have the full exponential dependence bound, by multiplication and analytic exponentiation of localized approximations. The exact vertical-feedback difference B_diff=Σ_i B_i-B_M is retained, with exp(B_diff/N)=1+O_A(1/N).

At the exact stationary point the q segment positive stability ratio is sqrt(|det H_q|) by the exact noncommuting determinant formula. Including the true critical pure magnetic concatenation therefore gives the actual rooted coefficient identity

    ∏_(i=1)^q c_(m_i,xi_i^*+u_i) × ordinary cocycle
       = c_M(Z) exp(2pi i N S_rel(X,u)) A_rel(X,u),

and at u=0,

    A_rel(X,0)=sqrt(|det H_q|) exp(B_diff(X,0)/N).

These identities concern the corrected ordinary amplitude with exactly its maintained vertical determinant omission; they do not set the feedback difference to zero and do not replace the literal W6 deck ratio.

## 4. Combined q-fold ordinary wrap and affine external anchor

For odd N in the maintained ordinary/raw convention, W_(k+Na)=s(k,a) W_k with its exact scalar sign s(k,a), and W_(-k-Na)=s(k,a) W_-k. This is the ordinary section/deck covariance used already in TRACE766 and cff81cda; on an actual translated-root branch the same marked coefficient sign is carried by its continued deck relabeling, with relative graph, determinant and feedback unchanged. The q-label cocycle is the scalar of the reverse product W_-kq...W_-k1 under the exact continued integer constraint Σ k_i=0.

Under changing continued lifts k_i -> k_i+N a_i with Σ a_i=0 (the dependent last label shifts by the negative sum of the others), this reverse product scalar changes exactly by ∏ s(k_i,a_i). The product of actual source coefficients changes by the same ∏ s(k_i,a_i). Since these factors are signs, their product in the total source-plus-cocycle coefficient is one. This proves ordinary combined deck covariance for fixed q, not individual Weyl periodicity or a replacement of individual ordinary signs by raw periodic labels. In particular transporting an independent label by a unit grid step across its centered representative boundary and changing the dependent last label uses this same exact relabeling. The local relative equations stay with their continued solution branch by uniqueness.

On a true local seam chart the q critical covectors xi_i^*=J^-1(x_(i+1)-x_i) are real affine lifts. For every integer alias vector or cutoff Fourier vector in the independent q-1 labels, its scalar at these anchors equals a product of q actual integral seam characters, because J is integral and each xi_i^* is a difference. Thus the anchor is an external character, not a purported globally periodic affine analytic function. Use a fixed finite Gevrey partition of unity in the q-1 independent anchor torus (or the equivalent seam chart cover), with real support and fixed lift margins. The local lifted retained modular label is unique near its chart anchor when the contact radius is sufficiently small. As in 9d419331, the chart weights are inserted after target reindexing and sum to one on each true target reference; hence they introduce no branch multiplicity, and the ordinary wrap law just proved assembles them consistently across the full finite grid.

## 5. Fixed-q corrected unmarked stationary composition under the genuine signed contact input

Assume the fixed-q mixed signed word/contact estimate of 17fc293a section 4 with its actual periodic branch relabeling and polynomial full-date strip budget. These word inputs are available whenever the exact fixed-q external terminal character bounds are invoked separately on each genuine source trace: expanding a joint independent-date Fourier mark gives a product of q such word traces, with at most a fixed q number of exceptional external insertions and fixed q total powers of N. The pure finite difference ratio on the local target chart is exactly that of the preceding centered relative coefficient; the leading cumulative gap is D_u S_rel and the O_A(1/N) correction is retained. The multi-source near-contact branch bijection of 17fc293a section 3 supplies the actual target relabeling. The q-fold hard Gevrey contact guard and mixed random-walk norm proof are in fixed dimension 2(q-1), so all polynomial counts and absolute-entropy far-tail dominance have the same form.

Then the unmarked corrected local stationary combination proof of 0c61040c applies verbatim in fixed dimension 2(q-1). The finite divergence contains only a fixed number of b_j factors for each fixed requested order, exact shifted same-target branches, and a polynomial number of retained contact powers. Each such term factors into a common centered positive guard power P0^T, L<=T<=C_J L, times actual analytic bounded corrections and the true relative amplitude (2). The hybrid core estimate e1c536be handles O_q(log N) core dates at a Planck-near shrinking strip and retains the fixed exterior word budget; for q source libraries the same statement follows by the indicated separate factor estimates and Fourier expansion (or after reindexing, one actual ordinary target trace). The direct complex-centered finite-grid stationary comparison, or its valid Gevrey alias form, treats the fixed local affine anchor charts with polynomially many retained terms and arbitrary fixed signed accuracy. The rescaled stationary Ward identity c2a15894 is dimension-independent and removes all artificial contact-strength terms below its \(\lambda^J\) error.

The Weyl lattice normalization is \(N^{1-q} N^{2(q-1)}\), and the continuum Fresnel stationary integral in this dimension contributes \(N^{-(q-1)}|\det H_q|^{-1/2}\) with signature phase one by section 2. Combining (2) at the critical point therefore gives the same exact leading stationary target coefficient exp(B_diff/N), its true bounded relative feedback, and ordinary integer stationary corrections in 1/N (retained to arbitrary fixed signed accuracy) rather than artificial contact-scale artifacts. The finite ordinary modular chart partition in section 4 assembles the corrected unmarked full-grid contraction without multiplicity.

This is a fixed-order all-q collective stationary sewing mechanism with actual pure action, amplitude and wrap data, conditional on the specified genuine fixed-q signed contact and stationary-transfer premises. The quantum complete sewing identity is already exact algebraically; the stationary mechanism becomes scientifically useful when a genuinely marked contraction can be proved to fit its hypotheses. The original independently localized scalar source/target histories, signed synchronization of their chronological operators, and literal W6 relative ratio remain separate tasks; no rank-one canonical J2 or weak Sine2 value follows from the complete q-trace sewing alone.
