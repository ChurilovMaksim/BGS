# Internal-channel collapse from the canonical single half-Heisenberg budget: arbitrary matrix Fourier fermions

**General theorem plus conditional native consequence.** Allow an arbitrary finite or separable countably dimensional internal Hilbert space H. Let F(p) be a measurable field of nonnegative trace-class contractions 0≤F(p)≤I_H, with d=∫Tr F(p)dp≤1. On R×a countable color basis, the Fourier multiplier F defines a locally trace-class determinantal process. Forget the internal colors and add independent homogeneous Poisson dust of intensity 1−d; call its unit-density law Q_F. Classical mixtures over these laws are allowed, as are arbitrary center boosts, unbounded momentum support, infinitely many colors and independent matrix profiles (their direct sum is one F). Countable independent superpositions of scalar or matrix profiles of total density ≤1 are included. This is a broader structural class than the scalar Slater closure. The presence of such a representation for actual native weak limits remains unproved.

Let a be exactly the autocorrelation of the normalized canonical window ω(t)=6(1−4|t−3/2|)_+². Its support is [−1/2,1/2], ∫a=1, and b=∫|t|a(t)dt=5/56. Let

    J(F)=∬ a(p−q) Tr[F(p)F(q)]dpdq,
    J₁=∫ a(t)(1−|t|)_+ dt=1−b,
    D=J₁−J(F).

**Inverse theorem.** D≥0. There are a momentum interval I of length one and a *constant rank-one projector* P_* on H such that

    1−d ≤ C D,       ∫ ||F(p)−1_I(p)P_*||₁ dp ≤ C sqrt D.            (1)

The first bound can be strengthened to total mass outside the top eigenvalue channel, including Poisson dust. Not only occupation bands but all varying internal orientations are forced to align in a *single* common direction. In particular for every bounded spatial interval W,

    d_TV(Q_F|_W, Sine₂|_W) ≤ C_W D^(1/4),
    0 ≤ 8/3 − ∫w(t) S_F(t)dt ≤ C D,                                 (2)

where S_F is the structure factor of the uncolored gas plus dust, and w(t)=16(1−4|t−3/2|)_+² is the original positive canonical window including its stated high clock support. The norm in (1) is the internal trace norm; constants are independent of dim H and position of I. For mixtures replace D by its mean; the TV bound follows by Jensen. The exponent in TV is not claimed optimal. Exact zero budget excess gives exactly one filled interval in a common one-dimensional internal space, whose uncolored local law is Sine₂. The angle-varying colored counterexample to the **infrared slope** pin, v(p)=(cos θp,sin θp) and F(p)=v(p)v(p)*1_[0,1], is excluded by this positive half-budget even though S_F(t)/|t|→1.

## 1. Exchange rearrangement pin, no commutativity assumption

For each p list the eigenvalues λ₁(p)≥λ₂(p)≥…≥0 of F(p), padding zeros, and let d_j=∫λ_j. They satisfy d_1≥d_2… and Σd_j=d≤1. Trace layer cake gives, pointwise,

    Tr[F(p)F(q)] ≤ Σ_j λ_j(p)λ_j(q).                                 (3)

Indeed for positive contractions A,B, layer-cake integrate their spectral projections 1_{A>s},1_{B>t}; trace of their product is ≤the smaller rank. This last quantity equals the number of ordered eigenvalue indices above both thresholds. Monotone nonnegative integration gives (3), including countably many eigenvalues. No simultaneous diagonalization is presumed.

For any scalar f with 0≤f≤1 and mass u≤1, its increasing quantile q on (0,u) obeys q(v)−q(v′)≥v−v′ for v≥v′. Since a is even nonincreasing on the positive half-axis (scalar layer cakes of the centered pulse), rearrangement by these quantiles shows that its exchange is at most

    J_I(u)=∫a(t)(u−|t|)_+dt.

For u>0, the ratio J_I(u)/u=∫a(t)(1−|t|/u)_+dt is increasing; for u≥1/2 it equals 1−b/u. Thus by (3), for d₁>0,

    J(F) ≤ Σ_j J_I(d_j) ≤ (J_I(d₁)/d₁) Σ_j d_j ≤ J_I(d₁)/d₁≤J₁.

If d₁≤1/2, the penultimate expression is at most 1−2b, so D≥b and 1−d₁≤D/b. If d₁≥1/2, D≥b(1/d₁−1)≥b(1−d₁); F=0 is trivial. Therefore

    1−d₁ ≤ D/b.                                                    (4)

This is the promised combined nonleading-channel and dust bound. It is an inverse statement rather than a fixed-rank hypothesis.

## 2. Scalar occupancy and then operator orientation

Choose a scalar f∈[0,1] of mass one dominating λ₁, by adding the missing mass into finite capacity on a sufficiently large interval. Positivity of a and (3) give

    0≤J₁−J(f)≤D+Σ_{j≥2}J(λ_j)≤D+1−d₁≤C D,

using J(λ_j)≤d_j. Apply the previously proved scalar inverse in fermi_exchange_rigidity.md §1 (SHA ff26098b8f83fab4ae2b23f8ea0282fb9ffaa3e676c1f11ef92e41f65be25c77). It supplies a unit interval I such that ||f−1_I||₁≤C sqrt D, and for every fixed η>0 the total f(p)f(q) mass with |p−q|≥1+η is ≤C D/min(η,1). Hence also

    ||λ₁−1_I||₁ ≤ C sqrt D.                                       (5)

All constants are uniform in the carrier center.

For p with λ₁(p)>0 choose measurably a rank-one top eigenprojector P_p (e.g. project the first available vector in a fixed countable basis onto the top eigenspace and normalize). Arbitrary degeneracy is allowed. Write F(p)=λ₁(p)P_p+R_p with 0≤R_p≤I and total trace ∫Tr R_p=d−d₁. If λ₁=0 choose any fixed direction. The difference between J(F) and the exchange of λ₁P is nonnegative and at most 2(d−d₁): expand one top-plus-tail factor at a time, use 0≤F,λ₁P≤I, and integrate ∫a=1. Thus

    ∬ a(p−q)λ₁(p)λ₁(q) ||P_p−P_q||₂² dpdq ≤ C D.                  (6)

Indeed for rank-one projectors ||P−Q||₂²=2(1−Tr PQ), and J(λ₁)≤J₁. This controls the *actual* orientation discrepancy, not just eigenvalue profiles.

For sufficiently small D, divide I into 16 equal cells. By (5) each cell carries λ₁-mass ≥1/32. The function a has a positive minimum on [−1/8,1/8]; accordingly (6) bounds by CD the expected squared projector discrepancy for two independent λ₁-weighted samples from any one cell or neighboring cells. For any two cells choose a path of adjacent cells, sample all intermediate cell points independently from these normalized weights, and apply squared triangle/Cauchy to at most 16 increments. It follows that every two-cell mean squared discrepancy is O(D), hence also the global λ₁⊗λ₁ mean on I. Choose a representative P_* in I with ∫_I λ₁(p)||P_p−P_*||₂²dp≤CD (if D=0 a.e. such representative suffices). The difference of two rank-one orthoprojectors has rank ≤2, so ||P−P_*||₁≤√2||P−P_*||₂. By Cauchy, (4),(5), and the outside-I λ₁ mass, the triangle inequality gives

    ∫||F−1_I P_*||₁
       ≤ d−d₁ + ||λ₁−1_I||₁ + ∫_I λ₁||P−P_*||₁ ≤ C sqrt D.

For large D, the left norm is at most 2 and choice of I,P_* arbitrary (a nonzero H may always be added in the dust-only model). This proves (1).

## 3. Exact pair response, stronger high-clock stability and local law

For the uncolored law, summing the colored two-point determinant gives distinct pair density 1−Tr(K(x)K(x)*), where K(x)=∫F(p)e^{2πipx}dp; the Poisson dust supplies the missing constant intensity and only cross constants. Plancherel, with matrix inner product, gives

    S_F(t)=1−∫Tr[F(p)F(p+t)]dp,      0≤S_F≤1,     ∫a S_F=b+D.        (7)

These claims hold for trace-integrable matrix kernels by finite-rank truncation and the domination 0≤F≤I; ∫||F||₂²≤d. The scalar sea structure factor equals min(|t|,1). On the support of the positive window w, the physical high-test deficit equals ∫w(t)∫Tr[F(p)F(p+t)]dpdt. Apply (3); the λ₁ term is dominated by the scalar f of §2 on pairs at separation≥5/4, so costs O(D). The other terms cost at most ||w||∞Σ_{j≥2}d_j²≤C D by (4). This proves the linear high-test assertion.

For clarity a full local-TV continuity lemma for matrix-symbol DPPs is included, with no external noncommuting stochastic-domination premise. A trace-integrable symbol difference G defines a localized operator on L²(W;H) of trace norm ≤|W|∫||G(p)||₁dp: decompose G into positive and negative parts and use the square-integrable Fourier feature map F(p)^{1/2} (or each positive part) from functions supported in W. Its Hilbert--Schmidt norm squared is exactly |W|∫Tr F, so the positive localized trace equals this expression. Thus the local covariance contractions A,B of the compared gas and constant one-band model obey ||A−B||₁≤C|W|sqrt D.

**Finite-rank local continuity.** A positive contraction A on a finite-dimensional Hilbert space describes a fermionic mixture of independent Bernoulli occupancies of its orthonormal eigenmodes, whose position measurement yields its determinantal law. A purification is the Slater determinant of the d orthonormal columns of the isometry V_A=(sqrt A, sqrt(1−A))ᵀ into two copies of that space. In an eigenbasis of A, expansion of the wedge and tracing the ancillary copy leaves precisely those Bernoulli weights. Let P_A=V_A V_A*, and similarly P_B. The squared overlap of the two Slater vectors equals |det(V_A*V_B)|², hence is the product of squared cosines of the principal angles of the two subspaces. One minus this product is at most the sum of squared sines (=||P_A−P_B||₂²/2). Linear algebra of two rank-one pure state densities gives trace distance ≤2 times the square root of that overlap deficit. Partial trace and any position measurement are contractive (for trace norm of selfadjoint differences, by its dual characterization with bounded tests).

For two positive matrices X,Y, A'=sqrt X, B'=sqrt Y and D'=A'−B', take S=sign D'. Variational trace-norm inequality yields ||X−Y||₁≥Tr[S(A'D'+D'B')]=Tr[|D'|(A'+B')]≥Tr|D'|², the last inequality by expectation in eigenvectors of D' (both A',B' nonnegative). Thus the square-root inequality is elementary. Expanding P_A's four blocks gives diagonals A,1−A and off-diagonal sqrt(A(1−A)). Use the square-root inequality and ||A(1−A)−B(1−B)||₁≤3||A−B||₁ to obtain ||P_A−P_B||₂²≤8||A−B||₁. The preceding purification proves a TV bound ≤2 sqrt(||A−B||₁) for their local determinantal observations (TV sup-event convention). For positive trace-class contractions on separable L²(W;H), compress to a common increasing finite-rank basis, which converges in trace norm. The corresponding position laws converge weakly by Fredholm Laplace determinants (the determinants are continuous in trace norm by their absolutely convergent exterior-power series); the TV upper bound persists by joint weak compactness, or its dual characterization by continuous bounded tests on the locally finite configuration space. Forgetting colors cannot enlarge TV.

Apply this continuity bound to (1), and couple away the independent Poisson dust at cost ≤|W|(1−d). The constant projector sea, after forgetting colors and an immaterial momentum gauge shift, is exactly Sine₂. This proves (2). The bound remains uniform over infinitely many colors. Factorial densities of the uncolored process plus dust of unit total density satisfy ρ_k≤1, by colored Hadamard, summing independently over color assignments and the Poisson assignments. This also supplies all local moment existence assertions used here.

## 4. Native conditional consequence without Ward or a color-rank prior

For the original arrays write the actual TRACE2599 budget L_N=(2/N)Σ_{h>0}a_{N,h}|Tr U_N^h|², with ω_m=w(m/N)/Σ_j w(j/N), a_{N,h}=Σ_m ω_mω_{m+h}. Assume every common-origin weak subsequential limit of the actual arrays belongs to the matrix-gas-mixture class specified here, and limsup L_N≤5/56+δ. There is no assumption of a fixed color count, entropy, underlying common projector, or scalar determinantal kernel.

By the positive finite-pair identity and defect argument in TRACE2599 §§2–3, as explicitly adapted in fermi_exchange_rigidity.md §3, the limit of any joint subsequential full pair measure is μ_Q+σ where σ≥0 is positive definite, and D_Q+∫K dσ≤δ, K=|hatω|². The unit component intensity and continuous two-point structure (7), not Ward, give the needed Q law calibration; uniform compact second moments and first-count UI follow from the positive K near zero. The same defect argument bounds its high-clock contribution in absolute value by C∫K dσ. By (2), after integrating over the reference mixture and Jensen, every weak limit is within local TV ≤C_W δ^(1/4) of Sine₂, and limsup |V_N−8/3|≤C δ for the actual unmarked canonical statistic. At δ=0, σ vanishes by the translated triangle argument for positive-definite nonnegative defects, giving square-count UI, full weak unit Sine₂ and actual V_N→8/3 (hence full selected-complement J₂→−4/3). No full higher factorial moment UI is asserted.

This is a genuine extension to arbitrary noncommuting internal matrix occupations of the scalar one-budget inverse criterion, not a proof of modeling the literal spectrum by any arbitrary fermionic state. The actual matrix-profile membership and actual canonical low-budget saturation remain open. The matrix colored counterexample above shows why mere NA plus one unit infrared slope would not be a valid substitute. No first-in-literature claim is made for DPP quasifree constructions, scalar exchange rearrangement, or trace norm inequalities; the explicit internal collapse and its common canonical-budget consequence are the new argument.
