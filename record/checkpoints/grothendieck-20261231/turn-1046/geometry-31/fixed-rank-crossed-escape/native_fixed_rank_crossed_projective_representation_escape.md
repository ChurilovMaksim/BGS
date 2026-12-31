# Fixed-rank crossed approximately invariant spaces are impossible at polynomial precision

## Scope

Use the actual fixed map and scalar-free deck holonomies H of the frozen fast flatness/one-sided signed digit sources (81400a45, 74d30afc), not a bare Weyl replacement. On the crossed physical Hilbert space put
\[
 E_z=H_z(0)\otimes\overline{H_{-z}(0)},\quad Q=U_0\otimes\bar U_0.
\]
The same argument permits an arbitrary scalar choice of E_z and Q, a dual-coordinate integer hyperbolic matrix L, and conjugate or adjoint convention changes of the common clock, provided its exact projective covariance is Q E_z Q*=scalar E_{Lz}. Then for every fixed positive integer r there is **no** sequence of rank r orthogonal projections P with
\[
 \max_{A\in\{Q,E_{e_1},E_{e_2}\}}\|(1-P)AP\|\le O(N^{-c}),\qquad c>0.\tag{1}
\]
In fact the proof needs only sufficiently rapid inverse-polylog decay (depending on r); constants for bounded r can be taken uniform over that finite range. It uses the actual constant projective fundamental crossed pair gap of fa1f6cbe, not a phase-blind one-copy frame. The statement concerns bounded-rank spaces, not arbitrary high-rank spaces or moving time-dependent projectors. If a global near-Floquet vector yields a crossed reduced density with nonvanishing purity, spectral-cut extraction below applies. A moving density without approximate invariance under the same Q does not automatically meet (1).

## 1. Compression and commuting diagonal proxies

Identify Ran P with C^r. If A is unitary and leakage <=d, the compression C=PAP satisfies C*C >= (1-d²)I. Its polar unitary A' differs from C in operator norm by <=d² for d<1/2. Consequently ||AP-PA'|| <=2d, and also ||A*P-PA'^*||<=2d by multiplying this inequality by A* and A'^*. Unit telescopes of any fixed finite word in these unitaries and their adjoints give the same comparison with factor word length. Thus replace E_ei and Q on P by unitary matrices A_i,V. The fixed-label scalar-free holonomy estimates, applied also at negative fixed labels and combined on the two crossed factors, imply [E_e1,E_e2]=O(epsilon_N) and, for each fixed integer d, E_d equals up to scalar E_e1^d1 E_e2^d2+O_d(epsilon_N), epsilon_N=log²N N^{-b_*}. In particular this applies to the two fixed columns Le_i. Covariance and compression then give
\[
 \|[A_1,A_2]\|\le C h,\quad
 \|VA_iV^*-\phi_i A_1^{L_{1i}}A_2^{L_{2i}}\|\le C h,\quad h=d+\epsilon_N,\quad |\phi_i|=1.\tag{2}
\]
In the scalar-free crossed convention the fixed Weyl scalar cancels between the two signs and the conjugate, but (2) permits arbitrary phases. The elementary commutator estimate would also hold if a fixed Weyl scalar 1+O(1/N) remained.

Diagonalize A1. Join eigenvalues whose chordal separation is <=sqrt(h), and take connected components. Their diameters are <=r sqrt(h), cross-component distances >sqrt(h). Replace A1 by its unit scalar at one representative per component. The off-component entry of A2 obeys |(A2)ab|<=Ch/sqrt(h), directly from the commutator; deleting off-component blocks costs O_r(sqrt(h)) in operator norm. The resulting block diagonal matrix is within O_r(sqrt(h)) of the unitary A2, so every diagonal block has singular values within that distance of 1. Polar each block to a unitary, costing O_r(sqrt(h)). Diagonalize these block unitaries without altering the scalar A1 proxies. We obtain exactly commuting diagonal D_i with ||D_i-A_i||<=C_r sqrt(h). Fixed monomial telescoping, including inverses, in (2) gives
\[
 \|V D_i V^*-F_i(D_1,D_2)\|\le\eta,\quad
 F_i(x)=\phi_i x_1^{L_{1i}}x_2^{L_{2i}},\quad \eta=C_r\sqrt h.\tag{3}
\]
F is a bijection of (S¹)² because L is unimodular; with max chordal metric its and its inverse's Lipschitz constants are uniformly bounded by a fixed K depending only on L, not on the phases. This handles all affine clock phases directly.

## 2. Finite spectrum permutation with power precision

Write x_a for the joint diagonal point of D1,D2 at index a=1,...,r, counted with multiplicity. Equation (3), multiplied by V on the right, gives the entrywise constraints
\[
 |V_{ab}|\,\operatorname{dist}(x_b,F(x_a))\le\eta.\tag{4}
\]
Fix C>10(r+1)(K+1). For sufficiently small eta, the interval [eta^{1/2},eta^{1/4}] contains r²+1 disjoint annuli [s,Cs] (take centers geometrically spaced by 2C). At most r(r-1)/2 pair distances are positive, so choose one annulus with no pair distance. Cluster the x_a by links of length <=s. Every cluster has diameter <=(r-1)s; distinct clusters have distance >Cs. Each row or column of V contains an entry of modulus >=1/sqrt(r), hence for every b some a has dist(x_b,F(x_a))<=sqrt(r)eta. Conversely for every a some b has this property.

If b,b' are in the same cluster and a,a' are such selected predecessors, then dist(x_a,x_a')<=K[(r-1)s+2sqrt(r)eta]<Cs, so a,a' must be in the same cluster. The reverse implication follows with F's forward Lipschitz bound and identical estimate. Thus selection of a predecessor induces a well-defined bijection on the finite clusters, with inverse induced by successor selection. If a is not in the cluster prescribed for b, compare it to a selected a0 for b: their distance is >Cs, hence dist(F(x_a),x_b)>Cs/K-sqrt(r)eta >=c s. By (4), every off-prescribed-block entry V_ab is O(eta/s). Delete those entries, obtaining B with ||B-V||<=C_r eta/s=o(1). Since B is within <1 of a unitary, it is invertible. It maps each source cluster to its prescribed target, which are pairwise disjoint; its invertibility implies equal source and target dimensions. Block polar normalization therefore gives a unitary V0 that permutes the cluster spaces exactly, with ||V0-V||<=C_r eta/s.

No eigenvector of V0 is needed. Take a unit y in any one cluster. For every integer j, V0^{-j}y remains in a single cluster, where each D_i differs from the corresponding phase at any representative by <=rs. Norm telescopes for positive and negative powers yield
\[
 \inf_{|\gamma|=1}\|V^j A_i V^{-j}y-\gamma y\|
 \le C_r\bigl(s+\sqrt h+|j|\eta/s\bigr).\tag{5}
\]
These phases may depend on i,j; no fictitious global linear character is needed. Comparing the physical Q,E_ei powers to their compressions on P by the first-step telescope, and then using exact projective covariance, gives
\[
 \inf_{|\gamma|=1}\|(E_{L^je_i}-\gamma)y\|
 \le C_r\bigl(s+\sqrt h+|j|(d+\eta/s)\bigr).\tag{6}
\]
Here and below physical y is the chosen isometric lift from Ran P. The estimate holds signed j. For every fixed digit d0 the same estimate, with an additional O_{d0}(epsilon_N), applies to E_{L^j d0} by covariance and fixed-word approximation; unitary adjoints inherit the same projective vector defect.

## 3. Broad actual projective character escape

Fix the broad polynomial box radius R needed by the actual fundamental crossed pair gap. Use the frozen one-sided digit access for z=L^J z0, |z0|∞<=R, J=O(log R), z=sum_{j=0}^M L^j d_j, M=O(log R), fixed bounded digits. The positive and negative actual holonomies have the same low-to-high product order, so their crossed pair product also does, with a scalar and operator error O((M+1)epsilon_N). Conjugate the entire product by Q^{-J} (projective exact covariance). This gives directly E_z0 as that ordered product with generators E_{L^{j-J}d_j}; no claim that y is a Q-eigenvector is used. Every exponent has absolute value O(log N), so (6) and product telescopes at the fixed input y prove
\[
 \sup_{|z_0|_\infty\le R}\inf_{|\gamma|=1}\|(E_{z_0}-\gamma)y\|
 \le C_r(1+\log N)^2\bigl[d+\epsilon_N+\eta^{1/4}\bigr].\tag{7}
\]
We used s<=eta^{1/4} and eta/s<=eta^{1/2}; the generous squared logarithmic factor absorbs each product length and each power. In particular with h polynomially small the right tends to zero, since eta=C_r sqrt(h). The same holds for h=o(log^{-16}N). This contradicts the genuine constant gap of fa1f6cbe,
\[
 \inf_{\|y\|=1}\mathbb E_{z_0\in Q_R}\inf_{|\gamma|=1}\|(E_{z_0}-\gamma)y\|^2\ge c_\tau>0.
\]
The physical sign is essential: this is H_z tensor conjugate H_-z, the constant inner-graph gap. The other fundamental pair H_z tensor H_-z has a power rather than constant gap and is not asserted here. No large-label near-commutativity assumption enters the argument; only two fixed axes, their two fixed clock images, and the actual signed digit products enter.

## 4. Extracting a bounded rank spectral cut from nonvanishing purity

Let rho be density of trace 1 on this crossed physical space. Suppose Tr rho²>=p>0, and max_{A=Q,E_ei}||A rho A* -rho||<=d_0 in operator norm. Then lambda_1>=p since sum lambda_i=1. At most floor(2/p) eigenvalues exceed p/2. Include p/2 and p as endpoints of the interval [p/2,p]; among its eigenvalues choose a maximal gap of length at least (p/2)/(2/p+1), with midpoint t. P=1_{[t,∞)}(rho) has rank at most floor(2/p), at least 1, spectral gap g=Omega(p²). For any A and orthonormal eigenbasis v_i of the selected space, (rho-lambda_i)A v_i=[rho,A]v_i; on the complement, the operator rho-lambda_i has inverse norm <=1/g, so ||(1-P)A v_i||<=d_0/g. Summing these r columns gives ||(1-P)AP||<=sqrt(r)d_0/g. Therefore polynomially small conjugation defects contradict (1) at fixed p. Equivalently any sequence of crossed densities with all three defects polynomially small must have purity tending to zero. This implication also works with ordinary trace norm or HS defects since they dominate operator norm.

For a normalized four-physical-endpoint vector X, when regrouped along the crossed cut, partial trace is contractive in trace norm on self-adjoint differences. If a paired unitary A tensor B satisfies ||(A tensor B)X-gamma X||<=d, its reduced rho obeys ||A rho A*-rho||_1<=2d (difference of rank-one vector projectors). Thus actual crossed marginal purity vanishes for any literal near-Floquet vector with polynomial-small fundamental fixed axis and clock defects. This is a new bounded-rank exclusion; it does not itself imply all possible residual high-rank sectors are absent. For a changing base/time trajectory, a separate recurrence or actual single-clock near-eigen argument is necessary before invoking the invariant-density statement.
