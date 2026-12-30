# Deterministic adaptive-depth CMV: Gram free-energy curve and backward current-state tests

**Scope.** This is a strengthening of the deterministic signed-block-area and beta-two terminal floor mechanism. It replaces the separate pointwise small-Verblunsky bound and sharp radial profile by one integrated weighted Gram free-energy curve, using adaptive blocks. It also removes all actual path-tightness and past-history martingale conditions: only fixed-depth endpoint laws are needed, and they follow from a finite sum of explicit backward current-state signed quadrature/area tests. In the Gaussian-vector selection setting, the weighted integrated Gram curve is uniformly concentrated about its deterministic mean. The actual native mean integrated curve and the remaining backward marked tests are not known. No independent eigenphase or phase-increment ensemble is introduced. This is a sufficient deterministic mechanism, not a proof of BGS.

## 1. Integrated Gram curve supplies radial profile and the needed smallness

Keep the fixed simple $N$-point spectrum and any selected positive cyclic weights of the companion, and let $D_j(w)>0$ be its monomial Gram determinants, $D_0=D_1=1$. Put $L_j=-\log D_j$, $\ell_j=-\log(1-|\alpha_j|^2)$ for $0\le j\le N-2$. The exact Szegő norm recurrence gives
\[
 L_j=\sum_{l=0}^{j-2}(j-1-l)\ell_l,\qquad
 L_{j+1}-L_j=\sum_{l=0}^{j-1}\ell_l.
\tag{1}
\]
All $\ell_j\ge0$, so the linear interpolation $f_N$ of points $(j/N,L_j/N)$ is convex and nondecreasing. Suppose simply that at every fixed $0\le u<1$,
\[
 f_N(u)\longrightarrow F(u):=u+(1-u)\log(1-u).
\tag{2}
\]
We show that this condition implies exactly the needed radial clock, without any individual $N^{-1/2+o(1)}$ cap. For any fixed $0<u<1$, by convexity the slopes of $f_N$ at mesh points tending to $u$ are bounded above and below by secants using fixed points $u\pm\eta$ and $u\pm2\eta$ for sufficiently small $\eta>0$. Pointwise (2), followed by $\eta\downarrow0$, bounds both by $F'(u)=-\log(1-u)$. The slopes are nonnegative and monotone, so their convergence to this continuous target is uniform on every fixed ([0,c]), $c<1$: a finite subdivision on an interior compact interval and monotonicity give uniform squeezing; near zero, bound between zero and the slope at a fixed small positive point and use $F'(0)=0$. To handle the last mesh point just beyond $c$, run the same argument on a larger fixed $c'<1$.

By (1), this gives uniform cumulative logarithmic reflection profile, and successive differences show $\max_{j<cN}\ell_j\to0$. Since $0\le \ell-(1-e^{-\ell})\le \ell^2/2$ for $\ell\ge0$,
\[
 \sup_{0\le u\le c}\left|Q_N(u)+\log(1-u)\right|\to0,\qquad
 Q_N(u)=\sum_{0\le j<\lfloor uN\rfloor}|\alpha_j|^2,
 \quad a_N(c):=\max_{j<cN}|\alpha_j|\to0.
\tag{3}
\]
Indeed the cumulative difference between $\ell_j$ and $|\alpha_j|^2=1-e^{-\ell_j}$ is bounded by half the maximum $\ell_j$ times the bounded cumulative logarithmic profile. Conversely if (3) holds, the quadratic-to-log difference is $o(1)$ on each fixed $c<1$, and (1) with a Riemann--Stieltjes sum yields (2). Thus (2) is equivalent to the uniform sharp radial clock on each fixed depth; importantly, it implies only $a_N(c)\to0$, which will suffice below. It does not assert that the native mean profile equals $F$.

### Frozen Gaussian vectors: the actual integrated curve is asymptotically deterministic

Use the notation of the all-depth Gaussian-seed Gram budget companion. Let the independent weight variables be $E_i$ of rate-one exponential law, $y_i=\log E_i$, $S=\sum E_i$, $w_i=E_i/S$. The exact weighted Vandermonde expansion gives, for fixed support and each $j$,
\[
 L_j=L_j^0-F_j(y)+j\log(S/N),\qquad
 F_j(y)=\log\sum_{|I|=j}\pi_{j,I}\exp\Big(\sum_{i\in I}y_i\Big).
\tag{4}
\]
Here the positive subset probabilities $\pi_{j,I}$ depend only on the fixed spectrum, not on the vector. The derivative of $F_j$ in any one coordinate is its tilted inclusion probability between zero and one (finite positive sum, differentiate directly). Thus it is coordinatewise 1-Lipschitz uniformly over supports and all $j$.

For completeness, expose $y_1,\ldots,y_N$ in order. The Doob martingale increments of $F_j$ are, conditional on the exposed past, centered functions of the next $y_i$ that are 1-Lipschitz: conditional averages over independent future variables preserve the coordinate Lipschitz bound. If $H$ is any 1-Lipschitz real function then $|H(y)-H(0)|\le|y|$, so the centered $H(y)-EH(y)$ has an absolute exponential moment uniformly over such $H$ for some fixed positive exponent, since $E e^{a|y_i|}<\infty$ for $0<a<1$. Expanding the conditional log moment-generating function at zero gives a uniform bound $C\lambda^2$ for $ |\lambda|\le a_0$ sufficiently small. Iterating conditional expectations and optimizing the exponential Markov bound yields
\[
 \Pr\{|F_j-EF_j|>t\}\le2\exp[-c_1\min(t^2/N,t)].
\tag{5}
\]
The constants do not depend on support or $j$. Taking $t=C\sqrt{N\log N}$ with sufficiently large $C$ and a union bound over the $N$ depths gives simultaneous concentration.

The common normalization obeys $\Pr(|\log(S/N)|>C\sqrt{\log N/N})=O(N^{-4})$ by the elementary exponential Chernoff estimate. Also $E|\log(S/N)|=O(N^{-1/2})$: on $S/N\ge1/2$, use $ |\log t|\le2|t-1|$ and variance $1/N$. On $S/N<1/2$, Chernoff gives $\Pr(S/N< e^{-s})\le\exp[N(1-s-e^{-s})]$ for $s\ge\log 2$. The exponent is negative at $\log2$ and has derivative at most $-N/2$ thereafter, so its integrated tail (and the threshold boundary term) is exponentially small. Consequently (4)-(5) prove on a simultaneous high-probability set
\[
 \boxed{\max_{1\le j\le N}|L_j-E_w L_j|\le C\sqrt{N\log N}.}\tag{6}
\]
In particular the weighted free-energy curve divided by $N$ is uniformly concentrated around its deterministic mean function of the actual support. If that mean curve converges pointwise to $F$ of (2), one frozen vector can be chosen from the simultaneous high-probability event to satisfy (2). The further backward marked conditions below must also hold for those selected arrays; (6) does not establish them or the deterministic mean curve.

## 2. Adaptive blocks: no separate coefficient cap is required

Use the exact relative-phase recursion of the terminal-block companion,
$\psi_{j+1}=x/N+T_{A_j}(\psi_j)$, $A_j=\alpha_j B_j(e^{i\theta})$,
where the single uniform common origin is the only randomness after weights have been frozen. Write vector states $v=(\psi(x_i))_{1\le i\le d}$, for fixed $x_i>0$. Fix $c<1$ and $k_c=\lfloor cN\rfloor$. Partition indices $0,\ldots,k_c-1$ into consecutive blocks of length at most $L_N\to\infty$, chosen so
\[
 L_N^2 a_N(c)\to0,\qquad L_N/\sqrt N\to0.
\tag{7}
\]
Such a choice exists by (3), e.g. integer part of $\min(a_N(c)^{-1/3},N^{1/4})$ with the first term omitted if $a_N(c)=0$. Choosing a different mesh for each fixed depth is harmless, as no simultaneous shrinking terminal window is required.

For a block $b\le j<b+L_b$, put $q_b=\sum_{j\in b}|\alpha_j|$, $Q_b=\sum_{j\in b}|\alpha_j|^2$, $\Delta u_b=L_b/N$. Let $Z_b,W_b,I_b$ have exactly the definitions (8) of the terminal-block companion. Its second-order recursion is valid with the sharpened deterministic error
\[
 v_{b+L_b}-v_b=\mathbf x\Delta u_b+F(v_b,Z_b)+H_b(v_b)+R_b,
 \qquad |R_b|\le C_{\mathbf x}(q_b^3+q_b\Delta u_b),
\tag{8}
\]
where coordinatewise $F(v,Z)=2\operatorname{Im}[(e^{iv}-1)Z]$ and $H_b$ is exactly the quadratic expression (9) of that source. To see the sharper remainder, repeat its deterministic Taylor audit with $\sum |F|\le Cq_b$, $\sum |G|\le C\sum |\alpha_j|^2\le Cq_b^2$, logarithm cubic remainder at most $C\sum|\alpha_j|^3\le Cq_b^3$. The true within-block displacement is at most $C_{\mathbf x}(q_b+\Delta u_b)$, and replacing the linear displacement by the frozen first-order sums costs at most $C_{\mathbf x}(\Delta u_b+q_b^2)$ since $q_b\le L_N a_N(c)=o(1)$. These estimates in the same Taylor expansion prove (8) with an absolute uniform bound independent of pointwise block shape. By Cauchy--Schwarz,
\[
 \sum_b q_b^3\le (L_N a_N(c))\,L_N\sum_{j<k_c}|\alpha_j|^2=o(1),\qquad
 \sum_b q_b\Delta u_b\le \frac{L_N}{N}\sum_{j<k_c}|\alpha_j|=o(1).
\tag{9}
\]
The last bound is at most $L_N\sqrt{Q_N(c)/N}$. Thus the full deterministic endpoint error tends to zero with no rate for $a_N(c)$ besides its vanishing.

The unmarked and restricted Hardy current-state cancellations of the companion survive these adaptive blocks with summable $O(q_b^3)$ errors. Indeed the exact first-order Möbius difference gives $B_j(z)=z^{j-b}B_b(z)+O(q_b)$ on the circle, so $Z_b=B_bP_b+O(q_b^2)$, $W_b=B_b^2 P_b^{(2)}+O(q_bQ_b)$, $Z_b^2=B_b^2P_b^2+O(q_b^3)$. In the unmarked covariance/area calculation, $|E B_j\bar B_h|\le C\sum_{r=h}^{j-1}|\alpha_r|$ for $j>h$; multiplying by $|\alpha_j\alpha_h|$ and summing gives $O(q_b^3)$. The analytic current-state marks of total nonnegative degree at most two annihilate the leading $B_b^2$ terms exactly as before. These partial cancellations do not establish the general tests below.

## 3. Backward comparison: one current-state signed test per endpoint observable

The terminal floor transfer requires only weak convergence of the same-time vector of relative phases at each fixed $c<1$; it does not require the relative-phase path law at preceding depths. A backward-generator comparison therefore removes native history-dependent marks and path tightness completely.

For the fixed finite endpoint parameters $x_i>0$, define smooth bounded vector fields $V_1(v)_i=2\sin v_i$ and $V_2(v)_i=2(\cos v_i-1)$. Write
\[
 \mathcal A g=\tfrac14(V_1V_1^{\mathsf T}+V_2V_2^{\mathsf T}):D^2g.
\tag{10}
\]
For every actual deterministic block, let $P_b$ be the one-step transition operator of a **reference** diffusion of time one with generator $\Delta u_b\,\mathbf x\cdot\nabla+Q_b\mathcal A$. Equivalently its Itô noise coefficients over this unit interval are $\sqrt{Q_b/2}V_1,\sqrt{Q_b/2}V_2$. This diffusion is just a reference test-function construction; it does not randomize the original angle or the actual coefficients. For a terminal $f\in C_c^\infty(\mathbb R^d)$, define deterministic smooth backward tests $g_{b+L_b}=P_{b+L_b}\cdots P_{\text{last}} f$ (empty product $f$ at $k_c$), and $g_b=P_b g_{b+L_b}$. No unknown native joint law occurs in these tests beyond the positive scalar sequence $Q_b$.

All these $g_b$ have uniformly bounded derivatives through order four on $\mathbb R^d$, with constants depending on $f,\mathbf x,c$ and a bound for $Q_N(c)$, not on the mesh. Here is a justification of the uniformity: concatenate the reference intervals and rescale each by its positive total clock $\Delta u_b+Q_b$, giving a diffusion on a time interval of length $c_N+Q_N(c_N)=O(1)$, with drift coefficient at most $|\mathbf x|$ and the two smooth noise vector fields multiplied by deterministic factors of absolute value at most one. All spatial derivatives of the noise vector fields are uniformly bounded. The stochastic variational equations for the first through fourth spatial derivatives of the flow have bounded linear coefficients and lower-order polynomial forcing; differentiating the Picard integral equations proves these variational equations, and Itô moment estimates/Gronwall inductively bound all their finite moments over this bounded time interval. The chain rule and the bounded smooth terminal $f$ give the asserted derivative norms. This is the elementary smooth-coefficient diffusion semigroup derivative estimate; no spatial ellipticity is needed. It follows by two iterations of Itô's formula (or the generator integral formula) that
\[
 P_b g_{b+L_b}(v)=g_{b+L_b}(v)+\Delta u_b\,\mathbf x\cdot\nabla g_{b+L_b}(v)
 +Q_b\mathcal A g_{b+L_b}(v)+r^{\rm ref}_b(v),
 \quad \sup_v |r^{\rm ref}_b(v)|\le C_f(\Delta u_b+Q_b)^2 .
\tag{11}
\]
Indeed the generator on each unit interval is a fixed linear combination of a bounded first-order and a smooth bounded second-order differential operator. Its square acting on the uniformly $C^4$-bounded function is bounded by $C_f(\Delta u_b+Q_b)^2$; the transition semigroup is a contraction in supremum norm. The sum of (11) remainders tends to zero since $\sum_b(\Delta u_b+Q_b)=O(1)$ and the largest of these clocks tends to zero by (3),(7).

For the true deterministic update, Taylor (8) with the same test and (9) gives
\[
 \begin{split}
 g_{b+L_b}(v_{b+L_b})-g_{b+L_b}(v_b)
 ={}&\Delta u_b\,\mathbf x\cdot\nabla g_{b+L_b}(v_b)+Q_b\mathcal A g_{b+L_b}(v_b)\\
 &+\mathcal R_b(v_b,\theta)+r_b(\theta),\quad
 \sum_b\sup_\theta|r_b(\theta)|=o(1),\\
 \mathcal R_b(v,\theta)={}&\nabla g_{b+L_b}(v)\cdot[F(v,Z_b)+H_b(v)]\\
 &+\tfrac12D^2g_{b+L_b}(v)[F(v,Z_b),F(v,Z_b)]-Q_b\mathcal A g_{b+L_b}(v).
 \end{split}\tag{12}
\]
The Taylor remainder bound uses the uniform $C^3$ norms, $ |F\!|\le C_d q_b$, $ |H_b|\le C_d q_b^2$, and (9), plus $\sum_b(\Delta u_b)^2=o(1)$. The displayed residual is a known bounded-smooth-coefficient linear combination of the same eight real drivers of the earlier block criterion: the two components of $Z_b$, the real and imaginary parts of $Z_b^2,W_b$, $ |Z_b|^2-Q_b$, and $I_b$. The last subtraction exactly cancels the isotropic reference covariance, since $F_i=V_{1,i}\operatorname{Re}Z_b+V_{2,i}\operatorname{Im}Z_b$. Every mark in (12) involves the actual **current block state only** and the explicit deterministic backward functions constructed from the positive clocks $Q_b$.

Here is the sole remaining signed condition in this strengthened criterion, for every fixed $c<1$, every finite positive list $x_i$, and every terminal $f\in C_c^\infty(\mathbb R^d)$:
\[
 \boxed{\qquad \sum_{\text{blocks }b} E_\theta\,\mathcal R_b(v_b,\theta)\longrightarrow0.\qquad}\tag{13}
\]
One may prove it by vanishing of the separate eight driver sums with their respective explicit derivative marks; (13) also permits cancellation across drivers. It requires no full path tightness, independent block refreshment, history conditioning, or generic classes of native random test functions. In particular it is strictly less demanding than proving a full functional martingale problem for the actual relative phases. The general current-state (13) for the actual native map remains open, notwithstanding the restricted Hardy cancellation in §2.

By (11)-(12) and the identity $g_b=P_b g_{b+L_b}$, telescoping actual origin expectations gives
\[
 E_\theta f(v_{k_c})-g_0(v_0)=\sum_b E_\theta\mathcal R_b(v_b,\theta)+o(1)\to0,
\tag{14}
\]
where the actual initial state $v_0=(x_i/N)_i$ tends to zero. The deterministic $g_0(v_0)$ is exactly the expected reference diffusion endpoint test. This is a direct one-time marginal comparison; it asserts no native path-law convergence.

## 4. Reference diffusion limit and true terminal count transfer

We verify that the deterministic reference chain used above converges to the desired finite-depth coupled sine equation under (3). Regard its cumulative positive noise clock as continuous piecewise linear $q_N(u)$ on $[0,c_N]$, $c_N=k_c/N$, with increments $Q_b$ on the true blocks. It converges uniformly to $q(u)=-\log(1-u)$ on the fixed depth, by (3), monotonicity and continuity. Stretch time by $r_N(u)=u+q_N(u)$, let $u_N(r)$ be its inverse and $\widetilde q_N(r)=r-u_N(r)$. Both are nondecreasing 1-Lipschitz on the stretched interval. Extend both constantly past its endpoint to a common bounded stretched horizon $R>c+q(c)+1$. They converge uniformly to the corresponding stretched clocks $u(r),\widetilde q(r)$ with the same constant extensions (uniform convergence of $r_N$, strict monotonicity of the limiting $r$, and inverse continuity).

The reference diffusion in stretched time has drift $\mathbf x u_N'(r)$ and covariance $\widetilde q_N'(r)(V_1V_1^{\mathsf T}+V_2V_2^{\mathsf T})/2$. These time-dependent scalar rates are defined almost everywhere, bounded by one; the extended process is constant after its endpoint. The bounded coefficients imply reference path tightness by fourth-moment increment bounds $C|r-s|^2$ (Itô/BDG and bounded drift). Every reference subsequential limit satisfies the martingale problem with deterministic Stieltjes clocks $du(r),d\widetilde q(r)$: in the martingale formula, bounded continuous spatial test functions and uniform clock convergence give convergence of the Stieltjes integrals on high-probability path-compact sets by fixed coarse Riemann sums. In the limit undo the stretched clock (or use its smooth inverse before stopping at $c$); in $u$-time the equation is
\[
 dV_i=x_i\,du+\sqrt{2/(1-u)}[\sin(V_i)dB_1+(\cos(V_i)-1)dB_2],\quad V_i(0)=0.
\]
Its smooth globally Lipschitz coefficients on $u\le c<1$ make the martingale problem unique by the standard Brownian representation and Lipschitz Itô well-posedness (an explicit argument appears in the original terminal-block companion). This proves convergence of the reference chain endpoint at $c$, with no analogous tightness assumption for the true deterministic phase paths. Combining (14) with this reference convergence identifies the true same-time phase vector; compact containment at this one endpoint follows already from its exact mean and nonnegativity in the original companion (or from convergence for all compact smooth terminal functions and probability-one reference law).

The original deterministic terminal floor transfer now applies unchanged. At the full CMV depth, writing $M_k(x)=\lfloor\psi_k(x)/(2\pi)\rfloor$ and $C_N(x)$ for the actual count on the angular $x/N$ interval, it gives for every $0<\eta<1$
\[
 \Pr_\theta\{C_N(x)\ne M_{k_c}(x)\}\le \eta+\frac{x/(2\pi)-E M_{k_c}(x)}{\eta}.
\tag{15}
\]
At beta two the coupled sine equation tends to its integer terminal count from above (Valkó--Virág, arXiv:0712.2000v4, Theorem 7; exact locators and count normalization in the original source). Letting fixed depth $c\uparrow1$ through count-continuity times and finally $\eta\downarrow0$ proves full joint common-origin Sine₂ counts and bounded local Laplace convergence under (2),(13). No last $o(N)$ coefficient estimate, no actual history tests or actual path-tightness hypothesis, no separate individual Verblunsky cap, no nonnative eigenphase ensemble, and no count-square uniform integrability are used. The repeated-label density-one corollary of the original source applies with the reduced distinct degree as before.

## 5. Exact native frontier

On the literal fixed BGS operator these reductions apply at simple dimensions (in particular the $41^n$ tower). For a frozen Gaussian cyclic seed, it is enough to evaluate the deterministic mean Gram curve to (2), by concentration (6), and prove (13) for the selected seed sequence and adaptive blocks. The actual two-sided Gram budget and logarithmic-prefix law of the companion give real linear-depth positivity and short-scale asymptotics, but not this sharp mean curve. The signed backward current-state tests are explicit finite sums of coefficients and Blaschke boundary values of the original weighted spectrum. They retain both ordered area and quadratic covariance deviations, and allow their signed compensation. The partial current-state Hardy cancellations are proved, not the general tests. This criterion is a constructive narrowing of the actual remaining task; it is not asserted that the literal coefficient or Gram data satisfy its hypotheses.
