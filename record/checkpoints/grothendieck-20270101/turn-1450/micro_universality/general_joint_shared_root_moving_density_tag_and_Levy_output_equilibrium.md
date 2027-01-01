# The actual moving broad density is the joint outgoing ergodic intensity tag under a shared origin

**Theorem.** For arbitrary deterministic or random finite unitary arrays, let $t_N\to\infty$ be arbitrary diverging microscopic cot-level Lévy times and use the same independent common uniform root for the original and the actual outgoing spectra. Put $R_N=2\pi t_N$ and
$$
W_N=X_{N,R_N}(U_N)
$$
for the original positive unmarked circular Poisson density at this moving radial height, and let $\xi_{N,t_N}$ be the outgoing rooted counting measure. Then if $W_N\Rightarrow\Lambda$ in distribution, there is **joint**, not merely marginal, convergence
$$
(W_N,\xi_{N,t_N})\ \Longrightarrow\
(\Lambda,\mathrm{Sine}_{2,\Lambda}),
\tag{1}
$$
where conditional on the first coordinate being $\lambda$, the second coordinate has the canonical intensity-$\lambda$ sine law (vacuum at $\lambda=0$). Moreover in every joint subsequential limit the first coordinate is almost surely the invariant ergodic-component density of the **same** outgoing point configuration. Neither first-count UI, square UI, an initial weak law, nor any initial component-density assumption is needed.

In particular the exact moving density law characterizes convergence of the whole jointly observed pair; the weak output by itself determines this joint tag since density is a measurable function of its configuration. This does not claim an independent copy of the output intensity or independence of the tag from the output. It does not assert pointwise conditional convergence at each observed finite tag value. With moving $p$th power uniform integrability ($p>1$), the all-order count-UI theorem further gives joint convergence for every bounded continuous function of the tag times a compact factorial probe of fixed integer order $\le p$, by truncating the corresponding local count power. All assertions concern the actual auxiliary finite process and same root, not native zero-age universality.

Exact inputs:
* `gauge_free_levy_raw_low_band_slope_conservation.md`, SHA256 `5aa4a53887756f27c962c3ceeb01ed0f7bdc6227e2923ee69b70d537788c687e`, §1 exact holomorphic trace drift and Eq. (3);
* `general_refined_Levy_Poisson_variance_transport_and_arbitrary_time_pair_relaxation.md`, SHA256 `3a6302c39696da18284023dfb0ecb631cae9cc452035904dc604ca5ec5ba6fbd`, Eq. (10) finite coarse variance transport;
* `general_all_density_joint_time_Levy_weak_law_exact_moving_density_mixture.md`, SHA256 `97ba3b50ab4c1ea317252dc1abb37101d6d4e68ec120391b7d276389ffc9d84e`, Eq. (1) moving-height L¹ comparison and its full weak Sine density mixture identification;
* `general_all_order_count_UI_exact_Levy_radial_characteristic_threshold.md`, SHA256 `cf6dba331fb1af4d8f69bb5f352dca072e28b31cc4d82553f9162832ab607e0d`, for the optional all-order count-power premise.

## 1. Exact conditional spatial mean transport at the same origin

The finite central Lévy generator satisfies the exact pointwise holomorphic trace drift $J_N q_m=-2\pi m q_m/N$, $q_m=\operatorname{Tr}U^m/N$, for every positive integer $m$ (the finite polynomial-in-phase calculation of the pinned raw slope source). Finite semigroup differentiation thus gives
$$
\mathbb E[q_m(U_{N,t})\mid U_{N,0}]=e^{-2\pi mt/N}q_m(U_{N,0}).
$$
A single uniform angle $\theta$, sampled independently of the entire flow, enters the actual Poisson field through its absolutely convergent finite-height Fourier expansion
$$
X_{N,h}(U,\theta)=1+2\Re\sum_{m\ge1}e^{-hm/N}q_m(U)e^{im\theta}
$$
(up to one harmless consistent reversal of angular signs). At any finite $N,h>0$ the sum is absolutely bounded uniformly in the matrix and root, because $|q_m|\le1$. Conditioning on the full input matrix and this **same** origin, without averaging the origin independently between the stages, gives the exact equality of random variables
$$
\mathbb E[X_{N,h}(U_{N,t},\theta)\mid U_{N,0},\theta]
=X_{N,h+2\pi t}(U_{N,0},\theta).
\tag{2}
$$
Independent initial matrix randomness is harmless because the conditional trace drift is pointwise in its input, and the independent root is unchanged by the flow.

For each finite dimension, both fields in (2) are bounded random variables at their strictly positive heights, so elementary conditional variance identity yields the exact finite mean square difference
$$
\mathbb E|X_{N,h}(U_{N,t},\theta)-X_{N,h+2\pi t}(U_{N,0},\theta)|^2
=V_N(h,t)-V_N(h+2\pi t,0).
$$
Both variance terms refer to the ordinary unconditional mean one including the root and input randomness; this is not subtraction of limiting divergent moments. The established finite universal quadratic characteristic (refined transport source Eq. (10)) bounds the difference by $1/h-1/(h+2\pi t)\le1/h$. Thus
$$
\mathbb E|X_{N,h}(U_{N,t},\theta)-X_{N,h+2\pi t}(U_{N,0},\theta)|\le h^{-1/2}.
\tag{3}
$$
At $t=t_N$, the exact pointwise height ratio and equal original means, from the pinned moving-density source, further give $\mathbb E|X_{N,h+R_N}(U_{N,0},\theta)-W_N|\le2h/R_N$. Combining with (3), for every **fixed** $h>0$,
$$
\mathbb E|X_{N,h}(U_{N,t_N},\theta)-W_N|\le h^{-1/2}+2h/R_N .
\tag{4}
$$
This finite inequality needs no uniform input moments and makes no replacement by independent roots.

## 2. Identify the actual output component, not just its distribution

The joint laws of $(W_N,\xi_{N,t_N})$ are tight: $W_N\ge0$ has exact mean one and outgoing rooted spectra have exact finite count intensity one. Let $(W,\xi)$ be any joint weak subsequential limit, with stationary outgoing marginal $Q$, finite mean intensity at most one. For each fixed $h$, uniform actual first-intensity tail truncation of the positive periodized Poisson kernel, followed by compact convergence, gives
$$
(W_N,X_{N,h}(U_{N,t_N},\theta))\ \Longrightarrow\
(W,X_h(\xi)),\qquad
X_h(\xi)=\int\frac{2h}{h^2+4\pi^2 x^2}\,d\xi(x)
$$
along this same joint subsequence. To justify this jointly, first use a continuous compact truncation which is a continuous local functional of the outgoing point measure; the other coordinate $W_N$ is already in the weak pair. Its omitted field tail is small in expectation uniformly by exact prelimit intensity one and integrable kernel decay. The limit tail is small by its finite intensity. Bounded probability tests or the usual converging-together argument give the stated joint convergence.

The absolute difference of the two real coordinates is nonnegative continuous, so Portmanteau for its bounded truncations, followed by monotone convergence, passes (4) to
$$
\mathbb E|X_h(\xi)-W|\le h^{-1/2}.
\tag{5}
$$
This is valid even if $\{W_N\}$ or outgoing Poisson field moments have escaped; no equality of finite and limiting first moments has been used. For the stationary finite-intensity limit, its broad positive Poisson density $X_h(\xi)$ tends in probability to its invariant component density $\Lambda_Q(\xi)$ by the spatial ergodic theorem and positive interval-average form of the kernel (indeed in $L^1$, since the broad averages and their conditional density share the same finite mean). Let $h\to\infty$ in (5) along integers if needed. The triangle inequality in probability (or in $L^1$) gives
$$
W=\Lambda_Q(\xi)\quad \text{almost surely}.
\tag{6}
$$
Thus the tag is a measurable function of the very outgoing realization; the claim is not inferred solely from equality of its marginal distribution.

## 3. Complete joint-law identification and optional factorial observables

By the independently verified full moving-density weak classification, if $W_N\Rightarrow\Lambda$, the outgoing point marginal of every subsequential joint law is the canonical mixture of sine laws at $\operatorname{Law}(\Lambda)$. These positive-density components are stationary ergodic at their declared intensities, and the zero-density component is exactly vacuum. Equation (6) then determines the unique joint law with the tag: conditional on the tag it is the corresponding canonical Sine law. All subsequential joint weak limits coincide, giving (1).

Conversely any weak convergence of the outgoing law forces convergence of $W_N$ by the previously proved moving-density marginal theorem; (6) then forces this same joint law. For the optional factorial assertion let a compactly supported continuous $k$-point factorial test be multiplied by a bounded continuous scalar function of $W_N$, with integer $k\le p$. Its absolute value is bounded by a constant times the $k$th count power of one fixed enclosing window. Moving $W_N^p$ UI gives outgoing count-power UI by the exact characteristic theorem, so the joint bounded-test limit extends by count truncation to this factorial test. The factorial observable with compact support is continuous under vague counting measure convergence, including multiplicities, after ordinary identical-label partition subtraction, and its limit under (1) is the corresponding mixture integral. This verifies joint convergence only for the stated integrated bounded-tag tests, not a stronger pointwise disintegration assertion.

**Boundary.** The true conditional trace drift makes this an actual shared-origin tag theorem, strengthening the earlier marginal density classification at diverging cot-level ages. The very useful $h^{-1/2}$ mean-error comparison is a finite conditional-variance estimate, not a statement that the original microscopic configuration remains close to the perturbed one. It gives no retrospective transfer from unbounded age, no native initial stationarity or ergodicity, and no solution of the literal unperturbed BGS problem.
