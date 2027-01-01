# Complete pair-uniform-integrability threshold for simultaneous diverging cot Lévy ages, at arbitrary density

**Theorem.** For arbitrary deterministic or random finite unitary arrays, let $t_N\to\infty$ be arbitrary simultaneous diverging microscopic cot-level rank-one Lévy times and keep one independent uniform common origin. Set
$$
R_N=2\pi t_N,\qquad W_N=X_{N,R_N}(U_N)
$$
where $X_{N,h}$ is the true unweighted mean-one circular Poisson density. Then the actual full outgoing rooted spectra at $t_N$ have uniform integrability of the square of the count in every fixed bounded interval **if and only if** $\{W_N^2\}$ is uniformly integrable. No initial local count bound, convergence, ergodicity or component-density assumption is required.

Consequently, by the separate exact moving-density weak classification, whenever $W_N\Rightarrow\Lambda$ and $\{W_N^2\}$ is uniformly integrable, the actual outgoing weak law and all ordinary local pair integrals converge to those of the Sine₂ mixture at the law of $\Lambda$, with its finite second density moment. Conversely, outgoing weak convergence with all local square-count UI implies convergence of the moving density distribution to that mixture's own invariant density law and UI of its squares. For $\Lambda=1$ the result specializes to the exact $L^2$ moving-density criterion for unit Sine₂ plus its ordinary pair convergence. This is classification of a genuinely diverging auxiliary evolution, not a proof of the original unperturbed native BGS law or backward inference from diverging ages.

Exact inputs:
* prior finite convex radial characteristic `universal_one_ratio_levy_resolvent_and_cesaro_relaxation.md`, SHA256 `aad7cbbff407d98ff2f082062cca307fab7ffc4dcc29d7fda76f80b0b125ab60`, §5 Eq. (9);
* true quadratic cot-square production, Haar weights and coarse transport `general_refined_Levy_Poisson_variance_transport_and_arbitrary_time_pair_relaxation.md`, SHA256 `3a6302c39696da18284023dfb0ecb631cae9cc452035904dc604ca5ec5ba6fbd`, Eqs. (4)–(10);
* finite Poisson height ratio and distant-past truncation `general_sharp_joint_time_Levy_full_pair_sine_criterion_and_native_log_prefix_application.md`, SHA256 `a52ea3f70f4eb8e96c1530fcdeb6b1dfca6019662134f9a9320a90642f3c9ec2`;
* positive disjoint tiling and fixed-height square-tail convergence `general_zero_raw_low_band_slope_forces_pair_UI_and_full_Levy_retrospection.md`, SHA256 `57f79008bc39d7022ee5188567ecc63149595f8e4038a44e853c2ccb9ba1fc27`, §§2–3;
* full moving-density weak classification `general_all_density_joint_time_Levy_weak_law_exact_moving_density_mixture.md`, SHA256 `97ba3b50ab4c1ea317252dc1abb37101d6d4e68ec120391b7d276389ffc9d84e`.

## 1. Density-independent production: use differences of broad variances

Retain the exact variance $V_N(v,r)=\mathbb E[(X_{N,v}(U_{N,r})-1)^2]$ and nonnegative full quadratic production $\mathcal P_N(v,r)$ from the refined variance source. Its identity is
$$
\mathcal P_N(v,r)=2\sum_{m\ge1}e^{-2vm/N}P_m(r)
=2\pi\,\mathbb E\frac{|\partial_v H_v^{\rm mark}|^2}{b},\quad
b=\Re H_v^{\rm mark}>0.
$$
Here $H_v^{\rm mark}$ is the genuine fresh Haar-direction Herglotz field at height $v$, and $P_m(r)$ is the exact cot-square production of $N^{-1}\operatorname{Tr}U^m$ (the reused letter $v$ here denotes height only, not the Haar vector). The exact derivative bound $|\partial_v H_v^{\rm mark}|\le b/v$ and $\mathbb E b=1$ give the previous universal $\mathcal P_N(v,r)\le2\pi/v^2$.

For arbitrary positive $u$, $u^2 e^{-2u}\le C(e^{-u}-e^{-2u})$, since $u^2/(e^u-1)$ has finite supremum on $u>0$. Use exact Haar second moments and analytic Fourier Parseval as in the refined production source, but retain this **difference** of exponential weights for the unweighted part:
$$
\mathbb E|\partial_v H_v^{\rm mark}|^2
\le \frac{C}{v^2}\left[V_N(v/2,r)-V_N(v,r)+\frac1v\right].
\tag{1}
$$
In detail the unmarked normalized square trace coefficient $A_m(r)$ occurs with coefficient at most one; $(m/N)^2e^{-2vm/N}\le C v^{-2}(e^{-vm/N}-e^{-2vm/N})$ and the remaining additive Haar $1/(N+1)$ contribution is bounded by $C v^{-3}$ via the geometric series. The variance difference is nonnegative by the positive Fourier expansion. Every equality here is finite, including for repeated labels and independent random current arrays.
   
Split the marked positive real part at any $0<\delta\le1$. On $b\ge\delta$, the ratio in the production is at most $\delta^{-1}|\partial_v H_v^{\rm mark}|^2$; on $b<\delta$ the exact deterministic derivative bound gives at most $b/v^2\le\delta/v^2$. No probability estimate on near-zero marked density, and no inverse moment, is needed. Thus
$$
\mathcal P_N(v,r)\le\frac{C}{v^2}
\left[\delta+\delta^{-1}\left(V_N(v/2,r)-V_N(v,r)+1/v\right)\right].
\tag{2}
$$
In contrast to the earlier refinement around the unit mean, (2) also works when the broad field converges to a random density other than one, with vacuum components: only its change in variance between nearby scales matters.

## 2. Bound integrated production at the moving height for bounded second moments of $W_N$

Suppose $\sup_N\mathbb E W_N^2<\infty$, a necessary consequence of square UI. Fix $h\ge1$, $M>h$, and in the characteristic from time zero to $t_N$ write $v=h+2\pi(t_N-r)$. The previous exact lower and coarse upper variance transport give
$$
0\le V_N(v/2,r)-V_N(v,r)\le
 V_N(R_N+h-v/2,0)-V_N(R_N+h,0)+2/v.
\tag{3}
$$
Indeed use the upper bound at $v/2$ with its true shifted initial height $v/2+2\pi r$, and the nonnegative-production lower bound at $v$ with its initial height $v+2\pi r$. These become the two stated heights exactly. For $h\le v\le M$, both initial heights differ from $R_N$ by bounded offsets. The finite height ratio inequality from the sharp moving-age source says, for $0<a<c$,
$$
0\le V_N(a,0)-V_N(c,0)
\le [(c/a)^2-1]\,[1+V_N(c,0)] .
$$
Here $c=R_N+h\ge R_N$, so $1+V_N(c,0)\le\mathbb E W_N^2$ by Fourier monotonicity. For fixed $h,M$ the factor $(c/a)^2-1$ tends uniformly to zero as $R_N\to\infty$. The difference on the right of (3) thus vanishes uniformly on the fixed near-past range.

Integrate (2) over physical time in this range, using $dv=-2\pi\,dr$. The dimension limsup is bounded by $C[\delta/h+\delta^{-1}/h^2]$. Over the rest $v>M$, use the universal actual $\mathcal P_N(v,r)\le2\pi/v^2$ and obtain total at most $1/M$. First $N\to\infty$, then $M\to\infty$, and finally choose $\delta=h^{-1/2}$ to conclude
$$
\limsup_N\int_0^{t_N}\mathcal P_N(h+2\pi(t_N-r),r)\,dr\le C h^{-3/2},
\qquad h\ge1.
\tag{4}
$$
No uniform control of initial moving offsets over growing $M$ or ultra-long radial scales was assumed; their contribution was discarded only by the dimension-uniform distant-past estimate. This proves precisely the extra $o(1/h)$ production needed to lift arbitrary-density square tails.

## 3. Exact convex-tail transport and lifting to local square counts

For $L\ge0$, let $\Phi_L(x)=(x-L)_+^2$ for $x\ge0$. For a smooth convex approximation of $\Phi_L$ with second derivative between zero and two (ordinary mollification of this convex function on the real line suffices), the exact finite radial entropy identity in the pinned source gives a linear transport term $2\pi\partial_h\mathbb E\Phi_L(X_h)$ and a nonnegative Taylor remainder at most $\mathcal P_N(h,r)$. The estimate follows directly by subtracting $\Phi_L'(X_h)\Delta X_h$ inside the actual level-jump integral; the linear part is the exact PV mean and the square integral is the same true $\mathcal P_N$ as above. At every fixed finite dimension and positive fixed height interval the Poisson fields are bounded on the compact group, so the smoothed convex functions and all relevant finite integrands have the required boundedness there, even though their growth as functions on all $[0,\infty)$ can be quadratic. Duhamel along the radial characteristic is the same finite argument as in the pinned Eq. (9). Sending the mollification to zero at fixed finite $N,h,t_N$ by bounded convergence gives
$$
\begin{split}
0\le&\ \mathbb E\Phi_L(X_{N,h}(U_{N,t_N}))
   -\mathbb E\Phi_L(X_{N,h+R_N}(U_N))\\
\le&\ \int_0^{t_N}\mathcal P_N(h+2\pi(t_N-r),r)\,dr .
\end{split}
\tag{5}
$$
There is no need to pass an unbounded test through a weak spectral limit in obtaining (5).

For the upper implication now assume $\{W_N^2\}$ is uniformly integrable. The circular Poisson convolution semigroup and conditional Jensen under the uniform root show
$$
\mathbb E\Phi_L(X_{N,h+R_N}(U_N))\le\mathbb E\Phi_L(W_N).
$$
Hence (4),(5) give
$$
\limsup_N\mathbb E\Phi_L(X_{N,h}(U_{N,t_N}))
\le\limsup_N\mathbb E\Phi_L(W_N)+C h^{-3/2}.
\tag{6}
$$
The first term tends to zero as $L\to\infty$.

For a fixed interval size $a>0$, use the disjoint-cell tiling of the broad positive field of the outgoing arrays exactly as in the zero-raw-slope theorem. For $h\ge\max(1,2a)$ and sufficiently large finite $N$ the positive Poisson kernel is at least $c/h$ on shortest distances at most $h$. Tile $M_h=\lfloor h/a\rfloor\ge h/(2a)$ disjoint $a$-cells there. If any cell count $C_j>K$ with $K\ge2 Lh/c$, then $X_{N,h}>2L$. Thus pointwise
$$
\Phi_L(X_{N,h})\ge\frac{c^2}{4h^2}\sum_{j=1}^{M_h} C_j^2{\bf1}_{\{C_j>K\}}.
$$
On no high cell the right side is zero. Each cell has the same count law as $C_a$ by root stationarity, with no independence, so
$$
\mathbb E C_a^2{\bf1}_{\{C_a>K\}}
\le C_a' h\,\mathbb E\Phi_L(X_{N,h}(U_{N,t_N})).
$$
First take dimension limsup at fixed $h,L,K$, then $K\to\infty$, then $L\to\infty$ using (6). The resulting tail limsup is at most $C_a''h^{-1/2}$. Send $h\to\infty$. This is precisely square-count UI for every outgoing bounded interval. Fixed finite initial segments of dimensions cause no issue because their counts are deterministically bounded by the finite dimensions.

## 4. Necessity and full arbitrary-density pair classification

Suppose instead the outgoing local square counts are uniformly integrable. For each fixed $h>0$ the squared outgoing circular Poisson field is uniformly integrable. To check explicitly, truncate the field by a continuous compact cutoff of radius $D$. The truncated field is bounded by $C_h$ times the count in a fixed enclosing interval, so its square is UI by assumption. The omitted far field is uniformly small in $L^2$ as $D\to\infty$: the fixed-height circular kernel on shortest representatives is bounded by $C_h/(1+x^2)$ and stationary unit-bin second count moments are uniformly bounded. Minkowski over the unit bins therefore gives a summable inverse-square tail estimate. The full squared field is then uniformly approximated in $L^1$ by the squares of the compact truncations, since $\|Y^2-Z^2\|_1\le\|Y-Z\|_2\|Y+Z\|_2$ and the $L^2$ norms are uniformly finite. Such a uniformly approximable family of UI variables is UI.

The lower bound of convex transport (5) now implies
$$
\sup_N\mathbb E \Phi_L(X_{N,R_N+h}(U_N))\longrightarrow0
\qquad (L\to\infty).
$$
For nonnegative $x$, $x^2{\bf1}_{\{x>2L\}}\le4(x-L)_+^2$, hence the squares of these shifted original positive densities are UI. The finite pointwise comparison
$$
W_N\le(1+h/R_N)\,X_{N,R_N+h}(U_N)
$$
transfers square UI to $W_N$, since $R_N\to\infty$ and the factors are eventually uniformly bounded (any finite initial set of positive-age terms is harmless; a zero initial age, if present, may simply be omitted in this asymptotic statement). This proves necessity.

Combining the two implications with the already proved full simultaneous arbitrary-density moving-law theorem gives a complete density-and-pair threshold. When $W_N\Rightarrow\Lambda$ and $W_N^2$ is UI, the limit has finite $\mathbb E\Lambda^2$, and the outgoing weak Sine₂ mixture's ordinary compact pair statistics converge by the now proved local square UI and the standard compact factorial-measure truncation. Conversely such outgoing weak and square-UI convergence identifies the moving density distribution and forces its square UI by the same necessity. The proofs retain the original independent common origin and actual finite cot-level process throughout, and do not claim a native unperturbed input law, a vanishing native J generator, or retrospection from unbounded microscopic age.
