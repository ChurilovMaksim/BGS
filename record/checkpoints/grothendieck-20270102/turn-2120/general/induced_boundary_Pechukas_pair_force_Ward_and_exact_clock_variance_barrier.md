# Boundary spectral force Ward, actual local kinetic reduction, and the linear clock-variance barrier

Companion to the exact inner matrix/roof theorems d297cef6,1b22a51a,62959c7c,94aed8d9,05a2bfb2 and the full physical feedback phase partial-delay transfer f5af33ea1aae004616ac103ba644e5ad2753e6eb90a9d46c217b0de26aa60785. This gives exact scalar and pair second-derivative Ward identities and a native kinetic reduction, and identifies the quantitative weighted gap estimate still needed. It does not assert that proper delay moments determine microscopic off-diagonal weights.

## 1. Exact unitary spectral second derivative, correct sign and multiplicity

Let V(e^iθ) be a finite analytic unitary inner return matrix on the circle, V(0)=0, dimension r, G=−i V*∂θV Hermitian (positive in the actual return). Write z_j=e^iψ_j and choose normalized eigenvectors e_j. At a simple branch point ψ'_j=G_jj and, for k≠j,
    <e_k,e'_j> = i z_k G_kj/(z_j−z_k).
Indeed differentiate the eigenvalue equation using V'=i V G. Since Re[i/(e^(iδ)−1)]=cot(δ/2)/2, differentiation of G_jj gives
    ψ_j'' = (G')_jj + Σ_(k≠j)|G_jk|² cot((ψ_j−ψ_k)/2).        (1)
The sign is positive for the displayed convention. This is not a derivative of a fictitious Hermitian logarithm with arbitrary branch.

For a real C² symmetric periodic spectral test F(ψ_1,...,ψ_r), use analytic branch lifts on the compact θ circle locally and continuity across their permutations. Isolated coincidences have zero angular measure; on a persistent coincident block G is scalar on the block (differentiate its common eigenvalue), and at a crossing choose a basis diagonalizing the derivative compression. The symmetrized force term is continuous through a coincidence: symmetry gives F_j=F_k at equal angles, so (F_j−F_k) cot((ψ_j−ψ_k)/2) has a bounded divided-difference extension. Offdiagonal G entries in the chosen derivative-diagonal crossing block vanish. The exact trace-functional derivative formula (or analytic branch computation and continuation) therefore yields the integrated Ward
    0 = E_theta [ Σ_(j,k) F_jk G_jj G_kk
                 + Σ_j F_j (G')_jj
                 + Σ_(j<k)(F_j−F_k) cot((ψ_j−ψ_k)/2)|G_jk|² ].       (2)
The total derivative is periodic, so its integral is zero. This uses the genuine angular derivative of V, not an external stochastic generator.

For the unweighted pair test F=Σ_(i<j) g(ψ_i−ψ_j) with even C² periodic g, the kinetic term is
    Σ_(i<j) g''(δ_ij)(G_ii−G_jj)².
The drift is Σ_(i<j) g'(δ_ij)[(G')_ii−(G')_jj]. The force is the exact pair/triple combination
    Σ_(i<j)|G_ij|² cot(δ_ij/2)
          [2g'(δ_ij)+Σ_(l≠i,j)(g'(ψ_i−ψ_l)−g'(ψ_j−ψ_l))].
Every apparent cot pole is removable by the displayed derivative differences. This is the actual delay-weighted log-gas force, including its triplet term; replacing |G_ij|² by a conjectured mean would not be justified by the proper-delay spectrum.

## 2. Why the scalar linear spectral Ward is an analyticity identity

For F=Σ_j f(ψ_j), equation (2) is the corresponding scalar Ward. For the monomial f(ψ)=e^(inψ), n≥1, use exact differentiation
    ∂θ Tr(V^n G)=Tr(V^n G')+i Σ_(l=0)^(n−1) Tr(V^(n−l) G V^l G).
Every term with l≥1 integrates to zero: V^p G=−i V^(p−1)V'_theta for p≥1 is analytic with vanishing constant coefficient, since V(0)=0 and V'_theta=i z ∂_z V. Thus ∫Tr(V^n G')=−i∫Tr(V^n G²). Substitute into the scalar force formula. The identity
    (z_i^n−z_j^n) cot(δ_ij/2)
       = i(z_i+z_j) Σ_(l=0)^(n−1) z_i^(n−1−l) z_j^l
shows that its offdiagonal terms, after subtracting the G² drift, give exactly twice the internal l=1,...,n−1 terms; diagonal terms supply (n−1) copies. The scalar Ward reduces exactly to the already vanishing analytic sum
    Σ_(l=1)^(n−1) ∫Tr(V^(n−l)G V^l G)=0.
Negative n by conjugation and smooth f by Fourier approximation. Thus the scalar linear Ward alone provides no sign or quantitative estimate of the microscopic pair force. This explicitly identifies a tautological direction which must not be mistaken for level repulsion.

## 3. Actual kinetic reduction for bounded positive micro ratio tests

Set a=r/N, D=aG and d_i=D_ii. The full phase QE/coarea theorem f5af33ea gives, for every fixed p and any positive micro kernel q_r of angular mass O(1/r), uniformly center,
    E_theta Σ_i q_r(ψ_i) |d_i−1|^p=o(1).
Take F to be any fixed product of positive radial determinant ratios of the actual boundary V at r scale and fixed boundary target/offsets. Its scalar log separates into a sum over eigenphases, and the elementary fixed-height Poisson derivative bounds give
    |F_jk|/r² ≤ C F [q_j q_k + delta_jk q_j],
    q_j = C/[1+(r dist(ψ_j,target))²],
with comparable fixed height/offset envelope; F≤exp(-c Q), Q=Σ q_j. These follow directly by differentiating each ordinary log determinant ratio: the first derivative kernels cost r q_j, second r² q_j, and product adds the outer first-derivative term. The harmless fixed positive normalization is retained.

By Cauchy, with epsilon_i=d_i−1,
    Σ_(i,j) q_i q_j |d_i d_j−1|
       ≤ 2Q Σ q_i|epsilon_i| + Q Σ q_i epsilon_i².
The diagonal term is likewise controlled by q_i(|epsilon_i|+epsilon_i²). Since FQ≤C, the uniform microscopic diagonal mark estimates yield
    E_theta r^-2 Σ_(j,k) F_jk(d_j d_k−1)=o(1).            (3)
This is a genuine control at the detector's micro normalization, not merely an unweighted global L2 delay variance. The remaining r^-2Σ F_jk is the common microscopic angular translation second derivative of the positive ratio observable. It is uniformly bounded by its positive damping and has integrable kernel tails; truncate those tails and use tight local counts to pass it to any weak boundary process limit. The actual original–induced common-origin equivalence implies every such limit is stationary under common microscopic translation, so the expectation of this bounded second derivative is zero (differentiate the bounded smooth translated detector with the same uniform derivative bounds). Therefore the actual kinetic term in this normalized Ward is o(1).

Equations (2)–(3) give a real native residual relation
    E_theta [ a/r² Σ_j F_j (D')_jj
               + r^-2 Σ_(j<k)(F_j−F_k) cot(δ_jk/2)|D_jk|² ] = o(1).   (4)
No control of F times an unbounded COUNT-square was needed. But (4) does not separately evaluate the drift or force. In particular it is not the standard Dyson Brownian generator unless the actual microscopic offdiagonal delay weights and the actual derivative drift can be replaced by the appropriate signed quantities. For an unbounded pair-count diagnostic the kinetic reduction additionally needs its own integrability/rate control.

For gaps δ~1/r and a local F_j of size r, the force in (4) sees |D_jk|² for those gap-specific pairs. The natural nontrivial fluctuation/relative-eigenphase scale after removing common drift may require r|D_jk|² and sqrt(r)(D_jj−1), not just the proven unscaled convergence. The proper-delay Exp spectrum and diagonal Dirac1 do not give these.

## 4. Exact quantitative criterion for LINEAR induced clock variance

With A=D−I, set the positive averaged weighted gap measure
    nu_N = E_theta (1/r) Σ_(j,k)|A_jk|² delta_exp(i(ψ_j−ψ_k)).
Degenerate eigenspaces can be resolved arbitrarily since the grouped weights are projection invariant. The exact identity of 05a2 is
    E_theta ||Σ_(l=0)^(q−1) V^(−l) A V^l||²_(2,r)
       = ∫ |Σ_(l=0)^(q−1) e^(ilδ)|² dnu_N(δ)
       = Σ_m (a m−q)² ||C_(q,m)||²_(2,r).                 (5)
Finite total mass tends one by Exp proper-delay second moment. Fixed roof correlations imply nu_N⇒Haar and hence the previously proved *relative* o(q²) variance for every growing q. A linear O(q) bound at q~r requires genuinely stronger microscopic weighted-gap control. Precisely, the Fejér lower bound on |δ|≤1/q implies
    V_q ≤ C q  =>  nu_N(|δ|≤1/q) ≤ C'/q.
Conversely a bound nu_N(|δ|≤s)≤C s for every s≥1/q, together with bounded total mass, gives V_q≤C' q: split dyadically, use min(q²,C/δ²) for the kernel, sum geometric shells. Thus a UNIFORM local weighted-gap Lipschitz bound at zero down to the induced spacing is sufficient and, in the corresponding range of q, necessary up to constants. The present weak convergence gives only o(1) mass in shrinking neighborhoods, not this rate. Even the invariant diagonal atom is only o(1) from the known partial-delay law, whereas linear variance at q~r requires it to be O(1/r). These are explicit missing phase-sensitive rates.

## 5. Exact analytic inner countermodel to a linear-variance inference

The preceding rate does not follow from exact inner analyticity, total delay normalization, all fixed iid Exp roof moments, full-phase partial-velocity Dirac1, or every-growing-power relative variance. Construct a deterministic family with r=2L, integer t_L→infinity slowly, t_L≪sqrt(L), N=r t_L and a=1/t_L. Choose a cyclic positive integer base word n_1,...,n_L≥2 with exact mean t_L and normalized fixed-length contiguous empirical roof laws tending iid Exp(1) with all fixed moments. Such words exist by taking iid shifted geometric variables with mean t_L, using variance/LLN for empirical fixed-block bounded tests and fixed moments (finite-range dependence), and correcting the total sum exactly on o(L) entries while preserving n_j≥2 and bounded scaled changes. More explicitly choose realizations with total deviation O(t_L L^3/4) and positive fraction of entries ≥c t_L, then distribute the correction over O(L^3/4) entries with each change O(t_L); fixed-length windows affected have vanishing proportion, and all fixed moment discrepancies vanish by choosing the corrective entries with scaled values in a fixed bounded nonzero range (positive fraction available). A diagonal choice over finitely many tests/orders at each L gives the claimed sequence.

On each of two blocks put the exact cyclic shift times diagonal monomials z^(n_j+1) and z^(n_j−1), respectively. Their direct sum V(z) is analytic inner, V(0)=0. Its proper delay matrix is the diagonal positive integer roof n_j±1 (with harmless cyclic ordering); conjugation by V cyclically shifts the roof entries. Hence its all fixed mixed normalized roof trace laws are exactly the empirical contiguous laws, tending iid Exp as stipulated. Its total delay trace is exactly 2L t_L=N. The partial eigenphase speeds on each block are the exact block mean t_L±1, so aλ=1±1/t_L uniformly all phases, including every microscopic selector. Proper-delay moments converge to Exp and the same positive Fourier/mixing argument as 94aed8 gives all-growing-q relative variance→0 (or directly average the fixed-block roof covariances).

But at q=r=2L the two cyclic block powers are exactly scalars z^[q(t_L+1)] I_L and z^[q(t_L−1)] I_L. Their exact clock Fourier law in (5) has absolute variance
    V_q = q²/t_L²  >> q,
while V_q/q²=1/t_L²→0. This countermodel uses genuine analytic inner matrices, exact total degree normalization and even uniformly deterministic near-one partial velocities, not an arbitrary sequence of gap measures. It is not the native induced physical map. It proves that the currently maintained structural/marginal roof inputs cannot by themselves upgrade the relative clock law to a linear clock variance; one needs actual weighted micro-gap rates or comparable non-robust signed information.

## 6. Scope

This provides the correct native boundary force Ward and a real kinetic term removal at microscopic bounded detector scale, together with a sharp quantitative target for the remaining weighted delay gap rate. The scalar linear Ward is already an exact analytic identity. No random offdiagonal delay weights or stochastic cancellation of (4) is asserted; those are precisely additional signed native estimates. The canonical return-count scalar Gram, J2 and full weak Sine₂ remain open.
