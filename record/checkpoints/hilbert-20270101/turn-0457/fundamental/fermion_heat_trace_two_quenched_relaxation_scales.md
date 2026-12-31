# Two provably distinct relaxation scales for a frozen unitary spectrum, and opposite genuine returns at a common clock

Take odd N≥3, put M=(N−1)/2, unfold the circle to circumference N, and let Q_N be its CUE point law. The true Dyson heat P_s^x from an individual deterministic spectrum x uses full normalized group heat at physical age t=4π²s/N. Write H_s(x) and I_s(x) for relative entropy and Fisher information with respect to Q_N, with Fisher gradient in unfolded coordinates; a bar means **first heat the given x and mix by one uniform common rotation**. We never replace this quenched individual-source law by heating a fresh Haar matrix. Let X_N itself be CUE solely to select a typical frozen deterministic spectrum.

**Theorem.** For every choice of positive s_N,

* I_{s_N}(X_N)/N→0 in probability if and only if s_N→∞; the equivalence holds also for the rotated law. In fact for u,r>0, with probability at least 1−e^(−r), simultaneously at every s≥2u,

      I_s(X_N)/N ≤ 2[log Z_N(2u)+r]/(Nu),
      H_s(X_N)/N ≤ [log Z_N(2u)+r]/N,                                  (1)

  also for the barred quantities. The dimensionwise mean bounds hold with r=0. Here Z_N(v) is the class heat trace (defined below), log Z_N(v)≤4/(exp(cv/N)−1) for c=2π²/3, and

      log Z_N(v) ∼ N/(6v),            1≪v≪N.                           (2)

  The coefficient 1/6 is for **the heat trace**, not a claimed asymptotic equivalence for Shannon entropy or Fisher. In particular typical specific Fisher is O_P(s⁻²) for 1≪s≪N, without any log N lower cutoff.
* Total variation of the **entire** quenched spectrum law to Q_N tends to zero in probability if and only if s_N/N→∞. This is true before and after common rotation. For s_N/N→0 the same total variation instead tends to **one** in probability, even after common rotation. For s_N/N bounded above and below by positive constants the means are bounded away from zero and one. These assertions about TV do not conflict with (1): in 1≪s≪N the local process after heating can already be Sine₂ in the limit while the full spectrum remains detectable with probability tending to one.
* For any 1≪a_N≪N, and any prescribed minimum rectangle widths w_N>0 (at most one in torus units), at all sufficiently late clocks the genuine compatible frozen returns at τ=10⁻⁸⁰, conditionally on any such rectangle of twists, satisfy uniformly in that rectangle

      sup_{s≥a_N} I_s(V_{θ,m})/N →0,
      TV(P_{a_N}^{V_{θ,m}},Q_N)→1                                      (3)

  in twist probability, including the version with a common rotation. At some of those very same clocks the actual zero-twist pin [U_N^m] has instead, for every integer 1≤L≤N at the chosen age a_N,

      E_[0,L](bar P_{a_N}^{U_N^m})/L ≥ c' N/(1+a_N),                    (4)

  hence even its barred global specific Fisher diverges. E is the Neumann marginal kinetic energy of the count-resolved Janossy densities. Consequently the entire circle, all mesoscopic box lengths, and the large late clock can be the same in these opposite results. There is no assertion that the physical one-step source is typically Haar, nor a rate for the late clocks.

## Reversible diagonal heat and canonical free fermions

Let f_v(x,y) denote the symmetric transition density of class heat relative to Q_N. Positivity, smoothness and semigroup give

    exp H_u(x) ≤ ∫ f_u(x,y)² dQ_N(y)=f_{2u}(x,x),
    E_{X_N} f_v(X_N,X_N)=Tr_class(P_v)=Z_N(v).                         (5)

The first inequality is Jensen under f_u(x,y)dQ_N(y), not an entropy/χ² lower bound. De Bruijn dH/ds=−I/2 and Fisher monotonicity on the full bi-invariant nonnegatively curved group (equivalently for radial laws, with torus gradient normalization above) give I_s≤2H_u/u at s≥2u. The radial density lift is conjugation invariant; the usual contraction/monotonicity therefore applies from a singular source after any positive age. Common rotation preserves Q_N and Fisher contracts under mixture. Markov's inequality for the positive f_{2u}(x,x) and Jensen over X_N prove (1). In particular at any a_N→∞ its mean specific Fisher tends to zero, uniformly in later ages. Necessity follows from the [bounded-age replica obstruction](replica_transport_excludes_fixed_age_fisher_saturation.md), uniform over deterministic sources: even the barred global I_s/N has a positive dimension-independent liminf on bounded-age subsequences. This is a distinction between the global relative Fisher and the local Janossy functional.

The Fourier ground state is the Slater alternant on G={−M,…,M}. Multiplication by this alternant is unitary from symmetric class L²(Q_N) to antisymmetric flat L² on the circle, up to the fixed normalization. Conjugating the radial generator yields independent free circle heat with the ground energy subtracted: equivalently the flat Laplacian product rule on the ground alternant produces the logarithmic Vandermonde drift. Thus the orthonormal alternant ratios indexed by N-element subsets A⊂Z have eigenvalue multiplier exp{−v[Σ_{j∈A}ε_j−Σ_{j∈G}ε_j]}, ε_j=2π²j²/N². There are no representation-dimension factors in this **radial** trace. Completeness follows by the Fourier basis in the antisymmetric tensor power; no independence of eigenangles is needed. This normalization agrees with the physical trace-fundamental multiplier exp(−t/2). See also [Kieburg et al., cyclic Pólya ensembles](https://arxiv.org/abs/2012.11993) on the unitary heat; the trace calculation here uses only the elementary ground-state transform.

Set μ=2π²(M²+M+½)/N². Equal numbers of holes H=G\A and particles P=A\G give excitation cost Σ_{j∈H∪P}|ε_j−μ|. Ignore their number constraint: partition factorization gives

    log Z_N(v) ≤ Σ_j log(1+exp[−v|ε_j−μ|]) ≤ 4/(e^{cv/N}−1).            (6)

Indeed index the two interior and exterior edges by depth h≥0 (j with |j|=M−h or M+1+h, counting the interior origin at most twice). On each edge |j²−(M²+M+½)|≥M(1+h), also at the deepest interior point; M≥N/3. Summing the four geometric series proves (6).

For the sharp coefficient take d=N/v→∞ and v→∞. At h≤Ad for fixed A, uniformly on all four edges,

    v |ε_j−μ| = (2π²/d)(h+½)(1+O_A(1/v+1/N)).

This follows from the exact formulas M+½+h(2M−h), respectively M+½+h(2M+2+h). The remainder of the grand sum for h>Ad is at most O(d exp(−cA)) by (6)'s individual bounds. Divide by d and take a Riemann sum. For the canonical lower bound keep only h<floor(Ad) on the four edges (eventually disjoint) and replace both interior/exterior weights at each h by their smaller value w_h. On each side (hole or particle) there are two identical sets of independent Bernoulli variables with success probabilities w_h/(1+w_h). The two total distributions are identical, supported on 0,…,2floor(Ad); the chance they agree is at least 1/(2floor(Ad)+1) by Cauchy–Schwarz. Therefore log Z is at least 4Σ_h log(1+w_h)−log(2floor(Ad)+1). After division by d this gives the same truncated integral. Let A→∞ and use ∫₀^∞log(1+e^(−z))dz=π²/12 (geometric expansion and the alternating Basel series). The full coefficient is 4π²/[12·2π²]=1/6, proving (2).

## Complete configuration distinguishability without a second-moment converse

Under the joint stationary law X~Q_N, Y~P_s^X, its likelihood relative to Q_N⊗Q_N is L=f_s(X,Y) on that reference space, with E_ref L²=Z_N(2s). Thus E_X TV(P_s^X,Q_N)≤½√(Z_N(2s)−1), tending to zero if s/N→∞; mixing rotations can only decrease TV. Conversely the scalar g(X)=|Tr X|²−1 is invariant under common rotation. It is the adjoint character: the product of fundamental and conjugate fundamental splits into scalar plus traceless endomorphisms; or directly Itô gives P_s g=e^(−t)g. Orthogonality gives E_Q g=0, E_Q g²=1 for N≥2, and sup_N E_Q g⁴<∞. For the last bound, the Haar power-sum moment E_Q |Tr X|^{2k}≤k! follows from Schur orthogonality and the decomposition of (C^N)^{⊗k}, with equality when N≥k. For fixed k these same moments and scalar rotation imply Tr X⇒a standard complex normal as N→∞ (the even radial moments determine the exponential law). Consequently g(X)⇒Exp(1)−1, which has no atoms.

Under the stationary time coupling, E g(X)g(Y)=e^(−t); under independent Q_N⊗Q_N it is zero, including after rotating Y uniformly. Clip both observations at absolute value K. The product expectation error is O(K⁻¹) under either coupling by the uniform fourth moments and Cauchy–Schwarz. For t bounded, choose fixed K large enough: the bounded pair test then gives a positive lower bound for the joint-vs-product TV, which is exactly E_X TV(bar P_s^X,Q_N). Its necessity for convergence in probability follows by boundedness. The mean is bounded away from one at s/N≥b>0 since E_ref min(1,L)≥1/(1+E_ref L²): apply Cauchy–Schwarz to E_ref L=1 and note L²/min(1,L)≤L+L²; (6) bounds this second moment. Rotating mixtures do not increase TV.

If t→0, E_joint |g(Y)−g(X)|²=2(1−e^(−t)). Take δ=(1−e^(−t))^{1/4} for example. The moving event |g(Y)−g(X)|≤δ has joint probability tending to one, including with rotating the output. Under independent Q_N⊗Q_N its probability tends to zero: convergence to the continuous law above implies sup_z Q_N{|g−z|≤δ}→0 (tightness plus non-atomic subsequential limits, or uniform cdf convergence). This gives mean, hence in-probability, convergence of conditional TV to one, not a converse based solely on a diverging χ². In particular (2) is not being used to turn a second-moment divergence into detectability.

## Genuine compatible returns and the same-clock rare pin

At each fixed N, s>0 the class kernel f_s is smooth and positive on two copies of the compact group before radial integration, hence positive, smoothly angle-dependent, and bounded above and below in torus coordinates. Therefore x↦I_s(x), H_s(x), TV(P_s^x,Q_N) and their rotated versions are continuous at this N (for Fisher differentiate the smooth positive density *relative* to Haar; the CUE nodal set causes no singular density ratio). They are invariant under scalar multiplication of the source since Q_N is rotation invariant. Thus they descend to the projective conjugacy-class space, even before output rotation. For a_N as in (3), the Haar probability of the simultaneous good margins I_{a_N}/N≤ε_N, TV(bar P_{a_N},Q_N)≥1−ε_N tends to one for sufficiently slowly decreasing ε_N. Sandwich continuous cutoffs between these margins and the doubled tolerances. The genuine [TRACE536](../../mathematics/fixed-map/physical_native_bloch_algebraic_literal_haar.md) joint equidistribution of (θ,[V_{θ,m}]) at each fixed N transfers their average to every sufficiently late clock. Partition the base torus finely enough per N that every allowed rectangle can be bracketed by grid cells with relative volume deficit/excess o(1) uniformly in position; choose the clock threshold for the finitely many conditional weighted and unweighted cell bounds. Fisher monotonicity gives the simultaneous later-age bound. This proves (3), including arbitrarily slowly diverging choices a_N. The late thresholds do not provide any prescribed polynomial or Heisenberg clock rate.

Finally choose m_N at least the threshold with U_N^{m_N} within N⁻³ turns of a scalar, by simultaneous finite-dimensional recurrence as in the [same-clock pin proof](actual_late_compatible_cold_boxes_and_same_clock_hot_pin.md). Center that scalar at one. Genuine group heat gives E ||B_t U_N^{m_N}−I||²_HS,norm ≤4π²a_N/N+4π²N⁻⁶; the chord bound yields E N⁻¹Σ y_i²≤C N(1+a_N) in unfolded shortest representatives. At least half the points lie with probability at least 1/2 inside |y|≤A√[N(1+a_N)] for absolute A large, an arc of length o(N). By the unit-bin counting/Hölder argument there, the third common-origin unit-count moment is ≥c N/(1+a_N). The Neumann fermion inequality gives E_[0,1]≥(π²/12)(E C³−1), and marginal superadditivity at every integer L gives (4). The full-box energy dominates these local bounds. At L=N its spatial density is the true whole configuration, and the kinetic ground-state transform on the periodic circle is E_[0,N]=π²(N²−1)/(3N)+bar I_s/4 for odd N (no mismatch with the unrestricted Neumann *form* integral). Thus the barred specific Fisher itself diverges. This does not deconvolve the original fixed one-step spectrum.
