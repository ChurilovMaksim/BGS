# Exact all-order local count uniform-integrability threshold along the cot Lévy radial characteristic

**Theorem.** Fix any real $p>1$ and one positive height $h$. For arbitrary deterministic or random finite unitary arrays and arbitrary auxiliary cot-level Lévy times $t_N\ge0$, let $U_{N,t_N}$ be the actual independently propagated output with the original independent common uniform root. Then the outgoing squares/real powers $C_a^p$ of local counts (all fixed finite $a>0$) are uniformly integrable **if and only if** the original moving positive density
$$
X_{N,h+2\pi t_N}(U_N)^p
$$
is uniformly integrable. The criterion is independent of the chosen fixed positive offset $h$. In particular for $t_N\to\infty$ (or more generally bounded away from zero), equivalently use $W_N^p=X_{N,2\pi t_N}(U_N)^p$. At diverging ages, combined with the exact full moving-density weak classification, this gives all local $p$th count UI and ordinary factorial convergence through every integer order $\le p$ for the outgoing same-density Sine₂ mixture, exactly when the moving density distribution converges and its $p$th powers are UI. No external count bound or initial weak law is required.

Inputs: exact finite cot density jump and convex characteristic calculation in `universal_one_ratio_levy_resolvent_and_cesaro_relaxation.md`, SHA256 `aad7cbbff407d98ff2f082062cca307fab7ffc4dcc29d7fda76f80b0b125ab60`, §5; fixed-height Poisson kernel comparison in `general_sharp_joint_time_Levy_full_pair_sine_criterion_and_native_log_prefix_application.md`, SHA256 `a52ea3f70f4eb8e96c1530fcdeb6b1dfca6019662134f9a9320a90642f3c9ec2`; arbitrary-density weak late law `general_all_density_joint_time_Levy_weak_law_exact_moving_density_mixture.md`, SHA256 `97ba3b50ab4c1ea317252dc1abb37101d6d4e68ec120391b7d276389ffc9d84e`. This stronger convex-tail mechanism is separate from the refined variance and zero-slope proofs; it does not assert their explicit variance rates.

## 1. Uniform per-jump displacement and all-power cot-square integral

At fixed positive radial height $v$, common origin and fresh Haar aperture, put $H=b+iY$ for the marked field, $b>0$. Use the exact finite real-gauge-centered level coordinate $s$ of the cot update (a translation of the actual level in the full Lebesgue integral). The actual density change satisfies
$$
\Delta X_v=2\frac{(\partial_vY)s+b\partial_v b}{s^2+b^2},
\qquad |\partial_vH|\le b/v.
$$
Only the harmless centered coordinate/sign may differ under the opposite phase convention; the absolute estimates and full level measure $ds$ are unchanged. Cauchy–Schwarz gives
$$
|\Delta X_v|\le \frac{2b}{v\sqrt{s^2+b^2}}\le 2/v,
\qquad
\int_{\mathbb R}|\Delta X_v|^q\,ds\le C_q b/v^q,\quad q>1,
\tag{1}
$$
where $C_q=2^q\int_{\mathbb R}(1+z^2)^{-q/2}dz<\infty$ by $q>1$. This is a per-update finite bound for every aperture, spectral multiplicity and field value, not just an averaged quadratic estimate. Conditional Haar expectation on the unmarked matrix and root gives $\mathbb E_v b=X_v$ (here the expectation subscript denotes fresh direction, not radial height).

For a smooth convex $\Phi$ on the positive half-line, the exact finite cot-level convex transport from the pinned source is
$$
(\partial_r-2\pi\partial_v)\mathbb E\Phi(X_v(U_{N,r}))
=\mathbb E\int_{\mathbb R}
[\Phi(X_v+\Delta X_v)-\Phi(X_v)-\Phi'(X_v)\Delta X_v]\,ds\ge0 .
\tag{2}
$$
The expectation includes the fresh Haar direction on the right, and root/current array on both sides. The signed linear term is exactly the PV mean, after averaging the same aperture marks; the remainder is ordinary and nonnegative. At each finite dimension and compact positive height interval the relevant functions are bounded on the compact group. The same symmetric generator and ordinary Duhamel justification thus applies even to positive polynomial-growth smooth convex $\Phi$. For nonsmooth powers below one can smooth by mollification of their $C^1$ convex extensions to the real line ($x_+^p$ or $(x-L)_+^p$), pass at fixed finite dimension and height by bounded convergence, and use (1) with powers $q>1$ to dominate the remainders. Equivalently derive the exact integrated inequalities from smooth approximants, with the estimates below uniform as the smoothing radius decreases. No weak-limit interchange is involved in this stage.

## 2. Convex power and tail remainder bounds

For $p\ge2$ the ordinary integral Taylor remainder of $\Phi_L(x)=(x-L)_+^p$, $L\ge0$, is nonnegative and at most
$$
C_p |\Delta X_v|^2 (X_v+2/v)^{p-2}{\bf1}_{\{X_v+2/v>L\}}.
$$
It is zero if the entire line segment between $X_v$ and $X_v+\Delta X_v$ lies below $L$, and otherwise bounded by the maximum second derivative on that segment. This includes $p=2$ by the Lipschitz first derivative. For $1<p<2$, the derivative $p(x-L)_+^{p-1}$ has uniform Hölder exponent $p-1$ on the real line; integrating the derivative difference instead gives the bound
$$
C_p|\Delta X_v|^p{\bf1}_{\{X_v+2/v>L\}} .
$$
The same estimates with arbitrarily small threshold shifts and a fixed additive smoothing radius in the base apply to mollifications; let that radius tend to zero in the finite identity. Using (1) and the exact conditional Haar mean of $b$, the right side of (2) for $\Phi_L$ is therefore bounded, respectively, by
$$
\begin{cases}
C_p v^{-2}\mathbb E\big[X_v(X_v+2/v)^{p-2}{\bf1}_{\{X_v+2/v>L\}}\big],&p\ge2,\\
C_p v^{-p}\mathbb E\big[X_v{\bf1}_{\{X_v+2/v>L\}}\big],&1<p<2 .
\end{cases}
\tag{3}
$$
All expectations are of the unmarked actual Poisson field at current time and height. In particular no inverse moment of $b$ or count prior enters. Fix $h>0$ and use heights $v\ge h$; constants depending on $p,h$ may harmlessly absorb $2/v\le2/h$.

## 3. Uniform characteristic moment and tail bound at arbitrary times

For each finite output age $t=t_N$, follow the full radial characteristic $v(r)=h+2\pi(t-r)$, $0\le r\le t$. Its starting height is $h+2\pi t$. Suppose the $p$th moments of those original moving fields are uniformly bounded. Apply (2),(3) first with $L=0$ to their $p$th power means $g_N(r)=\mathbb E X_{N,v(r)}(U_{N,r})^p$. For $p\ge2$,
$$
g_N(r)\le g_N(0)+C_{p,h}\int_0^r v(u)^{-2}(1+g_N(u))\,du
$$
using $X(X+2/h)^{p-2}\le C_{p,h}(1+X^p)$. For $1<p<2$ the exact first mean $\mathbb E X=1$ gives $g_N(r)\le g_N(0)+C_p\int_0^r v(u)^{-p}du$. Because $\int_0^t v(u)^{-q}du\le C_q h^{1-q}$ for all $q>1$, Gronwall in the first case and direct integration in the second give
$$
\sup_N\sup_{0\le r\le t_N}g_N(r)\le C_{p,h}(1+\sup_Ng_N(0)).
\tag{4}
$$
Only the given moving characteristic, not an arbitrary time-height supremum of the initial moments, is bounded.

Now assume UI of the original moving fields' powers, so the bound in (4) holds. For $L\ge 4/h+2$, the high event in (3) implies $X_v>L/2>1$. For $p\ge2$ its expectation is bounded by $C_{p,h}\mathbb E[X_v^{p-1}{\bf1}_{X_v>L/2}]\le C_{p,h}g_N(r)/L$; for $1<p<2$ it is bounded by $C_pg_N(r)/L^{p-1}$. Integrate (2) along the same full characteristic to obtain
$$
0\le\mathbb E\Phi_L(X_{N,h}(U_{N,t_N}))
   -\mathbb E\Phi_L(X_{N,h+2\pi t_N}(U_N))
\le C_{p,h}'L^{-\min(1,p-1)} .
\tag{5}
$$
The constant depends only on the uniform initial moving-$p$ moment bound, $p,h$, not on times or dimension. The initial tail expectation tends uniformly to zero by the assumed UI, so $X_{N,h}(U_{N,t_N})^p$ is UI, using $x^p{\bf1}_{x>2L}\le2^p(x-L)_+^p$.

Any fixed local count $C_a$ is bounded pointwise by $C_{a,h}X_{N,h}$ for all sufficiently large $N$ since the fixed-height circular Poisson kernel is uniformly bounded below by a strictly positive constant on that fixed unfolded window. By stationarity shift the window to the origin if necessary. Thus all outgoing $C_a^p$ are UI. Unlike the earlier broad geometric tiling argument, this implication uses the per-jump uniform magnitude and the high-tail-specific Taylor remainder, so does not require $h$ to grow.

## 4. Necessity and offset-independence

Conversely assume outgoing local $p$th count UI for every fixed bounded window. At a fixed positive height $h$, the outgoing Poisson field power $X_{N,h}^p$ is UI: truncate by a compact continuous spatial cutoff of radius $D$. Its $p$th power is bounded by a constant times the local count power in the enclosing window. The omitted field tends uniformly to zero in $L^p$ as $D\to\infty$ by Minkowski, the inverse-square circular kernel tail on shortest representatives, and the stationary uniform unit-bin $L^p$ count bound. Uniform $L^p$ bounds and the elementary inequality $|Y^p-Z^p|\le p|Y-Z|(Y+Z)^{p-1}$ for nonnegative $Y,Z$, followed by Hölder, show that the full field powers are uniformly approximated in $L^1$ by their compact truncation powers. Thus they are UI.

The nonnegative convex remainder in (2) gives the first inequality of (5) without any initial moment assumption. Hence all original moving fields' $p$th powers are UI by $\Phi_L$ and its high-tail lower bound. This proves necessity at the chosen fixed $h$.

For any other fixed positive $h'$, the circular Poisson semigroup makes the larger-height field convex-smaller by Jensen under the uniform root, and the direct finite height ratio in the pinned source bounds the smaller-height positive field pointwise by the larger times the ratio of heights (uniformly bounded for $h,h'>0$). Thus the moving-field UI criterion is independent of offset. If $t_N$ is bounded away from zero, the same comparison and Jensen apply to $R_N=2\pi t_N$ versus $R_N+h$, with bounded factor $1+h/R_N$; zero times in a finite initial segment do not affect the asymptotic characterization. This completes the stated equivalence for all ages and all real $p>1$.

**Scope.** The exact all-order tail propagation/backward criterion is for the genuine finite cot-level auxiliary dynamics. For arbitrary diverging ages, it combines with the full moving-density weak theorem to give genuine outgoing factorial moment measures at every fixed integer order whose original moving density power is UI. It is not a proof of original native BGS, unbounded native pair integrability, or native invariance under the auxiliary evolution. At bounded times, offset-independence plus necessity and sufficiency do imply propagation of local $p$th UI both ways through this finite microscopic flow (the input-to-output shift stays bounded above and below for each fixed $h$); this is a genuine general strengthening of the earlier square-only backward result.

## 5. Full fixed-positive-age inverse for every fixed factorial order

Combine the new all-order UI transport with the independently verified bounded-time ergodic weak retrospection, `general_fixed_positive_microscopic_levy_time_full_ergodic_retrospection.md`, SHA256 `4ff73335a6d302a6b8bacd5f4df006193517fd40c0d448a1405570dc2b6e099a`. For arbitrary bounded times $0\le t_N\le T$ and any finite fixed integer $k\ge2$ (indeed any real $p>1$), genuine outgoing weak unit Sine₂ **and** local $k$th count UI imply original weak unit Sine₂ by ergodic retrospection and original local $k$th count UI by the preceding characteristic theorem plus bounded shift. Conversely original weak Sine₂ and local $k$th UI give outgoing weak Sine₂ by the established fixed-time weak semigroup/invariant Sine₂ plus its compact time-continuity (take subsequences $t_N\to t\in[0,T]$), and outgoing local $k$th UI by this new theorem. Ordinary factorial measures of every fixed integer order at most $k$ then converge in both directions. The assertion holds separately for every $k$, and simultaneously when the UI premise is given for all fixed orders. At $t_N=t>0$ this is a genuine all-order one-fixed-positive-age retrospective theorem, not an inverse at diverging times.

## 6. Actual all-odd native full factorial relaxation at the same sharp prefix scale

Retain the precise native prefix input of TRACE-651 (L1), `physical_native_raw_leclerc_pressure_prefix.md`, SHA256 `7ab2df10f0fb48c62e6a7b3bccc62af8a444598e3d1eebdec68851538e7d8947`: literal fixed $\tau=10^{-80}$, zero twist, all sufficiently large **odd** dimensions; $J_N=\lfloor(1/P+a)\log N\rfloor$ with positive constants $a,b$ and normalized $|p_m/N|\le CN^{-b}$ for $1\le m\le J_N$.

The usual circular Erdős–Turán interval discrepancy estimate (the exact same input and normalization already maintained in `actual_one_step_mesoscopic_fisher_relaxation_sharp_from_prefix.md`, SHA256 `c407950a543b2bd07ded35bf3a5a24f9dfbefddab7a3c73cfeb76ff3d22867e6`, Eq. (2)–(3) discussion) gives the empirical turn-circle measure $\mu_N=N^{-1}\sum_j\delta_{\theta_j/(2\pi)}$ discrepancy
$$
D_N=\sup_I|\mu_N(I)-|I||\le C(1/J_N+N^{-b}\log(2J_N))=O(1/\log N).
$$
Here $I$ is any circular interval; the arc discrepancy costs at most a factor two compared with a star discrepancy. On the turn circle the Poisson kernel at $r=e^{-R/N}$ has maximum $\coth(R/(2N))$, minimum $\tanh(R/(2N))$, and is monotone on each half-circle. Its total variation is exactly
$$
2[\coth(R/(2N))-\tanh(R/(2N))]=4/\sinh(R/N)\le4N/R,\qquad R>0 .
$$
For each root angle, integration by parts of the kernel translated by that angle against the empirical probability minus uniform, using the bounded cumulative discrepancy on the cut and periodic cancellation at endpoints, therefore gives
$$
\sup_{\rm root}|X_{N,R}(U_N)-1|\le 4D_N N/R.
$$
This bound holds at **all** heights, without any requirement that $R=o(N)$. Consequently for the actual all-odd native arrays and any auxiliary ages $t_N\log N/N\to\infty$ the actual moving density $W_N=X_{N,2\pi t_N}(U_N)$ converges uniformly in root to one. In particular every fixed real $p>1$ power is UI. The sharp moving-density weak classification and the all-order count UI threshold now give actual full weak Sine₂ and convergence of **every fixed-order local factorial moment measure** for the true outgoing central cot-level Lévy process at those ages. This strengthens the previously proved ordinary pair conclusion for this particular auxiliary process, not the original deterministic spectrum. The weak critical-prefix adverse comparator in the sharp moving-age source continues to show that this mesoscopic age scale cannot in general be reduced using the exact native short-prefix and determinant information alone. No claim concerns native unperturbed BGS, one fixed microscopic age for the physical pin, or original $J_2$.
