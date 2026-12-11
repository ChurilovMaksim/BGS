# Sine₂ for a different ensemble: shrinking kick, polynomially late compatible returns, random spectral origin

**BGS-TRACE-530 (scoped).**

This result is **not the BGS law for the fixed, untwisted native map**. It is a microscopic law for a related, fully specified changing-coupling boundary ensemble, without replacing the native kick symbol by a random potential. Let \(N\to\infty\) through odd integers, take
\[
        t_N=N^{-3},\qquad m_N=N^{20},\qquad
        \theta\sim\mathrm{uniform}(\Theta_{m_N}),\qquad \omega\sim\mathrm{uniform}(\mathbb R/\mathbb Z)
\]
with \(\omega\) **independent** of \(\theta\). Let \(e(\phi_1),\ldots,e(\phi_N)\) be the eigenvalues with multiplicity of any choice of implementing unitary for the true clock-\(m_N\) monodromy \(V^{(t_N)}_{\theta,m_N}\). Unfold its periodically repeated spectrum at the random origin:
\[
                 \Xi_N=\sum_{a=1}^N\sum_{\ell\in\mathbb Z}\delta_{N(\phi_a-\omega+\ell)}.
\]
Because of \(\omega\), its law is independent of every choice of implementing scalar. Then \(\Xi_N\) converges in law, as a locally finite point process, to the unit-intensity determinantal Sine₂ process with kernel \(\sin(\pi(x-y))/(\pi(x-y))\). All fixed-order factorial correlation measures converge vaguely as well. Except at special twists the return is **not** a power of one fixed unitary on the original fiber. Neither the independent origin nor the compatible boundary average may be dropped here. The proof does not give Sine₂ for \(U_N(10^{-80})\), or at Heisenberg times.

More generally the same conclusion holds for nonzero real \(t_N\) and positive integer \(m_N\) whenever, with \(\beta_N=Nt_N\),
\[
                N|\beta_N|\to0,\qquad
                \frac{m_N\beta_N^2}{N^{15}\log(2N)}\to\infty .                    \tag{1}
\]
These are sufficient scales, not necessity or a physically practical onset. Only the analytic degrees needed to resolve one mean spacing are used. The result rests on a quantitative estimate **at tensor orders growing linearly in \(N\)**; a list of fixed trace moments converging to Haar would not justify it.

## Uniform balanced trace comparison at microscopic frequencies

For each fixed \(B<\infty\) and all balanced lists of positive powers \((p_i),(q_j)\) with total degree \(1\le s=\sum p_i=\sum q_j\le BN\), the [native tensor estimate](physical_native_bloch_tensor_quantitative_mixing.md), using its [polynomial Lie-control version](physical_bloch_polynomial_lie_coercivity.md), bounds the error between the compatible and CUE expectations of the mixed trace product by
\[
                  7100 N^{2s-2}\exp\!\left(-c (m_N-1)\beta_N^2/(s^2 N^{12})\right).   \tag{2}
\]
The permutation insertion here is constant and commutes with every fiber multiplier and every Weyl gauge. The invariant contribution is the **exact Haar integral even when \(s>N\)**. Under (1), \(s|\beta_N|\to0\) uniformly in this range, and \((m_N-1)\beta_N^2/(s^2N^{12})\gg_B N\log N\). Thus (2) tends to zero more rapidly than any inverse power, uniformly over all lists in this range. For the concrete model, the damping exponent is \(\ge c_B N^2\), compared with a trace-dimension exponent \(O_B(N\log N)\).

Define a useful auxiliary factorial measure \(\nu_{N,k}\) on \(\mathbb R^k\): sum over **distinct eigenvalue indices** \(a_1,\ldots,a_k\) but include all integer translates of each, and average the resulting points over the two independent variables. This counts multiplicities of the original labels; different real copies of one label are *not* distinct in \(\nu_{N,k}\). On any fixed compact set in \(\mathbb R^k\), for all large \(N\) this is exactly the ordinary factorial measure of \(\Xi_N\), because two distinct copies of a single label are distance at least \(N\) apart. Define \(\nu^{\rm Haar}_{N,k}\) the same way for one Haar-unitary spectrum and an independent uniform origin.

For Schwartz functions \(f_i\) with compact Fourier support in \([-A,A]\), the periodized one-point test has exact Fourier expansion
\[
   \sum_{\ell\in\mathbb Z} f_i(N(x+\ell))
                  =N^{-1}\sum_{|n|\le AN}\widehat f_i(n/N)e(nx)
\]
with \(\widehat f(\xi)=\int f(x)e(-\xi x)dx\). Integrating the \(k\)-fold product over \(\omega\) kills every frequency vector except \(\sum_i n_i=0\). For a surviving tuple, the distinct-label sum is exactly
\[
 \sum_{\pi\,\mathrm{partition\ of}\,[k]}
       \prod_{D\in\pi}(-1)^{|D|-1}(|D|-1)!\
       \prod_{D\in\pi}\operatorname{Tr}(V^{n_D}),\qquad n_D=\sum_{i\in D}n_i .        \tag{3}
\]
This is the partition-lattice inclusion–exclusion identity, valid also for repeated eigenvalues and repeated exponents. A zero \(n_D\) contributes \(N\), a negative power the conjugate of the corresponding positive trace; the positive and negative total degrees are equal and each is \(\le kAN\). If they are zero the term is identical in both ensembles. Multiplying (2) by at most \(N^k\) for zero blocks is harmless. There are \(O_{k,A}(N^{k-1})\) surviving frequency tuples, bounded Fourier weights and a common prefactor \(N^{-k}\). Hence, for fixed \(k,A\),
\[
       (\nu_{N,k}-\nu^{\rm Haar}_{N,k})(f_1\otimes\cdots\otimes f_k)\to0.              \tag{4}
\]
This also holds uniformly under separate translations of the tests, since those translations only multiply individual Fourier coefficients by unit phases. No independent phases at individual levels or in individual coordinates have been introduced.

## A true point-process limit rather than just bandlimited tests

For unfolded CUE the distinct-index factorial density on \(\mathbb R^k\) is the periodic projection-kernel determinant with entries
\[
                 K_N(x,y)=N^{-1}\sum_{j=0}^{N-1}e(j(x-y)/N).
\]
This classical finite formula follows from Haar's eigenangle Vandermonde density and orthogonality of its Fourier rows; the CUE-to-sine limit is also studied in [Maples–Najnudel–Nikeghbali, *Strong convergence of eigenangles and eigenvectors for the circular unitary ensemble*](https://doi.org/10.1214/18-AOP1311). Hadamard gives \(0\le\det K_N\le1\). On compacts, after cancelling diagonal gauge phases in the determinant, the entries converge uniformly to the sine kernel by the finite geometric series. Thus the Haar factorial measures converge vaguely to the sine factorial measures, and their masses on every product of unit intervals are uniformly bounded independently of its location.

The native measures have the same uniform translation-boundedness at each fixed \(k\). Take a nonnegative Schwartz bandlimited \(\psi\ge1\) on a unit interval, obtained by squaring and rescaling a real bandlimited Schwartz function nonzero at its center. For the product of its separately translated copies, the Haar expectation is at most \(\|\psi\|_1^k\); the error in (4) is uniform in those translations. Positivity therefore bounds the mass of \(\nu_{N,k}\) on **every** integer unit box in \(\mathbb R^k\) by a constant depending on \(k\), for all large \(N\). This step is useful because the smooth bandlimited tests need not have compact spatial support.

For \(f_i\in C_c^\infty(\mathbb R)\) multiply \(\widehat f_i\) by a smooth cutoff equal to one on \([-A,A]\) and supported on \([-2A,2A]\). Its inverse transform converges to \(f_i\) in the Schwartz topology as \(A\to\infty\). Translation-boundedness on unit boxes uniformly bounds the integral of each tensor-approximation error by a fixed weighted Schwartz seminorm: sum the suprema on the boxes using a summable product of quadratic tails. Taking the two limits in this order extends (4) to all these compactly supported tensors. On each compact box finite sums of smooth tensor products approximate continuous compact tests uniformly, with a slightly larger common compact support. Local mass bounds complete vague convergence of all the factorial measures, now also for the actual repeated process \(\Xi_N\) on each fixed compact.

Finally for nonnegative \(f\in C_c(\mathbb R)\) set \(q=1-e^{-f}\). The Laplace functional is the expectation of the product \(\prod_{x\in\Xi_N}(1-q(x))\), counting points with their multiplicities. Alternating inclusion–exclusion through odd/even orders gives lower/upper Bonferroni bounds involving exactly the factorial moments of \(q^{\otimes j}/j!\); one can see the inequalities by independently marking the finitely many local points with probabilities \(q(x)\), purely as a proof of the algebraic bounds. At each fixed truncation those moments converge. The limiting sine factorial integrals have absolute sum at most \(\sum_j\|q\|_1^j/j!<\infty\), since its determinant densities are bounded by one. Sending the truncation to infinity proves convergence to the sine Laplace functional. The processes have mean intensity exactly one by the independent uniform origin, so their counts on compacts give tightness as well. This establishes the asserted point-process limit rather than deducing it from one or two correlation statistics.

[Exact finite controls for balanced, distinct-label, DPP and positivity identities](../../computations/verification/replay_native_auxiliary_microscopic_rmt.py); [independent permutation and factorial controls](../../computations/verification/replay_balanced_projective_tensor.py). Finite replays of the cover, native coercivity and relative estimates are cited in the linked analytic inputs; no simulation of \(N^{20}\) clocks purports to prove an asymptotic law.

## A density-one statement for individual compatible monodromies

Write \(P_{N,\theta}\) for the conditional law of \(\Xi_N\) at *one* compatible twist, with only the origin \(\omega\) random, and \(P_{\rm sine}\) for the limiting point-process law. For any compatible metric \(d\) for weak convergence of probability laws on locally finite configurations, (1) implies
\[
 \frac{\#\{\theta\in\Theta_{m_N}:d(P_{N,\theta},P_{\rm sine})>\varepsilon\}}
      {|\Theta_{m_N}|}\longrightarrow0\qquad(\varepsilon>0).                          \tag{4}
\]
To see why the averaging can be removed *in density*, every conditional law is translation-stationary and has intensity one, simply because there are \(N\) points per period \(N\) counted with multiplicity. These laws form a uniformly tight family on locally finite point configurations: on each of an exhaustion of compact intervals choose successively large bounds for the counts by Markov, with summable failure probabilities. The corresponding simultaneous compact-containment sets are relatively compact for the vague topology. Hence the laws of the random probability measures \(P_{N,\theta}\) are tight as well. Every subsequential mixture limit is supported on stationary laws (a closed condition), and its barycenter is \(P_{\rm sine}\) by the already-proved averaged convergence, tested against bounded continuous functions.

The sine process is ergodic under translations. For completeness, on translating any of two fixed compact windows far from the other, off-diagonal sine-kernel blocks tend uniformly to zero. The factorial joint determinants then factor for every fixed order. The bound by one and the absolutely summable local Laplace expansions give factorization of local Laplace functionals, and their products generate the configuration sigma-field; a monotone-class/density argument gives mixing and hence ergodicity. An ergodic stationary probability is extreme among stationary probabilities. Thus a mixture of stationary laws with barycenter \(P_{\rm sine}\) must be a point mass: otherwise a bounded continuous distinguishing test and conditioning on which side of an intermediate test value the law lies would give a nontrivial convex decomposition of its barycenter. This proves weak convergence of the random laws to the deterministic point mass and hence (4).

There exist, in particular, deterministic choices of individual compatible returns with the same Sine₂ law under the origin randomization. Moreover all but a vanishing fraction of compatible points have primitive base period \(m_N\): the nonprimitive count is at most \(\sum_{d\mid m_N,\,d<m_N}|\Theta_d|=O(m_N\lambda^{m_N/2})\), versus \(|\Theta_{m_N}|\asymp\lambda^{m_N}\). Cyclically changing the starting point conjugates the projective holonomy, so (4) also holds when counting primitive \(m_N\)-orbits uniformly, each of which has exactly \(m_N\) points. No rate or explicit rule here selects a good individual twist, and (4) does **not** make the distinguished fixed twist \(\theta=0\) typical.

There is a separate **non-effective fixed-coupling comparison**: for any one of the co-countably many fixed real \(t\) in the [ordered projective Haar theorem](physical_native_bloch_generic_projective_haar.md), there exists a threshold \(B_N(t)\) such that these averaged and density-one Sine₂ conclusions hold along every integer sequence \(m_N\ge B_N(t)\). Indeed for each \(N\) the finite-dimensional compatible class laws tend to Haar as \(m\to\infty\). Given any compactly supported continuous nonnegative test \(f\), integrating the conditional Laplace functional over the origin gives a continuous class test on \(PU(N)\) (the individual contribution is a continuous periodic function, symmetric in eigenvalues, and the averaged value is scalar-invariant). Choose a countable convergence-determining family of such tests; enforce error at most \(1/N\) for its first \(N\) members by the definition of the fixed-\(N\) limit. The resulting thresholds can be enlarged to tend to infinity. Intensity one gives compact tightness and convergence for the determining family gives the sine law; the same ergodicity argument gives (4). This auxiliary diagonalization does not identify a usable time or establish that the specific literal coupling is nonexceptional.
