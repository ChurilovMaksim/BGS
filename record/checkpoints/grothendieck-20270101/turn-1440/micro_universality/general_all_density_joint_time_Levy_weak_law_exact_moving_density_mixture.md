# Complete simultaneous late-time weak Lévy law at arbitrary density: the exact moving broad density is the sole parameter

**Theorem.** For arbitrary deterministic or random finite $N$-label unitary arrays, let $t_N\to\infty$ be arbitrary simultaneous diverging microscopic cot-level Lévy times. Preserve a single independent common uniform origin, and let
$$
W_N=X_{N,2\pi t_N}(U_N)
$$
be the actual unweighted positive circular Poisson density of the **original** arrays at this moving radial height, with the normalization of the maintained radial-characteristic transport. The nonnegative variable has exact finite mean one, so its laws are tight. The full actual finite Lévy outputs, in weak rooted point-process topology, have precisely the following characterization:

* Along every sequence for which $W_N\Rightarrow\Lambda$ in distribution, the entire outgoing rooted laws converge weakly to the Sine₂ mixture $\int \mathrm{Sine}_{2,\lambda}\,d\operatorname{Law}(\Lambda)(\lambda)$, where $\mathrm{Sine}_{2,\lambda}$ denotes intensity $\lambda$ and $\lambda=0$ denotes vacuum. Here $\mathbb E\Lambda\le1$; no moment UI is assumed.
* Conversely, whenever the outgoing rooted laws converge weakly, the laws of $W_N$ converge to the distribution of the limiting invariant component density. Thus all simultaneous late-time output laws and their component-density distributions are determined exactly by this moving positive one-body density.

In particular outgoing weak unit Sine₂ is equivalent to $W_N\to1$ in probability. By the independently proved sharp joint-time weak-plus-pair criterion, the stronger outgoing weak unit Sine₂ **with all local square-count UI** is equivalent to $W_N\to1$ in $L^2$. Both characterize the supplied arrays at their actual diverging auxiliary ages, allowing even original weak laws with lost intensity, nonergodic density mixtures, vacuum, or no weak limit at all. No claim concerns native unperturbed BGS or retrospection from unbounded age.

Exact inputs:
* `uniform_levy_gradient_decay_and_joint_time_full_sine_relaxation.md`, SHA256 `f926f59d19139faef172a30e0a80ef40c2c6d1beceef74d72b84bd2d28793776`, Eqs. (6),(7);
* `gauge_free_cot_level_rank_one_levy_generator.md`, SHA256 `0a9649e236d4f80b1ea80e8faf4cc3b8c27888fe8aa2d2ea4da36d1f3992256e`, maintained gauge-free generator weak continuity, with no density preservation premise;
* `general_full_levy_core_density_mixture_corollary.md`, SHA256 `194b46ba406109909b507b16341905a70a2fd177ab4bba5a247fa0b9ff42ba6e` with its exact full J-core stationarity input;
* `general_sharp_joint_time_Levy_full_pair_sine_criterion_and_native_log_prefix_application.md`, SHA256 `a52ea3f70f4eb8e96c1530fcdeb6b1dfca6019662134f9a9320a90642f3c9ec2`, for the stronger pair-UI equivalence and exact finite Poisson ratio bound.

## 1. Moving positive density has negligible fixed-height offsets

For the unweighted circular Poisson density and any $R,h>0$, the pointwise kernel comparison in the sharp moving-age source gives
$$
X_{N,R}(x)\le(1+h/R)\,X_{N,R+h}(x)
$$
for every spectrum and every root $x$. Both random variables have exact finite mean one, under the same array and root distribution. Consequently
$$
\mathbb E|X_{N,R}-X_{N,R+h}|
=2\mathbb E[(X_{N,R}-X_{N,R+h})_+]\le2h/R.
\tag{1}
$$
This is a full first-moment difference even when both distributions have escaped mass in higher moments. In particular with $R_N=2\pi t_N\to\infty$, every bounded Lipschitz expectation of $X_{N,R_N+h}(U_N)$ for a fixed positive offset $h$ has the same limit as that of $W_N$.

## 2. Identify the output density law before identifying its full point law

Suppose along a subsequence that $W_N\Rightarrow\Lambda$. The actual full finite output arrays at $t_N$ have exact mean intensity one at the independently retained common origin. They are tight for vague counting measures by Markov on a countable nested compact exhaustion. Let a further weak subsequential outgoing law be $Q$, stationary by uniform origin and finite mean intensity at most one by Fatou.

Use the maintained exact finite radial characteristic inequality with the bounded Poisson Laplace probe, fixed $D,h>0$:
$$
\mathbb E e^{-D X_{N,h+2\pi t_N}(U_N)}
\le \mathbb E e^{-D X_{N,h}(U_{N,t_N})}
\le \mathbb E e^{-D X_{N,h+2\pi t_N}(U_N)}+\frac{D^2}{2h}.
\tag{2}
$$
The original first and last expectations converge to $\mathbb E e^{-D\Lambda}$ by (1). For each fixed $h$ the middle expectation converges to $\mathbb E_Q e^{-D X_h}$, with the line Poisson density $X_h(\xi)=\int k_h(x)d\xi(x)$ and normalized Cauchy kernel $k_h(x)=2h/(h^2+4\pi^2x^2)$. This is standard compact kernel convergence followed by uniform first-moment control of its integrable tails (exact finite first intensity one suffices); no convergence in mean of the unbounded field is claimed.

Let $\Lambda_Q$ denote the invariant component spatial intensity of $Q$. The stationary ergodic theorem on local integrable counts, plus the expression of the positive broad Cauchy kernel as a weighted average of centered interval densities whose weights move to large lengths, gives $X_h\to\Lambda_Q$ in probability as $h\to\infty$. Its bounded Laplace expectations therefore converge to $\mathbb E e^{-D\Lambda_Q}$. Taking $h\to\infty$ in (2) proves
$$
\mathbb E e^{-D\Lambda_Q}=\mathbb E e^{-D\Lambda},\qquad D>0.
$$
Uniqueness of the Laplace transform for finite nonnegative variables identifies $\operatorname{Law}(\Lambda_Q)=\operatorname{Law}(\Lambda)$. All variables are finite almost surely by finite intensity/finite mean bounds; countable parameter intersection and ordinary continuity suffice if desired. Neither equality of the original and outgoing point laws nor persistence of a finite-level uncentered Hilbert field has been inferred.

## 3. Full J-core stationarity closes the arbitrary-density weak limit

Let $f_N$ be any fixed positive product-ratio root observable in the full bounded determining algebra. The maintained uniform late-time gradient bound (Eq. (6)) gives
$$
|\mathbb E J_N f_N(U_{N,t_N})|\le C_f t_N^{-1/4}\log(2+t_N)\longrightarrow0.
\tag{3}
$$
Here the exact finite semigroup identity identifies this expectation with the time derivative of the finite propagated root mean at $t_N$; arbitrary initial random arrays are allowed by averaging the uniform bound. The gauge-free cot generator weak continuity passes this expectation to $J(f;Q)$ along the outgoing weak subsequence. Its proof uses the compensated pole vector, symmetric physical-level integration and positive damping, so does not require the outgoing first intensity to equal one or its escaped gauge to vanish. Consequently $J(f;Q)=0$ for every finite positive product ratio probe.

Apply the now independently verified full J-core + density-mixture theorem: any stationary realizable weak law with this full hierarchy of zero gauge-free generator expectations is exactly the Sine₂ mixture at its own invariant component-density law, including possible density above one in individual components and vacuum. The verified density conditioning proof obtains stationarity on the unit-rescaled conditional laws before applying the full graph-norm core, not a scalar one-ratio completeness assertion. This identifies
$$
Q=\int \mathrm{Sine}_{2,\lambda}\,d\operatorname{Law}(\Lambda)(\lambda).
\tag{4}
$$
All outgoing weak subsequences along the original moving-density convergence produce the same (4), proving the full forward statement.

Conversely, if outgoing laws have a weak limit $Q$, extract a further weak limit of the tight nonnegative laws of $W_N$ along any subsequence. The preceding argument identifies that limit as the law of $\Lambda_Q$, regardless of the choice of subsequence. Thus the whole sequence of moving-density laws converges to this law. Since each positive-density Sine₂ process is translation ergodic at its stated intensity (and vacuum has deterministic zero intensity), its mixing measure in (4) is precisely the invariant component-density distribution, so the characterization is injective at the level of mixing laws.

If the output limit is unit Sine₂, this distribution is $\delta_1$, equivalent to $W_N\to1$ in probability; conversely that moving-density convergence gives weak unit Sine₂ by (4). The sharp pair-UI result in the pinned separate source says in precisely this same simultaneous time regime that full outgoing weak Sine₂ plus all local square UI is equivalent to $\mathbb E(W_N-1)^2=V_N(2\pi t_N,0)\to0$. This distinguishes the exact weak and weak-plus-pair thresholds without substituting a stronger density moment for the weak one.

**Boundary.** This result solves the complete dimension-and-time joint weak relaxation classification for the actual auxiliary finite cot-level process, using the established all-product J stationarity core to remove the previous arbitrary-density late-law obstruction. It does not evaluate these moving densities at bounded native microscopic times and does not retrospect the original spectral law from arbitrary diverging ages. The literal all-odd application at $t_N\gg N/\log N$ is already supplied by the separate sharp pair theorem; none of those results is the original unperturbed BGS proof.
