# Refined exact-flow Poisson variance transport: universal joint-time pair relaxation from broad density variance

**Theorem.** For arbitrary deterministic or random finite circular unitary spectra, let $X_{N,h}$ be the unweighted, mean-one circular Poisson density at unfolded radial height $h>0$ and uniform common root, as in the pinned raw slope theorem. Let
$$
V_N(h,t)=\mathbb E[(X_{N,h}(U_t)-1)^2],
$$
where $U_t$ is the actual auxiliary finite central cot-level rank-one Lévy flow from the given array and expectations include root and all independent matrix randomness. For a numerical universal constant $C$, all $N\ge2$, $h>0$, $t\ge0$,
$$
V_N(h+2\pi t,0)\ \le\ V_N(h,t)\
\le V_N(h+2\pi t,0)+\frac{C}{h}V_N(h/2,0)+\frac{C}{h^2}.
\tag{1}
$$
This strengthens the elementary universal additive $1/h$ upper transport precisely when the original broad field is close to its unit mean.

1. If the original raw zero-frequency slope $B=0$ (defined in the zero-slope theorem), all local pair-count square uniform integrability holds for the outputs at **every** sequence of times $t_N\ge0$, bounded or unbounded, even without an initial weak-law assumption.
2. Suppose only the original broad variance condition
   $$
   \lim_{h\to\infty}\limsup_{N\to\infty} V_N(h,0)=0.
   \tag{2}
   $$
   Then at **every** simultaneous arbitrary diverging microscopic sequence $t_N\to\infty$, the genuine full auxiliary outputs converge weakly to unit Sine₂ and have all local square-count uniform integrability. This needs neither original pair UI nor original raw slope zero nor original soft log-energy bounds. It is a forward joint-time relaxation, not retrospection at diverging times.
   
Exact maintained inputs: \`gauge_free_levy_raw_low_band_slope_conservation.md\`, SHA256 \`5aa4a53887756f27c962c3ceeb01ed0f7bdc6227e2923ee69b70d537788c687e\`, Eqs. (2),(3), and \`uniform_levy_gradient_decay_and_joint_time_full_sine_relaxation.md\`, SHA256 \`f926f59d19139faef172a30e0a80ef40c2c6d1beceef74d72b84bd2d28793776\`, §§3–4. The new broad zero-slope-to-pair-UI theorem is \`general_zero_raw_low_band_slope_forces_pair_UI_and_full_Levy_retrospection.md\`, exact SHA \`57f79008bc39d7022ee5188567ecc63149595f8e4038a44e853c2ccb9ba1fc27\`. No physical BGS initial variance condition or native auxiliary-invariance condition is claimed.

## 1. Conditional marked derivative and its genuine quadratic production

Write $q_m=N^{-1}p_m$, $A_m(t)=\mathbb E|q_m(U_t)|^2$ and let $P_m(t)\ge0$ be the exact Haar rank-one cot-square production of the maintained theorem:
$$
A_m'(t)=-4\pi(m/N)A_m(t)+P_m(t).
\tag{3}
$$
For an independent fresh Haar direction $v$ and a common uniform angular origin $\theta$, write
$$
H_v(h,\theta)=v^*\frac{I+e^{-h/N+i\theta}U_t}{I-e^{-h/N+i\theta}U_t}v,
\qquad b=\Re H_v(h,\theta)>0.
$$
The exact quadratic Poisson jump residue (maintained source Eq. (3)) identifies the whole nonnegative production profile:
$$
2\sum_{m\ge1}e^{-2hm/N}P_m(t)
  =2\pi\mathbb E\frac{|\partial_h H_v(h,\theta)|^2}{b}.
\tag{4}
$$
Here expectations also include the current random $U_t$, and every origin uses the same rank-one update before averaging. There is no independent choice of origin-dependent phase or vector.

For any fixed finite $U$, exact Haar weight moments give
$$
\mathbb E_v|v^*U^mv|^2
  =\frac{|p_m|^2+N}{N(N+1)}
  \le |q_m|^2+\frac1{N+1}.
\tag{5}
$$
This follows by expanding in any eigenbasis (multiplicities allowed) and using $\mathbb E(N|v_i|^2)(N|v_j|^2)=N(1+\mathbf1_{i=j})/(N+1)$. The analytic expansions at height $h$ are
$$
H_v=1+2\sum_{m\ge1}e^{-hm/N+im\theta}v^*U_t^m v,\qquad
\partial_h H_v=-2\sum_{m\ge1}(m/N)e^{-hm/N+im\theta}v^*U_t^m v.
$$
Parseval, (5), and the elementary geometric estimate
$(N+1)^{-1}\sum_{m\ge1}e^{-hm/N}\le 1/h$ give
$$
\mathbb E(b-1)^2\le V_N(h,t)+1/h,\qquad
\mathbb E|\partial_h H_v|^2
 \le C h^{-2}\big(V_N(h/2,t)+1/h\big).
\tag{6}
$$
For the second inequality use $(m/N)^2e^{-hm/N}\le C/h^2$ and the remaining exponential $e^{-hm/N}$; $V_N(h/2,t)=2\sum e^{-hm/N}A_m(t)$. These manipulations use absolutely convergent positive coefficient series at each finite height, with no count UI assumption.

The exact deterministic per-label differential inequality also used in the maintained raw source is
$$
|\partial_h H_v|\le b/h .
\tag{7}
$$
Indeed for a single point the derivative's modulus divided by its positive real part is $2e^{-h/N}/[N(1-e^{-2h/N})]=1/[N\sinh(h/N)]\le1/h$. Positive weights and the triangle inequality give (7) for every direction, including tiny weights and coincident labels.

On $b\ge1/2$, the ratio in (4) is at most $2|\partial_h H_v|^2$. On $b<1/2$, (7) bounds it by $b/h^2\le1/(2h^2)$, and
$\Pr(b<1/2)\le4\mathbb E(b-1)^2$ by Markov. Using (6) and monotonicity of $V_N(h,t)$ in $h$ via nonnegative Fourier coefficients therefore gives the dimension- and time-uniform **refined production bound**
$$
2\sum_{m\ge1}e^{-2hm/N}P_m(t)
 \le \frac{C}{h^2}\left(V_N(h/2,t)+\frac1h\right).
\tag{8}
$$
This is a full mixed-sign quadratic production estimate, not a selected primitive trace amplitude calculation. In particular no inverse marked denominator moment was assumed or needed.

## 2. Integrate exactly along the radial drift characteristic

Duhamel in the scalar finite identity (3), followed by multiplication by $2e^{-2hm/N}$ and Tonelli on the positive production, gives
$$
V_N(h,t)=V_N(h+2\pi t,0)
+\int_0^t 2\sum_{m\ge1}e^{-2(h+2\pi(t-r))m/N}P_m(r)\,dr.
\tag{9}
$$
The diameter/time independent bound from the maintained source, also immediate from (4),(7), is
$$
2\sum_{m\ge1}e^{-2hm/N}P_m(r)\le 2\pi/h^2
$$
since $\mathbb E b=1$. Hence for any $a>0$, $r\ge0$, the same characteristic gives
$$
V_N(a,r)\le V_N(a+2\pi r,0)+1/a-1/(a+2\pi r)
\le V_N(a,0)+1/a .
\tag{10}
$$
This preliminary coarse estimate does not require the initial broad field to be small.

For the integral in (9) set $v=h+2\pi(t-r)\ge h$. By (8) and (10),
$$
2\sum_{m\ge1}e^{-2vm/N}P_m(r)
 \le C v^{-2}\left(V_N(v/2,r)+1/v\right)
 \le C v^{-2}\left(V_N(h/2,0)+3/v\right).
$$
Here monotonicity on the original array is used at $v/2\ge h/2$; no uniform bound of $h V_N(h,0)$ over growing $h$ and $N$ is imposed. Integrate with $dv=-2\pi dr$ over $v\in[h,h+2\pi t]$, bounding by the integral to infinity, to obtain (1). The lower bound is positivity of production. This remains valid for arbitrarily large individual finite times, not just fixed times in the dimension-first limit.

## 3. Arbitrary joint times and genuine pair uniform integrability

If $B=0$ for the original arrays, the proved zero-slope theorem gives $h\limsup_NV_N(h,0)\to0$. For any time sequence $t_N\ge0$, (1) and monotonicity give
$$
h\limsup_N V_N(h,t_N)\le
 h\limsup_N V_N(h,0)+C\limsup_N V_N(h/2,0)+C/h\longrightarrow0.
$$
The positive broad tiling proof of that theorem then gives square-count UI for the outputs at these arbitrary joint times. No weak-limit convergence of the initial or outgoing matrices was assumed for this implication.

Now assume only (2). For any fixed $h$ and $t_N\to\infty$, the first term on the right of (1) tends to zero: for every fixed $R>0$, eventually $h+2\pi t_N\ge R$, so its dimension limsup is at most $\limsup_N V_N(R,0)$, and take $R\to\infty$. No joint control of broad $R_N$ is required. Multiplying the remaining two terms by $h$, taking dimension limsup and then $h\to\infty$, gives
$$
\limsup_{h\to\infty}h\limsup_NV_N(h,t_N)=0.
$$
Consequently the true outputs, along any such time sequence, have zero raw slope and all local square UI even if the original slope is nonzero or infinite.

Condition (2) also ensures that every original weak subsequential law has component density one: choose one sufficiently large fixed height with bounded dimension-limsup variance, use the lower positive Poisson kernel on each fixed window to get a uniform local second-moment cap, so first intensity is preserved; then compact convergence of the compensated positive field and first-moment tail truncation give the limiting broad variance at most $\liminf_N V_N(h,0)$. The broad line Poisson average tends in probability to the invariant component density by the positive interval-average form of the ergodic theorem. Condition (2) therefore pins that density to one for every subsequential weak law. Tightness uses the exact finite mean intensity one and requires no original weak limit as an additional hypothesis.

Apply the already established simultaneous joint-time full weak Sine₂ relaxation to each converging original subsequence (its component density is one, with no count UI needed by that proof). Every subsequence of the outputs thus has a further weak subsequence converging to Sine₂, so the entire output sequence converges. Coupling this to the square UI proved above yields the claimed full ordinary pair convergence to Sine₂ as well.

**Scope:** For a fixed finite positive microscopic time, the original raw slope is exactly conserved, so a sequence with original nonzero slope cannot obtain weak Sine₂ plus square UI at that fixed time. The present simultaneous diverging-time result is compatible: the shift $h+2\pi t_N$ acts before the dimension limit. A clock with one collapsed $\lfloor\sqrt N\rfloor$-label cluster (the previous sharp finite-slope adverse example) has $B=1$ but satisfies (2) and hence does gain square UI after any diverging sequence of auxiliary times; no weak or pair retrospection from unbounded ages is inferred. The physical initial spectrum's broad variance condition (2) remains a separate native estimate.
