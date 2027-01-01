# The moving original complex Herglotz tag determines the exact shared-root outgoing density, escaped gauge, and entire spectral lift

**Theorem.** For arbitrary deterministic or random finite unitary arrays, let $t_N\to\infty$ be an arbitrary simultaneous diverging cot-level Lévy microscopic age, with one independent common uniform origin used throughout. Put $R_N=2\pi t_N$, and write the actual moving original **complex** tag
$$
Z_N=Z_{N,R_N}(U_{N,0},\theta),\qquad
Z_{N,R}(U,\theta)=\frac{1}{N}\sum_j\frac{\lambda_j+e^{-R/N+i\theta}}{\lambda_j-e^{-R/N+i\theta}} .
$$
Use the original ordinary characteristic ratio of the actual outgoing unitary under this same root, normalized to one at zero, with the adjoint/exponential convention of the maintained entire secular lift theorem. Jointly observe its outgoing rooted counting measure $X_N^{\rm out}$ and entire normalized ratio $Q_N^{\rm out}(z)$.

The complex moving tags have tight laws. If $Z_N\Rightarrow Z=\lambda+i y$, then
$$
(Z_N,X_N^{\rm out},Q_N^{\rm out})\ \Longrightarrow\ (Z,X,Q)
$$
jointly in complex, vague, and entire compact-open topologies. The limit is uniquely specified by:
* conditional on $Z=\lambda+i y$, $X$ is intensity-$\lambda$ Sine₂, with vacuum at $\lambda=0$;
* the actual escaped real Stieltjes constant of the outgoing configuration is $D=-\pi y$, and $\lambda$ is the invariant component density of this *same* configuration;
* with canonical spatial reciprocal PV $h_X^0=\operatorname{pv}\sum_{x\in X}1/x$ (zero on vacuum),
$$
Q(z)=e^{(i\pi-h_X^0-D)z}\prod_{x\in X}(1-z/x)e^{z/x}.
$$
Every joint subsequential limit has these properties with its actual moving complex tag. Conversely weak convergence of the outgoing pair consisting of the point process and its entire ratio implies convergence of the moving original complex tags, because the two tag coordinates are measurable functions of the outgoing stationary lift. The statement includes escaped mass, random density components, vacuum, arbitrary correlation of the two tag coordinates, and lack of an original weak law or count moment UI. It is not a claim that the complex tag distribution has a new universal marginal beyond the known analytic normalization; its law depends on the original moving broad field.

This is a full joint outgoing spectral-lift classification at diverging auxiliary cot ages, not an inverse from diverging ages or a proof of the unperturbed native BGS. Exact inputs: known full secular Cauchy lift `common_origin_secular_lift_and_cauchy_escape.md` SHA256 `13a6e935f36312cc2c8cde34c130cb4d38ddd977993eb04394ea7ba629daa4ab`; automatic stationary canonical PV `general_stationary_canonical_stieltjes_principal_value_from_ergodic_Hilbert_transform.md` SHA256 `42362744071a723304f9cafc99fe146ca2e6641bbded067492c3813d17297118`; exact conditional holomorphic drift and quadratic characteristic in `general_joint_shared_root_moving_density_tag_and_Levy_output_equilibrium.md` SHA256 `3abe45a4ad284ead14143ba0b63b5e705b8cced05280f2bca427054653d8af82`; full moving-density weak classification SHA `97ba3b50ab4c1ea317252dc1abb37101d6d4e68ec120391b7d276389ffc9d84e`.

## 1. Conditional complex-field comparison at the same origin

The normalized complex field has positive real part, center value one in the disk, and quadratic origin mean
$$
\mathbb E|Z_{N,R}-1|^2=2V_N(R,0)
$$
(with the same identity at arbitrary output times). Indeed its one-sided Fourier expansion is $1+2\sum_{m\ge1}e^{-Rm/N+im\theta}q_m$, with one consistent eigenphase-sign choice; integration yields twice the real-part variance. For every $0<p<1$, the analytic mean-value argument on the right half-plane gives
$$
\mathbb E|Z_{N,R}|^p\le \sec(\pi p/2)
$$
uniformly in $R,N$ and any initial matrix. Apply the principal power and use $\Re z^p\ge\cos(\pi p/2)|z|^p$. Thus the moving complex tags are tight, even if their first absolute or second moments are not uniformly integrable.

The genuine holomorphic trace drift, conditional on the original matrix and same origin, passes termwise through the absolutely convergent finite-height Fourier expansion and gives
$$
\mathbb E[Z_{N,h}(U_{N,t},\theta)\mid U_{N,0},\theta]
=Z_{N,h+2\pi t}(U_{N,0},\theta).
$$
At each finite dimension both variables are bounded on the group at their positive heights. Conditional complex mean-square identity (or its real and imaginary counterparts) plus the exact finite variance bound therefore gives
$$
\mathbb E|Z_{N,h}(U_{N,t},\theta)-Z_{N,h+2\pi t}(U_{N,0},\theta)|^2
=2[V_N(h,t)-V_N(h+2\pi t,0)]\le2/h.
\tag{1}
$$
This is a difference of two finite means, never of limiting divergent moments.

For each original matrix the deterministic radial derivative bound is
$$
|\partial_R Z_{N,R}|\le R^{-1}\Re Z_{N,R}.
$$
For each label its derivative/real-part ratio is $1/[N\sinh(R/N)]\le1/R$; use the triangle inequality and positive real parts for the sum. Taking expectation over the same uniform root, $\mathbb E\Re Z_{N,R}=1$ for every finite $R$, gives the exact complex shift control
$$
\mathbb E|Z_{N,R+h}(U_{N,0})-Z_{N,R}(U_{N,0})|
\le\log(1+h/R).
\tag{2}
$$
In particular at the actual joint diverging ages, (1),(2) imply
$$
\mathbb E|Z_{N,h}(U_{N,t_N},\theta)-Z_N|
\le\sqrt{2/h}+\log(1+h/R_N)
\tag{3}
$$
for every fixed $h>0$. This strengthens the earlier same-root *real* tag bound and needs neither a conjugate moment assumption nor arbitrary-origin comparisons.

## 2. Identify both tag coordinates in the actual outgoing lift

The known entire secular lift tightness theorem applies to each sequence of outgoing arrays, including their randomness conditional on the independent origin. Together with tightness of $Z_N$, extract any joint weak limit $(Z,X,Q)$, with the outgoing stationary point marginal of finite intensity at most one. Under the maintained convention the analytic unnormalized Stieltjes lift is $H=i\pi-Q'/Q$, and at positive unfolded height $z=i h/(2\pi)$ the normalized complex Herglotz field equals $-i H(z)/\pi$. Every limit of the outgoing ratio is nonzero at every nonreal probe (its zeros are exactly the real configuration and it is normalized at zero). Compact-open convergence therefore implies joint convergence of this complex field at each fixed $h$, also jointly with the already observed moving original complex tag. For instance use the continuous derivative/quotient map away from zeros. This requires no tail re-estimation of a separate uncentered conjugate field.

The absolute complex difference is nonnegative continuous, so Portmanteau with bounded truncations in (3) yields
$$
\mathbb E\left|-\frac{i}{\pi}H\big(i h/(2\pi)\big)-Z\right|
\le\sqrt{2/h}
\tag{4}
$$
for every fixed $h$. By the stationary PV construction, $H(z)=H_X^0(z)+D$ with a finite invariant real constant $D$, where $H_X^0(z)=\operatorname{pv}\sum_{x\in X}(x-z)^{-1}$. Its broad vertical limit is $H_X^0(i h/(2\pi))\to i\pi\lambda(X)$ in probability (imaginary part by the density ergodic theorem, real part by Abel summation of the convergent reciprocal PV), including vacuum. The known joint secular stationarity makes $D$ invariant under translations. Let $h\to\infty$ in (4) along a sequence and use convergence in probability to conclude
$$
Z=\lambda(X)-iD/\pi\quad\text{almost surely}.
\tag{5}
$$
No moment of $D$ has been assumed or deduced. This equality is a relation on the joint limit; in particular matching of the two complex marginals is not the reason for the identification.

## 3. Identify the whole conditional microscopic law and entire ratio

Whenever the moving complex tag converges in law, its real part does as well. The full arbitrary-density moving weak theorem therefore identifies the outgoing point marginal of any joint limit as the Sine₂ mixture at the law of $\lambda=\Re Z$. By (5) its invariant component density is $\lambda$, and the joint law of $(X,D)$ is stationary under translations of $X$ leaving $D$ unchanged. Conditional on a fixed positive density $\lambda$ the point marginal is the spatially ergodic Sine₂ law of that density (if $\lambda=0$ it is the deterministic vacuum). Disintegrating this law further by the invariant real $D$, its conditioned laws are stationary and average to an ergodic law. Extremality, applied to any mark event and its complement and then a countable determining test family, implies they are the same Sine₂ law at that density almost surely. Hence conditional on the entire complex tag $Z$, not just its real part, the local unmarked law is precisely Sine₂ at that real density. This is a conditional-independence statement given density for the **outgoing equilibrium mixture**; it is not an assertion of such independence for arbitrary nonergodic input laws.

The known entire lift factorization with the actual reciprocal PV and escaped real constant gives $Q(z)$ exactly as in the theorem. To verify the PV normalization directly, its Herglotz logarithmic derivative is $i\pi-Q'/Q=H_X^0+D$; near zero the canonical reciprocal product has derivative zero, so the normalized ratio's linear exponential coefficient is $i\pi-h_X^0-D$. The entire product is locally convergent by the absolutely integrable reciprocal-square tail. This identifies the law of every triple $(Z,X,Q)$ uniquely from the distribution of $Z$, proving full joint convergence. Conversely tightness of the moving complex tag and the measurable relation (5) identify each moving-tag subsequence from any convergent outgoing lift; uniqueness gives full convergence.

The 17c screened/literal completion criterion can additionally read the escaped-gauge obstruction directly from this moving tag on the outgoing sequences at these diverging ages: their unmarked laws are already sine-density mixtures (hence satisfy the screened hierarchy by the established converse), and the material tilt diagnostic in each joint cluster is exactly $\mathbb E[\min(1,\Re Z)\min(1,\pi^2(\Im Z)^2)]$. If one invokes the separately verified literal/screened completion theorem, the criterion for their literal circular Gibbs residual is zero material tilt in every such moving-complex cluster. This is a use of the completion theorem at the correct dimension-first outgoing order; it does not infer a native zero-age diagnostic merely from control at moving broad original heights.

**Related bounded-age fact.** For any bounded time sequences $t_N\le T$, (1),(2) applied instead with the original fixed broad height $h$ give
$$
\mathbb E|Z_{N,h}(U_{N,t_N})-Z_{N,h}(U_{N,0})|
\le\sqrt{2/h}+\log(1+2\pi T/h).
$$
Thus any joint subsequential limiting original and outgoing entire lifts at such ages have the same invariant pair of component density and escaped real gauge, by taking dimension limit first at fixed $h$ and then $h\to\infty$. This is tag preservation under the actual coupling, not an assertion that the whole conditional point-law semigroup at arbitrary nonunit density has been identified from this estimate alone.
